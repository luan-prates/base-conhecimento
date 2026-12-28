---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Chains e processamento"
aula: 2
titulo: "Chains como decorators"
duracao: "08:55"
status: transcrita
conteudo_id: 16529
video_id: "060e8b0c-7bf3-4384-bbf8-b68222cbd23c"
temas: []
---

# Chains como decorators

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Chains e processamento](fc18-m04-chains-e-processamento.md)

← [Iniciando com Chains](../m04-chains-e-processamento/fc18-m04-a01-iniciando-com-chains.md) · [Runnable Lambdas](../m04-chains-e-processamento/fc18-m04-a03-runnable-lambdas.md) →

## Material complementar

### 2-chains-com-decorators.py


```python
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.runnables import chain
from dotenv import load_dotenv
load_dotenv()

@chain
def square(input_dict:dict) -> dict:
    x = input_dict["x"]
    return {"square_result": x * x}

question_template = PromptTemplate(
    input_variables=["name"],
    template="Hi, I'm {name}! Tell me a joke with my name!"
)

question_template2 = PromptTemplate(
    input_variables=["square_result"],
    template="Tell me about the number {square_result}"
)

model = ChatOpenAI(model="gpt-5-mini", temperature=0.5)

chain = question_template | model
chain2 = square | question_template2 | model

result = chain2.invoke({"x":10})
print(result.content)
```

## Transcrição

**[00:01]** Bom, pessoal, agora que você já teve a sua primeira experiência com chains, você vai perceber que o LangChain tem algo bem interessante, tá? Deixa eu duplicar esse arquivo aqui pra gente, tá? E isso aí significa o quê? Chains com decorators, tá? O que acontece? Quando você está trabalhando ali, muitas vezes o que você vai fazer é criar métodos, criar funções, porque você não vai colocar tudo isso num código. Então, é muito comum eu fazer o quê? Eu criar métodos, eu ter classes, e muitas vezes essas classes vão representar um chain ali pra mim. Pra eu conseguir deixar isso mais flexível, o que eu posso fazer aqui nesse caso? Eu posso simplesmente criar um chain. Então, eu posso fazer o seguinte, eu posso criar uma função, e essa minha função vai ser algo do tipo, eu vou imaginar que eu quero pegar a raiz quadrada, qualquer coisa desse tipo. Então, vou colocar square, onde eu vou receber um x, que é um inteiro, e ele vai retornar um inteiro pra mim, e aqui ele vai dar um return x vezes x. Beleza? Agora, como que eu consigo fazer com que isso aqui pra mim vire um chain, de forma geral? Na realidade, é bem simples. Basta, aqui em cima, eu importar e colocar essa anotação com chain, tá? E, como ele não apareceu aqui pra mim, agora ele completou. E eu tenho que importar lang chain, mas aqui que eu falei pra vocês, galera, que vocês têm que tomar cuidado em relação aos pacotes. O pacote de chains, nesse caso, a gente pode utilizar, porque ele é anotação, é a lang chain core.runnables.

**[01:59]** Import runnables, import chain aqui pra mim. Então, é esse cara aqui que a gente tem que se ligar. Então, quando eu coloco esse chain aqui, as coisas acabam ficando um pouco mais simples. Por exemplo, vão imaginar que eu quero executar isso aqui como um determinado chain, ou seja, tudo que é um runnable eu consigo dar um invoke, tá? Então, se eu consigo dar um invoke, eu consigo trabalhar ali de diversas formas ali para mim. Então, eu consigo, por exemplo, pegar o resultado de uma coisa, colocar em outra coisa e coisas desse tipo. Como que eu consigo mostrar que esse chain aqui, na realidade, ele funciona? Porque ele tem um invoke. Então, se eu conseguir botar ele aqui, por exemplo, result, é igual a square.invoke de 10. Então, se eu der um print aqui para mim no resultado, você vai perceber que eu tenho, no final das contas, a minha execução aqui. Então, raiz quadrada de 10 é 100 aqui para mim.

