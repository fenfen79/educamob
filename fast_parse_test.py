# -*- coding: utf-8 -*-
with open('content/fundamental-2/6-ano/matematica/cap-15-retas-paralelas-perpendiculares/ebooks/ef06ma22-ef06ma23-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# Split by question block cleanly without regex backtracking
blocks = text.split('### Questão ')
print(f"Total blocks: {len(blocks)}")
for i, b in enumerate(blocks[1:], 1):
    # b has the number at the start, e.g. "1\n..."
    lines = b.splitlines()
    q_num = lines[0].strip()
    # Check for long lines in options (lines starting with a), b), c), d), e))
    for l in lines[1:]:
        l_s = l.strip()
        if re.match(r'^[a-eA-E][\)\.]', l_s):
            if len(l_s) > 210:
                print(f"Q{q_num} option long ({len(l_s)} chars): {l_s[:60]}...")
