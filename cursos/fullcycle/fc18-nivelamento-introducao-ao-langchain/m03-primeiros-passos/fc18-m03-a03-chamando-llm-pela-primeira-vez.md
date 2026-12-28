---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Primeiros passos"
aula: 3
titulo: "Chamando LLM pela primeira vez"
duracao: "06:11"
status: transcrita
conteudo_id: 16526
video_id: "604518f4-637f-48cb-b06e-e94423a8c0c1"
temas: []
---

# Chamando LLM pela primeira vez

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Primeiros passos](fc18-m03-primeiros-passos.md)

← [Criando API Keys](../m03-primeiros-passos/fc18-m03-a02-criando-api-keys.md) · [PromptTemplate](../m03-primeiros-passos/fc18-m03-a04-prompttemplate.md) →

## Material complementar

### 1-hello-world.py


```python
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model_name="gpt-5-nano", temperature=0.5)
message = model.invoke("Hello World")
print(message.content)
```

### 2-init-chat-model.py


```python
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

gemini = init_chat_model(model="gemini-2.5-flash", model_provider="google_genai")
answer_gemini = gemini.invoke("Hello World")
print(answer_gemini.content)
```

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente já está aqui com a nossa API Key, a gente vai iniciar aqui, então, os nossos primeiros exemplos. Então, somente para a gente organizar aqui, tá? Alguns exemplos eu vou digitar do zero, alguns eu vou copiar e colar, dependendo do tamanho, da complexidade e tudo mais, tá? Mas vamos começar pelos fundamentos. Então, eu vou colocar fundamentos aqui para a gente, onde eu vou fazer o nosso primeiro Hello World com o LangChain, para que a gente comece a colocar o pé na água, tá? Então, eu vou colocar aqui, ó, hello, world.py, tá? Novamente, galera, Python é uma linguagem simples. Eu vou tentar ser o mais didático possível se você nunca trabalhou com Python, tá? Então, a primeira coisa que a gente tem que entender é que, nesse caso, o meu objetivo é fazer uma chamada no modelo da OpenAI. Então, o que eu vou fazer? Eu vou dar um from lang chain OpenAI import chat OpenAI. Aqui ele já citou o que eu estou querendo fazer. Daí, eu vou dar um from .env import .env. O que isso significa, galera? Esse .env vai ajudar a carregar minhas variáveis de ambiente. Então, eu vou dar um load .env aqui para mim. E agora que eu dou um load, ele vai carregar aquele meu .env ali. E agora, simplesmente, eu vou fazer a chamada para o meu modelo. Então, eu vou dar um model. Model é igual a chat.openai. Eu vou colocar aqui o meu gpt5 Nano aqui para mim, temperatura de 0,5 para ele ficar mais criativo, vou dar um message.

**[01:40]** Invoque hello world aqui pra mim e depois eu vou dar um print message.content. Então, basicamente, o que eu estou fazendo aqui é o seguinte, eu estancei o modelo falando que eu vou trabalhar especificamente com a OpenAI, passei o meu modelo, qual que eu quero, passei qual é a temperatura que eu vou utilizar e, obviamente, tem um monte de outros parâmetros. Se você quer passar, eu vou passar somente esses dois, é o que importa no momento. E agora eu vou executar meu programa. Eu vou dar um python um traço fundamentos, um helloWorld.py. Então, quando eu dou um Enter aqui para mim, ele vai chamar o modelo e vai responder o helloWorld aqui para mim, tá? Então, olha o que ele trouxe aqui. Hello, how can I help you today? If you are coding, have quick helloWorld examples in a few languages, tá? Então, pronto. Ele trouxe e a gente, então, tem o nosso primeiro exemplo que a gente utilizou aqui para conseguir trabalhar com o LangChain.

**[02:36]** Galera, falem bem a verdade. É simples, né? Eu acho que é uma boa camada de abstração que facilita muito a vida do que você ficar fazendo chamada REST e etc. para OpenAI. Mas a grande sacada aqui não é só fazer essa chamada, tá? O importante é você conseguir entender que a gente está trabalhando com camadas de abstração, tá? Uma outra coisa que eu vou criar aqui já nesse vídeo mesmo, nem que ele fique um pouquinho grande, vou criar um outro exemplo. que é um outro cara que se chama InitChatModel. Ele é como se fosse uma variação desse exemplo que a gente está fazendo. Por que eu estou dizendo isso? Porque ele vai usar um outro pacote, que é LandChain.ChatModels.import InitChatModel. O que esse cara faz aqui no final das contas? A gente pode carregar. Deixa eu carregar o meu .env.

**[03:40]** eu vou dar um load no meu .env aqui para mim, e agora eu posso carregar passando qual o nome do modelo, e ele vai chamar isso internamente. Ou seja, é como se você tivesse uma factory, e essa factory vai tomar todas as medidas para fazer a chamada, a instanciação, vamos dizer assim, do nosso objeto. Vamos trabalhar, por exemplo, com o Gemini. Então, eu vou colocar aqui, Gemini, é igual a init chatModel, tá? Deixa eu colocar aqui que eu não preciso passar API key, nada disso. Eu vou falar o model vai ser, eu nem preciso escrever dessa forma, eu posso colocar assim, gemini-2.5-flash, por exemplo, que é um dos modelos do Gemini. E aqui, o que eu vou fazer? Eu tenho que passar qual é o provider. Então, eu coloco aqui o model provider, E aqui, nesse caso, o Model Provider é o Google Gen AI, porque é esse cara que a gente instalou, certo? Então, esse é o cara que a gente está trabalhando. Uma vez que a gente fez isso, o que eu vou trabalhar? Basicamente, eu vou colocar a minha message aqui para mim. Eu posso colocar message ou vou colocar, assim, answer, gemini, que está escrito errado, answer, para ajudar, answer, answer gemini, e eu vou dar um gemini.evoke, hello world aqui para mim, e eu vou dar um print answer gemini content também. Então, agora, vamos rodar o nosso exemplo 2. Eu vou dar, então, python,

**[05:30]** 1, traço fundamentos, 2, init chat model. Vou dar um enter agora aqui e você vai perceber que ele acabou fazendo a chamada e agora por trás dos panos ele chamou o Google Gemini. Então, aqui galera, é uma boa forma de mostrar para vocês como consegue ser simples você trabalhar com o lang chain acabar com todas essas camadas de abstrações, porque se eu fosse fazer esses exemplos, eu iria ter que utilizar o SDK de cada um desses caras. Mas é dessa forma que a gente consegue trabalhar. Fechou? Próximo vídeo, a gente vai falar sobre um assunto muito importante, que são os nossos Prompt Templates. Então, vamos nessa!

---

← [Criando API Keys](../m03-primeiros-passos/fc18-m03-a02-criando-api-keys.md) · [PromptTemplate](../m03-primeiros-passos/fc18-m03-a04-prompttemplate.md) →
