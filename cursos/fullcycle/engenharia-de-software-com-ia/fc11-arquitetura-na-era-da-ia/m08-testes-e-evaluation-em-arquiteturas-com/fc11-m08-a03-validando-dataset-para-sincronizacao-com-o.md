---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 3
titulo: "Validando dataset para sincronização com o Langfuse"
duracao: "07:13"
status: transcrita
conteudo_id: 18782
video_id: "35c51c7d-d7cb-4926-92c3-d4994b932afc"
temas: []
---

# Validando dataset para sincronização com o Langfuse

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [A arquitetura de uma evaluation](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a02-a-arquitetura-de-uma-evaluation.md) · [Sincronizando e visualizando dataset no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a04-sincronizando-e-visualizando-dataset-no-langfuse.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? O que eu fiz aqui para a gente começar essa nossa jornada com um dataset? Então, o negócio é o seguinte, se você ver, eu tenho esse JSON gigantão aqui, onde cada linha faz parte dessas informações para a gente ter o nosso dataset. Então, se você olhar, eu tenho o ID... eu tenho a question, eu tenho o shouldAnswer, por exemplo, igual a true, o shouldClarify igual a false, a acceptSearchFiles, o nome dos arquivos, os termos obrigatórios, uma hora, 24 por 7, os documentos esperados, por exemplo, o SLA plan, o expected plan, o enterprise, as tags e tudo mais.

**[00:50]** Então, se você perceber, o nosso dataset é uma quantidade... entre aspas, gigante, de casos que a gente tem, no final das contas, pontos que a gente espera acontecer. Por isso que a grande sacada é no data center, no dataset, a gente ser intencional. Ou seja, eu coloco um caso e esse caso foi pensado exatamente, por exemplo, para falhar. Então, esse tipo de coisa é importante. Eu utilizei, obviamente, IA para gerar esses datasets aqui, mas o grande ponto é que quando eu pedi, eu pedi em casos que realmente para mim são importantes. Ou seja, quando tem que ter resposta, quando não tem que ter resposta, quando a gente tem uma pergunta ambígua e coisas desse tipo.

**[01:41]** Então, de forma geral, olha só que interessante aqui. Primeira coisa, eu vou pegar somente para... você tem uma ideia de avaliação. Então, se eu olhar aqui, eu posso pegar, por exemplo, aqui o Evolves e você vai ver que eu tenho 37 itens aqui, que é a mesma coisa que eu tenho aqui. Legal? Outra coisa que eu posso também fazer é olhar aqui o meu... Deixa eu pegar aqui o meu head aqui. Somente para você dar mais uma olhada aqui no formato da estrutura. Porque eu mostrei em uma linha só, então eu tenho o ID, a question, o should answer, o should clarify, no caso, o caso seja ambíguo, a source que a gente aceita, os required terms, os expected doctypes, expected plan e as tags que eu tenho aqui.

**[02:34]** Agora, o grande ponto aqui é, por exemplo, eu tenho alguns onde eu tenho algumas atribuições. Por exemplo, se eu olhar aqui, você vai ver que eu tenho... 29 casos onde o should answer é igual a true. Ou seja, isso aí é importante para a gente fazer esses tipos de teste. Eu tenho aqui, por exemplo, 4 casos onde o should clarify, quando uma pergunta é ambígua e a gente pede uma clarificação, eu tenho 4 casos. Eu tenho também... Casos, aqui, que o should clarify aqui nesse meu caso, ele é falso. Opa, onde eu tenho aqui as minhas cinco recusas, deixa eu dar um... Entra aqui, ó.

**[03:21]** Onde ele é falso... O que ele tá dando? O meu grep não tá funcionando, deixa eu pegar aqui, peraí. É por conta da aspas aqui, né? Provavelmente. Duro que não, deixa eu olhar aqui, peraí. Deixa eu tentar fazer assim, botando um pipe na frente. Porque eu tenho o shouldAnswerFalse e o shouldClarifyFalse aqui para mim, onde é como se ele tivesse cinco recusas aqui. Aqui, eu tenho os quatro mesmo. É isso mesmo. E uma coisa interessante que eu acabei fazendo, eu tenho aqui dentro um EvolveDataSet, um arquivo que foi criado. E esse arquivo... ele tem, na realidade, ele gera para a gente um comando, depois eu vou mostrar mais a fundo, porque a gente vai ter uma sincronização com o Langfuse aqui, tá? Mas, basicamente, quando eu dou um python -m app -evol -dataset -e -validate -only, né? Quando eu der um enter, o que ele vai fazer no final das contas? Ele vai carregar os datasets, ele vai ver os casos, e ele vai validar se esse dataset faz sentido.

**[04:34]** E nesse caso aqui, o dataset é válido. Por que esse caso aqui é importante para mim? Porque aqui eu estou realmente conseguindo validar a estrutura desse dataset para eu garantir, antes mesmo de eu começar a querer fazer aqueles testes, sei lá, num Langfuse da vida, eu consigo fazer a validação para garantir que essas regras que eu tenho, elas, no final das contas, elas façam sentido. Porque se eu subir isso... De qualquer forma, o que vai acontecer? Eu posso ter casos de regras, de negócio mesmo. Por exemplo, shouldAnswer igual a false. Mas ele traz um monte de outras informações que não deveriam aparecer. Então, o primeiro passo aqui, no final das contas, e depois a gente vai falar especificamente sobre isso, que é em relação à parte de testes determinísticos, depois a gente vai para frente e vai ficando mais fácil de a gente entender.

**[05:29]** Mas o fato principal aqui é que eu consigo validar a integridade aqui do meu dataset. No próximo vídeo, eu vou mostrar para vocês como que a gente, por exemplo, consegue... Como que eu posso dizer? Sincronizar isso com um Langfuse para que esse dataset possa subir numa plataforma para daí a gente começar a fazer esses testes e coisas desse tipo. Então, isso aí é um ponto importante que a gente pode trabalhar ou qualquer coisa desse tipo. O que mais? Eu posso, por exemplo, só para a gente testar uma validação, eu acho que eu podia... Vou pensar num exemplo aqui. Eu posso chegar aqui no meu chat. No meu chat não, nas minhas perguntas.

**[06:22]** Acho de answer os files aqui. Eu vou colocar qualquer arquivo. Deixa eu ver se ele vai passar na integridade aqui. Olha só que interessante. Somente para você ver. Eu coloquei aqui um nome de arquivo que nesse caso não existia. E aqui ele já bateu. Com o problema que a gente acaba tendo o problema aqui. Um anon source files, Esse cara aqui. Ou seja, se eu não tenho a minha integridade garantida, Esse vai ser um problema grande na hora que eu for rodar qualquer coisa semântica, Porque se eu não consigo garantir o meu contrato, a gente tem esse problema. A gente vai falar especificamente sobre esses testes depois. Fechou? Próximo passo aqui, Eu vou mostrar a parte do LangFuse para você ficar Por dentro de como que a gente está fazendo.

---

← [A arquitetura de uma evaluation](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a02-a-arquitetura-de-uma-evaluation.md) · [Sincronizando e visualizando dataset no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a04-sincronizando-e-visualizando-dataset-no-langfuse.md) →