**[03:13]** Agora, dando um CTRL Z aqui, olha por exemplo como é que eu consigo aplicar isso na LLM de forma geral. Eu posso, por exemplo, colocar alguma coisa do tipo eu posso pegar, vou criar mais uma question template aqui pra mim, vamos nessa, question template 2, e eu vou colocar compute variables aqui, eu vou chamar ele de square result, e aqui eu vou falar Diga-me sobre o número square result. Ou seja, basicamente, esse meu template vai ser um prompt chamado me fale sobre o número e aqui vai ser o número 100, por exemplo. Então, eu tenho o meu question template. Então, olha só o que eu posso fazer agora. Eu posso pegar, por exemplo, vou criar um chain número 2 e eu vou falar que esse chain número 2, no final das contas, ele vai pegar o chain chamado square, Legal? E o que acontece? Esse chain aqui, square, de forma geral, ele vai fazer o seguinte, ele vai jogar isso para o meu question template 2 e esse cara eu vou jogar para o model. Então, é basicamente isso que eu estou fazendo. E agora, olha só que interessante, deixa eu comentar esse cara aqui por enquanto. E eu vou fazer o seguinte, agora eu vou dar um chain 2, vou pegar um chain 2,

**[05:06]** ponto invoke e aqui eu vou ter que passar alguma coisa e o que eu vou passar aqui no meu invoke no final do dia eu vou passar o meu square result tá e o meu square result no final das contas vai ser a na realidade eu vou passar isso eu vou passar o meu Na realidade, nada disso. Na real, o que eu tenho que fazer é o seguinte. Eu posso colocar aqui o resultado como square result, que é igual a x vezes x. E, agora, eu não preciso nem formar o square result aqui. Por quê? Vamos lá, para você entender.

**[05:55]** Quando eu dou um chain2 invoke, ele vai receber, ele vai pegar e vai executar o square. O square vai retornar esse dicionário aqui chamado squareResult. Esse valor vai ser passado de squareResult para o QuestionTemplate2, que tem o squareResult. aí ele vai executar esse cara, ou seja, vai formatar esse template com o resultado e vai gerar para o modelo fazer a chamada. Então, a única coisa que eu preciso fazer é passar o valor de x, que é utilizado aqui no meu chain, esse x vai retornar automaticamente a esse dicionário que vai para a question2.template e vai pegar essa parada para o modelo. Vamos fazer esse exemplo aqui, ver se esse cara funciona.

**[06:41]** Vou colocar Python, dois chains aqui pra mim e vou executar. Opa, pera um pouquinho. O que eu fiz de errado aqui? Ah! Ele tem que retornar como um dicionário. Pera aí. Opa! Ah, claro, eu não posso botar um inteiro se ele vai entrar como dicionário. Então, eu tenho que colocar esse cara entrando como dicionário, aí eu posso chamar esse... deixa eu colocar assim, input x ou input dict aqui, somente para ficar mais fácil para a gente entender. Eu falo que x é input dict, e aí eu retorno o meu dicionário agora aqui. Acho que agora funciona. Vamos lá. Bom, aparentemente funcionou, porque senão ele já teria dado erro aqui pra gente. Então, vamos lá. Eu vou ter que começar a botar limitação de token pra ele não demorar muito, porque ele fica escrevendo textos muito grandes aqui pra gente.

**[07:45]** E prontinho! Por que ele demorou? Porque ele escreveu um monte aqui pra gente. Então, ele falou... Olha só que legal, galera. Então, se você perceber, olha só como é que... Ele até criou um square root aqui pra gente, que é o que eu nem queria. Não sei por que ele criou aqui. É a coisa do... cursor aqui pra gente. Mas se você perceber, galera, olha como é interessante. Então eu posso criar classes, métodos, funções, que são chains, que vão nos ajudar a enviar, né? todas essas informações para um determinado pipeline. E aí a gente consegue ter esses tipos de resultado de uma forma realmente bem simples aqui para a gente. Fechou? Então, agora você aprendeu a trabalhar com chains e decorators, e agora você já começa a ter inúmeras possibilidades para fazer chamadas de modelo, deixar as coisas cada vez mais dinâmicas, incluindo criando métodos das suas classes com as suas regras de negócio e etc.

**[08:53]** Fechou? Então é isso aí.

---

← [Iniciando com Chains](../m04-chains-e-processamento/fc18-m04-a01-iniciando-com-chains.md) · [Runnable Lambdas](../m04-chains-e-processamento/fc18-m04-a03-runnable-lambdas.md) →
