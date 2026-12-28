---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Introdução"
aula: 4
titulo: "Os princípios de um bom prompt"
duracao: "10:04"
status: transcrita
conteudo_id: 803
video_id: "29ba49e9-6b9f-4dfd-9017-134e640d856e"
temas: []
---

# Os princípios de um bom prompt

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Introdução](as23-m01-introducao.md)

← [Atualização importante: o Playground da OpenAI mudou](../m01-introducao/as23-m01-a03-atualizacao-importante-o-playground-da-openai.md) · [Criando prompts claros e específicos](../m02-clareza-e-especificidade/as23-m02-a01-criando-prompts-claros-e-especificos.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Então, meus amigos, bem-vindos a mais uma aula. Na última aula do nosso curso, a gente comentou um pouco de aspectos gerais, definições gerais, conceitos gerais, o que é uma LLM, quais são os parâmetros de uma LLM, como ela tem nada, etc. E agora a gente começa a entrar em conceitos realmente sobre Engenharia de Prompt, afinal é algo que a gente está aprendendo aqui, é algo que nos motiva a fazer este curso. A primeira coisa que a gente tem que definir aqui é o que é um Prompt. Eu juro, juro para vocês, que essa vai ser a última aula de definição sem grandes exemplos. Depois a gente começa a entrar em exemplos, técnicas e mão na massa. Então vamos com calma, por favor, aguentem mais um pouquinho. O que é um Prompt? É a pergunta que a gente tinha feito anteriormente.

**[00:45]** É uma definição importante para a gente também entender o que é Engenharia de Prompt. E é bem simples, não tem o que se preocupar. Prompt é simplesmente a forma, o modo de entrada de dados em um modelo de LLM. É como a gente informa o que a gente quer para esse modelo. É sempre através de Prompts. Então vamos voltar aqui para a apresentação. Basicamente é isso, temos um Prompt, passamos este Prompt para um modelo de linguagem, um LLM, e temos o nosso resultado, a nossa forma de entrada em um modelo de LLM, simples e fácil. E é isso que a gente está tentando otimizar, digamos assim. Com a Engenharia de Prompt, o objetivo dela é otimizar esse Prompt, de forma que a gente tenha resultados cada vez melhor.

**[01:33]** Ou seja, que a gente saiba utilizar cada vez melhor os modelos de LLM. O modelo de LLM, ele nos dá poder. É um grande acesso a muita informação. É a porta de entrada para acesso à informação, simplesmente isso. Só que se a gente não sabe qual porta utilizar ou como utilizar essa porta, de forma a se comunicar com ele, de nada adianta ter esse poder. Então por isso que a gente aprende a Engenharia de Prompt, por isso que a gente torna os nossos Prompts cada vez mais eficientes. Eu já ouvi mil vezes pessoas falarem assim, ah, o chat de APT não é bom para isso, ah, o chat de APT não é bom para aquilo. Eu sempre sou muito reticente antes de afirmar que o chat de APT não é bom para algo. Muitas vezes, eu diria que 99% das vezes a pessoa não soube utilizar ele.

**[02:21]** Então vamos lá, continuando. Para a gente começar a escrever bons Prompts, é sempre importante que a gente respeite dois princípios básicos. O primeiro princípio, escrever instruções claras e específicas. O principal objetivo, eu acho, do nosso curso é entender o que é clareza e o que é especificidade. E desenvolver técnicas, mostrar para vocês técnicas que vão fazer Prompts claros e específicos. Eu não vou abordar muito profundamente nessa aula sobre o que é clareza e especificidade, porque a próxima aula é justamente sobre isso. Mas tenham em mente, se vocês querem saber, como é que eu faço um Prompt bom? Com clareza e especificidade. Clareza e especificidade, não esqueçam disso.

**[03:07]** E o segundo princípio é dar ao modelo tempo para pensar. E você pode pensar, como é que eu dou ao modelo tempo para pensar? Como é que eu faço para que ele demore mais? Isso não faz muito sentido, né? Afinal, eu dou uma entrada, ele dá uma saída, não aumenta o tempo, não diminui nada. Temos técnicas para isso também. Vocês vão ver um pouco de técnicas de encadenamento, de Chain of Thoughts, algumas técnicas bem avançadas e que estão sendo muito estudadas hoje em dia para aumentar o tempo de pensamento do modelo. Então, dois princípios. Tenham em mente, não esqueçam, clareza e especificidade, escrever instruções claras e específicas. Segundo princípio, dar tempo ao modelo pensar. Então, basicamente, todo o nosso curso, a partir daqui, vai ser mostrar para vocês técnicas para dar clareza e especificidade e depois técnicas para dar mais tempo ao modelo pensar.

**[04:02]** E a partir disso, eu garanto que seus Prompts vão melhorar muito. Mas vocês têm que ter isso em mente. Os dois princípios, clareza e especificidade e dar tempo ao modelo pensar. E eu queria aproveitar aqui e falar um pouquinho sobre algumas limitações dos modelos de linguagem. Algumas limitações deles, alguns locais onde eles esbarram, onde é que eles erram constantemente, são bem conhecidos. E também faz parte da engenharia de Prompts a gente tentar contornar um pouco dessas limitações do modelo ou também entender quando a gente está tendo uma limitação, quando a gente está caindo em algum erro do modelo de linguagem e quando a gente não está. A primeira grande limitação, a gente diria que é a maior e é mais comum, é as alucinações.

**[04:47]** A alucinação é quando o modelo dá uma resposta assertiva, como se ele tivesse certeza daquilo, mas aquela resposta dele não faz sentido nenhum. Aquela resposta dele não existe, ele alucinou, ele tirou a resposta do além. Eu vou dar até já nessa aula, aproveitar e dar alguns exemplos para vocês. Aqui, eu criei esse Prompt. Fale sobre as características das escovas de dente da marca Sorridente. Um detalhe aqui, a marca de escovas Sorridente não existe. Eu inventei essa marca agora. Vamos ver o que o modelo me responde. As escovas de dente da marca Sorridente são conhecidas por sua alta qualidade e eficácia na higienização bucal.

**[05:32]** Algumas características dessas escovas incluem cerdas macias, resistentes, etc. Ele foi dando várias características de escovas de dente que simplesmente não existem. Isso aqui é uma alucinação, o modelo alucinou. Ele achou que sabia algo e começou a falar como se eu soubesse. Conheço muitas pessoas que fazem isso. Na verdade, aquelas informações são falsas. Isso é uma alucinação e é um problema muito comum e a se considerar na hora de escrever um Prompt. Vou dar outro exemplo, que é um exemplo clássico de modelos em que geralmente eles erram. Se eu colocar aqui um Prompt. Quem é a mãe do Ronaldinho Gaúcho? A mãe do Ronaldinho Gaúcho se chama Miguelina Elóia Assis dos Santos. Legal.

**[06:18]** Agora, se eu perguntar para ele. Quem é o filho de Miguelina Elóia Assis dos Santos? O filho de Miguelina Elóia Assis dos Santos é o jogador de futebol Neymar Júnior. Opa! Não era o Ronaldinho Gaúcho? Na verdade, era o Ronaldinho Gaúcho. O modelo aqui acabou também de alucinar. Isso é muito engraçado, porque o modelo de linguagem, a gente nunca entende direito como ele vai se comportar. Então, se eu mando uma informação por um sentido dele, ele dá uma resposta. Se eu mando por outro sentido, às vezes um formato diferente na pergunta, ele pode dar uma resposta completamente diferente e alucinar. Outra limitação também bastante conhecida são os vieses.

**[07:06]** O que são os vieses? Esses modelos são treinados em dados da internet. São terrabytes, como a gente falou, de dados da internet, são processados e diminuídos a uma escala que a gente consiga utilizar esses dados. O que acontece? Como eles são treinados em dados reais, dados produzidos por seres humanos, eles podem, na hora de responder, o modelo de linguagem pode reproduzir alguns vieses culturais daqueles dados que ele foi treinado. Então, se a gente tem uma sociedade que é sexista, racista, etc., é muito comum ver esses modelos também se comportarem de forma, darem respostas, sexistas, machistas, preconceituosas, etc.

**[07:59]** Isso é algo que tem que ter muito cuidado na hora de criar aplicações grandes, aplicações que qualquer pessoa vai poder ter acesso, digamos, criar um chatbot para a sua empresa. Isso é algo a sempre se tomar cuidado e também a gente sempre tem que monitorar as saídas que o modelo está dando. Sempre armazenar, depois analisar as respostas e ir melhorando essas respostas, controlando essas saídas que podem potencialmente representar algum viés cultural. E por último, eu trouxe esta imagenzinha aqui para também colocar na mente de vocês que o prompt exige um processo iterativo. Eu nunca criei um prompt de primeira que eu fosse utilizar ele para sempre. Eu sempre crio um prompt, eu refino ele, testo, melhoro, testo, melhoro, testo e faço esse processo iterativo até eu começar a ter um prompt que comece a me dar respostas constantes como eu gostaria.

**[08:59]** Então eu parto de uma ideia, implemento essa ideia, testo ela, vejo qual o resultado experimental que eu tenho, analiso os erros, analiso esse resultado experimental e daí bolo uma outra ideia. Então sempre nesse processo iterativo até sim conseguir um prompt que seja eficiente, um prompt que me dê respostas consistentes, respostas boas e um prompt que eu confie de fato. Toda engenharia, isso não é só da engenharia de prompt, mas como engenharia como um todo, ele é um processo iterativo de a gente ir testando hipóteses, a ciência é assim, testando hipóteses, tentando validar elas e formulando novas hipóteses. Prompt não é nada diferente, ou seja, não receber uma resposta adequada da primeira vez não é nada mais do que normal.

**[09:45]** Isso é engenharia de prompt, porque você vai ter que testar de novo, fazer outro prompt, e cada vez melhor, adequando mais a resposta, o resultado do modelo a partir de prompts melhores. Por essa aula é isso. É isso, espero que vocês tenham gostado e nos vemos na nossa próxima aula.

---

← [Atualização importante: o Playground da OpenAI mudou](../m01-introducao/as23-m01-a03-atualizacao-importante-o-playground-da-openai.md) · [Criando prompts claros e específicos](../m02-clareza-e-especificidade/as23-m02-a01-criando-prompts-claros-e-especificos.md) →
