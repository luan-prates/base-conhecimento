---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Como treinar uma LLM?"
aula: 4
titulo: "As propriedades de um modelo BASE"
duracao: "09:45"
status: transcrita
conteudo_id: 65445
video_id: "a78322ef-4080-4b1b-9ef6-e42bf58c9892"
temas: []
---

# As propriedades de um modelo BASE

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Como treinar uma LLM?](as19-m02-como-treinar-uma-llm.md)

← [Terceira etapa – Realizando o pretraining](../m02-como-treinar-uma-llm/as19-m02-a03-terceira-etapa-realizando-o-pretraining.md) · [Quarta etapa – O Supervised Fine-Tuning](../m02-como-treinar-uma-llm/as19-m02-a05-quarta-etapa-o-supervised-fine-tuning.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** Então beleza, agora a gente já pegou todos os dados da internet, já tokenizou todos eles, a gente já fez o processo de pre-training, a gente gastou milhões de dólares e a gente acabou de ter acesso ao que nós chamamos de modelo base. Nós não temos ainda um assistente, nós temos o que nós chamamos de um simulador da internet. Só que o que é esse modelo base? O que é esse simulador? Eu falei para vocês que a gente tem uma máquina geradora de tokens. Ela recebe tokens, olha o contexto e é capaz de gerar todos os tokens a seguir. Uma das melhores formas de poder fazer isso é pegar esses modelos cruz ainda, que não estão disponíveis para o público inteiro. Eu entrei aqui no Hyperbolic, que ele hospeda uma série de modelos base para a gente poder estudar, brincar, entender como essas coisas funcionam. E eu vou pegar aqui um modelo disponibilizado pelo Meta, que é o Llama 3.1 de 450 bilhões de parâmetros base.

**[00:52]** Então reparem que a gente tem, não sei se aqui vai aparecer para vocês, mas todos esses modelos que estão aqui são o que nós chamamos de assistant, eles são assistentes. E o processo de transformar um modelo base, que é o que a gente acabou de fazer, num assistente vai ser explicado na segunda etapa do treinamento, que seria o Supervised Fine Tuning. Mas aqui eu quero que vocês entendam um pouco das características desse cara. Então vamos começar vindo aqui e perguntar para ele, quanto é 2 mais 2? Se vocês perguntarem isso aqui para o chat GPT, ele vai dizer para vocês, a resposta é 4 e ponto. Não vai gerar mais nada. Mas esse cara daqui não funciona da mesma forma. Eu vou pedir para ele gerar para mim até 128 tokens. Vamos ver o que acontece. Quanto é 2 mais 2? Ele gerou uma coisa que não faz nenhum sentido.

**[01:38]** Anti-spam, css, dicionário informal. Não faz nenhum sentido isso que ele gerou aqui agora. Vamos gerar de novo. Quanto é 2 mais 2? 2 mais 2 is how much? Quanto é 3 mais 2? 3 mais 2 is how much? Quanto é 3 mais 3? 3 mais 3 is how much? Reparem que cada vez que a gente está colocando a mesma pergunta, em primeiro lugar, ele gera coisas diferentes entre si. Mais uma aqui que também não faz sentido. Anti-spam, movimento 2002, o basta. Talvez ele tenha encontrado esta pergunta aqui em algum livro que ele leu da internet, algum pdf que ele leu, alguma coisa na qual esta pergunta aqui, quanto é 2 mais 2, era precedida por essas outras aqui. Então ele encontrou um trecho da internet, um livro que ele leu, que quanto é 2 mais 2?

**[02:26]** Isso fechou um texto qualquer. E os textos que vinham a seguir era isso. Isso aqui, galera, é um modelo capaz de simular o que ele viu na internet. Ele é apenas um simulador de tokens que está imitando coisas que ele viu por aí nesse grande conjunto de dados de treino dele. Mas ele ainda não é um assistente. Ele não tem capacidade de nos assistir como um modelo de inteligência artificial. Agora vamos brincar mais um pouquinho. Vamos pegar aqui um documento comum, por exemplo, Zebra, da Wikipedia. É um documento, provavelmente ele deve ter visto isso aqui várias vezes. A Wikipedia ele deve ter utilizado um milhão de vezes. Eu vou colocar até aqui, todo esse trecho aqui, Tree Groups Been. Eu vou colocar em inglês porque eu acho que ele deve ter visto mais isso ao longo do dado de treino dele. Vou voltar para esse modelo base aqui e vou colocar todo esse trecho aqui. Girou um texto qualquer ali.

**[03:18]** Reparem que como esse conjunto de texto aqui é muito comum. Ele é capaz de repetir a Wikipedia perfeitamente. Eu vou até colocar de novo para a gente ver se ele se comporta da mesma forma. Mesma coisa. Então repara que como esse documento, essa sequência de caracteres aqui é muito mais específica e é de um conjunto de dados de muito mais valor, que é a Wikipedia, ele foi capaz de outputar perfeitamente o que ele leu aqui na Wikipedia. Então de novo, isso aqui é um grande simulador da internet. Isso que é o nosso modelo base. Agora esse modelo base que a gente está brincando aqui no Hyperbolic, o Meta 3.1, ele foi apresentado nesse paper aqui, que é um da Meta.

**[04:06]** Está aqui, modelo de 405B. Eu acredito que seja isso. Ele foi publicado em julho de 2024. Então todas as informações que são posteriores a isso, ele não vai saber. Então por exemplo, se eu entrar na Wikipedia, e eu vou entrar nos Estados Unidos, porque em inglês é onde eles mais têm informação. E vamos ver a eleição de 2024, que aconteceu em novembro de 2024, e copiar esse trecho de código aqui. A próxima palavra é Dan Phillips of Minnesota. Vamos ver o que ele vai dizer. Ele até acertou um pedacinho, Dan Phillips, em Democratic primaries. However, in October 2054, Biden died in a stroke of water, while military...

**[04:57]** Nossa! Ele ainda previu que o presidente dos Estados Unidos teria morrido. Nossa, que viagem. Não, está vivo ainda. Ou seja, isso aqui, galera, que ele colocou aqui, ele previu um pouquinho, e depois ele ainda fez uma predição, fez uma informação totalmente de mentira, totalmente inverídica, sobre fatos que ele ainda não viu, é o que nós chamamos de alucinação. Em alguns casos, os modelos, eles, por não terem acesso a esse conjunto de dados aqui, eles começam a gerar textos que, quando a gente lê, a princípio, fazem sentido, mas são completamente inverídicas. Então, essa aqui é uma das características mais marcantes dos modelos de linguagem e que vem tentado ser combatido pelas principais criadoras aqui de diferentes formas para poder evitar esse tipo de problema, que é modelos alucinarem e gerarem coisas como essas.

**[05:48]** Só que uma outra característica bem legal que os modelos base tem e que vocês vão ver é que, ao explorar essa característica que eu vou apresentar, isso aqui vai possibilitar que eles se comportem como assistentes e agentes, é o que nós chamamos de in-context learning. Seria um aprendizado dentro da própria janela de contexto. É simplesmente uma sequência de palavras e a forma como eu estruturo a minha comunicação com ele, que ele é capaz de conseguir entender as relações de contexto e eu consigo guiar a forma como ele vai se comportar. Deixa eu dar um exemplo. Vamos colocar aqui, gato, cat, cachorro, dog, água, water, abacaxi, ou seja, eu coloquei um padrão.

**[06:42]** Palavra em português com interrogação servido da resposta em inglês. Palavra em português e interrogação seguido da tradução em inglês e assim por diante. Vamos colocar uma outra, vamos ver se a gente consegue fazer com que ele traduza isso para a gente. Funcionou. Ele conseguiu aqui gerar um trechinho da tradução. Aqui ele começou a viajar na maionese. Mas reparem que simplesmente por eu induzir o prompt de uma certa forma, esse modelo aqui conseguiu se comportar e entender o contexto, a forma como a palavra, a estrutura de palavras estava sendo gerada e gerou uma resposta que fazia sentido nessa lógica. Mas como é que a gente pode pegar isso aqui e transformar ele em um assistente útil para a gente? A gente poderia chegar aqui e colocar algo do tipo assim. How are you?

**[07:28]** Assistant. I'm fine. How can I help you today? Human, por exemplo. Não consigo lembrar meu nome. I cannot remember my name. Can you help me? Check your ID. Your name will be there. Estou simulando uma conversa qualquer aqui entre um humano e um assistente e eu poderia colocar uma pergunta qualquer aqui.

**[08:20]** Where is the capital of France? Agora reparem o que vai acontecer. Ele veio aqui e já inventou na verdade uma resposta do assistente. A capital da França é Paris. Claro, aqui ele seguiu inventando uma possível pergunta do humano. Mas reparem que esse modelo aqui provavelmente não deve ter visto essa conversa aqui na internet, mas ele por em context learning conseguiu entender que um assistente de repente daria essa resposta aqui e inclusive acertou a resposta, a pergunta, porque ele contém essa informação aqui no seu banco, nos seus parâmetros. Todo esse conhecimento está lá da forma como a gente chama de conhecimento paramétrico que a gente ajustou lá.

**[09:08]** A gente fez o tuning dos elementos da capa e do modelo, todos aqueles bilhões de parâmetros e ele contém agora essa informação aqui dentro e a gente conseguiu tirar do modelo uma resposta, tirar esse comportamento de assistente simplesmente introduzindo aqui um prompt de uma forma adequada. Esse comportamento aqui que vocês viram agora é o que vai guiar a próxima etapa do treinamento desses modelos que é transformar esse simulador de internet que contém todo o conhecimento teórico sobre a raça humana, vamos dizer assim, em um assistente genuinamente útil. E é isso que a gente vai explorar na próxima aula.

---

← [Terceira etapa – Realizando o pretraining](../m02-como-treinar-uma-llm/as19-m02-a03-terceira-etapa-realizando-o-pretraining.md) · [Quarta etapa – O Supervised Fine-Tuning](../m02-como-treinar-uma-llm/as19-m02-a05-quarta-etapa-o-supervised-fine-tuning.md) →
