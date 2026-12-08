import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "A importância geopolítica vital da Bacia Hidrográfica do Rio da Prata (rios Paraná, Paraguai e Uruguai) para o Império do Brasil no século XIX decorria fundamentalmente do fato de que:",
        [
            "O Rio Paraguai constituía a única rota viável de transporte e comunicação regular entre a capital imperial no Rio de Janeiro e a província fronteiriça do Mato Grosso.",
            "As águas fluviais eram utilizadas para o descarte de resíduos químicos das usinas nucleares instaladas no litoral fluminense.",
            "O governo imperial pretendia transferir a capital do império para as margens do lago Titicaca na Cordilheira dos Andes.",
            "A bacia platina era o único local da América do Sul onde se podia cultivar trigo geneticamente modificado em larga escala comercial.",
            "O imperador D. Pedro II havia assinado um contrato de arrendamento perpétuo de todas as ilhas fluviais para armadores mercantes da Suécia."
        ],
        "A",
        "Antes da implantação de rodovias e ferrovias modernas, o acesso terrestre a Cuiabá levava até seis meses através de sertões inóspitos, enquanto a navegação fluvial pelos rios da bacia platina reduzia a viagem para menos de três semanas, tornando a livre navegação uma questão de segurança nacional."
    ),
    # Q02 (B)
    (
        "Um dos pilares inegociáveis da política externa do Segundo Reinado brasileiro na região platina, formulado por diplomatas como Paulino José Soares de Sousa (Visconde de Uruguai), consistia em:",
        [
            "Promover a anexação militar direta de todas as províncias argentinas para formar um império continental católico.",
            "Impedir a unificação dos países vizinhos e a reconstituição do antigo Vice-Reino do Prata sob a liderança de Buenos Aires, garantindo o Uruguai e o Paraguai como estados independentes de amortecimento.",
            "Subordinar a esquadra de guerra brasileira ao comando direto de generais da marinha mercante dos Estados Unidos.",
            "Proibir terminantemente a navegação a vapor em qualquer rio localizado ao sul da linha do Equador.",
            "Apoiar governos absolutistas hispânicos que pretendiam expulsar todas as famílias de estancieiros do Rio Grande do Sul."
        ],
        "B",
        "A diplomacia imperial atuava para manter a fragmentação política no Cone Sul, evitando a recriação do bloco hispânico unificado do antigo Vice-Reino do Prata, defendendo o Uruguai e o Paraguai como estados de amortecimento entre o Brasil e a Argentina."
    ),
    # Q03 (C)
    (
        "A intervenção militar brasileira no Uruguai em outubro de 1864, comandada pelo Almirante Tamandaré e pelo General Menna Barreto, teve como motivação imediata:",
        [
            "A exigência das cortes de Londres para que a marinha imperial fechasse o porto de Montevidéu ao comércio de lã.",
            "Uma rebelião de marinheiros republicanos que haviam tomado o controle do forte de Santa Teresa.",
            "A defesa dos interesses de estancieiros gaúchos que sofriam violência nas fronteiras e a deposição do governo Blanco de Atanasio Aguirre em favor do aliado Venâncio Flores, do Partido Colorado.",
            "O projeto do imperador D. Pedro II de transformar o Uruguai em uma colônia agrícola para imigrantes poloneses.",
            "A recusa do governo uruguaio em pagar tributos aduaneiros devidos à coroa da Espanha desde a batalha de Ayacucho."
        ],
        "C",
        "Sob pressão dos fazendeiros e estancieiros sulistas que possuíam terras no norte do Uruguai, o governo imperial invadiu o país vizinho para derrubar o presidente Aguirre (do Partido Blanco) e empossar o general Venâncio Flores (do Partido Colorado), aliado do Brasil."
    ),
    # Q04 (D)
    (
        "Ao contrário de vizinhos como o Brasil e a Argentina, o Paraguai desenvolveu ao longo da primeira metade do século XIX um modelo socioeconômico peculiar, caracterizado por:",
        [
            "Dependência extrema de empréstimos concedidos por bancos privados ingleses e importação maciça de alimentos.",
            "Submissão total da administração pública a conselhos de religiosos franciscanos subordinados ao Vaticano.",
            "Monopólio absoluto do cultivo de café voltado para exportação nos portos marítimos de Santos e do Rio de Janeiro.",
            "Forte intervencionismo estatal, eliminação do analfabetismo básico, autossuficiência agrária com as Estâncias da Pátria e modernização técnica sem dívida externa.",
            "Adopção imediata de uma república parlamentar democrática com sufrágio universal secreto e alternância partidária."
        ],
        "D",
        "Sob as presidências de Gaspar de Francia e Carlos Antonio López, o Paraguai estruturou um modelo estatizante autônomo, investindo em fundição de ferro, estaleiros navais e ferrovias com recursos fiscais próprios, sem contrair dívida externa com a Grã-Bretanha."
    ),
    # Q05 (E)
    (
        "O estopim militar que deflagrou a Guerra do Paraguai em novembro de 1864 foi a reação de Francisco Solano López à invasão brasileira no Uruguai, manifestada na:",
        [
            "Destruição imediata das fortalezas de pedra construídas na Baía de Guanabara.",
            "Declaração de guerra do governo paraguaio à armada imperial dos Estados Unidos.",
            "Execução sumária de todos os diplomatas britânicos residentes na cidade de Assunção.",
            "Expulsão voluntária de todos os cidadãos paraguaios que soubessem falar o idioma espanhol.",
            "Apreensão do navio a vapor mercante brasileiro Marquês de Olinda no Rio Paraguai e posterior invasão do território da província do Mato Grosso."
        ],
        "E",
        "López considerou a invasão do Uruguai uma violação do equilíbrio regional e apresou o vapor Marquês de Olinda, aprisionando o presidente da província do Mato Grosso, Frederico Carneiro de Campos, e ordenando o ataque ao Forte de Coimbra e Corumbá."
    ),
    # Q06 (A)
    (
        "Em 1º de maio de 1865, representantes diplomáticos do Império do Brasil, da República Argentina e do Uruguai assinaram o Tratado Secreto da Tríplice Aliança. Dentre os objetivos centrais formalizados no pacto, destacava-se:",
        [
            "A deposição inegociável de Francisco Solano López do poder paraguaio, o desmantelamento das fortificações militares e a garantia da livre navegação fluvial.",
            "A anexação definitiva de todo o território paraguaio como nova província do Império do Brasil.",
            "A entrega imediata de todas as jazidas de prata da Bacia do Prata aos banqueiros da corte da França.",
            "A restauração do domínio monárquico absolutista espanhol em todas as repúblicas da América do Sul.",
            "A expulsão de todas as ordens religiosas católicas das capitais de Buenos Aires e de Montevidéu."
        ],
        "A",
        "O Tratado da Tríplice Aliança estabeleceu a destituição compulsória de Solano López, a imposição da livre navegação fluvial, a perda de territórios contestados pelo Paraguai e a demolição dos arsenais militares paraguaios."
    ),
    # Q07 (B)
    (
        "A Batalha Naval do Riachuelo, travada em 11 de junho de 1865 nas águas do Rio Paraná, constituiu um divisor de águas estratégico da guerra porque:",
        [
            "Resultou no desembarque de tropas paraguaias na cidade do Rio de Janeiro.",
            "Destruiu a marinha de guerra paraguaia graças à audaciosa manobra de abalroamento do Almirante Barroso, garantindo o controle fluvial aliado até o final do conflito.",
            "Provocou o rompimento diplomático imediato entre a República Argentina e o governo imperial do Brasil.",
            "Consagrou a vitória militar da armada espanhola sobre as frotas mercantes da Inglaterra.",
            "Permitiu que as canhoneiras de Solano López navegassem livremente pelo Oceano Atlântico."
        ],
        "B",
        "Ao utilizar o casco de ferro da fragata Amazonas para abalroar e partir ao meio as embarcações adversárias, o Almirante Barroso aniquilou a armada paraguaia, bloqueando o acesso de López ao mar e confinando o combate ao território do Paraguai."
    ),
    # Q08 (C)
    (
        "Considerada a maior e mais sangrenta batalha campal da história da América do Sul, reunindo mais de 55 mil combatentes em choque direto em maio de 1866, foi a:",
        [
            "Batalha de Curupaiti.",
            "Batalha de Cerro Corá.",
            "Batalha de Tuiuti.",
            "Batalha de Acosta Ñu.",
            "Batalha de Monte Caseros."
        ],
        "C",
        "Na Batalha de Tuiuti (24 de maio de 1866), cerca de 24 mil paraguaios atacaram de surpresa as posições entrincheiradas aliadas; a carnificina corpo a corpo causou a perda de mais de seis mil veteranos paraguaios e aniquilou a elite do exército de López."
    ),
    # Q09 (D)
    (
        "A monumental cidadela militar de Humaitá, situada em uma curva estratégica do Rio Paraguai e conhecida na época como a 'Gibraltar da América do Sul', representava um formidável obstáculo às forças aliadas porque:",
        [
            "Estava guarnecida por destacamentos de mercenários suíços armados com mísseis aéreos.",
            "Possuía campos de minas magnéticas submarinas controladas por telégrafo a partir de Paris.",
            "Encontrava-se construída no cume nevado de um vulcão ativo nas montanhas andinas.",
            "Apresentava densa rede de baterias de artilharia pesada e grossas correntes de ferro suspensas sobre as águas para barrar a passagem de vapores.",
            "Contava com a proteção militar expressa de navios couraçados enviados pelo imperador da Rússia."
        ],
        "D",
        "Humaitá controlava a subida do Rio Paraguai com centenas de canhões instalados em terraplenos e casamatas de tijolos e correntes estendidas de margem a margem, exigindo anos de cerco e manobras arriscadas até sua queda em 1868."
    ),
    # Q10 (E)
    (
        "A nomeação do Marechal Luís Alves de Lima e Silva (Marquês de Caxias) como comandante supremo das forças brasileiras em 1866 alterou decisivamente o rumo da guerra por meio de:",
        [
            "Uma rendição diplomática imediata que devolveu a província de Mato Grosso ao controle de Assunção.",
            "Um bombardeio naval indiscriminado sobre cidades portuárias desarmadas da República do Chile.",
            "A dissolução do exército regular imperial em favor de milícias armadas de trabalhadores urbanos.",
            "A entrega da administração militar diretamente aos embaixadores da corte de Berlim.",
            "A reorganização profunda da intendência e dos hospitais contra a peste de cólera, construção de estradas nos pântanos do Chaco e manobras manobrais que culminaram na tomada de Assunção."
        ],
        "E",
        "Caxias saneou as tropas castigadas pela cólera, estruturou o abastecimento, mandou construir a famosa estrada de toras pelo Chaco pantanoso e executou a série de vitórias da 'Dezembrada' (1868), ocupando Assunção em janeiro de 1869."
    ),
    # Q11 (A)
    (
        "Na fase final da guerra (a Campanha da Cordilheira, entre 1869 e 1870), o comando das tropas brasileiras foi entregue ao Conde d'Eu (príncipe Gastão de Orléans). O episódio mais trágico dessa fase ocorreu na Batalha de Acosta Ñu, onde:",
        [
            "Cerca de 3.500 soldados paraguaios, compostos predominantemente por crianças de 9 a 15 anos com barbas postiças pintadas a carvão, foram trucidados pelas forças aliadas.",
            "Tropas mercenárias francesas invadiram a capital imperial para confiscar as reservas de ouro do Banco do Brasil.",
            "O presidente argentino Bartolomé Mitre desertou do campo de batalha com toda a cavalaria de Buenos Aires.",
            "Solano López foi capturado dormindo em sua tenda de campanha e assinou um armistício diplomático definitivo.",
            "Todas as forças de infantaria paraguaias foram resgatadas por navios a vapor pertencentes à marinha mercante do Peru."
        ],
        "A",
        "Em Acosta Ñu (16 de agosto de 1869), diante do esgotamento demográfico de homens adultos no Paraguai, Solano López armou crianças e adolescentes que foram massacrados e queimados no matagal pelas tropas comandadas pelo Conde d'Eu."
    ),
    # Q12 (B)
    (
        "O encerramento militar da Guerra do Paraguai ocorreu em 1º de março de 1870, às margens do arroio Aquidabã, no combate de Cerro Corá. O evento culminante desse confronto foi:",
        [
            "A coroação solene de Solano López como imperador constitucional da bacia platina.",
            "A morte em combate de Francisco Solano López, ferido pela lança do soldado Chico Diabo, proferindo a frase célebre 'Muero con mi patria!'.",
            "A assinatura de um tratado de paz mediado por observadores enviados pela Sociedade das Nações.",
            "A fuga bem-sucedida de toda a cúpula militar paraguaia em balões de hidrogênio em direção à Bolívia.",
            "O retorno pacífico de todas as tropas regulares brasileiras sem a exigência de reparações financeiras."
        ],
        "B",
        "Encurralado em Cerro Corá, Solano López recusou a rendição perante as tropas do General Câmara, foi alvejado após ser ferido pelo cabo José Francisco Lacerda (Chico Diabo) e expirou pronunciando que morria com sua pátria."
    ),
    # Q13 (C)
    (
        "A historiografia contemporânea sobre o impacto demográfico da Guerra do Paraguai estima que as perdas humanas da nação paraguaia foram aterradoras. A principal causa de mortalidade da população civil decorreu de:",
        [
            "Execuções sumárias em guilhotinas industriais instaladas nas praças de Montevidéu.",
            "Afogamentos coletivos causados por maremotos nas praias do litoral atlântico.",
            "Fome generalizada decorrente da destruição das lavouras e epidemias devastadoras (cólera morbo, tifo e sarampo) nos campos de refugiados.",
            "Inalação de gases tóxicos e bombardeios nucleares operados pelas frotas britânicas.",
            "Envenenamento voluntário de poços artesianos promovido por missionários jesuítas."
        ],
        "C",
        "Mais de 70% das mortes no Paraguai não resultaram de tiros nos campos de combate, mas sim do colapso sanitário e alimentar: a fuga em massa para as matas provocou mortandade desmedida por cólera, fome extrema e desnutrição crônica."
    ),
    # Q14 (D)
    (
        "A formação dos corpos de 'Voluntários da Pátria' e o Decreto nº 3.725 de 1866 tiveram enorme repercussão social no Brasil escravista ao estabelecerem que:",
        [
            "Todos os grandes proprietários de terras do Nordeste deveriam lutar na infantaria da linha de frente.",
            "O serviço militar tornava-se compulsório exclusivamente para a nobreza cortesã do Rio de Janeiro.",
            "A Coroa pagaria salários em moedas de ouro para que os soldados comprassem fazendas de café na Argentina.",
            "Escravizados da Fazenda Nacional ou cedidos por particulares como seus substitutos legais receberiam a alforria ao se alistarem para o combate.",
            "A escravidão ficava automaticamente extinta em todas as províncias do império a partir daquele decreto."
        ],
        "D",
        "Para suprir a dramática falta de soldados, o Império concedeu liberdade a escravizados públicos e autorizou senhores a libertarem cativos para irem à guerra em lugar de seus filhos brancos, alistando mais de vinte mil combatentes negros."
    ),
    # Q15 (E)
    (
        "A participação de dezenas de milhares de escravizados e negros libertos nas trincheiras da Guerra do Paraguai provocou qual impacto decisivo na sociedade brasileira pós-1870?",
        [
            "O banimento de todos os movimentos abolicionistas das cidades do litoral brasileiro.",
            "A exigência de que todos os ex-combatentes negros fossem reescravizados imediatamente nos portos de Salvador.",
            "A aprovação de emendas constitucionais proibindo o ingresso de negros e mestiços nas forças armadas imperiais.",
            "A entrega gratuita de todos os títulos de terras devolutas do Vale do Paraíba às famílias dos veteranos.",
            "O aprofundamento da crise moral e política da escravidão, fortalecendo a causa abolicionista perante a contradição de manter no cativeiro os defensores armados da pátria."
        ],
        "E",
        "A presença heroica de homens negros no front desmoralizou a ordem escravocrata: tornou-se politicamente insustentável manter acorrentados nas fazendas parentes e irmãos de soldados que haviam vertido sangue pela honra do Império."
    ),
    # Q16 (A)
    (
        "Um dos desdobramentos institucionais mais profundos da Guerra da Tríplice Aliança para o Brasil foi a emergência do Exército brasileiro como ator político corporativo. Esse fenômeno caracterizou-se por:",
        [
            "O nascimento de um forte espírito de corpo, disciplina profissional e orgulho corporativo militar, crescentemente influenciado pelo Positivismo e crítico à monarquia parlamentar.",
            "A subordinação definitiva das forças armadas regulares ao controle eleitoral da Guarda Nacional dos fazendeiros.",
            "A renúncia voluntária dos generais veteranos a qualquer tipo de manifestação pública sobre os destinos políticos da nação.",
            "A decisão unânime de todos os oficiais de transferirem seus salários para a manutenção da corte imperial em Petrópolis.",
            "A extinção de todas as escolas militares do império para impedir a circulação de livros didáticos de filosofia."
        ],
        "A",
        "Ao contrário da Guarda Nacional rural, o Exército voltou da guerra fortalecido, tecnicamente organizado e influenciado pelo ideário positivista da Escola Militar da Praia Vermelha (liderado por Benjamin Constant), encarando a monarquia como ineficiente e atrasada."
    ),
    # Q17 (B)
    (
        "Do ponto de vista econômico e financeiro, a sustentação de seis anos de guerra custou somas fabulosas ao Tesouro imperial brasileiro. Essa sobrecarga traduziu-se em:",
        [
            "Extinção total de todos os tributos sobre o café e enriquecimento das províncias do norte.",
            "Contração de pesados empréstimos bancários externos junto à casa financeira londrina Rothschild, aumento explosivo da dívida externa e emissão de moeda inflacionária.",
            "Doação de toneladas de ouro refinado enviadas gratuitamente pelo parlamento de Washington para auxiliar os arsenais da corte.",
            "Substituição integral da moeda de papel por barras de cobre extraídas das montanhas de Minas Gerais.",
            "Cancelamento de todas as despesas com armamentos por meio de doações voluntárias da nobreza de Paris."
        ],
        "B",
        "O custo do conflito superou 600 mil contos de réis (mais de onze vezes o orçamento imperial anual de 1864), exigindo empréstimos extorsivos com a banca britânica Rothschild, o que desestabilizou as contas públicas da monarquia até sua queda."
    ),
    # Q18 (C)
    (
        "A tese revisionista sobre a Guerra do Paraguai, amplamente difundida nas décadas de 1960 e 1970 por autores como León Pomer e Julio José Chiavenato, sustentava erroneamente que:",
        [
            "O confronto bélico decorreu exclusivamente de disputas de fronteira entre pecuaristas da província de Santa Catarina.",
            "Solano López foi um ditador sanguinário que pretendia anexar todo o território do continente americano ao império da Rússia.",
            "A Inglaterra conspirou secretamente e forçou a Tríplice Aliança a destruir o Paraguai para abrir o mercado de uma nação industrial autônoma e sem dívida externa.",
            "A marinha de guerra brasileira não participou de nenhuma batalha naval nas águas da bacia do Rio Paraná.",
            "Os exércitos aliados recusaram terminantemente utilizar navios a vapor ou canhões de longo alcance."
        ],
        "C",
        "O revisionismo esquemático dos anos 70 retratava o Paraguai como um modelo proto-socialista exemplar massacrado pela Grã-Bretanha imperialista; pesquisas documentais modernas (como as de Francisco Doratioto) desmentiram categoricamente essa conspiração britânica."
    ),
    # Q19 (D)
    (
        "Em sua obra referencial 'Maldita Guerra' (2002), o historiador Francisco Doratioto revisa criticamente a historiografia do conflito ao demonstrar que:",
        [
            "A guerra foi uma farsa teatral montada por atores profissionais em estúdios de cinema da cidade de Montevidéu.",
            "As mortes de civis paraguaios foram inventadas por jornalistas norte-americanos para prejudicar a imagem de D. Pedro II.",
            "O conflito resultou unicamente da falta de astrônomos para calcular com precisão a latitude da linha de Tordesilhas.",
            "A guerra foi deflagrada pelas contradições do próprio processo histórico de consolidação dos Estados nacionais na Bacia do Prata, situando-se entre o intervencionismo imperial brasileiro e os graves erros de cálculo de Solano López.",
            "O governo britânico forneceu armas e navios de guerra modernos gratuitamente para o exército de Solano López."
        ],
        "D",
        "Doratioto baseou-se em fontes documentais primárias dos quatro países beligerantes e de Londres, comprovando que a guerra decorreu de dinâmicas regionais e geopolíticas platinas endógenas e que o governo britânico foi contrário ao conflito que prejudicava seus negócios."
    ),
    # Q20 (E)
    (
        "No plano territorial, o término da Guerra da Tríplice Aliança garantiu ao Império do Brasil a consolidação de quais reivindicações de fronteira que perduravam desde o período colonial?",
        [
            "A anexação de toda a Patagônia e do estreito de Magalhães ao território da província do Rio Grande do Sul.",
            "A entrega voluntária da cidade portuária de Buenos Aires para a administração de juízes de paz paulistas.",
            "A incorporação perpétua das ilhas Malvinas e da península Antártica à marinha do Rio de Janeiro.",
            "A cessão gratuita de todas as estâncias de gado do Uruguai para a nobreza de Petrópolis.",
            "A demarcação definitiva da fronteira contestada no norte do Paraguai, assegurando para o Brasil a vasta região entre os rios Branco e Apa (atual Mato Grosso do Sul)."
        ],
        "E",
        "Pelo tratado de paz e limites de 1872 negociado pelo Barão de Cotegipe, o Brasil impôs seus termos de fronteira, incorporando em definitivo o território contestado entre os rios Branco e Apa, assegurando o domínio do sul de Mato Grosso."
    )
]

