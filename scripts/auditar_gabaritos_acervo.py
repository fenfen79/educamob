"""
Auditor determinístico de integridade de gabaritos em TODOS os 841 arquivos *-exercicios.md do acervo.
Verifica:
  1. Gabaritos vazios ou não parseáveis
  2. Arquivos com gabaritos monopolizados (ex: >= 90% mesma letra)
  3. Contradições entre a letra do **Gabarito:** e o conteúdo da **Resolução:** / alternativas (a..e)
"""
import glob
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "services", "mobme-api"))
from content_repo import extract_gabarito_letter


def clean(t: str) -> str:
    norm = unicodedata.normalize("NFD", (t or "").lower())
    return "".join(c for c in norm if unicodedata.category(c) != "Mn")


STOP = {
    "de", "da", "do", "das", "dos", "em", "no", "na", "nos", "nas", "para", "com",
    "por", "pelo", "pela", "um", "uma", "os", "as", "que", "se", "ao", "ou", "como",
    "mais", "nao", "ser", "sao", "tem", "sua", "seu", "isso", "esse", "esta", "entre",
    "sobre", "quando", "pois", "logo", "assim", "portanto", "seja", "igual", "valor",
}


def extract_all_questions(txt: str):
    """Extrai TODAS as 60 questões (não apenas 15 da rodada) com opções A-E, gabarito e resolução."""
    gabaritos_map = {}
    for sec in re.split(r"(?=^##\s+)", txt, flags=re.MULTILINE):
        if not re.match(r"^##\s+.*Gabarito", sec, re.IGNORECASE):
            continue
        for gm in re.finditer(
            r"(?:###\s*Quest[aã]o\s*(\d+)|\*\*Quest[aã]o\s*(\d+)\*\*|^\s*(\d+)[\.\)]\s*[\-\—]?)"
            r"(.*?)(?=(?:###\s*Quest[aã]o\s*\d+|\*\*Quest[aã]o\s*\d+\*\*|\n##\s|\Z))",
            sec,
            re.DOTALL | re.IGNORECASE | re.MULTILINE,
        ):
            q_num_str = gm.group(1) or gm.group(2) or gm.group(3)
            if not q_num_str:
                continue
            q_idx = int(q_num_str)
            block = gm.group(4) or ""
            gab = extract_gabarito_letter(block)
            res_m = re.search(r"\*\*Resolu[cç][aã]o(?:\s+Detalhada)?:\*\*\s*(.*)", block, re.DOTALL | re.IGNORECASE)
            res = res_m.group(1).strip() if res_m else re.sub(r"^.*?(?:\*\*)?Gabarito:?(?:\*\*)?:?[^\n]*\n?", "", block, count=1, flags=re.IGNORECASE).strip()
            if gab:
                gabaritos_map[q_idx] = (gab, res)

    q_pat = re.compile(
        r"<!--\s*id:\s*(q\d+)\s*\|[^>]+-->\s*(.*?)(?=(?:<!--\s*id:\s*q|\n##\s|\Z))",
        re.DOTALL,
    )
    questions = []
    for m in q_pat.finditer(txt):
        qid = m.group(1).strip()
        qnum = int(re.search(r"\d+", qid).group(0))
        raw = m.group(2).strip()
        inline_m = re.search(r"(?:^|\n)\s*>?\s*(?:\*\*)?Gabarito:?(?:\*\*)?:?", raw, re.IGNORECASE)
        if inline_m:
            tail = raw[inline_m.start():]
            gab = extract_gabarito_letter(tail)
            res_m = re.search(r"\*\*Resolu[cç][aã]o(?:\s+Detalhada)?:\*\*\s*(.*)", tail, re.DOTALL | re.IGNORECASE)
            res = res_m.group(1).strip() if res_m else re.sub(
                r"^.*?(?:\*\*)?Gabarito:?(?:\*\*)?:?\s*(?:(?:Alternativa|Letra|Op[cç][aã]o)\s*)?[\(\[\*]*[A-Ea-e][\)\]\*]*[\.\-:\s]*",
                "", tail.strip(), count=1, flags=re.IGNORECASE | re.DOTALL
            ).strip()
            body = raw[:inline_m.start()].strip()
            is_sep = False
        elif qnum in gabaritos_map:
            gab, res = gabaritos_map[qnum]
            body = raw
            is_sep = True
        else:
            gab, res = "", ""
            body = raw
            is_sep = bool(gabaritos_map)

        # Parse alternatives A..E
        opts = {}
        body_norm = re.sub(r"(?:^|\n)\s*-\s*\(([a-eA-E])\)\s*", lambda mm: f"\n{mm.group(1).upper()}) ", body)
        for om in re.finditer(r"(?:^|\n)\s*(?:-\s*)?\*?([A-Ea-e])[\)\.]\*?\s+([^\n]+)", body_norm):
            letter = om.group(1).upper()
            if letter not in opts:
                opts[letter] = om.group(2).strip()

        questions.append({
            "qid": qid,
            "qnum": qnum,
            "gabarito": gab,
            "resolucao": res,
            "options": opts,
            "is_sep": is_sep,
        })
    return questions


