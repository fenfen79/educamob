import re
import sys

def process():
    try:
        with open('temp_basic.md', 'r', encoding='utf-8') as f:
            basic = f.read()
        with open('temp_inter.md', 'r', encoding='utf-8') as f:
            inter = f.read()
        with open('temp_hard.md', 'r', encoding='utf-8') as f:
            hard = f.read()
            
        ebook_path = r'c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica\cap-21-tabelas-graficos\ebooks\ef06ma31-ma32.md'
        slug = 'cap-21-tabelas-graficos'
        habilidade = 'ef06ma31-ma32'
        serie = ''
        
        yaml = f'''---
série: "{serie}"
disciplina: "Matemática"
unidade_tematica: "Números"
objeto_de_conhecimento: "{slug}"
habilidades: ["{habilidade}"]
ebook_fonte: "{ebook_path}"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

'''
        
        content = yaml
        if '## Nível Básico' not in basic:
            content += '## Nível Básico\n\n'
        content += basic + '\n\n'
        
        if '## Nível Intermediário' not in inter:
            content += '## Nível Intermediário\n\n'
        content += inter + '\n\n'
        
        if '## Nível Difícil' not in hard:
            content += '## Nível Difícil\n\n'
        content += hard + '\n\n'
        
        content += '## Referências\n- BRASIL. Ministério da Educação. Base Nacional Comum Curricular. Brasília: MEC, 2018.\n'
        
        gabaritos = re.findall(r'\*\*Gabarito:\*\*\s*[A-Ea-e]', content)
        print(f'Found {len(gabaritos)} gabaritos.')
        if len(gabaritos) != 60:
            print('WARNING: Did not find exactly 60 gabaritos.')
            # fix minor formatting issues
            content = re.sub(r'\*\*Gabarito:\s*([A-Ea-e])\*\*', r'**Gabarito:** \1', content)
            content = re.sub(r'Gabarito:\s*([A-Ea-e])', r'**Gabarito:** \1', content)
            content = re.sub(r'\*\*Gabarito:\*\*\s*\*\*([A-Ea-e])\*\*', r'**Gabarito:** \1', content)
            gabaritos = re.findall(r'\*\*Gabarito:\*\*\s*[A-Ea-e]', content)
            print(f'After fix: {len(gabaritos)} gabaritos.')
            
        with open('temp_draft.md', 'w', encoding='utf-8') as f:
            f.write(content)
        print('Merge successful.')
    except Exception as e:
        print('ERROR:', e)

process()
