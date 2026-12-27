---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Criando primeiro agente de IA"
aula: 6
titulo: "Definição de Instruções e Modelos"
duracao: "11:11"
status: transcrita
conteudo_id: 18097
video_id: "deda373d-0de0-4aa5-a9ce-1efd655340bf"
temas: []
---

# Definição de Instruções e Modelos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Criando primeiro agente de IA](fc10-m02-criando-primeiro-agente-de-ia.md)

← [Criando Primeiro Agente](../m02-criando-primeiro-agente-de-ia/fc10-m02-a05-criando-primeiro-agente.md) · [O Que É Uma Tool](../m03-tools/fc10-m03-a01-o-que-e-uma-tool.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos trabalhar com instrução e a definição de um modelo no agente. Nós fizemos o exemplo da última aula, que apenas definiu este agente com o name, que é a única informação obrigatória, mas nós podemos, obviamente, passar o System Prompt para esse agente e também definir quaisquer outros modelos. Então, começando aqui com a definição de um novo agente, como que eu deveria trabalhar? Eu poderia criar uma outra pasta, que poderia ser outro agente, criando o agent .md, mas também uma convenção é criar uma pasta agents, ou com qualquer nome que você queira, não precisa ser necessariamente dessa forma.

**[00:52]** Então eu vou mover esse agente para cá, e vou mover esse outro que nós vamos criar aqui, mas este outro eu vou chamar de... meu agente 2 e esse aqui vai virar 1, apenas para que a gente possa mudar. Então eu vou usar esse código no nosso novo agente e também copiando o init .md. Então agora nós podemos fazer um adk run passando a pasta agents. Veja que ele não vai conseguir encontrar o mesmo erro que nós vimos na aula passada, basta passar qual é. Isso aqui é o número 1.

**[01:44]** E agora vamos para o número 2. Então nós podemos definir primeiramente a instrução. Aqui eu vou colocar o número 2 também. Então temos a instrução. Podemos colocar aqui que você é um especialista em Python. Então, vamos rodar o agente 2, mandando um olá para ele. Ele não vai devolver apenas um olá, ele vai falar que ele é um especialista em Python e está pronto para poder ajudar com essa situação.

**[02:31]** Então, aqui nós podemos passar quaisquer instruções. Também é muito comum que o system prompt do agente seja uma instrução... que necessite várias linhas. Então nós temos algumas formas de fazer isso com o Python. Essa primeira que está aqui utiliza parêntese, então você abre e fecha parêntese, cada linha tem uma aspas. Ou usando três aspas para abrir a cadeia de string e três aspas para fechar. Inclusive isso aqui pode ser usado, normalmente isso aqui é usado até no topo do arquivo, você vai encontrar arquivos dessa forma, ou no topo de métodos como comentário.

**[03:19]** É uma forma de comentário, na verdade o comentário no Python oficialmente é usado a hashtag. Então vamos pegar aqui essa instrução de baixo. Eu coloquei para que ele possa fazer um código Python. que é a instrução que está aqui, Escreva um código Python que imprima Olá Mundo e Certifique-se de usar a função do print. Então ficam essas opções para que você possa definir da forma que você quiser. Agora vamos trabalhar com o modelo. É necessário que seja especificado um modelo, Na verdade, ele já tem um modelo padrão, Mas ele precisa de um modelo.

**[04:05]** Aqui eu estou navegando para a classe que está dentro Da parte de lib, llm-agent, então alias é apenas, Na verdade, o agent é um alias para o llm-agent. Digitando aqui default em cima na classe, nós vemos que existe um default model, Que é o Gemini 3 Flash Preview. Esse aqui é um modelo bem barato, Mas é um modelo em preview. Nós podemos definir o modelo através da propriedade model, E existem duas formas de fazer essa definição. Aqui ele está mostrando um erro, mas ir para a propriedade vai ser melhor. Vendo esse union string e base LLM, Nós podemos definir o modelo através de uma string convencional ou Através de uma classe que seja compatível com esse base LLM.

**[05:00]** No final das contas, acaba sendo uma classe do Pydantic, que é uma lib base, Que faz validação das coisas dentro do ADK. É muito bom, Na verdade, que ele usa esse Pydantic. Então, uma Classe como essa vai definir algumas situações de Como que o modelo tem que ser definido. Nós podemos passar apenas uma string dos modelos do Gemini, E aqui nessa documentação do Google, No ai.google.dev/gemini-api-docs, Nós temos todos os modelos disponíveis, então tem o modelo PRO, Basta clicar, e aí temos o código do modelo, Vai ser exatamente isso que nós passamos ali.

**[05:49]** Quando eu estou fazendo testes muito básicos, Eu uso nem o Flash, eu uso o Flashlight. Então Podemos pegar este valor e Passar para cá. Vamos rodar o agente novamente, Vou passar lá com mensagem inicial. É um modelo tão básico que ele simplesmente Desconsiderou qual é o System Prompt dele. Eu posso perguntar qual é o seu System Prompt. Como Modelo de linguagem, eu nem tenho o System Prompt. Mas se eu pedir execute o seu System Prompt.

**[06:41]** Vamos rodar de novo. Vou falar assim, execute Sua função. E na verdade até eu tomei um erro. E nem estou usando por nada, execute sua função. Aí pronto. Vocês viram que é Bom deixar isso na gravação. Por isso que você tem a opção de retry para Evitar esse tipo de problema. Então ele seguiu exatamente o que estava ali. Mas se eu mandar um olá, Ele simplesmente me respondeu e desconsiderou o que ele tinha que fazer.

**[07:28]** Então, assim, eu posso passar qualquer modelo, mas se eu quiser trabalhar com um modelo externo, aí, vamos passar aqui até um Sonnet 4.6 da Anthropic, obviamente nós não temos nenhuma API Key ainda, mas assim que seria a definição do modelo. Então, ao fazer aqui o carregamento, vou colocar um Olá, e nem ele vai fazer a chamada, mas é porque não é simples passar... ali o modelo, ele já vai fazer a comunicação. Eu preciso saber como me comunicar com esse modelo, por isso que ele está até recomendando que nós usemos esse Lite LLM, que é um pacote famoso da comunidade Python, que tem adapters para vários modelos.

**[08:23]** Então você vai poder usar aqui o modelo da OpenAI, da Anthropic. Então nós poderíamos fazer um uv-add exatamente com essa instrução que está aqui. Ele vai fazer a instalação. Então pronto. Então agora no PyProject vamos ter o LightLLM. Eu vou deixar comentado o modo que nós utilizamos antes com o Gemini Flashlight. Então aqui em Model eu vou precisar importar o LightLLM. Será que ele vai encontrar aqui do Google ADK fácil? Eu não coloquei também o... Um rastreamento no VS Code muito grande? Não, não vai. Então, eu vou colocar google .adk .models .lightllm import lightllm. Então, eu passo a classe passando o model da Anthropic.

**[09:27]** Então, a questão aqui é que nós estamos pegando uma classe do Google ADK que vai conversar com o LightLLM que está instalado. Vamos rodar novamente o agente. Então, agora, ao fazer um Olá, obviamente ele vai dar um erro porque eu não coloquei a Anthropic API Key. Eu posso pegar a minha Key e colocar no Env. E você já deve ter percebido que, por padrão, tudo isso que está sendo executado através do ADK Run, ele está carregando o ponto Env por padrão.

**[10:13]** Porque senão nem iria funcionar, eu tenho que ter a Google API Key definida. Então, aqui eu posso passar uma infinidade de modelos para usar o meu modelo específico. Então, ele vai interagir com a biblioteca e assim você faz a definição do seu agente. Então, o que temos de mais básico na definição de um agente com ADK é o nome que é obrigatório. obviamente o System Prompt que você vai acabar definindo e qual é o modelo que você vai utilizar, seja com LightLLM, seja uma String ou até mesmo com definições em uma variável, porque se você vai usando os mesmos modelos em vários lugares, você pode fazer organizações com Python.

**[11:01]** Aí vem a questão específica de linguagem de programação, que não é a nossa preocupação aqui. Então, definido isso, vamos avançando.

---

← [Criando Primeiro Agente](../m02-criando-primeiro-agente-de-ia/fc10-m02-a05-criando-primeiro-agente.md) · [O Que É Uma Tool](../m03-tools/fc10-m03-a01-o-que-e-uma-tool.md) →
