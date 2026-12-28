---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Boas práticas e componentes especiais"
aula: 4
titulo: "Criando tabelas com Dash DataTable"
duracao: "02:46"
status: transcrita
conteudo_id: 1755
video_id: "f35d1562-13db-4039-9b9f-97c965346f6a"
temas: []
---

# Criando tabelas com Dash DataTable

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Boas práticas e componentes especiais](da29-m07-boas-praticas-e-componentes-especiais.md)

← [Atualizando projetos em tempo real](../m07-boas-praticas-e-componentes-especiais/da29-m07-a03-atualizando-projetos-em-tempo-real.md) · [Componentes da comunidade](../m07-boas-praticas-e-componentes-especiais/da29-m07-a05-componentes-da-comunidade.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** O próximo componente que eu quero passar rapidamente aqui, mas eu já tive vários alunos que perguntaram bastante sobre isso, é o Dash Data Table. Eu ainda, na data que eu estou gravando esse vídeo aqui, 22 de março, de 22, eu ainda não implementei algum projeto com isso, então eu não tenho nenhum exemplo agora para mostrar para vocês, a não ser da documentação. Mas eu quero que vocês saibam que existe, vocês podem criar tabelinhas dentro do Dash e utilizar esse componente em algum lugar. É uma tabelinha altamente customizável, e para isso vocês vão precisar fazer simplesmente um import, ele já vem instalado dentro do Dash, e a documentação disso e de outros componentes, caso vocês queiram, está aqui no Open Source Components Libraries, Dash Data Table. Tem uma documentação bem extensa, vocês conseguem fazer muita coisa com isso.

**[00:45]** E a gente tem uma tabelinha aqui visivelmente bem legal, que a gente pode trabalhar nela de diversas formas. Então, ele mostra aqui, por exemplo, como instanciar. Para passar dados para ela, ele aceita muito facilmente data frames, só que depois ele roda um toDict e bota records. Se vocês não sabem, isso aqui, a gente transforma um data frame em uma lista de dicionários, onde cada dicionário nessa lista vai representar uma linha desse data frame, e é um dicionariozinho que vai conter chave e valor, chave e valor, onde cada chave é o nome de uma coluna. Então, isso aqui, para alimentar esse conjunto de dados, ele vai pedir sempre uma lista de dicionários. A gente tem aqui o valor, tem outras formas de configurar colunas, por exemplo.

**[01:33]** E aqui ele tem alguns exemplos que ele mostra para a gente. Se eu posso clicar na tabela, ele vai me dizendo algumas informações. Por exemplo, linha 3 selecionado, coluna 1, ID da coluna. Então, você já consegue imaginar isso aqui sendo atualizado em tempo real e a gente criando algum tipo de aplicativo, que a gente clique aqui e faça algumas coisas. Dependendo de aplicação, a gente pode ordenar ou não essa coluna, a gente pode lidar com essa seleção, bem legal. E aqui na parte de User Guide, eu não vou ter como entrar em detalhe, mas é possível a gente formatar esse data frame, alterar algumas dimensões da coluna, colocar aqui separadores. Então, se vocês ficarem interessados, entrem na documentação, deem uma olhadinha. Tem muitos outros componentes aqui. Ele até cita o Dash Bootstrap Components.

**[02:20]** Eu tive uma aula específica do Dash Bootstrap Components, um módulo inteiro, porque eu acho que ele é usado em qualquer projeto. Essas tabelinhas aqui ainda não. Apesar desse aqui ser bem útil, bem legal. E por fim, eu quero apresentar para vocês os últimos elementos aqui, que são os Dash Community Components. Eu acho que eu vou passar rapidinho por elas na próxima aula. Vou deixar essa aqui específica para falar do Dash Data Table.

---

← [Atualizando projetos em tempo real](../m07-boas-praticas-e-componentes-especiais/da29-m07-a03-atualizando-projetos-em-tempo-real.md) · [Componentes da comunidade](../m07-boas-praticas-e-componentes-especiais/da29-m07-a05-componentes-da-comunidade.md) →