inter_list = [
    # Q21 (A)
    (
        "A análise dos condicionantes estruturais que levaram à Guerra da Tríplice Aliança (1864-1870) evidencia que o conflito não foi fruto da vontade isolada de um único governante. Sob a ótica da consolidação dos Estados nacionais no Cone Sul, a guerra representou:",
        [
            "O choque inevitável entre projetos nacionais antagônicos e não consolidados em uma região de fronteiras fluidas, na qual a indefinição de limites e a disputa pela hegemonia regional tornavam a Bacia do Prata um barril de pólvora geopolítico.",
            "Uma disputa religiosa medieval orquestrada por monges beneditinos para forçar a conversão de todos os generais ao islamismo sunita.",
            "A tentativa desesperada das repúblicas platinas de se protegerem de uma iminente invasão militar armada do Império Otomano.",
            "Um plano de desarmamento geral das marinhas mercantes concebido conjuntamente pelos parlamentos de Santiago e de Lima.",
            "Uma conspiração de corporações siderúrgicas da Prússia para monopolizar a produção de borracha na bacia amazônica."
        ],
        "A",
        "O conflito derivou do processo inacabado de formação dos Estados do Cone Sul no pós-independência, marcado por guerras civis crônicas, disputas sobre as fronteiras herdadas dos impérios coloniais e o controle vital das vias fluviais navegáveis."
    ),
    # Q22 (B)
    (
        "A doutrina diplomática da 'Livre Navegação dos Rios', defendida com intransigência pelo Império do Brasil na Bacia do Prata, apresentava uma evidente duplicidade quando confrontada com a política aduaneira metropolitana no norte do país. Essa contradição residia no fato de que:",
        [
            "O Brasil autorizava a entrada de qualquer navio estrangeiro na baía de Paranaguá, mas bloqueava o porto de Santos.",
            "Enquanto o governo imperial exigia pela força das armas a abertura irrestrita dos rios platinos para chegar ao Mato Grosso, manteve o Rio Amazonas fechado à navegação internacional de nações estrangeiras até 1866.",
            "O imperador permitia a circulação de mercadorias francesas nos Pampas, mas impunha o retorno das caravelas portuguesas em Salvador.",
            "A diplomacia brasileira exigia o pagamento de pedágio em ouro no Rio da Prata, mas concedia passagens gratuitas na calha do Rio São Francisco.",
            "O governo de D. Pedro II proibia o comércio de café com a Europa, mas estimulava o contrabando de prata boliviana."
        ],
        "B",
        "O Império brasileiro exigia que vizinhos platinos abrissem suas águas interiores como rios internacionais soberanos, mas manteve a Bacia Amazônica sob rígido protecionismo naval fechado até ser forçado por pressões norte-americanas e liberais a abri-la em 1866."
    ),
    # Q23 (C)
    (
        "A modernização econômica do Paraguai sob o governo de Carlos Antonio López (1844-1862) costuma ser destacada pelo pioneirismo de suas realizações técnicas. Dentre os empreendimentos estatais implementados pelo presidente paraguaio, cabe sublinhar:",
        [
            "A instalação de usinas nucleares nas margens pantanosas do Rio Pilcomayo.",
            "A privatização completa de todas as florestas de erva-mate para banqueiros de Amsterdã.",
            "A construção da Fundição de Ferro de Ybycuí, da primeira ferrovia da região e de estaleiros navais em Assunção com contratação de engenheiros britânicos.",
            "O fechamento de todas as escolas públicas primárias para destinar recursos a mosteiros católicos.",
            "A concessão de monopólios aduaneiros perpétuos para as empresas de navegação da marinha espanhola."
        ],
        "C",
        "Carlos Antonio López promoveu um programa de modernização fabril e militar sem endividamento externo: criou a siderúrgica de Ybycuí (capaz de fundir canhões), construiu arsenais, ferrovias e contratou técnicos ingleses para formar quadros locais."
    ),
    # Q24 (D)
    (
        "A decisão de Solano López de ordenar o apresamento do vapor Marquês de Olinda e a invasão do Mato Grosso e de Corrientes apoiou-se em um grave erro de cálculo geopolítico. López acreditava erroneamente que:",
        [
            "O governo dos Estados Unidos desembarcaria uma frota de fuzileiros navais para bombardear a cidade de Buenos Aires.",
            "A população escravizada do Brasil realizaria uma revolução socialista imediata e coroaria o líder paraguaio como imperador.",
            "A rainha Vitória da Grã-Bretanha havia assinado uma declaração formal de aliança militar perpétua com Assunção.",
            "Os caudilhos federalistas do interior argentino (como Justo José de Urquiza) e os Blancos uruguaios se rebelariam em massa contra Buenos Aires e o Império brasileiro, aliando-se a ele.",
            "O exército regular do Império do Brasil não possuía nenhum fuzil ou canhão em funcionamento em todo o território nacional."
        ],
        "D",
        "Solano López contava com o levante dos caudilhos das províncias argentinas (como Urquiza em Entre Ríos) e a resistência armada dos Blancos no Uruguai contra o poder portenho e brasileiro; contudo, Urquiza manteve-se leal a Mitre, isolando o Paraguai contra três países."
    ),
    # Q25 (E)
    (
        "O Tratado Secreto da Tríplice Aliança (1865) continha cláusulas territoriais que estipulavam a partilha de extensas zonas fronteiriças reivindicadas pelo Paraguai. Quando o texto secreto do tratado foi vazado pela diplomacia britânica em 1866, o impacto internacional manifestou-se em:",
        [
            "Um pedido unânime de todos os países europeus para que o Império do Brasil anexasse a totalidade do continente sul-americano.",
            "A entrega voluntária da administração da cidade de Assunção aos delegados da corte de Lisboa.",
            "A aprovação de moções de aplauso em todas as assembleias legislativas das repúblicas da América Central.",
            "A dissolução imediata do exército brasileiro e o retorno desarmado de todas as tropas para a cidade de Santos.",
            "Intensa indignação da opinião pública latino-americana e do parlamento britânico, que denunciaram o tratado como uma guerra predatória de conquista territorial e não uma mera cruzada contra a tirania."
        ],
        "E",
        "O vazamento do tratado secreto em Londres revelou que a guerra não visava apenas derrubar Solano López, mas esquartejar o Paraguai territorialmente e impor-lhe reparações financeiras escorchantes, gerando fortes protestos de repúblicas irmãs como o Peru e a Colômbia."
    ),
    # Q26 (A)
    (
        "A retirada da Laguna (1867), episódio célebre da Guerra do Paraguai imortalizado na literatura militar pelo Visconde de Taunay, retrata as dificuldades operacionais das forças imperiais no Mato Grosso. O fracasso dessa ofensiva terrestre brasileira decorreu de:",
        [
            "Graves deficiências logísticas de abastecimento, isolamento em terreno inóspito pantanoso, ataques de guerrilha e o contágio mortífero da peste de cólera que dizimou os soldados em marcha.",
            "Um levante militar de generais monarquistas que decidiram entregar suas armas aos destacamentos da marinha boliviana.",
            "A explosão acidental de todos os submarinos elétricos brasileiros que patrulhavam a bacia do Rio Miranda.",
            "A recusa dos oficiais brasileiros em combater em respeito às ordens de paz emitidas pelo parlamento francês.",
            "A interferência de tropas de infantaria prussiana que bloquearam os caminhos de montanha com artilharia pesada."
        ],
        "A",
        "A força expedicionária enviada por terra de São Paulo para retomar o Mato Grosso enfrentou distâncias colossais, falta crônica de alimentos e munições, ataques de emboscada da cavalaria paraguaia e a cólera morbo, forçando uma retirada dramática descrita por Taunay."
    ),
    # Q27 (B)
    (
        "A construção da passagem de Humaitá pela esquadra brasileira em fevereiro de 1868 exigiu uma inovação tecnológica militar decisiva na época. Tratou-se do emprego de:",
        [
            "Veleiros de madeira clássicos movidos unicamente por ventos alísios do litoral.",
            "Navios encouraçados de ferro a vapor (ironclads) com cascos blindados capazes de resistir ao impacto dos projéteis das baterias costeiras de artilharia paraguaias.",
            "Canoas indígenas de tronco único manobradas com remos de jacarandá nas corredeiras fluviais.",
            "Balões de hidrogênio com armas de lançamento automático de dinamite desenvolvidos em estaleiros de Santos.",
            "Balsas rústicas de junco construídas por engenheiros trazidos das margens do Rio Nilo."
        ],
        "B",
        "Os monitores e encouraçados blindados (como o Barroso e o Bahia), encomendados na Europa ou construídos no Arsenal de Marinha do Rio de Janeiro, foram cruciais para forçar a passagem de Humaitá sob fogo cruzado paraguaio sem serem afundados."
    ),
    # Q28 (C)
    (
        "A historiadora Emília Viotti da Costa, em 'Da Monarquia à República', aponta que a Guerra do Paraguai funcionou como um poderoso catalisador de contradições sociais no Brasil imperial. Essa dinâmica manifestou-se no fato de que:",
        [
            "O retorno vitorioso dos generais aristocratas garantiu o fortalecimento perpétuo da monarquia parlamentar e da escravidão nas fazendas de café.",
            "As elites senhoriais do Vale do Paraíba decidiram abolir voluntariamente o cativeiro para doar todas as suas terras aos ex-combatentes negros.",
            "O conflito expôs o arcaísmo institucional da monarquia escravista, forjou um Exército nacionalizado e profissionalizado com demandas próprias de cidadania e abriu caminho para as crises militar e republicana dos anos 1880.",
            "A Coroa de D. Pedro II extinguiu o parlamento e transformou o país em uma colônia militar governada diretamente pelo imperador da Áustria.",
            "Os partidos Liberal e Conservador fundiram-se em uma agremiação única que baniu qualquer debate sobre o trabalho livre no império."
        ],
        "C",
        "Viotti da Costa demonstra que a guerra acelerou o esgotamento do sistema monárquico: o Exército emergiu como força política autônoma, a contradição da escravidão tornou-se insustentável e o endividamento financeiro quebrou a estabilidade imperial."
    ),
    # Q29 (D)
    (
        "O recrutamento militar durante a Guerra do Paraguai revelou as profundas desigualdades de classe da sociedade brasileira do Segundo Reinado. Essa disparidade expressava-se na prática pela qual:",
        [
            "Homens ricos e membros das famílias proprietárias eram fuzilados caso se recusassem a marchar na linha de frente dos batalhões de infantaria.",
            "O alistamento nos corpos de Zuavos Baianos era reservado exclusivamente para cidadãos que comprovassem rendas anuais em ouro superiores a dez contos de réis.",
            "A totalidade dos soldados voluntários recebia títulos de nobreza e cargos vitalícios no Conselho de Estado do Império.",
            "Cidadãos brancos de famílias abastadas escapavam do serviço militar na linha de tiro mediante o pagamento da 'taxa de isenção' ou a entrega de homens negros escravizados como seus substitutos legais.",
            "O governo imperial proibia qualquer tipo de substituição pessoal no exército sob pena de confisco de todas as propriedades do infrator."
        ],
        "D",
        "A legislação permitia que homens livres abastados pagassem fianças ou comprassem escravizados no mercado para enviá-los ao front como seus 'substitutos legais', descarregando o peso sangrento das trincheiras sobre os escravizados e homens livres pobres desprovidos de proteção política."
    ),
    # Q30 (E)
    (
        "Na análise do historiador Eduardo Silva sobre a figura de Dom Obá II d'África (Cândido da Fonseca Galvão), destaca-se a relevância de sua trajetória histórica porque ele:",
        [
            "Liderou uma rebelião armada monarquista com o objetivo de restabelecer o domínio colonial espanhol em Montevidéu.",
            "Desertou do exército brasileiro durante a Batalha do Riachuelo para comercializar fumo no porto de Buenos Aires.",
            "Foi um general prussiano contratado pela corte imperial para fiscalizar as fazendas de gado do Rio Grande do Sul.",
            "Doou toda a sua fortuna pessoal para comprar a liberdade de generais aliados capturados nas trincheiras de Humaitá.",
            "Personificou a afirmação cívica do soldado negro voluntário veterano da guerra, que utilizou sua condição de oficial condecorado para cobrar do imperador D. Pedro II o fim da escravidão e o respeito à cidadania da população negra."
        ],
        "E",
        "Dom Obá II, príncipe iorubá liberto na Bahia e alferes voluntário no Paraguai, simbolizou a politização do homem negro combatente: retornou da guerra fardado e condecorado, tornando-se porta-voz da cidadania negra e do abolicionismo popular no Rio de Janeiro."
    ),
    # Q31 (A)
    (
        "A recusa obstinada de Solano López em assinar uma rendição militar após a queda de Assunção em janeiro de 1869 gerou debates historiográficos intensos. Do ponto de vista militar e estratégico, essa resistência obstinada provocou:",
        [
            "O prolongamento inútil de uma guerra já decidida militarmente, transformando a perseguição na Campanha da Cordilheira em um massacre que dizimou desnecessariamente dezenas de milhares de civis, idosos e crianças paraguaias.",
            "A recuperação de todos os fortes militares do Rio Paraná e a subsequente invasão paraguaia da cidade portuária de Santos.",
            "A retirada imediata de todas as tropas brasileiras e a concessão de empréstimos sem juros de bancos de Londres para a reconstrução de Assunção.",
            "A assinatura de um armistício diplomático definitivo supervisionado por embaixadores do império do Japão.",
            "A conversão pacífica do Paraguai em uma república democrática exemplar com o retorno imediato de todos os refugiados."
        ],
        "A",
        "Ao prolongar a luta por mais de um ano nas matas montanhosas sem qualquer chance de vitória, López arrastou os restos da população faminta para o sacrifício, enquanto as forças brasileiras sob o Conde d'Eu responderam com repressão impiedosa e destruição total."
    ),
    # Q32 (B)
    (
        "As relações diplomáticas entre o Brasil e a Argentina logo após o término da Guerra do Paraguai em 1870 caracterizaram-se por forte tensão e desconfiança mútua. Esse atrito derivou de:",
        [
            "Disputas doutrinárias sobre a tradução de missais eclesiásticos para o idioma guarani.",
            "Divergências agudas quanto à partilha dos despojos territoriais do Paraguai e à permanência prolongada das tropas de ocupação brasileiras em Assunção até 1876.",
            "Tentativas argentinas de fechar todos os portos marítimos do Oceano Atlântico para a navegação de vapores de madeira.",
            "Exigências do governo imperial de D. Pedro II para anexar as províncias argentinas de Corrientes e Entre Ríos.",
            "Recusa mútua em assinar acordos de livre comércio com as companhias mercantis da Grã-Bretanha."
        ],
        "B",
        "A Argentina pretendia anexar todo o Chaco até o Rio Pilcomayo e impor duras perdas territoriais ao Paraguai; o Brasil, temendo o fortalecimento excessivo de Buenos Aires, opôs-se diplomaticamente, negociou tratados de limites em separado (Tratado Cotegipe) e manteve tropas em Assunção até 1876."
    ),
    # Q33 (C)
    (
        "A Guerra da Tríplice Aliança exerceu papel determinante na gestação da 'Questão Militar', uma das crises crônicas da década de 1880 no Brasil. Essa crise consubstanciou-se em:",
        [
            "Reclamações da marinha mercante contra a introdução de telégrafos elétricos nos portos fluviais.",
            "Exigências de que o imperador D. Pedro II assumisse o comando militar direto de todos os navios de guerra do império.",
            "Conflito aberto entre os oficiais do Exército (que reivindicavam autonomia corporativa, direito de manifestação política na imprensa e modernização institucional) e os ministros civis do gabinete imperial.",
            "Recusa dos generais do Exército em aceitar a proclamação da República e a defesa intransigente do retorno dos reis de Portugal.",
            "Proibição do uso de fardas militares em qualquer espaço público ou solenidade cívica das capitais provinciais."
        ],
        "C",
        "A oficialidade do Exército, consciente de seu papel na salvação da pátria no Paraguai, recusava-se a ser tratada com desdém por ministros civis 'casacas' da monarquia; a proibição de manifestações de oficiais na imprensa deflagrou a Questão Militar que minou o trono de Pedro II."
    ),
    # Q34 (D)
    (
        "O impacto da guerra sobre a sociedade paraguaia pós-1870 reconfigurou radicalmente as estruturas familiares e produtivas do país. Essa mutação caracterizou-se pela:",
        [
            "Instauração de uma monarquia parlamentar hereditária chefiada por nobres vindos da corte de Madri.",
            "Substituição imediata de todas as lavouras de fumo e mandioca pela cultura mecanizada do trigo siberiano.",
            "Emigração massiva e espontânea de toda a população sobrevivente para as fazendas de cana-de-açúcar de Cuba.",
            "Prevalência absoluta de lares chefiados por mulheres sobreviventes ('Residentas') e a desnacionalização da economia agrária, com venda maciça de terras públicas a especuladores estrangeiros.",
            "Abolição definitiva de qualquer forma de tributação fiscal e fechamento de todos os portos fluviais do Rio Paraguai."
        ],
        "D",
        "Com a quase extinção da população masculina adulta, as mulheres paraguaias assumiram o comando da sobrevivência nacional; simultaneamente, o governo fantoche pós-guerra vendeu as terras públicas estatais a corporações anglo-argentinas, liquidando o modelo autônomo anterior."
    ),
    # Q35 (E)
    (
        "A Batalha de Curupaiti (22 de setembro de 1866) é lembrada como o mais retumbante fracasso tático das forças aliadas durante a guerra. A derrota das tropas comandadas por Bartolomé Mitre decorreu de:",
        [
            "Uma tempestade de areia que soterrou todas as tendas de campanha dos soldados em menos de dez minutos.",
            "A queima de todos os navios encouraçados brasileiros por marinheiros amotinados no porto de Corrientes.",
            "A traição voluntária do general Osório que entregou seus planos de combate diretamente a Solano López.",
            "O uso de fuzis de plástico descartáveis que derreteram sob a luz solar intensa das margens fluviais.",
            "Um ataque frontal desastroso de infantaria contra trincheiras e terraplenos paraguaios fortemente entrincheirados, sem que a artilharia naval aliada houvesse desmantelado as defesas inimigas."
        ],
        "E",
        "Mitre ordenou o assalto frontal através de lamaçal aberto contra as fortificações de Curupaiti acreditando que os navios de Tamandaré haviam destruído os canhões paraguaios; as baterias intactas ceifaram a vida de mais de quatro mil soldados aliados em poucas horas."
    ),
    # Q36 (A)
    (
        "A participação de contingentes indígenas no conflito platino, tanto nas tropas de Solano López quanto nas forças imperiais brasileiras, caracterizou-se por:",
        [
            "O emprego de populações nativas como soldados de infantaria e batedores experientes do terreno (como os terenas e cadiuéus no Mato Grosso apoiando o Brasil, e as massas guaranis no Paraguai), sofrendo pesadas perdas humanas sem garantias de posse de suas terras após o conflito.",
            "A recusa categórica de qualquer chefe indígena de adentrar em áreas de combate em respeito a pactos de neutralidade firmados com a corte britânica.",
            "A doação imediata de todas as cidades portuárias do Rio da Prata para a administração de conselhos de anciãos guaranis.",
            "A criação de um Estado indígena soberano unificado abrangendo todo o Chaco boliviano com aval de D. Pedro II.",
            "A proibição do uso de cavalos ou lanças nas batalhas campais decretada conjuntamente por todos os generais aliados."
        ],
        "A",
        "Indígenas guaranis lutaram tenazmente por sua pátria no Paraguai; no Brasil, etnias como os cadiuéus e terenas foram fundamentais na reconquista do Mato Grosso com sua cavalaria de fronteira, mas no pós-guerra viram suas terras ancestrais espoliadas por fazendeiros."
    ),
    # Q37 (B)
    (
        "A atuação da imprensa ilustrada durante a Guerra do Paraguai no Brasil (com publicações satíricas como 'Semana Illustrada' e caricaturistas como Angelo Agostini) exerceu importante papel na mobilização social ao:",
        [
            "Exigir a imediata rendição incondicional de D. Pedro II perante os embaixadores de Assunção.",
            "Construir no imaginário público a caricatura desumanizada de Solano López como tirano monstruoso e animalesco, enquanto registrava, com o prolongamento da guerra, o cansaço social e o sofrimento das tropas no front.",
            "Proibir qualquer tipo de circulação de ilustrações ou desenhos que mostrassem soldados negros uniformizados.",
            "Comemorar a vitória militar paraguaia em todas as capas de jornais publicadas na cidade de Salvador.",
            "Defender a anexação do Império do Brasil à coroa britânica para sanar as dívidas de guerra com a casa Rothschild."
        ],
        "B",
        "A imprensa inicial satirizou López como bárbaro sanguinário alimentando o ardor cívico; com o passar dos anos e o massacre prolongado, charges críticas (como as de Agostini) passaram a denunciar o luto das famílias, o horror da cólera e a hipocrisia política dos gabinetes."
    ),
    # Q38 (C)
    (
        "O Manifesto Republicano de 1870, lançado no Rio de Janeiro logo após o encerramento formal da Guerra do Paraguai, continha a célebre proclamação: 'Somos da América e queremos ser americanos'. Essa tomada de posição expressava:",
        [
            "O desejo de entregar o governo imperial brasileiro para a tutela militar dos Fuzileiros Navais dos Estados Unidos.",
            "A intenção de restaurar a subordinação eclesiástica e jurídica do Brasil à corte monárquica de Madri.",
            "A rejeição categórica do modelo monárquico hereditário europeu, considerado uma anomalia anacrônica no continente americano cercado de repúblicas soberanas.",
            "A proposta de expulsar todos os imigrantes de origem europeia que residissem nas capitais do Nordeste.",
            "A renúncia à posse territorial da província do Mato Grosso para dividi-la entre fazendeiros de Buenos Aires."
        ],
        "C",
        "Lançado no mesmo ano em que a guerra terminou (1870), o Manifesto Republicano apontava que o Brasil era a única monarquia das Américas, um anacronismo dinástico cercado por repúblicas e sustentado pela escravidão, inaugurando a marcha que culminaria em 1889."
    ),
    # Q39 (D)
    (
        "A análise comparativa entre as táticas de guerra paraguaias e as táticas aliadas revela que, a partir da queda de Humaitá em 1868, o conflito adquiriu feições de uma guerra assimétrica, caracterizada por:",
        [
            "Combates aéreos supersônicos com frotas de dirigíveis guiados por radiofrequência a vapor.",
            "Retirada voluntária de todas as forças de infantaria brasileiras para permitir a ocupação de Montevidéu por Solano López.",
            "Combates de cavalaria pesada clássica com armaduras medievais de ferro nas campinas de Porto Alegre.",
            "Transição do exército paraguaio de operações campais regulares para táticas desesperadas de guerrilha, emboscadas e terra arrasada contra tropas regulares aliadas amplamente superiores em número e poder de fogo.",
            "Desarmamento geral de todos os soldados de infantaria para realização de debates teológicos nas catedrais de Assunção."
        ],
        "D",
        "Destruído seu exército profissional em Tuiuti e Humaitá, López recorreu à guerra irregular de atrito e emboscadas nos desfiladeiros da Cordilheira, arrastando civis e crianças na terra arrasada contra uma máquina militar aliada esmagadora."
    ),
    # Q40 (E)
    (
        "Em síntese historiográfica abrangente, a Guerra da Tríplice Aliança (1864-1870) pode ser caracterizada como o episódio que:",
        [
            "Restaurou a harmonia fraterna e pacífica perpétua entre todas as tribos indígenas da Bacia do Prata.",
            "Eliminou todas as dívidas financeiras dos países da América do Sul perante os bancos da Europa Ocidental.",
            "Transformou o Paraguai na mais rica e industrializada superpotência nuclear do hemisfério ocidental.",
            "Garantiu a perpetuação incontestável da monarquia de D. Pedro II por mais de um século sem qualquer oposição interna.",
            "Redefiniu as fronteiras e consolidou os Estados nacionais do Cone Sul, aniquilando a soberania do Paraguai e deflagrando no Brasil as contradições financeiras, militares e raciais que culminariam na Abolição (1888) e na Proclamação da República (1889)."
        ],
        "E",
        "A guerra redesenhou o mapa da Bacia Platina: consolidou a integridade territorial brasileira e o Estado argentino, destruiu o Paraguai e operou como a pá de cal sobre a estabilidade da Monarquia brasileira, acelerando o colapso do cativeiro e do trono de Pedro II."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere a reflexão do historiador Francisco Doratioto sobre as origens da Guerra do Paraguai:\n\n'A guerra não decorreu da vontade demoníaca de um tirano solitário, tampouco foi uma conspiração imperialista britânica para destruir um idílico modelo autônomo. O conflito foi o resultado das contradições do próprio processo de consolidação dos Estados nacionais na Bacia do Prata, em um momento em que as soberanias territoriais e as rotas fluviais ainda estavam em disputa aberta.'\n(DORATIOTO, Francisco. Maldita Guerra. Adaptado).\n\nA partir da análise crítica do trecho e da historiografia contemporânea sobre o conflito platino, conclui-se que:",
        [
            "A guerra derivou de condicionantes geopolíticos e contradições endógenas regionais no Cone Sul (a livre navegação vital para o Brasil, a consolidação nacional argentina e a busca do Paraguai por equilíbrio de poder), superando tanto o ufanismo monárquico quanto o revisionismo esquemático.",
            "O conflito bélico foi minuciosamente planejado pelo parlamento britânico com o objetivo de instalar colônias agrícolas inglesas na foz do Rio Apa.",
            "A diplomacia imperial de D. Pedro II manteve-se estritamente neutra e passiva perante todas as guerras civis do Uruguai e da Argentina ao longo do século XIX.",
            "O Estado paraguaio de Solano López constituía uma democracia operária exemplar desprovida de exército regular ou prisões políticas.",
            "As fronteiras entre o Brasil, o Paraguai e a Argentina estavam perfeitamente delimitadas e pacificadas desde os primeiros tratados coloniais de Madri."
        ],
        "A",
        "- **Etapa 1:** O texto de Doratioto desconstrói os dois mitos clássicos: a 'lenda negra' (que culpava exclusivamente a suposta loucura de López) e a 'lenda dourada' revisionista (que atribuía a guerra a uma conspiração da Inglaterra para abrir mercados).\n- **Etapa 2:** As fontes documentais comprovam que os choques territoriais herdados da colonização e o intervencionismo mútuo dos Estados em consolidação na Bacia Platina foram os motores reais e materiais do conflito.\n- **Etapa 3:** A alternativa A formula perfeitamente a superação historiográfica dos esquematismos; as opções B, C, D e E contêm visões anacrônicas ou refutadas pelos arquivos históricos."
    ),
    # Q42 (B)
    (
        "Considere a célebre passagem do Tratado Secreto da Tríplice Aliança assinado em 1º de maio de 1865:\n\n'Os governos aliados obrigam-se a respeitar a independência, a soberania e a integridade territorial da República do Paraguai, contanto que o governo paraguaio não seja exercido pelo Marechal Francisco Solano López ou por qualquer membro de sua família.'\n(TRATADO DA TRÍPLICE ALIANÇA, Art. 6º. Adaptado).\n\nAo contrastar esse artigo formal com as cláusulas territoriais e financeiras secretas do mesmo tratado, constata-se uma evidente disjunção, uma vez que o tratado também impunha:",
        [
            "A renúncia de todos os aliados a qualquer indenização financeira ou concessão de terras na Bacia do Prata.",
            "A amputação de extensos territórios contestados (Misiones e Chaco para a Argentina; região entre os rios Branco e Apa para o Brasil), indenização financeira punitiva colossal e desmantelamento total dos arsenais defensivos paraguaios.",
            "A entrega voluntária da administração da alfândega de Montevidéu para generais do exército de Assunção.",
            "A obrigação de que todos os cidadãos paraguaios adotassem a cidadania brasileira sem direito a voto nas províncias do sul.",
            "O retorno imediato de todas as forças de infantaria aliadas para suas bases territoriais antes do início de qualquer combate armado."
        ],
        "B",
        "- **Etapa 1:** A propaganda pública aliada anunciava que a guerra era dirigida exclusivamente contra a pessoa do 'tirano' López para libertar o povo paraguaio.\n- **Etapa 2:** As cláusulas secretas do tratado (Artigos 14, 16 e 18) estabeleciam termos territoriais draconianos: a garantia de todas as reivindicações de fronteira de Brasil e Argentina e indenizações que asfixiariam a nação paraguaia por gerações.\n- **Etapa 3:** A alternativa B expressa com precisão a contradição entre a retórica de libertação moral e as duras imposições territoriais e materiais pactuadas em segredo."
    ),
    # Q43 (C)
    (
        "Sobre o impacto da Guerra do Paraguai na dinâmica da escravidão no Brasil imperial, analise as afirmativas:\n\nI. A promulgação do Decreto nº 3.725 de 1866 concedeu alforria a escravizados públicos e permitiu que proprietários privados alistassem cativos como seus substitutos legais no front de batalha, acelerando a presença de negros no exército.\nII. Os veteranos negros retornaram da guerra cobertos de condecorações militares e conquistaram automaticamente a abolição imediata da escravidão para todos os membros de suas famílias nas fazendas de café.\nIII. A experiência heroica dos 'Voluntários da Pátria' negros aprofundou a contradição moral da sociedade monárquica escravocrata, fortalecendo a militância política e as campanhas populares pelo fim do cativeiro.\n\nEstá correto o que se afirma em:",
        [
            "I, apenas.",
            "II, apenas.",
            "I e III, apenas.",
            "II e III, apenas.",
            "I, II e III."
        ],
        "C",
        "- **Etapa 1:** A afirmativa I é verdadeira: diante da falta de recrutas, o Império concedeu cartas de alforria como prêmio pelo serviço militar no front e aceitou a substituição de cidadãos livres por escravizados particulares.\n- **Etapa 2:** A afirmativa II é falsa: a alforria militar foi estritamente individual; milhares de veteranos negros voltaram condecorados e encontraram mães, esposas e filhos mantidos na escravidão sob o chicote das senzalas senhoriais.\n- **Etapa 3:** A afirmativa III é verdadeira: essa contradição escandalosa forneceu munição moral e política inquestionável aos líderes abolicionistas (Nabuco, Rebouças, Patrocínio) para deslegitimar a escravidão. Logo, apenas I e III estão corretas."
    ),
    # Q44 (D)
    (
        "Considere o seguinte trecho da análise historiográfica de Leslie Bethell sobre a atuação britânica no conflito platino:\n\n'Os arquivos do Foreign Office revelam que o governo britânico não planejou, não incentivou e não desejou a Guerra do Paraguai. A conflagração na Bacia do Prata desorganizou as rotas mercantis inglesas, encareceu o frete e aumentou o risco de calote dos títulos das dívidas soberanas.'\n(BETHELL, Leslie. A Guerra do Paraguai: História e Historiografia. Adaptado).\n\nA partir da análise do historiador, a atuação da Grã-Bretanha durante a guerra caracterizou-se por:",
        [
            "Financiamento militar direto e doação de canhões Armstrong gratuitos exclusivamente para o exército de Solano López.",
            "Intervenção de tropas navais da marinha real que desembarcaram milhares de marinheiros para ocupar a cidade de Buenos Aires.",
            "Apoio incondicional à proclamação imediata da república socialista em todas as províncias platinas.",
            "Neutralidade diplomática formal do governo britânico (que considerava a guerra prejudicial aos seus negócios comerciais), coexistindo com o enriquecimento privado de bancos ingleses (como a casa Rothschild) mediante a concessão de pesados empréstimos a juros para os beligerantes.",
            "Bloqueio naval cerrado a todas as embarcações que pretendessem cruzar o canal da Mancha durante o conflito sul-americano."
        ],
        "D",
        "- **Etapa 1:** Bethell e Doratioto demonstraram que a tese de que o governo de Londres orquestrou o conflito é insustentável perante a documentação diplomática primária britânica.\n- **Etapa 2:** A guerra travava o comércio e impedia o pagamento de juros de títulos prévios; contudo, bancos e indústrias bélicas privadas de Londres lucraram enormemente fornecendo empréstimos e armamentos para o Brasil e a Argentina financiarem suas campanhas.\n- **Etapa 3:** A alternativa D condensa com precisão essa distinção vital entre a política oficial do Estado britânico e o lucro financeiro privado dos banqueiros da City londrina."
    ),
    # Q45 (E)
    (
        "A análise iconográfica das fotografias e relatos da Batalha de Acosta Ñu (16 de agosto de 1869) revela um dos momentos mais sombrios da história das guerras na América Latina. O desespero da liderança paraguaia e a crueldade da ofensiva militar aliada expressaram-se no fato de que:",
        [
            "O exército paraguaio utilizou aviões a vapor para bombardear as trincheiras do Marquês de Caxias.",
            "Os soldados brasileiros recusaram-se a atirar e confraternizaram pacificamente com os generais de Solano López nas matas.",
            "As tropas aliadas foram desarmadas por destacamentos de mercenários espanhóis comandados pelo embaixador de Viena.",
            "O imperador D. Pedro II visitou o campo de batalha para distribuir alimentos frescos aos camponeses sobreviventes da etnia guarani.",
            "Diante do aniquilamento prévio de quase toda a população masculina adulta, o governo paraguaio mobilizou milhares de crianças com fardas improvisadas e barbas postiças desenhadas a carvão, as quais foram massacradas e tiveram seus corpos queimados no mato em chamas sob o comando do Conde d'Eu."
        ],
        "E",
        "- **Etapa 1:** A tragédia de Acosta Ñu é o retrato supremo do colapso demográfico e militar paraguaio: cerca de 3.500 crianças e adolescentes foram lançados como retaguarda defensiva contra vinte mil soldados veteranos aliados.\n- **Etapa 2:** Sob a liderança do Conde d'Eu, as forças imperiais não apenas trucidaram as crianças armadas com paus e espadas de madeira, como atearam fogo ao matagal para impedir o resgate de feridos.\n- **Etapa 3:** A alternativa E sintetiza com fidelidade documental esse episódio aterrador; as opções A, B, C e D contêm fantasias desprovidas de qualquer respaldo histórico."
    ),
    # Q46 (A)
    (
        "A Batalha Naval do Riachuelo (1865) é considerada pelos historiadores militares um confronto de alta relevância doutrinária na transição das marinhas de madeira para as marinhas encouraçadas a vapor. A vitória do Almirante Barroso apoiou-se no elemento tático de:",
        [
            "Utilizar a própria fragata Amazonas como uma arma de choque físico (aríete naval), manobrando a proa pesada em rota de colisão direta para abalroar e partir ao meio sucessivamente os vapores da esquadra paraguaia.",
            "Lançar torpedos atômicos teleguiados construídos nas oficinas do Arsenal de Marinha do Rio de Janeiro.",
            "Aguardar passivamente que a marinha paraguaia ficasse sem combustível nas águas rasas do Rio da Prata.",
            "Ordenar o desembarque de cavalaria montada para lutar sobre as coberturas dos navios inimigos ancorados.",
            "Recorrer a armistícios oratórios com o capitão paraguaio Pedro Ignacio Meza nas margens da província de Corrientes."
        ],
        "A",
        "- **Etapa 1:** Em Riachuelo, as táticas navais tradicionais de troca de tiros de canhão à distância tornaram-se arriscadas diante das baterias costeiras de barranca e do encalhe de navios brasileiros.\n- **Etapa 2:** O Almirante Barroso tomou a decisão inovadora de acelerar a fragata capitânia Amazonas e arremessá-la como aríete contra as embarcações de López, afundando o Paraguarí e o Marquês de Olinda por choque mecânico.\n- **Etapa 3:** A alternativa A define com exatidão a manobra de abalroamento que selou o triunfo naval brasileiro; as demais trazem armas anacrônicas ou comportamentos irreais."
    ),
    # Q47 (B)
    (
        "A Guerra do Paraguai provocou a reestruturação do quadro institucional das forças armadas do Império do Brasil, deflagrando o fortalecimento do corporativismo militar. Dentre os elementos que compuseram a identidade corporativa do novo oficialato do Exército no pós-guerra, destaca-se:",
        [
            "A defesa incondicional do sistema de votação indireta e da permanência da escravidão como bases eternas da grandeza nacional.",
            "A adesão maciça da oficialidade jovem ao Positivismo de Auguste Comte na Escola Militar da Praia Vermelha, encarando as forças armadas como vanguarda esclarecida e modernizadora contra o atraso das oligarquias civis da monarquia.",
            "O compromisso solene de jamais manifestar opiniões políticas ou críticas aos gabinetes de ministros na imprensa diária.",
            "A subordinação entusiástica dos comandantes de infantaria aos coronéis fazendeiros da Guarda Nacional do interior paulista.",
            "A proposta de transferir o comando do Exército brasileiro para generais reformados da armada imperial austro-húngara."
        ],
        "B",
        "- **Etapa 1:** O Exército brasileiro que retornou do Paraguai não era mais a força marginal e desunida do período regencial, mas uma corporação com forte espírito de corpo e orgulho nacional.\n- **Etapa 2:** Na Escola Militar da Praia Vermelha, professores como Benjamin Constant formaram gerações de oficiais sob o lema positivista de 'Ordem e Progresso', que viam na monarquia e no parlamento de bacharéis civis os símbolos do atraso e da corrupção.\n- **Etapa 3:** A alternativa B expressa com precisão a politização positivista do oficialato que desembocaria no golpe republicano de 1889; as demais opções sustentam subserviências refutadas pelos fatos."
    ),
    # Q48 (C)
    (
        "A análise da diplomacia do Barão de Cotegipe na assinatura dos tratados de paz e de limites com o Paraguai em 1872 revela a complexidade das relações entre os antigos aliados da Tríplice Aliança. A estratégia brasileira caracterizou-se por:",
        [
            "Aceitar a mediação das cortes monárquicas da Europa para doar a província de Mato Grosso ao governo argentino de Sarmiento.",
            "Dividir o território paraguaio ao meio com a Argentina, transformando o Rio Paraguai em divisa internacional entre os dois impérios.",
            "Negociar e assinar tratados em separado com o governo paraguaio derrotado, garantindo as fronteiras brasileiras entre os rios Branco e Apa e impedindo a Argentina de anexar o Chaco paraguaio, preservando o Paraguai como estado tampão.",
            "Exigir a imediata recondução de membros da família de Solano López à presidência da República de Assunção.",
            "Transferir a administração das alfândegas paraguaias para o controle conjunto da marinha de guerra dos Estados Unidos."
        ],
        "C",
        "- **Etapa 1:** O Tratado da Tríplice Aliança proibia a assinatura de acordos de paz em separado com o Paraguai.\n- **Etapa 2:** Contudo, diante das pretensões argentinas de anexar todo o Chaco e encurralar o Paraguai, o diplomata brasileiro Barão de Cotegipe quebrou a aliança e assinou os tratados de 1872 diretamente com Assunção, protegendo a sobrevivência territorial paraguaia para que continuasse servindo de barreira contra a Argentina.\n- **Etapa 3:** A alternativa C expressa com exatidão a astúcia diplomática de Cotegipe e o jogo de equilíbrio de poder no Prata."
    ),
    # Q49 (D)
    (
        "Considere a afirmação do historiador Mário Maestri acerca da composição social das tropas paraguaias durante a Guerra da Tríplice Aliança:\n\n'O soldado camponês paraguaio não lutou até a morte unicamente por terror cego ao Marechal Solano López. Ele defendeu com ferocidade o solo de sua pátria porque aquele Estado nacional e aquelas terras comunais, sob a autarquia de Francia e dos López, haviam assegurado à sua família a posse da roça, a subsistência e a dignidade cultural guarani perante as oligarquias mercantis de Buenos Aires e os senhores de escravizados do Brasil.'\n(MAESTRI, Mário. A Guerra contra o Paraguai. Adaptado).\n\nA partir da tese do autor, avalie as motivações da resistência das massas populares paraguaias:",
        [
            "Demonstra que as tropas de infantaria paraguaias eram formadas exclusivamente por nobres espanhóis que desconheciam o idioma guarani.",
            "Indica que os soldados camponeses foram forçados a lutar unicamente por promessas financeiras em ouro feitas por bancos de Londres.",
            "Comprova que a população paraguaia era adepta fervorosa do liberalismo econômico clássico defendido por Adam Smith.",
            "Revela que a resistência heroica e desesperada do povo guarani fundava-se no sentimento profundo de defesa de uma comunidade nacional que lhes havia garantido terra, alimentação e soberania cultural perante impérios vizinhos ameaçadores.",
            "Afirma que o campesinato paraguaio desejava a vitória imediata das forças aliadas para poder emigrar para as cidades portuárias do Brasil."
        ],
        "D",
        "- **Etapa 1:** A citação de Maestri supera a visão preconceituosa que retratava o soldado guarani como autômato embrutecido movido apenas pelo medo do chicote de López.\n- **Etapa 2:** O campesinato paraguaio desfrutara de décadas de estabilidade agrária sem latifúndios predatórios privados sob o regime das 'Estâncias da Pátria', enxergando na invasão da Tríplice Aliança a ameaça real de escravização, expropriação de terras e destruição cultural.\n- **Etapa 3:** A alternativa D condensa magistralmente essa dimensão de defesa da soberania material e identitária; as demais opções contêm anacronismos ou distorções conceituais."
    ),
    # Q50 (E)
    (
        "A repercussão da Guerra da Tríplice Aliança no endividamento público brasileiro manifestou-se na multiplicação da dependência financeira perante o sistema bancário britânico. Esse processo operou por meio:",
        [
            "Da concessão de empréstimos sem cobrança de juros concedidos pela rainha Vitória para a compra de sementes de café.",
            "Da extinção voluntária de todos os bancos privados de Londres para financiar a industrialização do interior da Bahia.",
            "Do perdão integral de todas as dívidas financeiras do tesouro imperial aprovado pelo parlamento de Westminster.",
            "Da troca direta de mercadorias brasileiras por canhões de bronze sem qualquer emissão de títulos de crédito no exterior.",
            "Da emissão maciça de apólices da dívida pública interna, forte desvalorização cambial e contratação de sucessivos empréstimos externos a juros escorchantes junto aos banqueiros Rothschild de Londres para custear o esforço de guerra."
        ],
        "E",
        "- **Etapa 1:** Para financiar encouraçados, munições, carretas de intendência e víveres durante seis anos ininterruptos, o Tesouro brasileiro esgotou suas reservas metálicas.\n- **Etapa 2:** O governo recorreu a emissões inflacionárias de papel-moeda e a volumosos empréstimos em libras esterlinas contraídos junto à casa N. M. Rothschild & Sons em Londres, hipotecando as receitas alfandegárias das décadas seguintes.\n- **Etapa 3:** A alternativa E expressa com rigor os mecanismos fiscais e o endividamento estrutural decorrente da guerra; as demais alternativas fantasiam perdões de dívida ou generosidades inexistentes."
    ),
    # Q51 (A)
    (
        "A passagem das correntes de Humaitá em 19 de fevereiro de 1868, realizada pelos encouraçados Barroso, Bahia e Tamandaré sob o comando do Capitão-de-Mar-e-Guerra Delfim Carlos de Carvalho (Barão de Passagem), provocou qual impacto estratégico imediato no conflito?",
        [
            "Provocou o isolamento definitivo da cidadela fortificada de Humaitá e abriu a calha navegável do Rio Paraguai para que a esquadra imperial brasileira pudesse alcançar e bombardear a capital Assunção.",
            "Resultou no naufrágio total de todos os navios a vapor pertencentes à armada do Império do Brasil.",
            "Levou à rendição incondicional de todas as tropas do general Osório perante os destacamentos paraguaios no Chaco.",
            "Determinou o imediato fechamento da foz do Rio da Prata para a navegação de embarcações mercantes britânicas.",
            "Permitiu que o presidente paraguaio Solano López transferisse seu quartel-general para a ilha de Santa Catarina."
        ],
        "A",
        "- **Etapa 1:** A fortaleza de Humaitá bloqueava a passagem naval havia quase dois anos com suas baterias de terra e correntes suspensas no rio.\n- **Etapa 2:** Ao desafiar o fogo cerrado das casamatas paraguaias e transpor as correntes, os encouraçados blindados romperam o cerco, chegaram a Assunção e tornaram Humaitá militarmente insustentável pela retaguarda, forçando sua evacuação.\n- **Etapa 3:** A alternativa A expressa com exatidão a virada estratégica proporcionada pela passagem de Humaitá; as opções B, C, D e E contêm cenários inverídicos."
    ),
    # Q52 (B)
    (
        "A resistência civil e camponesa paraguaia durante a Campanha da Cordilheira (1869-1870) envolveu a participação das chamadas 'Destinadas' e 'Residentas'. Na história social do conflito, esses termos designavam:",
        [
            "Comissões de diplomáticas paraguaias que viajavam pelas capitais da Europa buscando apoio financeiro.",
            "As mulheres paraguaias que sustentaram a retaguarda agrícola e o transporte de cargas militares da nação (Residentas), ou aquelas perseguidas e deportadas pelo regime de López acusadas de deslealdade política (Destinadas).",
            "Tropas mercenárias de enfermeiras trazidas de hospitais da Áustria para atender os prisioneiros aliados.",
            "Congregações religiosas que fundaram orfanatos nas cidades portuárias do Rio de Janeiro.",
            "Oficiais femininas de cavalaria que combatiam munidas de armaduras blindadas nos pântanos de Tuiuti."
        ],
        "B",
        "- **Etapa 1:** A história social da guerra evidencia o papel monumental desempenhado pelas mulheres paraguaias na sobrevivência coletiva durante a catástrofe bélica.\n- **Etapa 2:** As 'Residentas' eram as mulheres que doavam joias, cultivavam as lavouras comunais e transportavam munições a pé acompanhando o exército em marcha; as 'Destinadas' eram mulheres de famílias da elite suspeitas de traição por Solano López, arrastadas sob privações extremas pelo interior.\n- **Etapa 3:** A alternativa B distingue com precisão essas duas categorias históricas; as outras opções trazem suposições fantasiosas."
    ),
    # Q53 (C)
    (
        "A análise comparativa entre os modelos militares da Guarda Nacional e do Exército Imperial durante a Guerra do Paraguai evidencia uma transformação estrutural na correlação de forças do Estado brasileiro. Essa mutação consistiu em:",
        [
            "Extinguir todas as forças de infantaria profissional para subordinar a segurança nacional exclusivamente a coronéis fazendeiros locais.",
            "Transferir a administração das fortalezas costeiras para conselhos municipais operários formados por ex-escravizados.",
            "O declínio do poder e do prestígio da Guarda Nacional (milícia cidadã descentralizada e atrelada aos potentados rurais) em benefício da ascensão de um Exército regular profissionalizado, centralizado e nacionalizado.",
            "A fusão da Guarda Nacional com as frotas de guerra da marinha real da Grã-Bretanha.",
            "O fechamento de todos os arsenais de armas do império para impedir o surgimento de oficiais militares profissionais."
        ],
        "C",
        "- **Etapa 1:** Antes de 1864, o Império dependia da Guarda Nacional dos grandes proprietários de terras para manter a ordem interna e controlar revoltas provinciais, mantendo o Exército desestruturado.\n- **Etapa 2:** As exigências técnicas e o gigantismo da guerra platina exigiram a centralização de comando, intendência moderna e profissionalismo de carreira, esvaziando a relevância da Guarda Nacional e alçando o Exército à condição de ator corporativo supremo.\n- **Etapa 3:** A alternativa C reflete a análise sociopolítica consagrada da virada militar; as outras alternativas formulam desfechos contrários à evolução institucional."
    ),
    # Q54 (D)
    (
        "A epidemia de cólera morbo que assolou os acampamentos militares da Bacia do Prata entre 1867 e 1868 ilustra os limites da medicina de campanha da época. O impacto sanitário dessa peste manifestou-se no fato de que:",
        [
            "Atingiu exclusivamente os generais comandantes sem causar nenhuma baixa entre os soldados de linha.",
            "Foi erradicada em menos de 24 horas graças ao uso pioneiro de antibióticos sintéticos industriais.",
            "Foi transmitida por armas biológicas lançadas por balões aerostáticos da marinha francesa.",
            "Dizimou mais soldados e civis de ambos os lados do que o próprio fogo direto dos canhões e fuzis nas trincheiras, desestruturando operações militares e vitimando milhares de homens em ambos os exércitos.",
            "Provocou o fechamento imediato de todas as rotas marítimas comerciais do Oceano Pacífico."
        ],
        "D",
        "- **Etapa 1:** A cólera (transmitida por água e alimentos contaminados em acampamentos superlotados e sem saneamento nos pântanos) irrompeu com fúria nos acampamentos aliados e paraguaios.\n- **Etapa 2:** A mortalidade pela peste superou as mortes em combate direto: milhares de soldados brasileiros, argentinos e paraguaios faleceram desidratados nos hospitais de sangue em Corrientes e no Chaco.\n- **Etapa 3:** A alternativa D condensa a realidade aterradora do impacto sanitário das epidemias no conflito; as demais contêm medicamentos anacrônicos ou teorias conspiratórias falsas."
    ),
    # Q55 (E)
    (
        "A participação de combatentes voluntários gaúchos liderados pelo General Manuel Luís Osório na Guerra da Tríplice Aliança conferiu particularidades regionais às tropas imperiais brasileiras. Essa participação expressou-se:",
        [
            "Na recusa categórica da cavalaria sulista em cruzar o Rio Paraná para combater fora das fronteiras da província de São Pedro do Rio Grande do Sul.",
            "No apoio prestado pelos estancieiros gaúchos às tropas de Solano López em troca de rebanhos de gado chimarrão.",
            "Na entrega voluntária do porto de Rio Grande para o controle militar de frotas da marinha mercante russa.",
            "Na exigência de que todos os soldados do sul fossem remunerados exclusivamente com moedas de prata boliviana.",
            "No emprego decisivo de corpos de cavalaria ligeira adaptados ao relevo dos Pampas, na experiência de combates de fronteira e na forte liderança popular carismática exercida pelo general Osório sobre a tropa."
        ],
        "E",
        "- **Etapa 1:** Os combatentes do Rio Grande do Sul traziam longa tradição de guerras platinas e conflitos de fronteira, dominando o manejo de cavalos e lanças.\n- **Etapa 2:** O General Osório (Marquês do Herval) encarnou essa liderança militar carismática nos combates de vanguarda (como no Passo da Pátria e Tuiuti), tornando-se ícone heroico da cavalaria nacional.\n- **Etapa 3:** A alternativa E sintetiza com precisão a contribuição tática e a representação regional dos gaúchos no exército imperial; as outras opções sustentam alianças traidoras ou recusas irreais."
    ),
    # Q56 (A)
    (
        "A atitude do imperador D. Pedro II diante das tentativas de mediação diplomática de paz formuladas por potências neutras (como os Estados Unidos e a Grã-Bretanha) durante a guerra caracterizou-se pela intransigência pessoal em exigir:",
        [
            "A deposição compulsória e a rendição incondicional de Francisco Solano López como pré-condição inegociável para qualquer cessar-fogo ou término das hostilidades bélicas.",
            "A devolução voluntária de todo o território da província de Pernambuco à coroa monárquica da Holanda.",
            "A doação perpétua das jazidas de ouro de Cuiabá para o parlamento da cidade de Washington.",
            "A coroação de seu genro, o Conde d'Eu, como imperador hereditário de toda a Bacia Platina.",
            "A conversão de todos os sacerdotes católicos do Paraguai ao protestantismo anglicano de Londres."
        ],
        "A",
        "- **Etapa 1:** Diversas iniciativas diplomáticas de paz (como a conferência de Yataity Corá em 1866 e mediações oferecidas pelos embaixadores norte-americanos) propuseram acordos de cessar-fogo.\n- **Etapa 2:** D. Pedro II recusou terminantemente qualquer acordo que mantivesse Solano López na presidência, assumindo uma postura de cruzada pessoal intransigente que arrastou o conflito até a morte final do líder paraguaio em Cerro Corá.\n- **Etapa 3:** A alternativa A expressa a determinação inabalável do monarca brasileiro na deposição incondicional de López; as opções B, C, D e E contêm cenários fictícios."
    ),
    # Q57 (B)
    (
        "A memória histórica da Guerra da Tríplice Aliança no Paraguai contemporâneo sofreu uma radical transmutação ideológica ao longo do século XX. Essa reelaboração caracterizou-se pela:",
        [
            "Condenação unânime e perpétua de Solano López como o único responsável pela destruição da pátria guarani em todos os manuais escolares.",
            "Transformação de Solano López em herói nacional supremo e mártir da resistência anti-imperialista, consagrado no Panteão Nacional dos Heróis durante o regime nacionalista do general Higinio Morínigo e na ditadura de Stroessner.",
            "Decisão do parlamento de Assunção de celebrar a data da Batalha de Cerro Corá como feriado de homenagem aos generais do Exército brasileiro.",
            "Eliminação de qualquer menção ao conflito nos currículos escolares para promover a integração econômica do Mercosul.",
            "Devolução voluntária de todas as terras públicas paraguaias aos descendentes dos soldados veteranos da Tríplice Aliança."
        ],
        "B",
        "- **Etapa 1:** Nos anos imediatamente posteriores a 1870, governos liberais pró-aliados em Assunção declararam Solano López um tirano fora-da-lei e traidor da pátria.\n- **Etapa 2:** A partir das décadas de 1930 e 40 (especialmente após a Guerra do Chaco), o nacionalismo paraguaio operou a reabilitação triunfal de López, convertendo-o no maior símbolo cívico de heroísmo e soberania nacional perante a espoliação estrangeira.\n- **Etapa 3:** A alternativa B descreve fielmente a virada memorial e historiográfica do lopismo heroico no Paraguai contemporâneo."
    ),
    # Q58 (C)
    (
        "A análise dos custos humanos da Guerra do Paraguai para as forças imperiais brasileiras indica que as baixas militares superaram cinquenta mil mortos. Dentre os fatores responsáveis por esse índice catastrófico, destaca-se:",
        [
            "O uso sistemático de armas nucleares táticas de curto alcance disparadas por canhoneiras de Assunção.",
            "A deserção voluntária da totalidade dos oficiais de infantaria que emigraram para as províncias da Bolívia.",
            "As condições desumanas de transporte fluvial, a precariedade absoluta dos hospitais de sangue no início da campanha e a violência das epidemias de cólera, tifo e disenteria nos pântanos.",
            "O bombardeio aéreo com aviões blindados franceses operados por esquadrões de mercenários da Prússia.",
            "A falta de uniformes e botas de couro que obrigou todos os generais imperiais a lutarem descalços na neve."
        ],
        "C",
        "- **Etapa 1:** A esmagadora maioria das mortes de soldados brasileiros não ocorreu por ferimentos de baioneta ou tiros nos combates campais.\n- **Etapa 2:** As viagens extenuantes de milhares de quilômetros em porões de vapores superlotados, a água contaminada das lagoas pantanosas e a deficiência crônica de leitos hospitalares e medicamentos transformaram a cólera e o tifo nos maiores carrascos das forças imperiais.\n- **Etapa 3:** A alternativa C resume realisticamente as causas sanitárias e logísticas da mortandade militar; as outras alternativas inventam armas modernas ou cenários risíveis."
    ),
    # Q59 (D)
    (
        "O impacto da Guerra da Tríplice Aliança sobre a geopolítica do Prata consagrou o princípio da 'Livre Navegação dos Rios Internacionais'. Na ordem jurídica contemporânea da América do Sul, esse legado histórico expressa-se na:",
        [
            "Extinção completa de todas as marinhas mercantes fluviais em benefício do transporte ferroviário transpolar.",
            "Proibição perpétua de navegação em qualquer trecho do Rio Paraguai imposta por tratados da União Europeia.",
            "Cobrança de taxas aduaneiras em moedas de prata de Potosí sobre todas as embarcações que cruzem o estuário de Montevidéu.",
            "Consolidação de tratados multilaterais modernos que garantem a navegação desimpedida da Hidrovia Paraguai-Paraná como artéria vital de integração logística e comercial para os países do Mercosul.",
            "Transformação do Rio da Prata em um canal militar fechado administrado exclusivamente pelo Conselho de Segurança da ONU."
        ],
        "D",
        "- **Etapa 1:** A livre navegação dos rios da bacia platina deixou de ser uma disputa armada entre impérios e tornou-se norma jurídica consolidada no Direito Internacional americano.\n- **Etapa 2:** A Hidrovia Paraguai-Paraná funciona hoje como corredor logístico estratégico para o escoamento de grãos (soja, milho) e minérios do Mato Grosso, Bolívia e Paraguai em direção aos portos atlânticos da Argentina e Uruguai.\n- **Etapa 3:** A alternativa D condensa a continuidade histórica e a relevância contemporânea da hidrovia para o Mercosul; as outras alternativas trazem proibições ou cobranças infundadas."
    ),
    # Q60 (E)
    (
        "Em perspectiva retrospectiva crítica, a Guerra da Tríplice Aliança (1864-1870) expõe uma das maiores tragédias estruturais da história sul-americana porque:",
        [
            "Foi um confronto desprovido de qualquer baixa humana ou dano material para as quatro nações participantes.",
            "Assegurou a independência pacífica e voluntária de todas as etnias indígenas das florestas equatoriais do Chaco.",
            "Eliminou todas as formas de desigualdade de renda e conflitos agrários nas províncias da Argentina e do Brasil.",
            "Resultou na criação de um parlamento continental conjunto presidido rotativamente por líderes dos povos autóctones.",
            "Mobilizou recursos monumentais e sacrificou centenas de milhares de vidas em uma guerra destrutiva de extermínio regional que aniquilou a população do Paraguai e aprofundou a dependência financeira de todo o Cone Sul perante os bancos da Grã-Bretanha, sem solucionar as desigualdades sociais e fundiárias históricas dos países envolvidos."
        ],
        "E",
        "- **Etapa 1:** A guerra custou a vida de centenas de milhares de seres humanos e arrasou material e demograficamente o Paraguai.\n- **Etapa 2:** Ao mesmo tempo em que garantiu fronteiras e integridade territorial, endividou gravemente o Brasil e a Argentina junto a banqueiros britânicos e preservou intactas as velhas estruturas latifundiárias de dominação oligárquica.\n- **Etapa 3:** A alternativa E sintetiza com precisão e densidade crítica o balanço trágico e o legado histórico desse conflito; as demais opções contêm visões ingênuas ou contrárias aos fatos documentados."
    )
]

