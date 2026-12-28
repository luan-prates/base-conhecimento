---
tipo: aula
curso: "Analista de Dados"
disciplina: "Python para dados: do zero à análise completa"
modulo: "Conhecendo o conjunto de dados"
aula: 1
titulo: "Os dados do Portal da Transparência"
duracao: "05:12"
status: transcrita
conteudo_id: 59239
video_id: "c53ec9fe-9412-45e1-a052-946a41c8cd0c"
temas: []
---

# Os dados do Portal da Transparência

[Analista de Dados](../../00-analista-de-dados.md) › [Python para dados: do zero à análise completa](../da07-python-para-dados-do-zero-a-analise-completa.md) › [Conhecendo o conjunto de dados](da07-m03-conhecendo-o-conjunto-de-dados.md)

← [Como aprender a programar](../m02-aprendendo-a-aprender/da07-m02-a06-como-aprender-a-programar.md) · [Como Python ajuda na análise de dados](../m03-conhecendo-o-conjunto-de-dados/da07-m03-a02-como-python-ajuda-na-analise-de-dados.md) →

Material: <https://drive.google.com/file/d/1luIw2jYhDM8JYbgtliRk2HnwMIFDceUr/view?usp=sharing>

## Transcrição

**[00:00]** Então, vamos lá galera, agora sim a gente vai começar a parte de análise de dados aqui desse curso. E o primeiro passo para uma análise de dados é ter dados para analisar, então vamos começar por isso. Como eu mencionei antes, a gente vai analisar os dados do Portal da Transparência do Brasil. E para quem não conhece, é uma plataforma onde qualquer pessoa consegue acessar dados de gestão pública, principalmente acessar dados de como o dinheiro está sendo utilizado. Então, para acessar o portal, basta procurar no Google mesmo, Portal da Transparência, vocês provavelmente vão encontrar com bastante facilidade, mas é esse site aqui. E aqui vocês podem ver que já tem dividido diversos dados diferentes, notas fiscais, pessoas físicas, pessoas jurídicas, emenda parlamentar, licitações e contratos.

**[00:45]** Então, vai ter dados de todos os servidores públicos do Brasil, sejam políticos, ministros, médicos, professores, todos eles os dados vão ficar registrados aqui, para diversas coisas diferentes relacionadas com gastos públicos e gestão pública. Então, vocês imaginem aí qual o tamanho do banco de dados que a gente vai ter que lidar para reunir toda essa informação, e parte do motivo por eu escolher esses dados é justamente para vocês verem que, mesmo quando os dados são grandes, o Python consegue ser uma ferramenta muito boa para a gente trabalhar. Então, de todos esses dados aqui, o que eu escolhi para a gente analisar é o de viagens a serviço. Poderia escolher algum dos outros, mas resolvi trazer esse aqui como exemplo. Então, quando a gente clica aqui na caixinha, vejam que aparecem dois links, vou até dar um pouquinho de zoom para vocês enxergar melhor, aparece aqui painel e consulta.

**[01:31]** Eu vou clicar aqui no painel e vejam que já tem um pequeno painelzinho, tirar um pouco o zoom aqui, que já mostra um pouco das informações que estão contidas nesses dados. Eu estou aqui, por exemplo, olhando para o ano de 2024 e eu consigo ver que 85% dos gastos de viagens dos servidores públicos neste ano foi em viagens nacionais e aqui em verdinho são viagens internacionais. E já aparece até o valor aqui assim, R$948.000 com viagens nacionais, R$166.000 com viagens internacionais. E aí, se eu for descendo aqui embaixo, tem diversos botões, diversas análises aqui separadas por ministério, aqui vai ter distribuição por estados do Brasil, enfim, já tem um painel com algumas informações, mas é claro que para ser mais legal a gente vai querer fazer esse tipo de análise aqui com o Python.

**[02:20]** E de certa forma, aqui já entra parte da vantagem de a gente utilizar Python, porque aqui eu tenho algumas análises e algumas ferramentas que o portal me disponibiliza, mas se eu quiser fazer algum tipo de análise diferente, algum tipo de cruzamento de dados que não é disponível aqui pelo portal, eu vou ter que usar uma ferramenta como o Python para baixar os dados, acessar e fazer exatamente o tipo de análise que eu quero fazer. Então, com o Python vocês conseguem muito mais longe nesse sentido. Então, vejam que aqui embaixo também aparecem algumas tabelas consolidadas, que é outra coisa que a gente vai fazer com o Python. Então, parece que assim, por exemplo, pessoas com maiores gastos de viagem a serviço nesse ano, tem aqui os valores. Gastos com passagens aéreas para os trajetos mais viajados, esse tipo de coisa também está aqui. Esse tipo de consolidação a gente vai conseguir fazer dentro de Python também.

**[03:06]** Então, eu vou voltar aqui para a página anterior e aqui eu vou clicar de novo em viagens a serviços e vou agora para a parte de consulta. Aqui na parte de consulta já aparece uma tabela com todos os dados, então cada uma das linhas aqui seria uma viagem. Eu consigo checar aqui qual o órgão, qual foi o tipo de viagem, se é nacional ou internacional, nome do servidor está aqui também, quando começou e quando terminou a viagem, quais foram os destinos, qual foi o valor total... Essa tabela aqui vai ser a principal tabela que a gente vai analisar depois dentro em Python. E só para mencionar para vocês, essa é uma tabela bastante grande. Aqui na página da web está aparecendo só 15 entradas, mas a tabela que a gente vai trabalhar tem mais de 800 mil entradas. Então, a gente realmente vai precisar de alguma ferramenta como o Python para conseguir lidar com tantos dados assim.

**[03:52]** Mas voltando aqui para cima da tabela, vocês vão ver que tem um botão de baixar. Se eu clicar aqui, vai abrir um aviso dizendo que o download da tabela de dados é limitado, aqui é um certo número de registros. Então, ou eu tenho que mudar a consulta ou fazer o download completo nesse link aqui, sobre o portal, dados do portal, dados abertos. Então, eu vou clicar aqui e aqui eu tenho acesso aos dados brutos de cada uma das sessões e o que eu vou me interessar aqui vai ser o último aqui de baixo, viagens a serviço. Vou clicar aqui, vai aparecer aqui a opção, clicar nesse outro link e aqui então eu consigo selecionar o ano dos dados que eu vou querer baixar. Então, aqui eu vou mudar para o ano de 2023, clicar para baixar e aí o download já vai começar a acontecer. E aqui eu peguei os dados de 2023 porque eu quero analisar de um ano completo. Eu estou gravando aqui esse curso em 2024, então tem ainda meses que faltam até o final do ano, mas para ter uma tabela maior eu peguei do ano passado.

**[04:44]** Mas vocês poderiam analisar de outros anos também se tiver interesse, porque a análise vai ser basicamente a mesma e vocês vão ver depois em Python como é fácil da gente mudar uma análise de um ano para o outro só mexendo um pequeno parâmetro e correndo a mesma análise que a gente vai fazer. Então, esses são os dados que a gente vai trabalhar, beleza gente? Na próxima aula eu vou abrir os dados que a gente acabou de baixar aqui e mostrar para vocês como é a cara desses dados para a gente entender um pouquinho e entender também em que outros lugares o Python vai conseguir nos ajudar quando a gente for analisar os dados. Até lá!

---

← [Como aprender a programar](../m02-aprendendo-a-aprender/da07-m02-a06-como-aprender-a-programar.md) · [Como Python ajuda na análise de dados](../m03-conhecendo-o-conjunto-de-dados/da07-m03-a02-como-python-ajuda-na-analise-de-dados.md) →
