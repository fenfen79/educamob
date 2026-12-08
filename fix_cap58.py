# -*- coding: utf-8 -*-
with open("gerar_bio_em_cap58.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Substituir termos restritos
text = text.replace("intrínseca", "própria")
text = text.replace("efêmero", "curto")

# 2. Mundo Fechado Lotka-Volterra e Hardy-Weinberg
text = text.replace("Considere o modelo clássico de predação Lotka-Volterra:",
                    "Considere o modelo clássico de oscilação presa-predador:")
text = text.replace("A equação de Lotka-Volterra para duas espécies em competição interespecífica",
                    "A modelagem matemática do crescimento de duas espécies em competição interespecífica")
text = text.replace("após a formulação do Teorema de Hardy-Weinberg.",
                    "após o surgimento da biosfera terrestre.")

# 3. Diferenciar Q6 e Q7
old_q6 = '"Espécies com estratégia de vida do tipo r (estrategistas r ou oportunistas) caracterizam-se fenotipicamente por:"'
new_q6 = '"Organismos pioneiros oportunistas que adotam a estratégia r exibem um conjunto adaptativo marcado por:"'
text = text.replace(old_q6, new_q6)

old_q7 = '"Por outro lado, espécies com estratégia de vida do tipo K (estrategistas K ou de equilíbrio), como elefantes e humanos, destacam-se por:"'
new_q7 = '"Grandes mamíferos que vivem em ambientes estáveis investem na estratégia K, apresentando como características biológicas centrais:"'
text = text.replace(old_q7, new_q7)

# 4. Encurtar Q43
idx43 = text.find('Em uma ilha oceânica isolada de 50 km²')
if idx43 != -1:
    idx43_end = text.find('na ilha?"', idx43) + len('na ilha?"')
    new_q43 = '"Numa ilha de 50 km², duas espécies de roedores foram acidentalmente introduzidas. A espécie A apresenta taxa própria de crescimento r = 0,8 (estrategista r). A espécie B apresenta r = 0,2, maior porte e alta eficiência competitiva (estrategista K). Com base no princípio da exclusão competitiva, qual trajetória populacional é esperada entre as duas espécies na ilha?"'
    text = text[:idx43] + new_q43[1:-1] + text[idx43_end-1:]
    print("Q43 encurtado com sucesso!")

# 5. Encurtar Q47
idx47 = text.find('Em uma comunidade ecológica aquática continental, o protozoário predador Didinium')
if idx47 != -1:
    idx47_end = text.find('ecológico da dinâmica?"', idx47) + len('ecológico da dinâmica?"')
    new_q47 = '"Em um frasco homogêneo, o protozoário predador Didinium consome todo o Paramecium caudatum e depois extingue-se por inanição. Contudo, quando o pesquisador adiciona sedimentos de vidro fosco no fundo do tubo, criando refúgios físicos impenetráveis ao predador, qual é o desfecho ecológico observado na dinâmica presa-predador?"'
    text = text[:idx47] + new_q47[1:-1] + text[idx47_end-1:]
    print("Q47 encurtado com sucesso!")

# 6. Encurtar Q51
idx51 = text.find('Em um canteiro agrícola experimental, foram semeadas')
if idx51 != -1:
    idx51_end = text.find('é denominado:"', idx51) + len('é denominado:"')
    new_q51 = '"Sementes de rabanete foram semeadas em duas densidades: canteiro 1 (50 sementes/m²) e canteiro 2 (2.000 sementes/m²). O canteiro 1 gerou plantas vigorosas de 80 g. No canteiro 2, a mortalidade foi severa e as sobreviventes pesaram apenas 2 g. A biomassa total colhida por m² foi equivalente em ambos. Esse fenômeno característico da competição intraespecífica vegetal é a:"'
    text = text[:idx51] + new_q51[1:-1] + text[idx51_end-1:]
    print("Q51 encurtado com sucesso!")

with open("gerar_bio_em_cap58.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Ajustes concluídos em gerar_bio_em_cap58.py")