def generate_full_markdown():
    lines = []
    lines.append("---")
    lines.append('série: "Ensino Médio"')
    lines.append('disciplina: "História"')
    lines.append('objeto_de_conhecimento: "As Disputas Territoriais e de Hegemonia no Cone Sul: A Bacia Platina como Única Via de Acesso Fluvial ao Mato Grosso e Centro-Oeste Brasileiro; As Intervenções Militares do Império do Brasil no Uruguai e na Argentina; O Projeto Nacionalista e Autônomo de Solano López no Paraguai; O Estopim da Guerra (1864-1870) e a Formação da Tríplice Aliança (Brasil, Argentina e Uruguai financiada por banqueiros britânicos); Os Principais Confrontos Bélicos; O Massacre da População Paraguaia e o Recrutamento de Escravizados no Brasil (\'Voluntários da Pátria\'); Consequências Geopolíticas e Institucionais."')
    lines.append('ebook_fonte: "em-his-c30-geopolitica-bacia-prata-guerra-paraguai.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS204, EM13CHS206, EM13CHS401"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: Geopolítica da Bacia do Prata e a Guerra da Tríplice Aliança (Guerra do Paraguai)")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS204", "EM13CHS206", "EM13CHS401"]
    slug_objeto = "geopolitica-bacia-prata-guerra-paraguai"
    
    # Nível Básico
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(inter_list, 21):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(diff_list, 41):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução Detalhada:**")
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BETHELL, Leslie. *A Guerra do Paraguai: História e Historiografia*. São Paulo: Companhia das Letras, 1995.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- CHIAVENATO, Julio José. *Genocídio Americano: A Guerra do Paraguai*. São Paulo: Brasiliense, 1979.")
    lines.append("- DORATIOTO, Francisco. *Maldita Guerra: Nova História da Guerra do Paraguai*. São Paulo: Companhia das Letras, 2002.")
    lines.append("- MAESTRI, Mário. *A Guerra contra o Paraguai: História e Historiografia*. São Paulo: Alameda, 2016.")
    lines.append("- POMER, León. *A Guerra do Paraguai: A Grande Tragédia Rioplatense*. São Paulo: Global, 1980.")
    lines.append("- SILVA, Eduardo. *Príncipes Negros e Homens Livres: A Invenção do Trabalhador Livre no Brasil*. Rio de Janeiro: Paz e Terra, 1988.")
    lines.append("- VIOTTI DA COSTA, Emília. *Da Monarquia à República: Momentos Decisivos*. São Paulo: Editora Unesp, 1999.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c30.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    # Pre-validation check for banned pedantic words and closed-world entities
    banned_words = [
        "prerrogativa", "intrínseco", "prescindir", "subjacente", "efêmero", 
        "supracitado", "destarte", "precípuo", "consubstancia", "depreende-se", 
        "assertiva", "mormente", "no tocante a", "dirimir", "ensejar", 
        "auferir", "hegemônic", "mitigar", "fomentar", "epistemológic", 
        "ontológico", "hermenêutic", "dicotomi", "anátema"
    ]
    for w in banned_words:
        matches = re.findall(rf"\b{w}\w*", content, re.IGNORECASE)
        if matches:
            print(f"ALERTA: Palavra pedante detectada: {matches}")
            
    # Check hyphenated capitalized words
    hyphen_caps = re.findall(r"\b([A-ZÁÉÍÓÚ][a-z]+-[A-ZÁÉÍÓÚ][a-z]+)\b", content)
    if hyphen_caps:
        print(f"Atenção: Palavras com hífen e maiúsculas encontradas: {set(hyphen_caps)}")
        
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-3-territorio-fronteiras\cap-30-geopolitica-bacia-prata-guerra-paraguai\ebooks\em-his-c30-geopolitica-bacia-prata-guerra-paraguai-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 30 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)
