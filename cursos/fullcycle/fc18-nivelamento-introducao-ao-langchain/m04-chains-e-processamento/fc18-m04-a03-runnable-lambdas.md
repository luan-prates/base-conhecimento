---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Chains e processamento"
aula: 3
titulo: "Runnable Lambdas"
duracao: "04:05"
status: transcrita
conteudo_id: 16530
video_id: "a04a0dc8-1326-490c-a401-54fb2d76b9e1"
temas: []
---

# Runnable Lambdas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Chains e processamento](fc18-m04-chains-e-processamento.md)

← [Chains como decorators](../m04-chains-e-processamento/fc18-m04-a02-chains-como-decorators.md) · [Criando Pipeline com mais etapas](../m04-chains-e-processamento/fc18-m04-a04-criando-pipeline-com-mais-etapas.md) →

## Material complementar

### 3-runnable-lambda.py


```python
from langchain_core.runnables import RunnableLambda

def parse_number(text:str) -> int:
    return int(text.strip())

parse_runnable = RunnableLambda(parse_number)

number = parse_runnable.invoke("10")
```

## Transcrição

**[00:01]** E pessoal, somente para complementar inclusive o vídeo anterior, tem algo bem interessante que você pode fazer para ajudar você a criar um chain, ter um runnable, algo que possa entrar no pipeline de um chain, mas que ele não seja, vamos dizer, um Chain como um Decorator, por exemplo, da vida. Aqui no exemplo anterior, a gente utilizou um Chain como um Decorator e tudo mais. Mas, muitas vezes, a gente não tem essa opção. Às vezes, você já tem uma classe pronta, você já tem suas regras de negócio, mas você gostaria muito de poder jogar isso aí para um Chain, como um Chain. Então, o que você pode fazer é fazer o seguinte, eu posso criar um Runnable, lambda.py. O que esse cara vai fazer? Ele vai me permitir pegar qualquer coisa e fazer com que ele vire um runnable para mim. Ou seja, isso vai fazer com que eu consiga colocar isso no meu pipe dentro de um chain.

**[01:07]** dentro de um Chain, não, dentro de um Pipeline. Dentro de um Chain que eu vou criar com diversos Runnables. Então, tudo que é um Runnable, você consegue colocar dentro de um Pipeline, que são vários caras que você pode executar. Então, aqui eu posso colocar from LangChain, core.runnables, runnable lambda aqui. Então, ele já importou. Eu vou criar algo bem simples somente para você entender que esse cara vira a possibilidade de você invocar ele. Então, eu vou dar um def, parseNumber, onde eu vou passar um text, que vai ser uma string, e eu vou ter que retornar um inteiro. Então, eu vou dar um return, e eu vou transformar esse texto, text.strip, aqui pra mim, strip, aqui pra mim, Esse cara. E agora, o que eu posso fazer? Eu posso pegar essa função e torná-la como um runnable. Como que eu faço isso no final das contas? É bem simples. Eu basicamente coloco parse, eu vou criar uma variável aqui que vai ser parse runnable, tá?

**[02:25]** que é igual a um runnable lambda de part number. Então, perceba, eu criei uma variável, essa variável virou um runnable lambda, ou seja, ele consegue... o que uma lambda faz? Consegue receber uma função, certo? Então, o que acontece? No runnable lambda eu informo qual é a função que eu estou querendo fazer esse cara virar um runnable. Então, a partir de agora, essa minha função, que não tem um decorator de chain, ela tem a possibilidade de ser chamada dentro de um chain, porque a gente fez um wrap nela utilizando um runnable lambda. E isso aí facilita bastante a nossa vida. Então, por exemplo, eu posso falar assim, eu quero ter um number, esse number é um parse runnable invoke 10 aqui pra mim.

**[03:15]** O que vai acontecer no final das contas? Eu vou ter esse resultado sendo executado pra mim com o valor de 10 no formato inteiro aqui pra mim. É basicamente essa a ideia. Então, se você não criou explicitamente um chain, não colocou um decorator e etc, mas você precisa que uma determinada função entre na jogada, você pode envelopar essa função com o runnable lambda por cima. Então, é basicamente essa ideia aqui para a gente. Então, fica aí como dica, porque nem sempre a gente pode utilizar tudo, a gente não pode sair modificando. Existem classes que a gente tem, que são antigas, mas às vezes a gente precisa mandar ela para algum chain. Fechou? Então, está aí uma forma de você conseguir trabalhar.

---

← [Chains como decorators](../m04-chains-e-processamento/fc18-m04-a02-chains-como-decorators.md) · [Criando Pipeline com mais etapas](../m04-chains-e-processamento/fc18-m04-a04-criando-pipeline-com-mais-etapas.md) →
