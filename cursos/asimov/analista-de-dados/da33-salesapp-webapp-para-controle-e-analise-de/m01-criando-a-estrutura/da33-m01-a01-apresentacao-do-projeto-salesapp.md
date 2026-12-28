---
tipo: aula
curso: "Analista de Dados"
disciplina: "SalesApp – WebApp para controle e análise de vendas (projeto)"
modulo: "Criando a estrutura"
aula: 1
titulo: "Apresentação do projeto – SalesApp"
duracao: "03:31"
status: transcrita
conteudo_id: 1175
video_id: "575fc46e-0067-4e46-8bb0-d8184b5626a5"
temas: []
---

# Apresentação do projeto – SalesApp

[Analista de Dados](../../00-analista-de-dados.md) › [SalesApp – WebApp para controle e análise de vendas (projeto)](../da33-salesapp-webapp-para-controle-e-analise-de.md) › [Criando a estrutura](da33-m01-criando-a-estrutura.md)

[Criando a home e páginas em branco](../m01-criando-a-estrutura/da33-m01-a02-criando-a-home-e-paginas-em-branco.md) →

Material: <https://drive.google.com/file/d/1LtHcj2RX-2zufvqalXU7GJ1fRzN_iUqA/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos, bem-vindos ao nosso projeto. Nesse projeto a gente vai desenvolver então o Sales App. Ele é um web app, tanto para análise de vendas executadas por uma loja, quanto para manipulação dessas vendas. Ou seja, adição de novas vendas, remoção de vendas antigas que não serão mais utilizadas. Vou mostrar para vocês então o que é o nosso web app e depois a gente vai conversar mais um pouquinho. Esse é o web app final que a gente vai ter como resultante. Então, primeiro ele tem uma página de boas-vindas aqui, explica o que é o web app e tal. Depois a gente tem uma página de visão geral, onde a gente pode modificar as datas. E ela vai ser interativa, então ela já atualiza conforme a gente vai modificando as datas.

**[00:49]** E vai mostrando um pouco de uma análise geral das vendas executadas pela nossa loja. Dizendo quais são as nossas principais filiais, nosso principal vendedor. Também aqui vai ter uma análise de percentual de vendas feitas, por exemplo, pela filial. Mas pode ser trocada para vendas por vendedor, por produto, etc. Também vai permitir uma visualização dinâmica para a gente entender quais as proporções de vendas estão ocorrendo dado algumas variáveis. Por exemplo, por filial, por produto, como é que são sendo nossas vendas. Aqui a gente pode trocar filial para, por exemplo, cliente, o sexo do cliente. Se é feminino ou masculino, então a gente consegue ver cada filial. Se está vendo mais para os homens, mais para as mulheres, etc. E a gente consegue fazer algumas análises rápidas do que está acontecendo na nossa loja.

**[01:37]** Aqui a gente consegue visualizar a nossa tabela total de vendas. Todas as vendas que foram realizadas. A gente pode filtrar algumas colunas, caso a gente queira ver só algumas colunas das nossas vendas. A gente pode filtrar algumas linhas. Digamos que eu quero só ver as vendas executadas pela filial de Porto Alegre, eu filtro. Posso ver as outras tabelas que foram utilizadas para construir o webapp como um todo. A vendas é uma, a outra é produtos, e a outra é a tabela de filiais. Por último, eu posso fazer adições a essa tabela. Digamos que eu queira reportar uma nova compra feita pelo Rodrigo Caetano. Sei lá quem é Rodrigo Caetano. Masculino. Comprou no crédito. Adicionar venda. Essa venda é adicionada.

**[02:24]** Está aqui. Rodrigo Caetano adicionou a venda. E eu posso também, obviamente, remover essas vendas caso eu tenha digitado algo de errado. Removida a venda. Perfeito, gente. É isto que nós vamos construir. Nós vamos utilizar três ferramentas principais. Pandas, para manipular esses dados em tabela. Streamlit, que é a biblioteca que nos permite criar webapps de forma rápida, super intuitiva, muito tranquilo de fazer. E, por último, Plotlink para geração daqueles gráficos que a gente viu. Gráfico de pizza, gráfico de linhas. Também uma biblioteca muito poderosa. Caso vocês tenham vindo do nosso curso de Python para usuários de Excel, então vocês já viram basicamente a construção de tudo. Aqui a gente vai só rearranjar um pouco dos elementos que a gente já construiu durante o curso.

**[03:09]** Caso vocês não tenham visto o curso ainda, então recomendo lá. É um curso que eu fiz para também explicar todos os elementos deste webapp. E também dar uma amostra de que tudo que você faz em Excel você pode fazer muito tranquilamente, muito facilmente com Python. Esse é o objetivo do nosso curso. Então vamos lá, vamos para o nosso projeto. Espero que vocês gostem.

---

[Criando a home e páginas em branco](../m01-criando-a-estrutura/da33-m01-a02-criando-a-home-e-paginas-em-branco.md) →
