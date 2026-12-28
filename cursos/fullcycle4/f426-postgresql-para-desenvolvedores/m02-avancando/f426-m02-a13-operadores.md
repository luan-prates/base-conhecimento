---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 13
titulo: "Operadores"
duracao: "04:15"
status: transcrita
conteudo_id: 18699
video_id: "90c3f468-8c4a-48bd-9f26-a3ee57af87cf"
temas: []
---

# Operadores

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Jsonb](../m02-avancando/f426-m02-a12-jsonb.md) · [Hands on 5](../m02-avancando/f426-m02-a14-hands-on-5.md) →

## Transcrição

**[00:00]** Bom, então, como a gente falou, para utilizar o tipo JSONB, a gente precisa de alguns operadores especiais para consultar dados que estão alinhados dentro dessa coluna. A gente pode fazer uma consulta direta por chave valor, extrair um campo específico. Então, vamos falar de alguns desses operadores que são importantíssimos aqui. O primeiro operador, que é com uma setinha, um traço, um sinal de maior, ele extrai... o JSONB completo, né? Ele extrai como um JSON, certo? Ele dificilmente a gente utiliza, né? Eu acho que mais sentido é o segundo aqui, que são dois sinais de maior. Ele extrai o campo como texto.

**[00:46]** Então, esse a gente viu o exemplo lá no módulo anterior, que eu consigo consultar o valor de uma das chaves do meu JSON utilizando esse operador. Então, ele é ideal para filtros. Eu vou pular aqui o arroba, eu vou falar do interrogação. Ele é uma pergunta, né? Ele pergunta se aquela chave já existe. Então, a chave 'cor' existe, ele vai te devolver isso, né? E eu acho que aqui o mais complexo de entender, que eu vou dar um exemplo um pouco mais detalhado, é o arroba, né? O arroba com a setinha, o sinal de maior, né? Ele busca se o JSONB da esquerda contém o da direita.

**[01:35]** Vamos dar um exemplo aqui. Você quer buscar produtos com a cor vermelha. Então, você pode pesquisar o WHERE, nome da coluna, arroba sinal de maior e aí você monta o JSON. Chaves lá, cor, dois pontos vermelho, fecha a chave. E aí ele vai fazer um filtro em cima disso. Então, você consulta todos os produtos que possuem a cor vermelha. Entendeu? É para isso que ele serve. É diferente de você buscar o WHERE cor igual a vermelho. Ele é um pouco diferente. Mas vamos lá. Se o seu principal caso de uso é buscar com o operador arroba.

**[02:25]** Esse arrobinho aí. Então, tem uma versão mais rápida do que usar esse operador, que é criar um índice. Existe um índice específico para o JSONB, que é o GIN. Generalized Inverted Index. Esse é o tipo de índice específico para o JSONB. Ele torna as consultas mais rápidas. Ele cria um índice para cada chave e valor dentro do JSONB. Sem eles, as consultas farão um sequential scan na tabela inteira, né? Então, você pode criar tanto o índice de IN, também pode criar o índice de IN parcial, certo?

**[03:14]** Para criar ele, é o mesmo comando que criar índices normais. A única diferença é que você vai dar o CREATE INDEX. A gente vai mostrar isso aqui no laboratório. Mas você faz o comando CREATE INDEX e você fala Que vai ser using GIM na coluna que é JSON B. Quando a gente utiliza o X-Play Analyze, ele também mostra que o índice GIM está sendo utilizado. Então vamos fazer uma demonstração. De consulta utilizando o JSONB mais o GIN, certo? Ele é especialmente utilizado, como eu falei, quando você tem que usar um comparador ou uma pergunta, se você tem que comparar a informação do JSONB ou se você tem que perguntar se um campo específico existe, esse índice é o que vai resolver para a gente a performance dessas consultas, certo? Então vamos lá fazer...

**[04:09]** Essa prática mostrando como que o índice GIN de zumbis se comportam. Até o próximo vídeo.

---

← [Jsonb](../m02-avancando/f426-m02-a12-jsonb.md) · [Hands on 5](../m02-avancando/f426-m02-a14-hands-on-5.md) →
