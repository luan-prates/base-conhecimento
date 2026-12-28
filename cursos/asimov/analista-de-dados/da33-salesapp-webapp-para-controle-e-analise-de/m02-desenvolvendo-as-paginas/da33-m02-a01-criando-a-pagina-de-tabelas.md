---
tipo: aula
curso: "Analista de Dados"
disciplina: "SalesApp – WebApp para controle e análise de vendas (projeto)"
modulo: "Desenvolvendo as páginas"
aula: 1
titulo: "Criando a página de tabelas"
duracao: "15:39"
status: transcrita
conteudo_id: 1172
video_id: "353804f1-6d50-4d8d-8b9e-1b52607bee37"
temas: []
---

# Criando a página de tabelas

[Analista de Dados](../../00-analista-de-dados.md) › [SalesApp – WebApp para controle e análise de vendas (projeto)](../da33-salesapp-webapp-para-controle-e-analise-de.md) › [Desenvolvendo as páginas](da33-m02-desenvolvendo-as-paginas.md)

← [Importando tabelas em todas as páginas](../m01-criando-a-estrutura/da33-m01-a03-importando-tabelas-em-todas-as-paginas.md) · [Criando a página de adição e remoção de linhas](../m02-desenvolvendo-as-paginas/da33-m02-a02-criando-a-pagina-de-adicao-e-remocao-de-linhas.md) →

Material: <https://drive.google.com/file/d/1LtHcj2RX-2zufvqalXU7GJ1fRzN_iUqA/view?usp=sharing>

## Transcrição

**[00:00]** Então pessoal, bem-vindos a mais uma aula aqui no nosso projeto. E nessa aula a gente vai construir a nossa página de tabelas, onde a gente apresenta todas as tabelas que são utilizadas para construir nosso webapp. Então vamos lá! Eu vou construir a página de tabelas. Essa página vai ficar assim, desta forma. Então ela vai apresentar todas as tabelas que estão por detrás do nosso webapp, que são utilizadas para fazer todas as análises. Então tem a tabela de vendas, de produtos e de filiais. Vocês podem ver que é de filiais e de produtos, a gente só mostra a tabela. E a de vendas a gente tem algumas opções a mais de filtro. A gente pode filtrar as colunas, então caso a gente queira visualizar apenas algumas colunas, a gente vai selecionando essa select box, multi-select, e a gente também pode filtrar algumas linhas. Então digamos que eu quero filtrar apenas, cliente, forma de pagamento, numpyx e o filtro.

**[00:49]** Então aqui só vai ter pagamentos numpyx, beleza? Conforme a nossa última aula, a nossa página de tabelas tem isso, que é o print das tabelas, não é isso que a gente gostaria, então vamos começar a construí-la. Primeira coisa, então, a gente vai colocar esta seleção de tabelas aqui, quer dizer, na sidebar aqui, este select box para poder selecionar as tabelas. Eu já tinha importado meus dados na aula anterior, mostrei como importar, então os dados já estão exportados, já estão dentro da session state, eu já simplesmente pego, claro, lembrando que tem que rodar esta função de leitura de dados. Então vamos colocar primeiro na nossa sidebar. Markdown, seleção de tabelas. Opa, eu coloquei na sidebar, ponto sidebar, show de bola, seleção de tabelas, que a gente tem aqui, acho que ficou até grande, vou colocar, aqui está como h1, aqui é h2, sidebar.

**[01:54]** Tá, melhor. Seleciona a tabela que você deseja ver e vai ter vendas, produtos e filhais. Isto ali é um st.sidebar.selectbox, já vimos anteriormente, caso vocês não sabiam disso, vocês podem ver nosso curso de Streamlit, podem ver nosso curso de Python para usuários de Excel, a gente explica melhor estas funcionalidades. Primeiro a gente passa a label que a gente quer na selectbox, seleciona a tabela que você deseja ver, depois a gente vai passar uma lista com as opções que a gente quer, vendas, produtos e filhais. Isto aqui vai nos retornar, então, tabela selecionada. Então a gente vai armazenar qual tabela o usuário selecionou nessa variável tabela selecionada.

**[02:45]** A gente até pode já mostrar esta tabela selecionada para ver se está tudo certo. Então vamos dar um write aqui na tabela selecionada. Por que eu estou escrevendo tabela selecionada aqui? st... pronto. Vendas, troquei, produtos, troquei, filhais. Certinho. Agora, caso seja produtos e filhais, eu já vou criar porque são os mais simples, porque eu simplesmente mostro as tabelas. Então, if tabela selecionada, igual, igual, produtos, st.dataframe de 10 produtos. If, aqui eu não posso usar tanto if ou elif, tanto faz, porque a tabela selecionada vai apresentar sempre um único valor.

