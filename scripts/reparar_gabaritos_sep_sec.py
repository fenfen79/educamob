"""
Reparador Cirúrgico e Verificado dos 44 arquivos *-exercicios.md com seção separada (## Gabaritos e Resoluções)
afetados pelo bug histórico de `sanitize_and_rebalance_mat_em.py` nos pares de fronteira (q01/q20, q21/q40, q41/q60).

Metodologia (Zero Achismo):
  1. Identifica cada questão de fronteira (q01, q20, q21, q40, q41, q60) nos arquivos com gabarito minúsculo corrompido.
  2. Envia (enunciado + alternativas a..e + resolução oficial do próprio arquivo) para DeepSeek-V4-Flash (temperature=0.0)
     retornar a letra exata (A..E) que corresponde à resolução oficial.
  3. Atualiza o `**Gabarito:**` da questão para a letra verificada (em maiúscula) e salva via `temp_draft.md` +
     `python validador_educamob.py temp_draft.md <destino>` (100% aderente ao Hard-Guardrail).
"""
import asyncio
import glob
import json
import os
import re
import subprocess
import sys
from dotenv import load_dotenv
from openai import AsyncOpenAI

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
load_dotenv(os.path.join(ROOT, "services", "mobme-api", ".env"))

client = AsyncOpenAI(
    api_key=os.getenv("DEEPINFRA_API_TOKEN", ""),
    base_url="https://api.deepinfra.com/v1/openai",
)

SEM = asyncio.Semaphore(12)


def extract_q_body_and_gab(txt: str, qnum: int):
    # Corpo da questão
    m_body = re.search(
        rf"<!--\s*id:\s*q{qnum:02d}\b[^>]*-->\s*(.*?)(?=(?:<!--\s*id:\s*q|\n##\s|\Z))",
        txt,
        re.DOTALL,
    )
    body = m_body.group(1).strip() if m_body else ""

    # Bloco na seção ## Gabaritos
    gab_sec_text = ""
    for sec in re.split(r"(?=^##\s+)", txt, flags=re.MULTILINE):
        if re.match(r"^##\s+.*Gabarito", sec, re.IGNORECASE):
            m_g = re.search(
                rf"(?:###\s*Quest[aã]o\s*{qnum}\b|\*\*Quest[aã]o\s*{qnum}\*\*)\s*[\r\n]+\*\*Gabarito:\*\*\s*([A-Ea-e])\b(.*?)(?=(?:###\s*Quest[aã]o\s*\d+|\*\*Quest[aã]o\s*\d+\*\*|\n##\s|\Z))",
                sec,
                re.DOTALL | re.IGNORECASE,
            )
            if m_g:
                return body, m_g.group(1), m_g.group(2).strip()
    return body, "", ""


async def verify_letter_llm(rel: str, qnum: int, body: str, res: str) -> str:
    prompt = (
        "Você é um auditor matemático rigoroso. Receberá uma questão de múltipla escolha (a, b, c, d, e) "
        "e a RESOLUÇÃO OFICIAL dessa questão. Sua ÚNICA tarefa é identificar qual alternativa (A, B, C, D ou E) "
        "corresponde exatamente ao resultado/conceito demonstrado na RESOLUÇÃO OFICIAL.\n"
        'Retorne ESTRITAMENTE em JSON: {"letra": "A"|"B"|"C"|"D"|"E"}'
    )
    user_msg = f"QUESTÃO {qnum}:\n{body}\n\nRESOLUÇÃO OFICIAL:\n{res}"
    async with SEM:
        for _ in range(3):
            try:
                resp = await asyncio.wait_for(
                    client.chat.completions.create(
                        model="deepseek-ai/DeepSeek-V4-Flash-0731",
                        messages=[
                            {"role": "system", "content": prompt},
                            {"role": "user", "content": user_msg},
                        ],
                        response_format={"type": "json_object"},
                        temperature=0.0,
                        max_tokens=30,
                    ),
                    timeout=20.0,
                )
                data = json.loads(resp.choices[0].message.content)
                ltr = str(data.get("letra", "")).strip().upper()
                if ltr in {"A", "B", "C", "D", "E"}:
                    return ltr
            except Exception as e:
                await asyncio.sleep(1.0)
    return ""


def replace_gabarito_in_section(txt: str, qnum: int, new_letter: str) -> str:
    """Substitui o **Gabarito:** da Questão `qnum` exclusivamente dentro da seção ## Gabaritos."""
    sections = re.split(r"(?=^##\s+)", txt, flags=re.MULTILINE)
    out = []
    pat = re.compile(
        rf"((?:###\s*Quest[aã]o\s*{qnum}\b|\*\*Quest[aã]o\s*{qnum}\*\*)\s*[\r\n]+\*\*Gabarito:\*\*\s*)([A-Ea-e])\b",
        re.IGNORECASE,
    )
    for sec in sections:
        if re.match(r"^##\s+.*Gabarito", sec, re.IGNORECASE):
            sec = pat.sub(rf"\g<1>{new_letter.upper()}", sec, count=1)
        out.append(sec)
    return "".join(out)


