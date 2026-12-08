# -*- coding: utf-8 -*-
with open("gerar_bio_em_cap59.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Reescrever Q20
old_q20 = '"A Floresta de Araucárias (ou Mata dos Pinhais), típica do planalto meridional brasileiro sob clima subtropical úmido com geadas, é dominada pela conífera nativa:"'
new_q20 = '"No planalto sul-brasileiro de clima subtropical com geadas frequentes, a fisionomia arbórea do dossel da Mata dos Pinhais destaca-se pela presença marcante da conífera nativa:"'
assert old_q20 in text, "old_q20 not found"
text = text.replace(old_q20, new_q20)

# 2. Reescrever Q48
old_q48 = '"O conceito de \'espécie pioneira facilitadora\' na teoria da sucessão ecológica de Connell e Slatyer fundamenta-se na premissa de que:"'
new_q48 = '"O modelo de facilitação na dinâmica sucessional de Connell e Slatyer preconiza que as espécies pioneiras inaugurais atuam no ecossistema:"'
assert old_q48 in text, "old_q48 not found"
text = text.replace(old_q48, new_q48)

# 3. Reescrever Q53
old_q53 = '"O conceito de \'espécie pioneira tolerante\' versus \'espécie pioneira inibidora\' na sucessão ecológica diferencia-se porque:"'
new_q53 = '"Na dinâmica temporal de substituição de comunidades, os modelos de tolerância e de inibição diferenciam-se essencialmente pelo fato de que:"'
assert old_q53 in text, "old_q53 not found"
text = text.replace(old_q53, new_q53)

# 4. Encurtar Q41
old_q41 = '''Um ecólogo monitorou uma área abandonada de pastagem de 10 hectares em regeneração secundária. No 5º ano de sucessão, a Produtividade Primária Bruta (PPB) da comunidade pioneira de gramíneas e arbustos foi medida em 12.000 kcal/m²/ano e a respiração total da comunidade vegetal foi de 4.000 kcal/m²/ano. No 50º ano, a comunidade atingiu o clímax com floresta estratificada, onde a PPB foi medida em 28.000 kcal/m²/ano e a respiração total somou 27.500 kcal/m²/ano. Qual foi a variação na Produtividade Primária Líquida (PPL)?'''

new_q41 = '''Um ecólogo monitorou uma pastagem abandonada em regeneração secundária. No 5º ano (comunidade pioneira), a PPB foi de 12.000 kcal/m²/ano e a respiração vegetal de 4.000 kcal/m²/ano. No 50º ano (floresta clímax), a PPB alcançou 28.000 kcal/m²/ano e a respiração somou 27.500 kcal/m²/ano. Qual foi a variação observada na Produtividade Primária Líquida (PPL)?'''

assert old_q41 in text, "old_q41 not found"
text = text.replace(old_q41, new_q41)

# 5. Encurtar Q42
old_q42 = '''Em um estudo sobre o processo de regeneração natural na Amazônia, foram comparadas duas clareiras: Clareira A (aberta pela queda natural de uma castanheira de 50 metros) e Clareira B (área de corte raso de 500 hectares onde houve queima intencional repetida e pastejo de gado por 15 anos). Após 10 anos de abandono simultâneo, a Clareira A regenerou uma floresta secundária fechada com árvores de 15 metros, enquanto a Clareira B permaneceu dominada por capim invasor e cupinzeiros. Qual fator edáfico e ecológico explica a disparidade?'''

new_q42 = '''Na Amazônia, duas clareiras foram comparadas: Clareira A (aberta pela queda natural de uma árvore) e Clareira B (corte raso de 500 ha com queima repetida e gado por 15 anos). Após 10 anos de abandono, a Clareira A regenerou uma floresta secundária fechada, enquanto a B continuou tomada por capim invasor. Qual fator edáfico e ecológico explica a disparidade?'''

assert old_q42 in text, "old_q42 not found"
text = text.replace(old_q42, new_q42)

with open("gerar_bio_em_cap59.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Ajustes concluídos em gerar_bio_em_cap59.py")
