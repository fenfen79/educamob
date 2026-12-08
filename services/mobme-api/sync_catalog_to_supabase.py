"""
Sincronizador Cloud-Native do Catálogo Curricular -> Supabase (`public.curriculum_chapters`).
Normaliza `chapter_id` determinístico único por arquivo, converte caminhos absolutos em relativos
(`content/...`), descarta arquivos meta (README, mapas, checklists) e faz upsert em lote no Supabase.
Uso:
  python services/mobme-api/sync_catalog_to_supabase.py [--dry-run] [--limit N]
"""
import argparse
import hashlib
import json
import os
import re
import sys
from dotenv import load_dotenv
from supabase import create_client

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_repo import extract_round_items


def sha256_text(text: str) -> str:
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()[:16]


def to_rel_content_path(p: str | None) -> str | None:
    if not p:
        return None
    norm = p.replace("\\", "/")
    if "content/" in norm:
        return "content/" + norm.split("content/", 1)[1].lstrip("/")
    return norm


def make_unique_chapter_id(rel_ebook_path: str) -> str:
    """
    Gera um chapter_id 100% único e determinístico a partir do caminho relativo do e-book:
    ex: 'content/medio/volume-unico/matematica/cap-13-funcao-quadratica/ebooks/funcao-quadratica.md'
     -> 'medio__volume-unico__matematica__cap-13-funcao-quadratica__funcao-quadratica'
    """
    p = rel_ebook_path.replace("\\", "/")
    if p.startswith("content/"):
        p = p[len("content/"):]
    p = re.sub(r"\.md$", "", p, flags=re.IGNORECASE)
    parts = [seg for seg in p.split("/") if seg and seg != "ebooks"]
    return "__".join(parts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Apenas valida localmente sem gravar no Supabase")
    parser.add_argument("--limit", type=int, default=0, help="Limita número de capítulos para teste")
    args = parser.parse_args()

    api_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(api_dir, "..", ".."))
    catalog_path = os.path.join(api_dir, "curriculum_catalog.json")

    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    payloads = []
    seen_ids = set()
    skipped_meta = 0

    for entry in catalog:
        eb_rel = to_rel_content_path(entry.get("ebook_path"))
        ex_rel = to_rel_content_path(entry.get("exercise_path"))
        disc = (entry.get("discipline") or "").strip()

        # Ignora arquivos meta fora de /ebooks/ (README, _index, mapa_curricular, checklist)
        if not disc or not eb_rel or "/ebooks/" not in eb_rel:
            skipped_meta += 1
            continue

        cid = make_unique_chapter_id(eb_rel)
        if cid in seen_ids:
            continue
        seen_ids.add(cid)

        full_eb = os.path.join(project_root, eb_rel)
        eb_md = None
        if os.path.exists(full_eb):
            with open(full_eb, "r", encoding="utf-8", errors="replace") as ef:
                eb_md = ef.read()

        ex_items = None
        if ex_rel:
            full_ex = os.path.join(project_root, ex_rel)
            if os.path.exists(full_ex):
                with open(full_ex, "r", encoding="utf-8", errors="replace") as xf:
                    ex_items = extract_round_items(xf.read())

        c_hash = sha256_text((eb_md or "") + json.dumps(ex_items or [], ensure_ascii=False))
        raw_h1 = (entry.get("h1_title") or "").strip()
        clean_h1 = re.sub(r"^(?:Cap[ií]tulo|M[oó]dulo|Unidade)\s+\d+\s*[:\-–—]\s*", "", raw_h1, flags=re.IGNORECASE).strip() if raw_h1 else None
        payloads.append({
            "chapter_id": cid,
            "discipline": disc,
            "grade": entry.get("grade"),
            "canonical_topic": entry.get("canonical_topic", ""),
            "h1_title": clean_h1 or entry.get("canonical_topic", ""),
            "keywords": entry.get("keywords", []),
            "tokens": entry.get("tokens", []),
            "ebook_path": eb_rel,
            "exercise_path": ex_rel,
            "ebook_markdown": eb_md,
            "exercises_json": ex_items,
            "content_hash": c_hash,
        })

    if args.limit > 0:
        payloads = payloads[:args.limit]

    print(f"Preparados {len(payloads)} capítulos únicos (descartados {skipped_meta} arquivos meta).")
    if args.dry_run:
        with_eb = sum(1 for p in payloads if p["ebook_markdown"])
        with_ex = sum(1 for p in payloads if p["exercises_json"])
        print(f"[DRY-RUN] Com e-book: {with_eb} | Com exercícios pré-parseados (15 itens): {with_ex}")
        print("Sample IDs:", [p["chapter_id"] for p in payloads[:3]])
        return

    load_dotenv(os.path.join(api_dir, ".env"))
    url = os.environ["SUPABASE_URL"]
    key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or os.environ["SUPABASE_KEY"]
    supabase = create_client(url, key)

    batch_size = 20
    for i in range(0, len(payloads), batch_size):
        batch = payloads[i:i + batch_size]
        supabase.table("curriculum_chapters").upsert(batch, on_conflict="chapter_id").execute()
        if (i // batch_size) % 5 == 0 or i + batch_size >= len(payloads):
            print(f"Upsert {min(i + batch_size, len(payloads))}/{len(payloads)} concluído.")
    print("Sincronização concluída com sucesso!")


if __name__ == "__main__":
    main()
