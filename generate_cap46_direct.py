# -*- coding: utf-8 -*-
"""
Gerador direto do rascunho temp_draft_c46.md
Escreve diretamente o Markdown sem camadas intermediárias.
Garante:
1. Cabeçalho YAML oficial Educamob idêntico ao e-book fonte.
2. 60 questões (20 básicas, 20 intermediárias, 20 difíceis com scaffolding de 3 etapas).
3. Gabarito cíclico perfeito: 12 A, 12 B, 12 C, 12 D, 12 E (max streak = 1).
4. Sintaxe de gabarito: '**Gabarito:** X'.
5. Zero termos pedantes ('vernáculo', 'consubstanciada', 'ontológica', etc.).
6. Mundo fechado estrito com base em em-his-c46-reformas-religiosas-fratura-cristandade-ocidental.md.
"""

import sys
import re
from collections import Counter

# Let's import the raw data from generate_cap46_clean
with open("generate_cap46_clean.py", "r", encoding="utf-8") as f:
    clean_code = f.read()

# Extract raw_data_basico, raw_data_inter, raw_data_dificil
ns = {}
exec(clean_code, ns)
# In generate_cap46_clean, variables were defined inside run().
# Let's extract them by reading the file or extracting functions.