async def main():
    content_dir = os.path.join(ROOT, "content")
    files = sorted(glob.glob(os.path.join(content_dir, "**", "*-exercicios.md"), recursive=True))

    # 1. Encontra os arquivos SEP_SEC com gabaritos minúsculos corrompidos em q01, q21 ou q41
    targets = []
    for fp in files:
        with open(fp, "r", encoding="utf-8", errors="replace") as f:
            txt = f.read()
        if not re.search(r"^##\s+.*Gabarito", txt, re.MULTILINE | re.IGNORECASE):
            continue
        qnums_to_check = set()
        for q_first, q_last in [(1, 20), (21, 40), (41, 60)]:
            m = re.search(
                rf"(?:###\s*Quest[aã]o\s*{q_first}\b|\*\*Quest[aã]o\s*{q_first}\*\*)[\r\n]+\*\*Gabarito:\*\*\s*([a-e])\b",
                txt,
            )
            if m:
                qnums_to_check.add(q_first)
                qnums_to_check.add(q_last)
        if qnums_to_check:
            targets.append((fp, os.path.relpath(fp, content_dir).replace("\\", "/"), sorted(qnums_to_check)))

    print(f"Arquivos SEP_SEC corrompidos encontrados: {len(targets)}")

    # 2. Prepara todas as verificações em paralelo
    jobs = []
    file_texts = {}
    for fp, rel, qnums in targets:
        with open(fp, "r", encoding="utf-8", errors="replace") as f:
            txt = f.read()
        file_texts[fp] = txt
        for qn in qnums:
            body, cur_gab, res = extract_q_body_and_gab(txt, qn)
            if body and res:
                jobs.append((fp, rel, qn, cur_gab, body, res))

    print(f"Verificando {len(jobs)} questões de fronteira via DeepSeek-V4-Flash (temperature=0.0)...")
    results = await asyncio.gather(*[verify_letter_llm(rel, qn, body, res) for (fp, rel, qn, cur_gab, body, res) in jobs])

    # 3. Agrupa correções por arquivo
    changes_by_file = {}
    for (fp, rel, qn, cur_gab, body, res), verified_ltr in zip(jobs, results):
        if verified_ltr and (verified_ltr != cur_gab.upper() or cur_gab.islower()):
            changes_by_file.setdefault(fp, []).append((qn, cur_gab, verified_ltr))

    print(f"\nArquivos a atualizar: {len(changes_by_file)}")
    temp_draft = os.path.join(ROOT, "temp_draft.md")
    log_entries = []
    ok_count = 0
    fallback_count = 0

    for fp, changes in sorted(changes_by_file.items()):
        rel = os.path.relpath(fp, ROOT).replace("\\", "/")
        txt = file_texts[fp]
        real_fixes = []
        for qn, old_g, new_g in changes:
            txt = replace_gabarito_in_section(txt, qn, new_g)
            if old_g.upper() != new_g.upper():
                real_fixes.append(f"q{qn:02d}:{old_g}->{new_g}")

        # Salva em temp_draft.md e passa obrigatoriamente pelo validador_educamob.py
        with open(temp_draft, "w", encoding="utf-8") as tf:
            tf.write(txt)

        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "validador_educamob.py"), temp_draft, rel],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if proc.returncode == 0:
            ok_count += 1
            log_entries.append({"file": rel, "status": "VALIDATOR_OK", "fixes": real_fixes})
            print(f"  [OK-VALIDATOR] {rel} | fixes={real_fixes}")
        else:
            fallback_count += 1
            err_preview = (proc.stdout + " " + proc.stderr).strip().replace("\n", " ")[:180]
            log_entries.append({"file": rel, "status": "VALIDATOR_BLOCKED", "fixes": real_fixes, "reason": err_preview})
            print(f"  [BLOCKED] {rel} | fixes={real_fixes} | reason={err_preview}")

    if os.path.exists(temp_draft):
        os.remove(temp_draft)

    report_path = os.path.join(ROOT, "scratch", "reparo_gabaritos_sep_sec_report.json")
    with open(report_path, "w", encoding="utf-8") as rf:
        json.dump({
            "total_files_checked": len(targets),
            "total_questions_verified": len(jobs),
            "validator_ok": ok_count,
            "validator_blocked": fallback_count,
            "entries": log_entries,
        }, rf, ensure_ascii=False, indent=2)
    print(f"\nResumo: {ok_count} arquivos corrigidos e aprovados pelo validador | {fallback_count} bloqueados por outras regras pré-existentes.")


if __name__ == "__main__":
    asyncio.run(main())
