# -*- coding: utf-8 -*-
import re
import subprocess

fpath = 'content/medio/volume-unico/biologia/cap-06-vitaminas-nutricao-celular/ebooks/em-bio-c06-obj1-vitaminas-nutricao-celular-exercicios.md'
with open(fpath, 'r', encoding='utf-8') as f:
    text = f.read()

# Substituir ocorrencias de podocitos
text = text.replace('lesão nos podócitos renais', 'lesão nos túbulos renais')
text = text.replace('liga-se diretamente aos podócitos renais e perfura as fenestrações endoteliais', 'liga-se diretamente aos tecidos renais e perfura os capilares')

# Substituir enunciados longos
subs_enunciados = {
    # Q41
    r'Um paciente de 58 anos procura atendimento médico relatando formigamento persistente em \'luva e bota\'.*?justificativa patológica para os sintomas neurológicos\?':
    'Um paciente adulto apresenta formigamento e dormência nas mãos e pés, desequilíbrio ao caminhar e anemia com hemácias aumentadas (macrocítica). Exames laboratoriais indicam carência de vitamina B12 (cobalamina) com níveis normais de ácido fólico. Qual é o diagnóstico nutricional e a causa dos sintomas neurológicos?',

    # Q43
    r'Em um experimento de nutrição celular, ratos de laboratório recém-desmamados foram alimentados com uma ração totalmente isenta de lipídios.*?sinais clínicos de carência vitamínica mesmo com a presença das vitaminas na mistura alimentar\?':
    'Ratos de laboratório foram alimentados com ração totalmente isenta de lipídios, mas com todas as vitaminas em pó. Semanas depois, desenvolveram sinais de carência de vitaminas A, D, E e K. Qual processo digestório explica o surgimento dessas deficiências vitamínicas mesmo com a presença dos nutrientes na dieta?',

    # Q44
    r'Durante uma ultrassonografia morfológica de segundo trimestre, constatou-se em um feto a presença de mielomeningocele.*?suplementação iniciada na décima semana foi ineficaz para evitar a anomalia descrita\?':
    'Um exame pré-natal diagnosticou má-formação do tubo neural em um feto cuja mãe só iniciou a ingestão de polivitamínicos contendo ácido fólico (vitamina B9) na décima semana de gestação. Por que a suplementação iniciada nesse momento não foi capaz de prevenir o fechamento incompleto do tubo neural?',

    # Q45
    r'Em 1747, o médico escocês James Lind conduziu um dos primeiros experimentos clínicos controlados.*?qual evento molecular justifica a restauração tecidual observada\?':
    'No clássico experimento de James Lind (1747), marinheiros com escorbuto que receberam frutas cítricas (laranja e limão) tiveram rápida cicatrização das feridas e recuperação das gengivas. À luz da bioquímica moderna da vitamina C (ácido ascórbico), qual evento celular justifica a restauração tecidual observada?',

    # Q50
    r'Um paciente em situação de rua, com dependência grave de álcool e visível desnutrição.*?Qual foi o erro iatrogênico metabólico cometido pela equipe médica ao infundir glicose pura sem tiamina\?':
    'Um paciente desnutrido com histórico de alcoolismo crônico recebe infusão intravenosa imediata de soro glicosado a 5% sem prévia administração de vitaminas do complexo B, desenvolvendo confusão mental aguda e paralisia ocular. Qual erro metabólico ocorreu ao se ofertar glicose abundante sem tiamina (vitamina B1)?',

    # Q54
    r'No início do século XX, a pelagra foi endêmica entre as populações rurais mais empobrecidas.*?técnica da nixtamalização – protegia essas populações contra a doença\?':
    'Povos que consumiam apenas milho sem tratamento prévio desenvolviam pelagra (carência de niacina/B3). Contudo, civilizações mesoamericanas tratavam o milho com água de cal (hidróxido de cálcio) e nunca desenvolviam a doença. Por que esse processamento tradicional (nixtamalização) protegia contra a pelagra?',

    # Q58
    r'Em um ensaio de biologia celular, culturas de fibroblastos dérmicos humanos foram mantidas sob duas condições.*?Qual a base físico-química dessa retenção intracelular\?':
    'Culturas de fibroblastos humanos cultivadas em meio sem vitamina C (ascorbato) apresentaram retenção intracelular de pró-colágeno no retículo endoplasmático e ausência de fibras na matriz extracelular. Qual alteração molecular no colágeno impede sua conformação correta e secreção na ausência de vitamina C?',

    # Q59
    r'Um paciente fez uso continuado, por conta própria e durante meses, de cápsulas manipuladas de vitamina D.*?Qual sequência fisiopatológica desencadeou o quadro clínico e a lesão renal descritos\?':
    'Um indivíduo consumiu durante meses doses diárias de vitamina D dez vezes superiores ao limite seguro, desenvolvendo náuseas, sede excessiva e depósitos de cálcio nos rins (nefrocalcinose). Qual sequência fisiológica explica a intoxicação e a sobrecarga mineral renal por excesso de vitamina D?'
}

for pat, rep in subs_enunciados.items():
    text, n = re.subn(pat, rep, text, flags=re.DOTALL)
    print(f'Substituído {pat[:30]}... ({n} ocorrências)')

with open('temp_draft_bio_em_c06.md', 'w', encoding='utf-8') as f:
    f.write(text)

print('Validando temp_draft_bio_em_c06.md...')
res = subprocess.run(['python', 'validador_educamob.py', 'temp_draft_bio_em_c06.md', fpath], capture_output=True, text=True, encoding='utf-8')
print('Exit Code:', res.returncode)
print(res.stdout)
if res.stderr:
    print('STDERR:', res.stderr)
