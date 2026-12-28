---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Chains e processamento"
aula: 1
titulo: "Iniciando com Chains"
duracao: "04:56"
status: transcrita
conteudo_id: 16528
video_id: "33d9ffe7-e7a5-42e8-bedb-ff4f93c69ca4"
temas: []
---

# Iniciando com Chains

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Chains e processamento](fc18-m04-chains-e-processamento.md)

← [PromptTemplate](../m03-primeiros-passos/fc18-m03-a04-prompttemplate.md) · [Chains como decorators](../m04-chains-e-processamento/fc18-m04-a02-chains-como-decorators.md) →

## Material complementar

### 1-iniciando-com-chains.py


```python
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

question_template = PromptTemplate(
    input_variables=["name"],
    template="Hi, I'm {name}! Tell me a joke with my name!"
)

model = ChatOpenAI(model="gpt-5-mini", temperature=0.5)

chain = question_template | model

result = chain.invoke({"name": "Wesley"})
print(result.content)
```

## Transcrição

**[00:01]** Bom, pessoal, até o momento a gente conseguiu fazer a chamada de modelo e a gente conseguiu deixar os nossos prompts mais dinâmicos. Obviamente, no dia a dia, você não vai gerenciar prompts dessa forma como eu estou colocando. Existem muitas formas, muitas técnicas de gerenciamento de prompts, por isso que a gente tem, inclusive, arquitetura focada para a parte de IA, que engloba todos esses tipos de coisa. Agora, uma das coisas que o LengChain foi feito, e é o grande diferencial dele, são os nossos chains. Então, o que eu vou fazer aqui? Eu vou criar aqui chains e processamento, somente para a gente lembrar do que se trata esse cara aqui. Então, o que acontece é o seguinte, galera. Vamos iniciar com chains somente para vocês entenderem como é que isso aqui funciona. Então, eu vou colocar um traço, iniciando...

**[00:56]** com o chains.py. Como eu falei para vocês, chains são uma das coisas mais importantes aqui para a gente quando a gente está trabalhando ali, tá? Então, o que eu vou fazer? Eu vou pegar esse nosso chat prompt template, eu vou pegar até o exemplo do nosso prompt template aqui para ficar mais fácil para a gente, tá? Eu tenho o nosso prompt template, tenho aqui o Wesley e tudo mais, a única diferença que eu vou fazer agora, eu vou pegar aqui o meu chat OpenAI, Vou colocar aqui pra mim. Também vou precisar pegar o meu model. Aqui pra mim. Tô fazendo um Frankenstein aqui, galera. E agora que eu tenho o meu modelo aqui pra mim, tá? Do chat OpenAI e tudo mais, eu vou fazer o seguinte, eu vou criar um chain, tá? Ou seja, um chain é algo que encadeia uma coisa na outra, tá? Então, isso aí é uma das coisas importantes pra você saber. Então, qual que vai ser o chain que a gente vai encadear?

**[02:05]** eu vou pegar a minha pergunta, a minha question, vou chamar até aqui de question template. pra gente saber, e eu vou pegar o meu, minha question template, e vou jogar ele para que o nosso modelo receba, tá? Então, o que eu vou fazer? Olha só que interessante, galera. Eu vou criar um chain aqui pra mim, tá? Pra ele responder uma pergunta, tudo bem? E aqui eu vou colocar question template, que é a pergunta, e a entrada disso aqui, quer dizer, a saída do meu question template, que é esse cara, vai entrar nesse meu model aqui, tá? É basicamente isso que vai acontecer. Então, eu tenho esse chain. Então, uma vez que eu tenho esse chain, esse chain é um cara que a gente consegue chamar, ele é um runnable. Então, o que acontece é o seguinte, uma vez que eu tenho o meu chain, eu posso chegar e fazer assim, ó, result é chain.invoke, né? E eu vou, nesse caso aqui, colocar da seguinte forma aqui pra mim. Minhas variáveis são name, né? Então, eu vou falar que name é Wesley aqui pra mim, tá? Mas, eu vou até mudar. Eu vou fazer o seguinte. Não, tá bom. Invoke name Wesley. Perfeito. Então, o que ele vai fazer? Ele vai substituir o meu name aqui, com o valor de Wesley ali no meu template. Então, ele consegue jogar um cara de um lado para o outro. E aqui embaixo, eu vou dar um print no meu result.content aqui para mim. Vamos chamar esse cara e ver se ele está funcionando. Então, eu vou dar um python2 aqui para mim, vou dar um enter.

**[04:01]** Vamos ver se ele vai me contar uma piada aqui para mim, com o meu nome. E aqui ele trouxe, então, a minha piada. Nice to meet you, Wesley. Here are a few with your name. Pick your favorite. Daí ele colocou três piadas ali com o meu nome. Ponto. Basicamente, é isso que aconteceu. Mas perceba que eu consegui agora, através de um chain, injetar algo de um lado para o outro. E é assim que o LangChain brilha, vamos dizer assim. Então, eu posso criar diversas coisas que eu posso executar e eu posso compor essas coisas, saída de uma e entrada de outro, que nem a gente acabou fazendo aqui com os nossos Chains. Legal? Tem diversas formas de você criar os seus Chains. No próximo vídeo, a gente vai falar um pouquinho de Decorator, tá? Então, vai ser bem bacana. Vamos nessa!

---

← [PromptTemplate](../m03-primeiros-passos/fc18-m03-a04-prompttemplate.md) · [Chains como decorators](../m04-chains-e-processamento/fc18-m04-a02-chains-como-decorators.md) →
