# -*- coding: utf-8 -*-
"""
Helper para saneamento de alternativas longas (> 250 caracteres)
nos Capítulos 07 ao 37 de Biologia Ensino Médio.
"""

import glob
import json
import os
import re
import subprocess
import sys

def get_chapter_file(cap_num):
    files = glob.glob(f"content/medio/volume-unico/biologia/cap-{cap_num:02d}*/**/*exercicios.md", recursive=True)
    if not files:
        files = glob.glob(f"content/medio/volume-unico/biologia/cap-{cap_num}*/**/*exercicios.md", recursive=True)
    if not files:
        raise FileNotFoundError(f"Arquivo de exercícios do Capítulo {cap_num} não encontrado.")
    return files[0]

def listar_longas(cap_num):
    fpath = get_chapter_file(cap_num)
    with open(fpath, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    longas = []
    q_atual = 0
    for idx, line in enumerate(lines, 1):
        m_q = re.match(r"^###\s*Quest[aã]o\s*(\d+)", line)
        if m_q:
            q_atual = int(m_q.group(1))
            
        m_alt = re.match(r"^([a-e])\)\s+(.*)", line)
        if m_alt:
            letra = m_alt.group(1)
            txt = m_alt.group(2).strip()
            if len(txt) > 250:
                longas.append({
                    "cap": cap_num,
                    "linha": idx,
                    "questao": q_atual,
                    "letra": letra,
                    "tamanho": len(txt),
                    "texto_original": txt
                })
    return fpath, longas

def aplicar_saneamento(cap_num, substituicoes):
    """
    substituicoes: dict mapeando {texto_original_ou_trecho: novo_texto_curto}
    ou lista de tuplas [(antigo, novo), ...]
    """
    fpath = get_chapter_file(cap_num)
    with open(fpath, "r", encoding="utf-8") as f:
        text = f.read()
        
    if isinstance(substituicoes, dict):
        substituicoes = list(substituicoes.items())
        
    for antigo, novo in substituicoes:
        if antigo not in text:
            print(f"[ERRO] Texto não encontrado no Cap {cap_num}: {antigo[:60]}...")
            return False
        if len(novo.strip()) > 250:
            print(f"[ERRO] Novo texto excede 250 chars ({len(novo.strip())}): {novo[:60]}...")
            return False
        text = text.replace(antigo, novo)
        
    # Salvar em rascunho temporário
    draft_path = f"temp_draft_san_c{cap_num:02d}.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(text)
        
    # Validar e promover
    cmd = [sys.executable, "validador_educamob.py", draft_path, fpath]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
        
    if res.returncode == 0:
        print(f"[SUCESSO] Cap {cap_num:02d} saneado e homologado com Exit Code 0!")
        if os.path.exists(draft_path):
            os.remove(draft_path)
        return True
    else:
        print(f"[FALHA] Validador rejeitou Cap {cap_num:02d} com código {res.returncode}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "listar":
        cap = int(sys.argv[2])
        fpath, longas = listar_longas(cap)
        print(f"Capítulo {cap:02d}: {len(longas)} alternativas > 250 chars")
        for item in longas:
            print(f"Q{item['questao']:02d} ({item['letra']}) [{item['tamanho']} ch]: {item['texto_original']}")
