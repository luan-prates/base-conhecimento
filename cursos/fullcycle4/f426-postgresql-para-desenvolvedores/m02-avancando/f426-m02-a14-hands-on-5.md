---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 14
titulo: "Hands on 5"
duracao: "10:38"
status: transcrita
conteudo_id: 18700
video_id: "2c9607c9-7e67-4972-a53b-1fab21a7475f"
temas: []
---

# Hands on 5

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Operadores](../m02-avancando/f426-m02-a13-operadores.md) · [Segurança](../m02-avancando/f426-m02-a15-seguranca.md) →

## Transcrição

**[00:00]** Vamos lá, pessoal. Então, Vamos fazer o nosso laboratório aqui para Entender melhor um pouquinho como que a gente Pode utilizar uma coluna de JSONB e como que o índice faz diferença na consulta. A gente vai usar alguns dos operadores que a gente Falou e também a gente vai falar aqui, Usar o explainer explain que a gente falou no último módulo, certo? Então, para começar, vamos criar uma tabela. Que tenha essa coluna. Vou chamar ela de produtos JSONB. Vamos criar então. De produtos JSONB. Ela vai ter. Primeira coisa. Um ID. Que vai ser um serial primary key. Primary key.

**[00:47]** Aí ela vai ter. Um campo que se chama. Uma coluna que se chama. Nome do tipo. VARCHAR de 100. E ela vai ter um campo que se chama. Detalhes do tipo JSONB. Que é o que a gente quer entender aqui. Beleza. Tabela criada. Agora a gente tem que inserir informações nessa tabela. Vamos inserir aqui uma linha. Então, insert into produtos de JSONB. Vou inserir o nome e detalhes. Certo? Com os seguintes valores. Vamos lá. Primeiro vai ser o smartphone X.

**[01:36]** E ele vai ter quais detalhes? Vamos lá. Ele vai ser da cor preto. Ele tem um estoque. Opa. Ele tem um estoque. Aí foi. Um estoque de 50. E ele tem as tags, vamos pensar numa tag aqui, isso é uma rede de tags. Então ele vai ter a tag eletrônico e ele vai ter a tag lançamento. Perfeito.

**[02:27]** Então a gente fecha aqui, fecha aqui, fecha aqui e fecha aqui. Então, inserindo produtos de JSONB, nome e detalhes, os valores, o nome e os detalhes, cor preto, estoque 50 e as tags de eletrônico lançamento, certo? Beleza. Vamos inserir outras linhas aqui? Para não escrever tudo, vamos repetir o comando. Vamos mudar aqui o smartphone Y, vai ser da cor prata, ele só tem o estoque 10 e ele vai ser também um eletrônico. Só que dessa vez ele não é lançamento. Ele é categoria vestimenta. E vamos colocar mais um aqui.

**[03:14]** Vamos colocar agora um pônei sem fio. Ele vai ser da cor branca. É branco. Ele tem o estoque 150. E as tags dele são acessório. Vamos mudar a ordem aqui. Acessório. Eletrônico. Eletrônico. Beleza. Tudo inserido. Vamos ver se está inserido certinho. Só para a gente, né? Selecionar de produtos JSONB. Está aí. Então, a gente está com a nossa tabela pronta. E está com os nossos... Nossa coluna de zombie aqui, populada. Vamos fazer, então, o comando explain analyze.

**[04:07]** eu vou dar um select eu quero saber o nome só o nome da produtos mas eu quero saber o nome filtrado pelos detalhes e o que eu quero filtrar o nosso primeiro operador aqui eu quero fazer uma consulta então nesse operador eu quero consultar o meu JSON Todos que possuem tags, certo? Tag com o valor lançamento. Lançamento. Então eu quero fazer essa consulta, tá certo? Tá certo, espero eu.

