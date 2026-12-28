---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Primeiros passos"
aula: 4
titulo: "PromptTemplate"
duracao: "08:59"
status: transcrita
conteudo_id: 16527
video_id: "ebba66af-421b-466e-af9c-88412bf73aec"
temas: []
---

# PromptTemplate

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Primeiros passos](fc18-m03-primeiros-passos.md)

← [Chamando LLM pela primeira vez](../m03-primeiros-passos/fc18-m03-a03-chamando-llm-pela-primeira-vez.md) · [Iniciando com Chains](../m04-chains-e-processamento/fc18-m04-a01-iniciando-com-chains.md) →

## Material complementar

### 3-prompt-template.py


```python
from langchain.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["name"],
    template="Hi, I'm {name}! Tell me a joke with my name!"
)

text = template.format(name="Wesley")
print(text)
```

### 4-chat-prompt-template.py


```python
from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

system = ("system", "you are an assistant that answers questions in a {style} style")
user = ("user", "{question}")

chat_prompt = ChatPromptTemplate([system, user])

messages = chat_prompt.format_messages(style="funny", question="Who is Alan Turing?")

for msg in messages:
    print(f"{msg.type}: {msg.content}")

model = ChatOpenAI(model="gpt-5-mini", temperature=0.5)
result = model.invoke(messages)
print(result.content)
```

## Transcrição

**[00:01]** Bom, pessoal, uma das coisas que é extremamente importante quando você está trabalhando com qualquer framework para você trabalhar com inteligência artificial, no final das contas, é trabalhar com prompts. Inevitavelmente, você vai ter o prompt que você vai passar para o seu modelo. O grande ponto é que você vai precisar de prompts que de forma geral, eles sejam dinâmicos, ou seja, você consegue substituir partes dele por variáveis. E o LangChain, ele tem um camarada chamado Prompt Templates, que eu vou mostrar aqui pra você. Inclusive, a gente vai usar ele bastante durante as nossas demonstrações aqui, tá? Então, eu vou colocar aqui, ó, Prompt Templates. Então, vamos lá. Eu vou colocar from LangChain, LangChain.prompt, import PromptTemplate aqui pra mim. Como é que funciona? Eu vou criar um template normal aqui pra mim, que vai ser um PromptTemplate. Nesse PromptTemplate eu vou passar as variáveis que eu quero, então eu vou colocar input verbos, e a primeira eu vou colocar name, E eu vou passar aqui o meu template, que é o meu conteúdo do meu prompt no final das contas. Então, eu vou colocar assim, ó... Hi, I am... Aí eu vou colocar meu nome. E eu vou colocar, tell me a joke with my name.

**[01:40]** Ok? Basicamente, isso que acontece e agora eu fecho esse cara. Então, se você perceber, eu posso carregar o meu prompt de onde eu quiser, eu posso download, eu posso carregar e o prompt template vai conseguir ver quais são as variáveis que eu tenho e ele vai substituir aqui para mim. Então, esse é o meu prompt template. Agora, como que eu consigo trabalhar? Basicamente, eu vou fazer o seguinte, eu vou dar um text vou dar um template.format name-john, eu vou colocar a name Wesley aqui pra mim. Então, quando eu fizer isso aqui, ele vai sair substituindo o Wesley nos lugares que tem name. E daí, se eu der um print no nosso text, o que você vai perceber é que você vai ter esse resultado. Então, eu vou dar um python um, aqui, prompt template, e você vai ver aqui, ó, Hi, I'm Wesley, tell me a joke with my name. Beleza? Então, isso aqui é uma forma bem simples de você trabalhar com prompt template, tá?

**[02:43]** O grande ponto é que na hora que você vai trabalhar com o Prompt Template, muitas vezes você quer trabalhar com um recurso um pouco mais avançado, principalmente quando você está numa conversação, ou seja, num chat. Então, eu vou chamar isso aqui de chatPromptTemplate.py. Eu coloquei alguma outra coisa errada no final, sem querer. .py, aqui para mim. E como é que vai funcionar esse cara aqui? Basicamente vai ser assim. from langChain.prompts import agora chatPromptTemplate, tá? Então vai ser um pouco diferente do que a gente fez até agora, tá? E também eu vou carregar o OpenAI aqui pra mim. langChain.openai e também eu vou carregar o meu from.env e vou dar também um load.env aqui pra mim. Agora que eu tenho esses caras, o que eu vou fazer? Eu vou fazer o seguinte, eu vou criar um prompt de chat, tá? Como é que funciona essa história? Como é que funciona? Então, eu vou colocar o seguinte, eu vou colocar assim, chat prompt é igual a chat prompt template.

