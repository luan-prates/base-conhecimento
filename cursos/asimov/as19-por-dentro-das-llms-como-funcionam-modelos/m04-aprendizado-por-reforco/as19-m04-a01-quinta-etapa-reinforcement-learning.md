---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Aprendizado por reforço"
aula: 1
titulo: "Quinta etapa – Reinforcement Learning"
duracao: "06:21"
status: transcrita
conteudo_id: 65450
video_id: "0f83ada0-ffbd-4f28-9859-9d4ae50866af"
temas: []
---

# Quinta etapa – Reinforcement Learning

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Aprendizado por reforço](as19-m04-aprendizado-por-reforco.md)

← [Quiz 2](../m03-aprimorando-uma-llm/as19-m03-a03-quiz-2.md) · [DeepSeek, AI Leaderboard e fechamento](../m04-aprendizado-por-reforco/as19-m04-a02-deepseek-ai-leaderboard-e-fechamento.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** Então, nesse momento, a gente já conseguiu sair daqueles dados cruz da internet, treinar um modelo capaz de imitar e replicar o conteúdo que existe dentro da internet e, através do in-context learning, a gente conseguiu desenvolver uma técnica para poder fazer com que esse modelo se comporte também como um assistente. E, nesse ponto aqui, a gente já conseguiria desenvolver inteligências artificiais super inteligentes. E os pesquisadores, desenvolvedores de inteligências artificiais, todas as vezes que surge um novo modelo, devem ter visto em algum lugar uma tabelinha como essa. Eles comparam diferentes modelos de outras empresas ou mesmo os seus próprios modelos utilizando essas métricas que estão aqui. E o que seriam essas métricas? São diferentes provas que a gente aplica nos modelos. Então, por exemplo, esse primeiro aqui, MMLU, Massive Multitask Language Understand.

**[00:47]** É um benchmark, teste de desempenho, usado para avaliar as capacidades dos modelos de linguagem e uma variedade de tarefas e domínios. Então, basicamente, um quiz que eles aplicam para os modelos e medem a pontuação deles. E esse quiz aqui reflete o quão bem ele vai em diferentes áreas. E o que acontece? Todos esses indicadores que estão aqui de perguntas e respostas, saber, de repente, falar as características técnicas da Zebra, que nem eu tinha comentado antes, ou recitar informações que eles viram na internet, os modelos são muito bons. Um modelo, por exemplo, aqui relativamente pequeno, que é o LLAMA13, 70 bilhões de parâmetros da meta, que é um modelo que roda nesse meu computador aqui, consegue pontuar com notas acima de 80 em alguns desses testes. Só que esses modelos, no geral, vão muito mal em uma categoria que a gente chama STEM. Seriam Ciência, Tecnologia, Engenharia e Matemática. Ou seja, perguntas que envolvem cálculo, que envolvem um raciocínio lógico.

**[01:35]** Reparem aqui o quão pior o LLAMA, por exemplo, que performa em matemática quando comparado com perguntas gerais. O mesmo vale para os outros modelos. Porque essa classe de problemas aqui representa um outro grau de dificuldade para os modelos de linguagem, que a arquitetura do Transformer não foi bem feita para isso. Então, foi para tentar melhorar os indicadores nesse tipo de áreas aqui, em raciocínio lógico, no geral, que os pesquisadores desenvolveram uma última etapa de treinamento chamada Aprendizado por Reforço. Na verdade, essa técnica já existe, já é uma área conhecida dentro do campo da inteligência artificial, mas eles a adaptaram para treinamentos de redes neurais. E qual é a intuição da coisa? Se a gente pensar em nós, seres humanos, pegar um livro de matemática qualquer aqui, quando a gente aprende, a gente pode dizer que existem três tipos de aprendizados. O aprendizado teórico, que é a gente pegar um livro de matemática e ler aqui a teoria por trás de algum conceito novo que a gente está estudando.

**[02:28]** Estudo teórico, no geral. A gente aprende observando como outras pessoas resolvem exercícios práticos do ponto de vista da matemática. Então, eu poderia olhar aqui como o meu professor resolveu alguma questão aqui, um sistema de equações. Como é que ele resolveu essa outra questão? Qual foi o passo a passo dele? Mas existe uma terceira etapa, que seria nós, por conta própria, pegarmos esses exercícios e tentarmos nós mesmos fazer. E se a gente fosse fazer um paralelo, ler toda a teoria é o que o modelo de linguagem fez na primeira etapa, quando ele simplesmente leu toda a internet e ficou decorando todos aqueles textos, as previsões de tokens baseados nos tokens passados. A segunda etapa, quando a gente montou conversas entre humanos e assistentes, é como se a gente estivesse mostrando para ele como ele deveria se comportar. Seria essa segunda etapa aqui dele imitando o nosso comportamento em relação a problemas práticos.

**[03:18]** E isso seria basicamente um modelo treinando sozinho, sem nós estarmos supervisionando ele. E como é que isso funciona? Então, eu vou voltar para o nosso problema anterior lá das maçãs e das laranjas. Eu vou perguntar para vocês. Antes, eu imagino que tenha ficado claro pela explicação que eu dei do porquê que este exemplo aqui, essa sequência de tokens, nós, como seres humanos olhando, dá para entender o porquê que isso aqui é melhor do que isso aqui. O modelo tem muito mais probabilidade de acertar emitindo uma sequência de tokens como esse do que esse. Agora eu pergunto para vocês, e se o modelo oitiputasse essas quatro linhas aqui? O que é melhor? Qual ele tem mais probabilidade de acertar? Será que é uma cadeia grande de texto onde as informações estão claras umas embaixo da outra? Ou será que ele consegue entregar boas respostas sendo mais conciso como essa? Claro que para nós, seres humanos, isso aqui parece muito melhor do que isso aqui.

**[04:05]** Tem mais informação aqui. Mas a cognição do modelo é outra. Ele vê os números, esses prompts aqui, através dessa forma, através desses números. Então, a questão é que nós não sabemos. Eu não consigo dizer para o modelo a priori o que é melhor e o que é pior. Então é difícil eu, enquanto ser humano, desenvolver um conjunto de dados que eu quero que ele mimetize, porque a gente vai limitar ele ao nosso entendimento sobre a coisa. E nós não entendemos claramente como é a cognição dele. Então foi para isso que os pesquisadores desenvolveram uma técnica na qual o modelo possa treinar por conta própria sem que nós, seres humanos, precisamos ler e ficar dando pitaco sobre a coisa. Não, ele vai descobrir por conta própria o que ele tem que fazer para resolver esses problemas. Então, como que funciona a lógica do treinamento por reinforcement learning? Imagina que a gente pega uma série de perguntas como essa das maçãs e das laranjas, que tem uma característica lógica de cálculo que envolve o que o modelo reflita para poder chegar em uma boa resposta.

**[04:58]** E, como você sabe, os modelos são probabilísticos. Então, se eu jogar a mesma pergunta dez vezes para ele, ele vai gerar dez respostas diferentes. Então, eu poderia montar um banco gigantesco de perguntas. E para cada uma dessas perguntas, vamos supor que a gente comece aqui com a pergunta número um, eu peço para o modelo gerar dez respostas diferentes, como essas que a gente está vendo aqui embaixo. O primeiro passo que a gente vai fazer é observar quais respostas ele errou. Então, suponha que ele erre cinco delas e acerte outras cinco. A gente vai pegar apenas as respostas certas e a gente vai elencar as que menos gastaram tokens. Então, a gente poderia pegar, por exemplo, essa aqui, essa aqui e essa aqui. E essas respostas aqui, que foram corretas, onde ele acertou e gastou pouco tokens, a gente vai montando um novo conjunto de treino, que eu quero que ele repita cada vez mais isso aqui.

**[05:56]** Porque nós não sabemos o que está acontecendo aqui, aqui dentro, mas a gente julga, além de acertar, ele foi eficiente na hora de expressar o seu raciocínio. Então, a gente diz, modelo, não sei o que você fez aí, mas faça mais disso. Essa é a lógica dessa terceira etapa de treinamento por reinforcement learning, é montar um grande conjunto onde o modelo treina por conta própria e executar esse novo treinamento, esse novo ajuste dos parâmetros da rede para que ele repita mais aquilo.

---

← [Quiz 2](../m03-aprimorando-uma-llm/as19-m03-a03-quiz-2.md) · [DeepSeek, AI Leaderboard e fechamento](../m04-aprendizado-por-reforco/as19-m04-a02-deepseek-ai-leaderboard-e-fechamento.md) →
