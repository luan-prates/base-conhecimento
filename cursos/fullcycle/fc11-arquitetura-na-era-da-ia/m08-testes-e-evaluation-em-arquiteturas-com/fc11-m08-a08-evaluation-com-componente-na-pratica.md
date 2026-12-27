---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 8
titulo: "Evaluation com componente na prática"
duracao: "07:41"
status: transcrita
conteudo_id: 18787
video_id: "846b877e-3f5e-4802-979a-3336fecd68ff"
temas: []
---

# Evaluation com componente na prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Evaluation por componente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a07-evaluation-por-componente.md) · [Entendendo falhas de onde e quem](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a09-entendendo-falhas-de-onde-e-quem.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora o negócio é o seguinte, nós temos ainda o nosso Evolve Dataset, onde a gente tem o foco no dataset de forma geral, para fazer todas essas verificações. Porém, o nosso ponto principal agora aqui é falar sobre componentes, porque o que acontece? Quando você faz uma avaliação direta ali só no dataset, você está olhando muito o quê? Principalmente a resposta final. Porém... Essa resposta final, no caso de um pipeline para RAG, ele tem diversas etapas para essa resposta final ser gerada. Então, o que eu preciso saber também é em quais componentes do meu RAG eu tive o problema para que a minha resposta estivesse errada.

**[00:47]** E eu acho que esse é o grande ponto, porque se você não consegue fazer esse tipo de verificação... você acaba ficando se perdendo. Você muda prompt, você muda isso, muda aquilo, mas você não sabe aonde realmente o problema aconteceu. Então, o que acontece? Nesse eval component, o que eu acabei fazendo? Eu consegui passar, eu consegui fazer a avaliação dele somente naquela etapa que ele está. Eu vou dar um exemplo que eu acho que fica um pouco melhor para você. Então, se você olhar, e depois eu vou mostrar isso como um Langfuse, provavelmente num próximo vídeo aqui, tá? Então, o que acontece? Eu tenho um run components evol a igual a true, e se você olhar, eu estou dando um Python -m, a evol components no Langfuse, eu não quero que ele mande isso para o Langfuse agora, e eu estou passando o case ID, que é o SLA P1 Enterprise. Quando eu dou um Enter aqui, o que acontece? Eu vou pegar esse case, e esse case vai gerar meio que um relatório aqui no meu console, trazendo aqui para mim todas as etapas do componente e se aquela etapa passou.

**[01:59]** Ou seja, se deu certo de acordo com o que eu estava imaginando. Então, se você olhar agora aqui, eu tenho o Planner Clarification Match. Então, ele deu um 1 de 1. Ou seja, o Planner passou. Ou seja, deu o resultado como eu esperava. O Plan Match deu certo também. O Doctype. Deu certo, o Retrieval Source Hit. Deu certo. O re-rank source-capt deu certo. E o clarification-skips-retrieval deu zero. Mas se você ver aqui, ele está como NA, como não aplicável. Por quê? Porque eu não preciso de clarificação, uma vez que não houve uma pergunta de clarificação. Então, não faz sentido esse aqui estar de um a um. Mas também o zero dizer que é um erro não é um erro. É simplesmente porque o ponto não é aplicável. Então, nesse momento agora, eu consigo ver que essa resposta, ela deu certo.

**[02:49]** Porque cada etapa do meu pipeline acabou dando certo no final das contas. Então, esse aí que é o grande ponto no meio dessa história. Eu vou dar mais um exemplo aqui de pontos que talvez, por exemplo, não se apliquem. Deixa eu limpar aqui. Aqui, se você perceber, eu tenho uma pergunta ambígua. Ou seja, se você olhar o meu case a dia, é ambíguo quanto ao pagamento. O que isso significa? Quando a pergunta é ambígua, ele precisa de clarificação, certo? Então, se você olhar aqui, o Planner Clarification, ele passou, ou seja, ele conseguiu verificar se precisa de clarificação. Todos os outros agora aqui, eles deram como não aplicável. Por quê? Porque se precisa de clarificação, ele não vai passar pelo Plymat, para o Doctype Coverage, com o Source Hit e com o Rerank, mas ele tem que dar um aqui, no final das minhas contas, o Clarification Skips Retrieval 1, porque eu pedi a clarificação. Então, eu espero que tenha feito sentido isso para você que eu estou te mostrando.

**[04:01]** Então, não é porque o score dá zero, nesse nosso caso que a gente acabou colocando, que necessariamente algo está errado. E por isso que você precisa entender... na hora que você está fazendo a evaluation, se o score 1 ou 0, 1 ou 0, se as coisas passaram ou não, faz sentido de acordo com o que a gente estava esperando. Agora, a gente começa a entrar em alguns outros pontos que a gente realmente começa a ver falha, ou seja, as coisas começam a poder ter problema. Eu vou dar um exemplo aqui para que você consiga entender, ficar mais claro. Se você olhar aqui, eu estou pegando um case ID que é ambíguos chamado urgente aqui para mim.

**[04:52]** E só para você saber, tudo isso que eu estou rodando agora, ele está chamando o modelo. Então, isso aí é um ponto importante que eu preciso dizer para você. Ele está chamando... o modelo aqui nesse caso. Então, o que acontece aqui para mim? Eu acho que esses pontos que são importantes. Eu tive aqui algumas falhas. Eu tive uma falha aqui no Planner Clarification Match, que ele estava explorando uma clarificação, e o Clarification Skip Retrieval, ele deu falso. O que aconteceu no final das contas aqui? Realmente houve falha. Esse caso, o que aconteceria? Era para ele dar um aqui, para ele pedir a clarificação. E aí, quando ele pedisse a clarificação, a clarificação aqui teria que dar um também e esses caras como zero.

**[05:45]** O que significa isso? Que nós temos problema realmente com esse case. Ou seja, eu estava esperando um resultado e o modelo me devolveu outro. E eu consigo saber agora que o problema... principal estava nessa rodada onde aqui era para ter dado 1 e gerou um efeito dominó. Então provavelmente eu teria que melhorar essa parte do sistema, talvez o prompt, etc. Mas focado aqui nessa parte de clarification match aqui para a gente. Então isso aqui é um erro que é uma falha limpa, vamos dizer. Quando o onde e quem são a mesma coisa, no final das contas. Então, isso aí para a gente é importante a gente conseguir entender.

**[06:31]** Então, isso aqui acaba ficando muito claro. Então, nos exemplos que eu te mostrei até agora, tudo está fazendo sentido. Onde as coisas acertam, eu consigo perceber que funcionaram. Quando algo não é aplicável, eu consigo perceber. E quando uma falha real acontece, A gente consegue perceber exatamente o porquê que isso aconteceu, em qual etapa que isso aconteceu. Então, eu acho que isso é um ponto importante. Agora, existe um outro tipo de falha, que vamos dizer, é uma falha mais rica. E quando a parte onde do negócio é quem, eles são diferentes. Porque nesse caso aqui são o mesmo cara, o Planner e o Clarification, eles têm total relação aqui.

**[07:18]** Agora o ponto é que você pode ter uma falha onde na etapa que está acontecendo aquela falha... Ela é consequência, na realidade, da falha anterior. Então, o problema está anterior, apesar de eu conseguir pegar essa falha. No próximo vídeo, eu vou mostrar isso aqui. Eu acho que vai ficar mais fácil aí para você entender. Vamos nessa.

---

← [Evaluation por componente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a07-evaluation-por-componente.md) · [Entendendo falhas de onde e quem](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a09-entendendo-falhas-de-onde-e-quem.md) →
