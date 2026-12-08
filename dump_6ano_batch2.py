import glob, re

for t in ['ef06ma01-ef06ma02', 'ef06ma07']:
    fpath = glob.glob(f'content/**/{t}-*exercicios.md', recursive=True)[0]
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()
    print(f'==={t}===')
    blocos = re.split(r'### Questão \d+', text)
    for i in range(1, len(blocos)):
        b_sem = re.sub(r'<!--.*?-->', '', blocos[i], flags=re.DOTALL).strip()
        m = re.search(r'^(.*?)(?=\n\s*(?:\*\*|-)?\s*\(?[aA][\)\.])', b_sem, re.DOTALL)
        enunc = m.group(1).strip() if m else b_sem.split('\n\n')[0].strip()
        if len(enunc) > 420:
            print(f'Q{i} ({len(enunc)} chars):\n{enunc}\n')
