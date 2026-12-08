# -*- coding: utf-8 -*-
import time
print("Step 1: start", flush=True)

t0 = time.time()
with open('content/fundamental-2/6-ano/matematica/cap-15-retas-paralelas-perpendiculares/ebooks/ef06ma22-ef06ma23-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()
print(f"Step 2: read file in {time.time() - t0:.2f}s", flush=True)

import subs_ef06ma22_23
print(f"Step 3: imported subs in {time.time() - t0:.2f}s", flush=True)

from fix_batch3_by_qnum import replace_prompt, add_etapas_to_diff
print(f"Step 4: imported fix_batch3 in {time.time() - t0:.2f}s", flush=True)
