import sys
import os
sys.stdout.reconfigure(encoding='utf-8')

p = 'content/medio/volume-unico/lingua-portuguesa/cap-44-romantismo-poesia-tres-geracoes/ebooks'
for f in os.listdir(p):
    full = os.path.join(p, f)
    print("ARQUIVO:", f)
    if f.endswith('.md'):
        with open(full, 'r', encoding='utf-8') as mf:
            content = mf.read()
            print("TAMANHO:", len(content))
            idx_end = content.find('---', 4)
            print("FRONTMATTER:")
            print(content[:idx_end+3])
            print("\nSEÇÕES:")
            for line in content.splitlines():
                if line.startswith('#'):
                    print(line)
