---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 20
titulo: "Conceitos avançados 3"
duracao: "08:35"
status: transcrita
conteudo_id: 18706
video_id: "6f3e67a2-4d02-4794-b41c-b73061fbc276"
temas: []
---

# Conceitos avançados 3

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Conceitos avançados 2](../m02-avancando/f426-m02-a19-conceitos-avancados-2.md) · [Conceitos avançados 4](../m02-avancando/f426-m02-a21-conceitos-avancados-4.md) →

## Transcrição

**[00:00]** Bom, pessoal, vamos mais uma demonstração aqui de algumas ferramentas um pouco mais avançadas do Postgres, só para a gente, como eu falei antes, entender um pouco mais sobre o potencial da ferramenta e coisas que a gente pode buscar, estudar, mais avançadas. Uma coisa legal de falar é sobre, de fato... Busca, né? Select no SQL. Todo sistema precisa de um campo de busca. Quase todo, na verdade, né? A gente tem muitos sistemas que precisam de campos de busca. E aí, a gente tem N ferramentas que auxiliam a nossa busca.

**[00:49]** Mas, vamos lá. O que é comum de acontecer? O que é comum de ser feito? Quando a gente faz uma busca com um termo que o usuário pode digitar, muitas vezes a gente coloca um select simples no nosso código. Mais ou menos assim, vou dar um exemplo aqui, um select asterisco from produtos, produtos, where, o nome, like, aí a gente põe aqui um termo que o usuário está digitando. A gente muitas vezes faz isso, usa o like. Uso o like com esses wildcards aqui de porcentagem pra buscar, né? Qual é o problema disso?

**[01:36]** O like, ele é literal e ele é burro, vamos dizer assim, né? Se o usuário digitar, por exemplo, carros e no seu banco tiver gravado, sem o S, tiver gravado carro, ele já não vai encontrar. Então, se não tiver digitado exatamente como está armazenado ou parecido, né? Como eu falei, se o usuário digitar carros e no banco estiver carro, ele não vai encontrar. Então, assim como acento também, né? Se o usuário digitar, por exemplo, E com acento, assim, e no seu banco tiver E sem acento, ele também não vai encontrar.

**[02:24]** Isso é um cenário muito comum. O que geralmente se vê aí no mercado, nos sistemas? A gente usar um banco de busca apartado, tipo um Elasticsearch da vida. Funciona, funciona muito bem, mas isso traz complexidade. Você tem que sincronizar o banco com o Elasticsearch. Você tem alguns outros passos, algumas outras coisas que você pode ter de problema aqui no meio do caminho, utilizando uma ferramenta externa. Resolve o problema, funciona, mas você pode ter estes outros problemas, certo? E o que é legal do Postgres é que ele tem uma ferramenta nativa de busca, que é o Full Text Search, o FTS.

**[03:18]** Ele entende qual é a língua que está armazenada, a linguagem. Língua não, língua. E aí ele remove preposições, né? Os top words, tipo é, do, de, para. Essas palavras que são preposições. E ele é muito rápido. Ele é muito rápido. Como que o FTS funciona? Por que ele é tão rápido, né? Ele transforma... O texto que está sendo buscado. Em tokens. Ele transforma em tokens. Ele ignora essas palavras. Essas preposições. Dessas top words. E ele reduz a palavra. Para o radical da palavra. E tem duas peças. Que fazem isso no post. Que é o ts vector.

**[04:09]** E o ts query. O ts vector. É o texto do banco. E o ts query. É o texto que o usuário pesquisou. E aí a gente cruza as duas informações utilizando o operador que é o arroba -arroba. Usa esse operador aqui para fazer esse cruzamento de informações. Vamos fazer uma demonstração aqui só para vocês terem uma ideia. Vamos fazer aqui usar o test vector primeiro. Select. O test vector é o texto do banco, como eu falei, né? Então a gente vai botar aqui, ó.

**[04:57]** Vou escrever em português. Português. E vamos escrever uma frase aqui. Os desenvolvedores estão programando sistemas rápidos. Beleza. Olhem esse retorno aqui. Ele sumiu com o os dos desenvolvedores. Certo? Ele transformou desenvolvedores em desenvolvedor. Ele transformou programando em programa.

**[05:46]** Certo? Ou seja, ele extraiu a raiz dessas palavras. Ele simplificou a frase para conseguir fazer uma busca mais inteligente, mais rápida em cima desse texto que eu escrevi ali. Os desenvolvedores são programadores extremamente rápidos. Imagina que isso estivesse em uma tabela, então ele faria essa busca. Como que a gente faz esse select aqui? Vamos pôr de novo aqui o mesmo select, certo? Só que agora a gente vai usar o operador arroba -arroba para fazer essa busca. Então vamos usar aqui, arroba -arroba, aí vamos usar o tsquery, que o tsquery é o que faz o... Caramba, é o termo do usuário, né? Desculpa. Estou confundindo as coisas.

**[06:35]** O test query é o termo de busca. Então, o test vector é o texto que está no banco. Test query é o termo de busca. Então, a gente usa aqui. Vai ser em português também. Português. E aí, vamos pesquisar. Programar. Programar. Olha, nem é o programando que está aqui. E nem é o program. Eu estou pesquisando programar. Certo? Tive que fazer um cortezinho aqui, mas vamos continuar lá. Então, a gente fez a busca aqui. Vamos escrever de novo só para não ficar aqui no histórico. A gente fez aqui o test vector, viu como ele alterou.

**[07:22]** E agora a gente vai fazer uma busca como programar. Não é nem programando e nem program. Vamos ver se ele vai encontrar. Está aí. e ele voltou aqui outro ele encontrou com isso então você acabou de fazer aqui uma busca tem vez mais inteligente do que usando o like ele pegou encontrou aqui o radical então Do programando ali o programa e ele entendeu que essa esse ele Encontrou essa linha né, vamos ver assim se A gente vai ser aplicado numa contexto operacional Então aqui, pessoal, uma representaçãozinha do FTS, Full Text Search, que é nativo do Postgres, Que é muito legal e que em muitos cenários Pode eliminar a necessidade aqui do Elasticsearch, Como eu falei, ou outras ferramentas de busca semântica. Certo?

**[08:28]** Acho que essa demonstração era para isso. Bons estudos e até o próximo vídeo.

---

← [Conceitos avançados 2](../m02-avancando/f426-m02-a19-conceitos-avancados-2.md) · [Conceitos avançados 4](../m02-avancando/f426-m02-a21-conceitos-avancados-4.md) →