**[03:37]** Se o valor elif for filhais, filhais, eu vou mostrar a tabela filhais. Agora eu vou já tirar essas tabelas daqui. Então vamos ver. Filhais, produtos, acho que já estou tendo o mesmo resultado que eu tinha aqui. Produtos, filhais. Perfeito, gente? E agora vamos fazer a de vendas, que a gente não fez ainda. Então, elif tabela selecionada for vendas. Vendas. E agora vai ser um pouquinho mais complicado. Não muito complicado, só um pouquinho, tá gente? Uma coisa que a gente poderia fazer pra ficar um código mais elegante, a gente pode criar essas funções anteriormente.

**[04:30]** Def, mostra, tabela, produtos. Deixa eu pegar isso aqui. Filhais, e aqui então filhais. Depois def, mostra, tabela, vendas. Vamos começar só mostrando as nossas tabelas de vendas. Então eu criei funções diferentes, e essas funções vão ser chamadas em momentos diferentes. Se a tabela selecionada for igual a produto, eu vou chamar essa função aqui, tabela, produtos. Se ela for filhais, eu vou chamar a função filhais. E se for vendas, eu posso chamar a vendas.

**[05:16]** E depois eu vou continuar construindo aqui. Passar isso aqui pra baixo, fica mais lentinho. Vamos ver. Beleza. Estamos conseguindo ver todas as tabelas da mesma forma. Assim fica legal, construção por função. Tá, primeira coisa aqui, essa aqui é a nossa tabela, o trabalho final, né? Vamos criar todo esse índice aqui assim, tá gente? Então vai ter o filtro da tabela, que vai ter um multiselect, e vai ter esses filtros aqui também. Então primeiro filtrar tabela, e tem um divider aqui. Então vou adicionar um divider, st.sidebar.divider. Depois eu vou dar um st.markdown.

**[06:08]** Filtrar a tabela. Selecione as colunas da tabela, isso aqui já faz parte do nosso multiselect, né? Então aqui é colunas que vão ser selecionadas para visualização. Selecionadas. Igual o nosso multiselect, st.sidebar.multiselect. Essa aqui vai ser a label. Eu copiei lá do nosso original, tá? Quais vão ser as opções do usuário, vai ser todas as colunas que tem no dfVendas. Então obviamente são todas as colunas que tu pode selecionar, né? .columns, assim que a gente pega as colunas dentro de um dataframe, dentro de uma tabela.

**[06:58]** Eu vou colocar como método como list. E agora eu vou adicionar os valores padrão também, default, caso não sejam preenchidos. Então ele vai começar com todas as colunas preenchidas. E agora eu vou filtrar meu dataframe. Então eu quero que caso o usuário retire alguma dessas colunas, vamos mostrar ela. Não tá sendo utilizada ainda. Tá aqui, então agora ele não tá fazendo nada ainda. Mas já tá mostrando todas as colunas que a gente tem dentro do dataframe. Dentro da nossa tabela de vendas. Mas não faz nada ainda, ele não filtra as colunas que a gente quer. Pra gente filtrar, isso aqui vai retornar uma lista.

**[07:43]** A gente quer filtrar, selecionar colunas de um dataframe. Então basta passar essa lista pro dataframe e já está feito. E aqui ó, já filtrou as colunas. Colocar produto de volta. Colocar o cliente nome de volta. Aqui apareceu aqui. Cliente gênero de volta. Apareceu aqui. Então o primeiro passo já está feito. Isso bem fácil. E agora a gente vai fazer esse filtro de linhas. Como é que a gente faz esse filtro de linhas? De novo, a gente vai passar qual coluna a gente quer filtrar. Vocês podem ver que isso aqui tá em colunas diferentes. Tá em colunas diferentes. Tem uma coluna 1 e uma coluna 2. Vamos fazer duas colunas então. Então é col1, col2 igual a st.sidebar.columns.

**[08:38]** Vou colocar duas colunas. Na primeira vai ficar um select box com todas as colunas que a gente tem. Porque ele pode filtrar qualquer uma delas. E na outra vai ficar as opções que a gente tem. Então como é que a gente vai fazer isso? Primeiro, filtro selecionados igual a col1.selectbox. Esses são os valores. Vamos ver quando a gente tiver colocado o label dele. Filtrar a coluna. Então essa vai ser a label.