def option_res_score(opt_text: str, res_text: str) -> float:
    if not opt_text or not res_text:
        return 0.0
    o_c = clean(opt_text)
    r_c = clean(res_text)
    # 1. Exact numeric/formula token matches (very high signal!)
    o_nums = set(re.findall(r"-?\d+(?:[\.,]\d+)?", o_c))
    r_nums = set(re.findall(r"-?\d+(?:[\.,]\d+)?", r_c))
    # Last line / final sentence of resolution carries final answer
    r_tail = r_c[-140:]
    r_tail_nums = set(re.findall(r"-?\d+(?:[\.,]\d+)?", r_tail))

    score = 0.0
    if o_nums:
        overlap_tail = o_nums & r_tail_nums
        overlap_all = o_nums & r_nums
        if overlap_tail:
            score += 4.0 * (len(overlap_tail) / len(o_nums))
        if overlap_all:
            score += 2.0 * (len(overlap_all) / len(o_nums))

    # 2. Content word overlap (IDF-like by length >= 4)
    o_words = {w for w in re.findall(r"[a-z0-9]+", o_c) if len(w) >= 4 and w not in STOP}
    r_words = {w for w in re.findall(r"[a-z0-9]+", r_c) if len(w) >= 4 and w not in STOP}
    if o_words:
        score += 3.0 * (len(o_words & r_words) / len(o_words))

    # 3. Direct substring of cleaned short option inside resolution
    o_stripped = re.sub(r"[\$\.\s]", "", o_c)
    r_stripped = re.sub(r"[\$\.\s]", "", r_c)
    if len(o_stripped) >= 3 and o_stripped in r_stripped:
        score += 3.0
    return score


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    content_dir = os.path.join(root, "content")
    files = sorted(glob.glob(os.path.join(content_dir, "**", "*-exercicios.md"), recursive=True))

    total_q = 0
    empty_gabs = []
    monopoly_files = []
    explicit_letter_conflicts = []
    high_conf_mismatches = []
    by_file_mismatches = {}

    for fp in files:
        rel = os.path.relpath(fp, content_dir).replace("\\", "/")
        with open(fp, "r", encoding="utf-8", errors="replace") as f:
            txt = f.read()
        qs = extract_all_questions(txt)
        total_q += len(qs)
        if not qs:
            continue

        gabs = [q["gabarito"] for q in qs if q["gabarito"]]
        if len(gabs) < len(qs):
            empty_gabs.append((rel, len(qs) - len(gabs), len(qs)))
        if len(gabs) >= 20:
            top_l = max(set(gabs), key=gabs.count)
            ratio = gabs.count(top_l) / len(gabs)
            if ratio >= 0.85:
                monopoly_files.append((rel, top_l, f"{gabs.count(top_l)}/{len(gabs)}"))

        for q in qs:
            gab = q["gabarito"]
            res = q["resolucao"]
            opts = q["options"]
            if not gab or not res or len(opts) < 4:
                continue

            # Check A: Explicit mention of a different letter as correct in resolution
            m_expl = re.search(r"(?:alternativa\s+correta\s*(?:e|é|:)|gabarito\s*(?:e|é|:)|resposta\s+correta\s*(?:e|é|:))\s*(?:a\s+)?(?:letra\s+)?[\(\*]*([A-E])[\)\*]*\b", res, re.IGNORECASE)
            if m_expl and m_expl.group(1).upper() != gab:
                explicit_letter_conflicts.append((rel, q["qid"], gab, m_expl.group(1).upper(), res[:140]))

            # Check B: Score each option against resolution
            scores = {ltr: option_res_score(otext, res) for ltr, otext in opts.items()}
            best_ltr = max(scores, key=scores.get)
            best_sc = scores[best_ltr]
            gab_sc = scores.get(gab, 0.0)
            # High-confidence mismatch: another option matches strongly (>= 4.5) AND beats declared gab by huge margin (>= 2.8)
            if best_ltr != gab and best_sc >= 4.5 and (best_sc - gab_sc) >= 2.8:
                by_file_mismatches.setdefault(rel, []).append({
                    "qid": q["qid"],
                    "qnum": q["qnum"],
                    "is_sep": q["is_sep"],
                    "declared": gab,
                    "suggested": best_ltr,
                    "gab_sc": round(gab_sc, 2),
                    "best_sc": round(best_sc, 2),
                    "declared_opt": opts.get(gab, "")[:90],
                    "suggested_opt": opts.get(best_ltr, "")[:90],
                })
                high_conf_mismatches.append((rel, q["qid"], gab, best_ltr))

    print(f"Total files audited: {len(files)} | Total questions audited: {total_q}")
    print(f"Files with EMPTY gabaritos: {len(empty_gabs)}")
    for x in empty_gabs:
        print("  EMPTY:", x)
    print(f"\nFiles with >=85% single-letter monopoly: {len(monopoly_files)}")
    for x in monopoly_files[:20]:
        print("  MONOPOLY:", x)
    print(f"\nExplicit letter conflicts in resolution: {len(explicit_letter_conflicts)}")
    for x in explicit_letter_conflicts[:20]:
        print("  EXPL_CONFLICT:", x)

    print(f"\nFiles with high-confidence Gabarito vs Resolution mismatches: {len(by_file_mismatches)} (total {len(high_conf_mismatches)} questions)")
    # Sort files by mismatch count descending
    for rel, items in sorted(by_file_mismatches.items(), key=lambda kv: len(kv[1]), reverse=True)[:30]:
        sep_tag = "SEP_SEC" if items[0]["is_sep"] else "INLINE"
        print(f"  [{len(items):02d} mismatches | {sep_tag}] {rel}")
        for it in items[:2]:
            print(f"      {it['qid']}: declared={it['declared']} ({it['declared_opt']}) vs suggested={it['suggested']} ({it['suggested_opt']})")

    out_report = os.path.join(root, "scratch", "auditoria_gabaritos_841.json")
    with open(out_report, "w", encoding="utf-8") as f:
        json.dump({
            "total_files": len(files),
            "total_questions": total_q,
            "empty_gabs": empty_gabs,
            "monopoly_files": monopoly_files,
            "explicit_letter_conflicts": explicit_letter_conflicts,
            "by_file_mismatches": by_file_mismatches,
        }, f, ensure_ascii=False, indent=2)
    print(f"\nSaved full JSON report to {out_report}")


if __name__ == "__main__":
    main()