**[04:56]** Eu vou consultar aqui todos os produtos, o nome de todos os produtos que tenham lançamento dentro da tag, dentro do JSONB. Então o operador aqui vai validar e a gente tem lançamento dentro de tags. Por que que ele deu? Ele deu um explain, tá escrito errado. Tá escrito errado explain e aí não vai funcionar, né? Mas vamos lá. Tá aí. Então ele fez um sequential scan. Olha aqui. Por que que ele fez um sequential scan? Ele teve que ler a tabela inteira, procurar dentro do nosso JSONB para conseguir fazer esse filtro que eu pedi para ele. Legal, como que a gente resolve isso? A gente tem um tipo de índice específico para JSONB, que é o índice GIN, né? O GIN. Então, vamos criar ele. Vamos lá, um create, index, vamos dar aqui o nome de index, produtos, detalhes, G, certo? Vai ser criado na produtos JSONB, usando o GIN, using GIN, Na coluna detalhes.

**[06:12]** Então como eu falei. O comando é igual. Só que você fala ali especificamente para usar o tipo DIN. Beleza. O índice está criado. Se a gente só repetir agora o XP Analyze. A gente vai ter um sexcan de novo. Por que que deu sexcan de novo? No último módulo eu falei que. Que a gente. Quando tem pouquíssimas linhas. É mais rápido colocar em memória. Existe um comando que a gente pode dar aqui que força ele a não utilizar sequential scan. Ele é um comando que não é bom de ser utilizado em produção, né? Mas, para fins didáticos, vamos desabilitar ele só para vocês conseguirem ver que está utilizando o índice, tá?

**[07:11]** Deixa eu só... Ele é enableSecScan, eu só não me lembro se a gente consegue aplicar direto aqui. Eu acho que sim. Vamos fazer direto aqui. Set enableSecScan igual a off. Beleza. Vamos rodar de novo? Pronto. Eu desabilitei o CXCAN. Isso aqui, lembrando pessoal, isso aqui não é para ser utilizado em produção, não é para ser utilizado, é só para fins didáticos mostrar que ele passa A utilizar o índice que a gente criou. Então ele fez a mesma consulta, dessa vez utilizando o índice DIN que a gente criou.

**[07:58]** Está aqui o índice que a gente criou. Então mostra aqui. Tem sim como ter ganho, tem sim como melhorar a performance utilizando índices específicos para dentro do JSONB. De novo, aqui, como são pouquíssimas linhas, é muito rápido, a gente não consegue fazer essa análise tão detalhada, mas eu consegui mostrar que antes de criar o índice ele usa o seqscan, depois de criar o índice ele usa sim o índice, tá? Esse é o primeiro... primeira demonstração que eu queria fazer. Mas é legal a gente falar de alguns outros operadores aqui, ó. Por exemplo, aquele operador que é as duas setinhas, que eu falei que é muito utilizado, né? Vamos fazer aqui um select. Agora um select seco. Select, nome e detalhes. E aí, o que eu quero no detalhes?

**[08:49]** Ó, o nosso operador. Eu quero a cor como cor. produtos JSONB. Então, esse operador aqui, eu consigo extrair os valores desta chave de dentro do meu JSON. Esse é um dos operadores que a gente aprendeu ali e que é muito útil. O outro é de perguntar se o campo existe. Vamos fazer aqui. Select nome from produtos. Produtos JSONB. Where. Detalhes.

**[09:36]** Detalhes que contenham estoque. Está aí. Então ele buscou quais que têm estoque. Todos esses aqui. Então esse operador pergunta se aquela tag existe. Esse operador extrai o valor de uma chave dentro do nosso JSON. E a gente viu aqui em cima que a gente consegue criar índices DIN para pesquisas específicas dentro do nosso JSON. E ele utiliza esse índice para fazer a consulta. Certo? Então a gente criou uma tabela com coluna JSONB, usou o EXPLAIN ANALYZE para mostrar uma consulta sem índice, criou um índice e mostrou de novo essa consulta com índice. A gente tem todos os ganhos que a gente tem como se estivesse utilizando índices em colunas relacionais.

**[10:27]** mas com essa flexibilidade da evolução do esquema de dados de um banco NoSQL. Certo? Eu acho que era isso para o módulo 6, a gente se vê no próximo vídeo.

---

← [Operadores](../m02-avancando/f426-m02-a13-operadores.md) · [Segurança](../m02-avancando/f426-m02-a15-seguranca.md) →