**[09:29]** E essas aqui são os valores possíveis de filtro. Que obviamente são todas as colunas que a gente tem no DataFrame. Então se a gente quiser filtrar o produto tal, quer dizer, a gente pode filtrar o produto tal porque a gente tem a coluna produtos. Se a gente quiser filtrar o filial tal, é porque a gente tem a coluna filial. Talvez faça sentido a gente retirar algumas colunas, por exemplo, preço. Talvez não faça sentido. Mas a gente pode retirar isso depois. Não tem problema. Pronto, está aqui. Devenda, Filial, Vendedor, Cliente Nome, Forma de Pagamento, etc, etc. Beleza, vamos lá. Agora a gente vai adicionar o valor do filtro, né? Então, no valor do filtro, a gente tem que entrar nessa coluna, digamos a coluna filial, e descobrir quais valores únicos tem dentro dessa coluna.

**[10:22]** E a gente já aprendeu no curso de Python para usuários de Excel fazer isso. Caso vocês não saibam, podem olhar lá ou podem olhar nos nossos outros cursos de DataFrame. De DataFrame de Pandas, desculpa gente. Filtro selecionado, então agora a gente vai pegar os valores únicos. Então, valores únicos, coluna, vai ser igual, vou pegar o def vendas. Já sei qual coluna selecionar, eu selecionei, que é o filtro selecionado, e vou dar um ponto de unique, isso, valores únicos, dá um list.

**[11:08]** Dado que eu tenho esses valores, eu posso criar minha outra select box. Aqui eu vou criar um valor filtro, o valor filtro é exatamente o mesmo nome da label. Valor filtro, e vai ser esses valores únicos que eu vou colocar como possibilidade do usuário filtrar. Isso vai ficar na col 2. Então, como é que a gente está no assunto? WebApp, PowerWall, está aqui. Forma de pagamento, crédito, picos, ponetos, cliente nome, vai aparecer um monte de cliente nome.

**[11:56]** Vendedor, a Sérgio, perfeito, tudo certinho até aqui gente. E agora a gente vai adicionar dois botões, filtrar e limpar. Então quando eu clico em filtrar, quero que esse DataFrame seja filtrado, e quando eu clico em limpar, é para tirar todos os filtros que tem. Então vou adicionar dois botões, na col 1.button, vou adicionar o filtrar. E aqui o limpar. O limpar praticamente eu não preciso fazer nada, já vou explicar pra vocês porque.

**[12:48]** Mas agora, if filtrar, ou seja, esse valor só vai retornar true quando na última interação com o StreamLit o usuário clicou no botão filtrar, então isso garante que ele realmente quer que eu filtre esses valores. Então if filtrar, o que eu vou ter que fazer? Eu vou ter que mostrar, vou mostrar também o meu DataFrame, só que eu vou mostrar o meu DataFrame filtrado. Como é que eu posso fazer isso? Posso dar um .lock, as colunas selecionadas continuam a mesma, só que eu vou dar um .lock no valor filtro selecionado Tem que ser igual a igual a valor filtro, e mostrar as mesmas colunas.

**[13:36]** Else limpar, eu vou mostrar sem filtro nenhum. E else, qualquer outra interação que o usuário tenha com o meu dashboard, ele também simplesmente mostra com as colunas selecionadas. Vamos ver se está funcionando isso aqui, gente. Opa, aqui a gente colocou na coluna errada. Então aqui está na col 2. Beleza. Vendedor Mário Sérgio, vou dar um filtrar, podem ver que agora está com todos os vendedores. Vou filtrar, oh, só o Mário Sérgio.

**[14:22]** Show de bola, parece que funcionou, gente. Vamos ver o produto, quero o tênis Nike, filtrar, só o tênis Nike, se eu der um limpar, limpo, está todas as vendas aqui de volta. Acho que vamos só aumentar o tamanho dessa tabela aqui, para a gente finalizar a aula de hoje. Como é que a gente faz isso? Dá um height maior, height de 800 aqui, por exemplo. Show de bola. Ah, isso aqui não, vamos fazer isso aqui também. Filtro tabela, aqui ele é a tabela sidebar, filtrar tabela, perfeito.

**[15:12]** Aqui vamos ver produto, vamos ver filhais, vendas, quero filtrar pelo vendedor Adriano Soares. Está aqui filtrado por Adriano Soares, show de bola. Então é isso, está criada a nossa primeira página aqui, página de tabelas, espero que tenham gostado, nos vemos na próxima.

---

← [Importando tabelas em todas as páginas](../m01-criando-a-estrutura/da33-m01-a03-importando-tabelas-em-todas-as-paginas.md) · [Criando a página de adição e remoção de linhas](../m02-desenvolvendo-as-paginas/da33-m02-a02-criando-a-pagina-de-adicao-e-remocao-de-linhas.md) →