**[04:01]** E aqui, eu vou fazer o seguinte, eu vou pegar esse chat prompt template a partir de mensagens que eu tenha. Quais mensagens que eu tenha? Então, vamos fazer o seguinte. Primeira coisa, eu vou criar aqui um system e esse system eu vou colocar assim. System, ou seja, um prompt do sistema, ou seja, um prompt global, e eu vou colocar assim, ó, You are an assistant that answers questions in a style.

**[04:49]** Então, é basicamente isso que eu estou falando para ele, que ele é um assistente e esse assistente me responde perguntas num determinado estilo. E eu vou ter aqui o user, e eu vou falar que o user tem a question. Legal? Então, é basicamente isso que acontece agora aqui pra gente. O que o prompt-template-chat e o prompt-template faz? A gente consegue colocar esse cara aqui, tanto o system. e tanto o user, aqui nessas minhas conversas. Imagine que isso é uma conversa aqui pra mim. E agora, o que eu posso fazer? Eu posso pegar as mensagens que estão no chat. Então, eu vou colocar assim, ó. Messages é igual a chat underline prompt, ponto format, messages, e aqui eu vou pegar todas as variáveis que eu vou colocar. Então, eu vou colocar style é igual a funny, e eu vou colocar question é igual, sei lá, who is Alan Turing?

**[05:58]** Então, é basicamente isso que eu fiz, ou seja, eu configurei que as minhas mensagens sejam formatadas dessa forma. E agora que eu tenho isso, o que eu posso fazer apenas para você entender como é que fica o print disso aqui? Eu vou fazer um loop aqui somente para você ver. For message in messages, eu vou dar aqui um print mensagem aqui pra mim, eu vou fazer até assim o seguinte, eu vou dar um print, a mensagem type e o content aqui pra mim, tá? E agora que eu tenho esse cara aqui pra mim, eu vou dar um... Ah, esse aqui já tá dando um print, né? Então, vamos rodar, eu vou dar um Python, um... Opa, perdão, deixa eu limpar. Python, um traço fundamentos, quatro chat prompt template.

**[06:51]** Então, agora você vai ver que ele imprimiu o system, you are in a system that answers questions in a funny style, human, who is Alan Turing? É basicamente isso que acaba acontecendo. Ou seja, ele transformou isso aqui, Opa, o WhatsApp não é mais importante do que essa aula, então vamos seguir, galera. Então, o lance é o seguinte, tá? Aqui é a forma de como a gente viu ele imprimindo esse chat. Então, perceba que ele formata esse nosso chat prompt no formato de mensagens de chat que o nosso modelo consegue receber, ou seja, que segue a interface da nossa chamada. Então, daqui pra baixo, o que eu posso fazer? Eu posso pegar aqui, ó, model, e eu posso colocar chat OpenAI, Temperatura igual a gente fez. Posso colocar aqui result, modo invokeMessages, e aqui eu posso dar um print result.content. Então, quando eu executar agora esse cara aqui... Então, vamos lá.

**[07:59]** Python, 1 traz fundamentos, 4 aqui para mim. Quando eu der um Enter aqui, olha só o que vai acontecer. Eu imprimi no loop o system e o user, que ele está trabalhando aqui, o Isallan Turing, e agora ele está fazendo a chamada ali para o LLM. E aqui, olha só o que aconteceu aqui para mim. ele respondeu sobre o Alan do Ring aqui pra mim, tá? Então, isso aqui que é um ponto, assim, bem importante pra você conseguir trabalhar. Fechou? Então, tá aqui mais um exemplo quando você consegue acumular mensagens de chat e você consegue que num chat inteiro, em todas aquelas mensagens no seu prompt, você consiga trabalhar com placeholders e ele faz essa substituição automaticamente pra gente.

**[08:49]** Fechou? Então, essa que é a grande ideia aqui do chat prompt template. É uma variação ali do prompt template pra gente. Fechou? Vamos nessa, galera!

---

← [Chamando LLM pela primeira vez](../m03-primeiros-passos/fc18-m03-a03-chamando-llm-pela-primeira-vez.md) · [Iniciando com Chains](../m04-chains-e-processamento/fc18-m04-a01-iniciando-com-chains.md) →
