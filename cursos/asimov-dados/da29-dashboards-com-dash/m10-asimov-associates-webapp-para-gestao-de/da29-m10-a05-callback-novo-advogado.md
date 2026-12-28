---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Asimov Associates – WebApp para gestão de escritório de advocacia"
aula: 5
titulo: "Callback novo Advogado"
duracao: "07:06"
status: transcrita
conteudo_id: 1645
video_id: "7753b25b-8a57-4d92-92bf-a38ed75b540d"
temas: []
---

# Callback novo Advogado

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Asimov Associates – WebApp para gestão de escritório de advocacia](da29-m10-asimov-associates-webapp-para-gestao-de.md)

← [Iniciando os Modais](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a04-iniciando-os-modais.md) · [SQL, finalmente!](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a06-sql-finalmente.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Sejam bem-vindos a mais uma aula. Nesta aula, eu vou estar explicando para vocês... Na verdade, vai ser mais um complemento da aula passada, mas eu vou montar o callback para a adição de novos advogados. Eu até poderia falar que eu planejei fazer essa aula separada dos modais, mas na verdade eu esqueci de fazer essa parte do callback na aula dos modais, então só estou complementando aqui, beleza? Vindo para a tela, a gente vai ver aqui o modal do novo advogado. Eu vou, primeiro, copiar e colar sobre os outputs, os inputs e os states, para a gente dar uma olhadinha aqui, dar uma analisada melhor, aproveitar que a gente tem uma aula inteira para isso. Então, aqui a gente instanciou o app.callback, tá? Nosso output, a gente vai ter três outputs, tá? Primeiro vai ser o DCC Store de advogados, beleza?

**[00:48]** Segundo vai ser o texto da DVR2, tá? Então, eu já vou até tirar esse nosso texto que eu botei aqui de test, deixar só o ID. E o terceiro vai ser o estilo dessa DVR, porque se não for um erro, se a gente conseguir concluir esse callback, se a gente conseguir realmente adicionar esse advogado, eu quero que esse texto esteja em verde. Se não, eu gostaria que esse texto estivesse em vermelho para simbolizar um erro de fato. O input vai ser o botão de save, o único input que a gente vai ter. E os nossos states vão ser, primeiro, o próprio Store ADV, ou seja, o próprio DCC Store. A gente vai sugar essa tabela e atualizar ela. E os outros states vão ser os campos que a gente preencheu, o nome, o AB e o CPF, tá? Então, aqui embaixo eu vou fazer o novo ADV, o nome qualquer, né?

**[01:35]** Primeiro vai ser o N, que vai ser o input de cliques, N cliques. O data set, que a gente vai ter que converter para um data frame. O nome, o AB e o CPF, tá? Eu vou iniciar aqui fazendo uma prática, não sei se é uma boa prática, mas é uma prática minha, que me ajuda bastante, que eu vou zerar essas variáveis aqui de erro de estilo, porque caso eu tenha algum caso que eu retorno elas vazias, eu só retorno descrevendo o erro ou o style que não... Elas nunca vão ser perdidas, digamos assim. Vamos fazer, então, aqui o nosso primeiro caso. Se N, ou seja, se o botão de salvar for clicado, a gente cai numa nova condicional. Se algum dos dados entre nome, AB ou CPF for none, ou seja, ele não estiver preenchido, a gente vai retornar o próprio data set sem nem tratar ele, a gente vai retornar para o DCC Store, porque não importa, ele já está em formato de dicionário, e a gente vai retornar a seguinte frase, todos os dados são obrigatórios para registro.

**[02:26]** A gente vai retornar o style da forma que a gente quiser. Nesse caso, a gente vai retornar um margin bottom de 15 pixels, uma cor vermelha e um text shadow aqui, que eu nem sei se é necessário, mas vamos botar só para ter uma cor para a gente poder adicionar. Se não, ou seja, se os dados forem válidos, se não tiver um none ali no meio, a gente vai transformar esse nosso data set em um DataFrame, vou chamar de DFADV, só para a gente poder trabalhar em cima dele. E a gente vai ter alguns casos excepcionais aqui em que a gente não vai adicionar, ou seja, se no nosso DataFrame que a gente trouxe, digamos, virgem, ele não foi alterado nesse callback ainda, se já existe o número de OAB dentro desse DataFrame, e a gente está querendo adicionar um outro advogado com esse mesmo número de OAB, ou com esse mesmo CPF, ou com esse mesmo nome, esse modal tem que nos retornar um erro, porque a gente não pode adicionar duas pessoas com o mesmo CPF, ou duas pessoas com o mesmo número de OAB, são números únicos, ou duas pessoas, talvez, com o mesmo nome.

**[03:29]** Talvez isso até possa ter, mas a gente vai negar esse tipo de informação para ter alguma separação de dados. Então, eu vou botar essas condicionais aqui, e botar, inclusive, já os seus erros. O número de OAB já existe no sistema, ou o número de CPF já existe no sistema, ou o nome, aí ele dá o próprio nome, já existe no sistema, beleza? Mesma coisa, a gente está retornando um texto em vermelho, com sombreamento e uma margem de 15 pixels na parte de baixo. Eu vou ler aqui para vocês o condicional, só para a gente dar uma passadinha por cima, que é uma questão mais de pandas aqui, tá? Se OAB, que está sendo ingerido aqui pelos parâmetros, estiver nos valores da coluna OAB do DFADV, ou seja, se dentro da coluna, que se chama OAB, do nosso DataFrame que a gente acabou de criar, tiver o valor que foi inserido como OAB, ele já cai nessa condicional e dá o return de erro.

**[04:20]** Mesma coisa para CPF e mesma coisa para NULL, ou seja, ele checa todos os valores da coluna nesse DataFrame. Ele transforma essa coluna em praticamente uma lista, com ponto values, beleza? Se não, se a gente passar de todas essas condicionais, a gente vai pegar o DataFrame, a gente vai dar um ponto lock, a gente vai pegar o formato que esse DataFrame está e a gente quer botar ele lá no fim do DataFrame. A gente vai inserir que a linha vai ter o nome, o OAB e o CPF. Então, a gente está criando aqui uma estrutura para esse nosso DataFrame. E a gente vai retornar o data set igual a DFADV, toDate, ou seja, para adicionário, para a gente poder retornar ele para o nosso DCC Store. Aqui embaixo a gente vai fazer os returns, mensagem de sucesso, cadastro realizado com sucesso, e a única diferença é que aqui eu transformei a cor em verde, beleza? Para demonstrar o nosso sucesso, digamos assim.

**[05:16]** Se ele não passar por nenhum desses, ou seja, se ele não for clicado, ele simplesmente retorna um data set cru, o erro e o style default que a gente definiu aqui em cima. Então, a gente não vai ter nenhum problema caso o callback seja trigado de uma maneira acidental. Então, eu vou salvar aqui, voltando para o nosso projeto, vou clicar aqui em advogados e a gente vai poder salvar. Vamos criar um OAB123457896, CPF qualquer e vou criar, vou me criar. Rodrigo Pires Anzellotti. E quando a gente clicou em salvar, surgiu esse probleminha aqui em cima. Esse probleminha aqui é um indicativo, é até bom que vocês vejam os erros, porque o projeto nunca sai de primeira. Então, é importante que vocês vejam qual o processo de montagem, digamos assim, desse processo, desse projeto.

**[06:04]** Então, o erro foi o seguinte, o erro é o keyerror OAB. Na verdade, é que foi o primeiro que ele encontrou. Se a gente invertesse isso daqui, ele ia dar o primeiro keyerror como CPF ou o primeiro keyerror como advogado. Por quê? Porque esse dfcadv foi gerado a partir de um data frame que veio do data set. Isso pode ser meio confuso, mas esse data set aqui está vazio. Lembra que a gente estabeleceu lá no início que ele está vazio? Então, o data frame é onde as colunas não têm nomes, as colunas não têm valores. Então, o que a gente vai ter que fazer para esse callback funcionar? A gente vai ter que criar essa tabela anteriormente. E é aí que vai entrar a parte do SQL para que esses nossos callbacks possam, de fato, funcionar. Beleza?

**[06:49]** Então, na próxima aula, eu vou dar uma interrompida no layout, uma interrompida na geração de dados para que a gente possa criar, de fato, o nosso SQL, para criar a nossa tabela através do SQL e depois começar a suprir ele. Beleza?

---

← [Iniciando os Modais](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a04-iniciando-os-modais.md) · [SQL, finalmente!](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a06-sql-finalmente.md) →
