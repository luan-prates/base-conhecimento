---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Chains e processamento"
aula: 4
titulo: "Criando Pipeline com mais etapas"
duracao: "10:21"
status: transcrita
conteudo_id: 16531
video_id: "8c288132-a11d-408e-931c-99835e903a45"
temas: []
---

# Criando Pipeline com mais etapas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Chains e processamento](fc18-m04-chains-e-processamento.md)

← [Runnable Lambdas](../m04-chains-e-processamento/fc18-m04-a03-runnable-lambdas.md) · [Iniciando com sumarização](../m04-chains-e-processamento/fc18-m04-a05-iniciando-com-sumarizacao.md) →

## Material complementar

### 4-pipeline-de-processamento.py


`````python
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

template_translate = PromptTemplate(
    input_variables=["initial_text"],
    template="Translate the following text to English:\n ```{initial_text}````"
)

template_summary = PromptTemplate(
    input_variables=["text"],
    template="Summarize the following text in 4 words:\n ```{text}```"
)

llm_en = ChatOpenAI(model="gpt-5-mini", temperature=0)

translate = template_translate | llm_en | StrOutputParser()
pipeline = {"text": translate} | template_summary | llm_en | StrOutputParser()

result = pipeline.invoke({"initial_text": "LangChain é um framework para desenvolvimento de aplicações de IA"})
print(result)
`````

## Transcrição

**[00:01]** E agora que a gente entendeu essa ideia geral de chain, vamos tentar criar algo um pouquinho mais bacana, com um pipeline mais, vamos dizer assim, mais cheio, com mais coisa que a gente possa colocar. Então, vamos ter um desafio aqui, deixa eu só renomear esse cara, porque eu não coloquei três na frente, só para a gente não perder. Então, o lance é o seguinte, galera. Eu vou criar um exemplo aqui, que vai ser um pipeline, de processamento. Ou seja, eu vou fazer um pipeline que eu vou trabalhar com bastante coisa aqui. Então, a primeira coisa que eu sei que eu vou utilizar vai ser o langchain.prompts, porque eu vou utilizar prompt template. Eu vou precisar também do chat.openai.

**[01:01]** Preciso do .env, mas eu vou precisar de outros caras aqui, tá? Deixa o meu cursor sair preenchendo, mas eu vou precisar também do str output parser, aqui também eu vou precisar. Então, é o lang chain core, output parser, esse cara, o .env, eu acho que estou com todos que eu preciso agora aqui. Então, o negócio vai ser o seguinte, pessoal. nós vamos criar dois... Nosso objetivo é duas coisas. A gente tem o objetivo de pegar algo e traduzir isso para o inglês. E depois que a gente traduz isso para o inglês, a gente vai pegar isso que a gente traduziu em inglês e vamos fazer um resumo em quatro palavras daquilo que foi traduzido em inglês. Então, a nossa ideia vai ser o seguinte. Eu vou criar um template, translate, que vai ser um Prompt Template, onde eu vou ter como input verbos, eu vou chamar isso aqui de Initial Text, daqui pra mim. E aqui embaixo, o que eu vou fazer? Eu vou colocar o meu template, e eu vou falar, Translate the following text to Portuguese, e eu não vou colocar português, eu vou colocar English.

**[02:26]** E aqui eu vou fazer até o seguinte, eu vou colocar um barra N aqui para ele pular, aqui para mim, e eu vou até colocar esse texto aqui para ele saber de qual texto eu estou falando depois. Mas é só um preciosismo no final das contas. E depois que eu fizer isso aqui, eu tenho que fechar essas chaves. Agora que eu tenho esse template para traduzir, eu vou criar um outro template para ele resumir. Então, template, summary, tá? Que é um prompt template, que vai ter input verbos, que vai ser o meu text, tá? E eu vou ter um template que eu vou falar, summarize the following text, Como eu não gosto quando eles ficam girando, eu falo em text em four words aqui para mim. E aí eu vou pegar o meu text aqui para mim, que eu mandei ele passar. Beleza? Estou mandando ele pular a linha aqui também.

**[03:43]** Então, é basicamente isso que eu estou colocando aqui para mim. O que mais que nós podemos ter no meio da história, eu acho que é isso. Então, eu tenho traduzir o texto em quatro palavras, e daí eu tenho o texto que eu vou colocar aqui para mim, e está de boas. Então, agora que eu tenho isso, eu vou fazer o seguinte, eu vou criar um LLM, um modelo aqui para mim, que é igual ao chat da OpenAI com a temperatura. Vou colocar a temperatura até zero aqui para ele tentar ser o mais estrito possível. E agora eu vou começar ali com o meu pipeline. Então, a primeira coisa que eu quero fazer é traduzir. Então, eu vou chamar de translate. E vai ser igual ao template translate para a minha LLM em inglês. E eu vou fazer esse cara aqui também.

**[04:43]** usar um strOutputParser. Por que ele faz isso? Ele vai pegar o resultado desse LLM e vai transformar esse cara numa string pronto para ser parciado num formato de runnable. Ou seja, esse output parser pode entrar dentro do meu pipeline numa outra chamada. Agora que eu tenho como traduzir, o que eu vou fazer? Eu vou ter o meu pipeline, que eu vou falar translate, quer dizer, meu pipeline vai ser text, dois pontos, o resultado em string do translate que ele traduziu aqui em cima. Agora que eu tenho esse cara aqui, eu vou chamar quem? O template summary aqui para mim.

**[05:41]** E agora que eu tenho o meu template que eu vou ter sumarizado, o que eu vou fazer? Eu vou mandar para minha LLM em inglês, aqui para mim, e vou dar um str.output.parser também. E agora, o que eu posso fazer simplesmente? Camar esse nosso pipeline. Então, vai ser o seguinte, result é igual a pipeline.invoke onde eu tenho o meu initial text, que vai ser... LangChain é um framework para desenvolvimento de aplicações de IA. Alguma coisa nesse tipo, certo? E eu tenho que, pelo jeito, fechar Alguma coisa aqui... Por que ele está dando bravo no meu invoke? Deixa eu ver... Ah, obviamente, né? Aqui tem que ser assim. Maravilha! Então, o que vai acontecer na lógica aqui? Eu vou dar um invoke nesse pipeline, onde ele recebe o initial text, tá? O initial text vai ser o seguinte...

**[07:07]** ele vai receber um text chamado translate, e esse translate, o que ele faz? É um outro cara que é executado, que recebe o initial text, que manda pra LLM, que transforma isso em texto, por isso que ele acaba trabalhando aqui. Então, o resultado desse cara entra aqui. Agora, como eu tenho o text aqui pra mim, tá? Por que eu tenho o translate summary? Aquela hora o meu cursor saiu escrevendo coisas aqui que não devia. Então, o que acontece, eu tenho o meu translate, e o que eu vou fazer agora? Eu pego o texto traduzido, mando pro meu template summary, onde ele vai substituir esse text, tá?

**[07:59]** aqui pra mim, eu vou colocar aqui em for words, onde ele vai passar esse cara aqui, beleza? E aí, depois que ele fizer isso, ele vai jogar, transforma o texto que foi traduzido para inglês, ele vai mandar para cá, a LLM vai executar para ele sumarizar, e a gente vai pegar o resultado desse cara aqui. E agora, aqui embaixo, nós vamos ter printResult.content. Vamos ver o que acontece agora aqui, galera. Então, perceba que esse exemplinho já começa a ficar um pouquinho mais elaboradinho para você fazer, percebe? Vamos ver o que vai acontecer aqui para a gente. Vamos aguardar. Opa! Ah, claro, não é result.content, né? Como ele está retornando um str.output.part, ele é uma string. Então, vamos executar esse cara aqui de novo.

**[09:05]** E prontinho, galera, tá aqui. Então, perceba o que aconteceu. A gente entrou com o texto, LengChain é um framework para desenvolvimento de aplicações de IA. O que ele fez? Esse pipeline chamou o translate, esse translate chamou o prompt de translate, legal? Ele mandou pra LLM, e recebeu uma string aqui nesse lugar. Então, esse aqui é o nosso primeiro ponto. Depois, ele pegou isso, mandou sumarizar, ou seja, pegou o template de sumarizar e substituiu o resultado do texto que a gente traduziu para inglês, mandou para IA, Ele mandou pra IA falando pra ele resumir, o que tá aquilo ali em quatro palavras, e ele retornou isso aqui como uma string. Quando eu chamei esse cara, ele traduziu e depois sumarizou ali pra mim. E agora eu tive esse lindo resultado.

**[09:59]** aqui que a gente acabou tendo. Então, em quatro palavras, a gente conseguiu fazer o encadeamento de operações. Desde entrar com o processo de tradução, fazer o processo de tradução entrar numa pipeline que faz a sumarização ali pra gente. Então, tá aqui, galera, o poder que a gente começa a ter pra trabalhar ali com o lang chain. Espero que você esteja curtindo aí.

---

← [Runnable Lambdas](../m04-chains-e-processamento/fc18-m04-a03-runnable-lambdas.md) · [Iniciando com sumarização](../m04-chains-e-processamento/fc18-m04-a05-iniciando-com-sumarizacao.md) →
