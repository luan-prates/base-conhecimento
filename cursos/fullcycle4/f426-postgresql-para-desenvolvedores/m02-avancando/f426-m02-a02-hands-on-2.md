---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 2
titulo: "Hands on 2"
duracao: "09:52"
status: transcrita
conteudo_id: 18693
video_id: "e210b16a-9c95-4e85-8f46-7074661d66e6"
temas: []
---

# Hands on 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Dados avançado](../m02-avancando/f426-m02-a01-dados-avancado.md) · [Gerenciamento de conexões](../m02-avancando/f426-m02-a03-gerenciamento-de-conexoes.md) →

## Transcrição

**[00:00]** Bom, então vamos lá para a nossa segunda demonstração para a gente entender um pouquinho mais sobre esses tipos de dados avançados. Eu já estou aqui logado no meu banco, né? Aqui de teste. Vamos lá, vamos fazer primeiro aqui, vamos criar uma tabela do zero. Criar uma tabela que tem esses tipos de dados. Vai ser a tabela de produto, o nome dela. E aí ela vai ter um ID. E aí a gente vai ter então como eu falei lá no vídeo anterior uma coluna de tags que vai ser do tipo array, vai ser aqui um array de texto, certo, e ela vai ter também uma tabela de config, uma coluna de config, desculpa, que é o tipo JSONB.

**[01:07]** Certo? Vamos criar essa tabela então. Vamos ver se tá certinho. Create table produtos. Tem o id, o nome, que é um tipo comum, vai achar. Um tipo avançado que é array de texto. E um tipo avançado que é o JSONB. Beleza. A tabela tá criada. Então agora a gente tem que inserir dados nessa tabela, né? Vamos inserir aqui... Vamos inserir... Vamos ver aqui. Insert... Pronto. Produtos, tabela que eu criei. E aí a gente tem que colocar, então, o nome, as tags e o config. Vamos lá. Quais são os valores que a gente vai colocar nesses caras? Vai ser, primeiro, produto X. O produto X, ele é do tipo, ele vai ter aqui as tags. Vamos lá, vai ser um array, né? Então a gente tem que abrir.

**[02:10]** Ele vai ser do tipo eletrônico. E ele é um lançamento. E vamos ver aqui o que a gente vai colocar nas configs do produto. Nas configs do produto, ele vai ser a cor. E a cor dele é preto. E ele tem mais uma config. Pra gente usar aqui o JSONB, legal. E ele vai ter um estoque.

**[02:56]** O estoque. E o estoque vai ser 50. E o estoque vai ser 50. Beleza. Acho que eu fiz errado. Tem que ser chave aqui. Aqui é chave. E aqui é chave. Beleza. Fechou. Fechou. Vamos inserir outro produto para ter dois. Para a gente fazer um teste legal. Vamos inserir outro então. Como seria outro aqui, produto o produto Y agora, produto Y. Produto Y, ele vai ser, vamos colocar aqui, o array, e ele vai ser um acessório e ele tá em promoção, ele tá em promoção, ele tá em promoção, e vamos colocar as tags dele.

**[04:12]** Ele vai, ele vai ser, vamos pôr a cor de novo, vai Ser a cor que Vai ser dessa vez é prata e Ele vai ter um estoque estoque Estoque vai ser 10 vamos ver Se eu escrevi certo insert insert Itens produtos nome tags nome tags E config, que são as colunas. Então, eu vou inserir o produto X.

**[05:03]** Baixar. Nas tags eu vou colocar o eletrônico lançamento. Que é o array. E na config eu vou colocar a cor preta, estoque 50. Beleza. E o segundo, produto Y. Acessório promoção. Cor prata, estoque 10. Fechou. Ponto e vírgula, acho que está certo. Vamos lá. Inserido. Agora, então, temos esses dados. Vamos dar um select asterisco aqui, só para ter certeza. Tá aí. Voltou a nossa tabela, então, com as informações que a gente deu em search. Legal. Agora que eu tenho essa tabela preenchida, o que eu faço com isso? Onde que eu tenho os benefícios aqui de usar...

**[05:57]** os tipos de array ou os tipos de JSONB. Vamos fazer duas consultas aqui específicas usando operadores específicos. Vamos lá. Eu posso buscar, por exemplo, todos os produtos da minha tabela que tenham a tag lançamento, por exemplo. Eu quero saber tudo o que é lançamento. Pô, mas lançamento está dentro de um array. Como é que eu faço isso? Bom, a gente consegue fazer com um operador que se chama n. Então vamos fazer aqui que eu vou explicar. Select. Nome. Tags. Pronto. Produto. Where. Até aqui. Normal. Certo? Eu quero saber então. Tudo que é lançamento.

**[06:46]** Que tiver dentro do meu array. Então a gente usa aqui o operador. N. Dentro de tags. Então eu vou buscar. Em qualquer posição da minha tag. Tudo que está escrito lançamento. Vamos ver? Está aqui. O produto X, então, possui lançamento dentro dessa tag. Esse operador N facilita muito a busca em arrays. Mas é como eu falei no outro vídeo. Se você vai fazer consultas frequentes, essas consultas, dependendo do tamanho do seu array, do tamanho da sua tabela, podem ficar muito lentas. Mas esse aqui é um dos superpoderes, vamos dizer assim, do tipo array. Nas tabelas aqui do Postgres, né? Utilizando esse operador N. E aí, vamos agora utilizar aqui o JSONB, né? Pô, ele tem um JSON lá dentro, né? Como se fosse, de novo, a gente falando lá do NoSQL e tudo mais.

**[07:41]** Eu posso usar um outro operador. O operador que é esse aqui, ó. Essa setinha. Que ele extrai o valor de uma chave dentro do JSONB. Então, vamos lá. Se eu quiser buscar... As cores. Cor. Cor que os dois têm cor. Vamos lá. Então vamos dar um select. Nome. E config agora. Config. E qual config eu quero? Eu quero buscar config cor. E aí. Vamos dar um exemplo aqui. Cor. Produto. Produto. Só para ficar bonitinho. Eu quero buscar isso na tabela. Produtos.

**[08:28]** Produtos. Então, eu vou buscar a cor dentro da coluna config da tabela produtos. Pronto. Ele votou então que o produto X é preto, o produto Y é prata. Então, dá para ver aqui como isso amplia muito as possibilidades de uso do banco de dados com esses supertipos aqui, esses tipos avançados. Eu busquei... o valor de uma das chaves do JSON dentro da coluna de JSONB. O que é legal da gente falar aqui, então? Operador N simplifica a busca em arrays e o operador seta aqui extrai o valor de uma chave de JSONB como texto.

**[09:16]** Esse era o nosso laboratório de agora. Acho que deu para ter uma ideia de como esses tipos podem escalar para coisas muito avançadas, como isso pode facilitar o dia a dia, pode... levar a gente a algumas soluções muito inteligentes para os cenários que a gente precisa de aplicações um pouco mais flexíveis como cada vez é mais importante no dia a dia de hoje. Certo? Então vamos fechar por aqui o módulo de tipos avançados e a gente se vê no próximo vídeo. Até mais.

---

← [Dados avançado](../m02-avancando/f426-m02-a01-dados-avancado.md) · [Gerenciamento de conexões](../m02-avancando/f426-m02-a03-gerenciamento-de-conexoes.md) →
