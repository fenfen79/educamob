# -*- coding: utf-8 -*-
with open("gerar_bio_em_cap53.py", "r", encoding="utf-8") as f:
    text = f.read()

import re

# 1. Substituir teleológicas
text = re.sub(r'teleol[oó]gic\w*', 'direcionadas a um propósito final', text, flags=re.I)

# 2. Substituir corrobor\w*
text = re.sub(r'corroborando', 'sustentando', text, flags=re.I)
text = re.sub(r'corrobora', 'sustenta', text, flags=re.I)

# 3. Substituir subjacente\w*
text = re.sub(r'subjacente', 'compartilhado', text, flags=re.I)

# 4. Substituir "teoria de Lamarck" e qualquer "lamarckista"
text = text.replace("A teoria de Lamarck provou que o uso continuado de glicose obriga todas as células a sintetizarem ATP mitocondrial.",
                    "A geração espontânea comprovou que reações inorgânicas sintetizam moléculas de ATP prontas no solo sedimentar.")

text = text.replace("Induções lamarckistas de uso.", "Induções de modificação física pelo uso frequente.")
text = text.replace("Herança lamarckista de membros adquiridos pelo treinamento contínuo na água.", "Adaptação induzida pelo esforço contínuo dos indivíduos em nadar.")
text = text.replace("Herança lamarckista de perda de folhas provocada pelo corte mecânico de herbívoros.", "Perda repentina de folhas causada por danos mecânicos acumulados.")
text = text.replace("Que as moscas sofreram mutações lamarckistas induzidas pela convivência com seres humanos.", "Que as moscas sofreram mutações orientadas pela convivência com humanos.")
text = text.replace("Herança lamarckista de bolsas marsupiais induzidas pelo hábito de carregar filhotes no colo.", "Bolsas marsupiais surgidas pelo hábito repetido de carregar filhotes no colo.")
text = text.replace("Os polvos desenvolveram olhos por herança lamarckista de caracteres adquiridos na escuridão marinha.", "Os polvos desenvolveram olhos pela necessidade voluntária de enxergar no fundo marinho.")
text = text.replace("Herança lamarckista de esforço da mãe baleia em tentar caminhar sobre praias arenosas.", "Esforço mecânico repetido de ancestrais aquáticos tentando caminhar na areia.")
text = text.replace("A luz do laboratório induziu mutações lamarckistas que reconstruíram as córneas de todos os filhotes.", "A iluminação artificial estimulou diretamente a reconstrução das córneas dos filhotes.")
text = text.replace("Transformismo lamarckista com uso e desuso de conchas calcárias.", "Modificação rápida de conchas pelo uso frequente em corais.")
text = text.replace("Herança lamarckista provocada pelo esforço contínuo dos primeiros mamíferos em mastigar gramíneas duras.", "Modificações dentárias adquiridas pelo hábito de mastigar gramíneas duras.")
text = text.replace("Herança lamarckista de brânquias adquiridas pelo esforço de respirar em águas límpidas subterrâneas.", "Surgimento de brânquias pelo esforço repetido de respirar debaixo d'água.")
text = text.replace("A herança lamarckista de dedos modelados pelo impacto repetido das nadadeiras contra rochas duras.", "Dedos esculpidos diretamente pelo impacto contínuo das nadadeiras nas pedras.")
text = text.replace("A ausência de mudanças decorre da herança lamarckista de desuso de todos os órgãos locomotores.", "A ausência de mudanças decorre da inibição mecânica do desenvolvimento de membros.")
text = text.replace("Herança lamarckista de bicos alongados pelo esforço voluntário dos pássaros em quebrar troncos de eucalipto.", "Bicos alongados desenvolvidos pela tentativa voluntária de quebrar madeira dura.")
text = text.replace("O transformismo lamarckista que defende que proteínas antigas se aperfeiçoam pela vontade do pesquisador.", "A teoria de que macromoléculas antigas se modificam espontaneamente para alcançar maior perfeição.")

# 5. Localizar enunciados longos e encurtá-los
import ast
# Let's inspect raw_questoes items
code_start = text.find("raw_questoes = [")
code_end = text.find("\ndef gerar_markdown():")

exec(text[code_start:code_end], globals())

print(f"Total questoes: {len(raw_questoes)}")
for i, q in enumerate(raw_questoes):
    if len(q["enunciado"]) > 500:
        print(f"Enunciado Q{i+1} excede 500: {len(q['enunciado'])} chars -> {q['enunciado'][:100]}...")

with open("gerar_bio_em_cap53.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Substituicoes concluidas em gerar_bio_em_cap53.py")

with open("gerar_bio_em_cap53.py", "r", encoding="utf-8") as f:
    text = f.read()

old_e = "A biogeografia de ilhas oceânicas vulcânicas isoladas (como o arquipélago do Havaí) documenta o fenômeno da radiação adaptativa extrema: a partir de um único pássaro tentilhão colonizador ancestral surgiram mais de 50 espécies distintas de 'honeycreepers' havaianos (família Fringillidae), cada uma com morfologia de bico exclusiva (bicos longos e curvos para néctar, bicos de papagaio para sementes e bicos retos para cascas de árvores). Quais fatores evolutivos conjugados propiciaram essa diversificação explosiva?"
new_e = "No arquipélago do Havaí, uma única espécie ancestral de ave colonizadora originou mais de 50 espécies de 'honeycreepers' com extrema variedade morfológica de bicos (curvos para néctar ou robustos para sementes). Quais fatores evolutivos conjugados propiciaram essa rápida radiação adaptativa nas ilhas?"

if old_e in text:
    text = text.replace(old_e, new_e)
    print("Q55 substituído com sucesso!")
else:
    print("old_e não encontrado!")

with open("gerar_bio_em_cap53.py", "w", encoding="utf-8") as f:
    f.write(text)
