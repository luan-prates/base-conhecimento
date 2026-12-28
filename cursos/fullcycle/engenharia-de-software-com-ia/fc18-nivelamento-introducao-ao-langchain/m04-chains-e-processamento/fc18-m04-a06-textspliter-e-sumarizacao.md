---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Chains e processamento"
aula: 6
titulo: "TextSpliter e Sumarização"
duracao: "13:41"
status: transcrita
conteudo_id: 16533
video_id: "0d252437-79f9-4d95-85b5-26e5454a0cd3"
temas: []
---

# TextSpliter e Sumarização

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Chains e processamento](fc18-m04-chains-e-processamento.md)

← [Iniciando com sumarização](../m04-chains-e-processamento/fc18-m04-a05-iniciando-com-sumarizacao.md) · [Sumarização com map e reduce](../m04-chains-e-processamento/fc18-m04-a07-sumarizacao-com-map-e-reduce.md) →

## Material complementar

### 5-sumarizacao.py


```python
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains.summarize import load_summarize_chain
from dotenv import load_dotenv
load_dotenv()

long_text = """
Dawn threads a pale gold through the alley of glass.
The city yawns in a chorus of brakes and distant sirens.
Windows blink awake, one by one, like sleepy eyes.
Streetcloth of steam curls from manholes, a quiet river.
Coffee steam spirals above a newspaper's pale print.
Pedestrians sketch light on sidewalks, hurried, loud with umbrellas.
Buses swallow the morning with their loud yawns.
A sparrow perches on a steel beam, surveying the grid.
The subway sighs somewhere underground, a heartbeat rising.
Neon still glows in the corners where night refused to retire.
A cyclist cuts through the chorus, bright with chrome and momentum.
The city clears its throat, the air turning a little less electric.
Shoes hiss on concrete, a thousand small verbs of arriving.
Dawn keeps its promises in the quiet rhythm of a waking metropolis.
The morning light cascades through towering windows of steel and glass,
casting geometric shadows on busy streets below.
Traffic flows like rivers of metal and light,
while pedestrians weave through crosswalks with purpose.
Coffee shops exhale warmth and the aroma of fresh bread,
as commuters clutch their cups like talismans against the cold.
Street vendors call out in a symphony of languages,
their voices mixing with the distant hum of construction.
Pigeons dance between the feet of hurried workers,
finding crumbs of breakfast pastries on concrete sidewalks.
The city breathes in rhythm with a million heartbeats,
each person carrying dreams and deadlines in equal measure.
Skyscrapers reach toward clouds that drift like cotton,
while far below, subway trains rumble through tunnels.
This urban orchestra plays from dawn until dusk,
a endless song of ambition, struggle, and hope.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=250, chunk_overlap=70, 
)

parts = splitter.create_documents([long_text])

# for part in parts:
#     print(part.page_content)
#     print("-"*30)

llm = ChatOpenAI(model="gpt-5-nano", temperature=0)

chain_sumarize = load_summarize_chain(llm, chain_type="stuff", verbose=False)

result = chain_sumarize.invoke({"input_documents": parts})
print(result["output_text"])
```

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior a gente entendeu de forma geral toda essa parte de sumarização, a ideia principal. Agora eu vou trazer um exemplo prático para que você consiga entender. Primeira coisa aqui que a gente vai fazer, a gente vai pegar um texto razoavelmente grande, que eu gerei aqui em inglês, falei para gerar uma espécie de um poema, nem li direito esse texto. E aqui a gente vai usar três caras. Um cara para a gente conseguir falar com a OpenAI, que é o que nós já estamos usando. Nós vamos usar esse recursive character text splitter, eu vou explicar para que ele serve, e eu vou utilizar essa chain aqui que serve para a gente sumarizar o nosso texto aqui, tá? Uma observação importante é o seguinte, tá? Esse nosso amigo aqui, esse componente recursive character text splitter, ele é bem inteligente, tá? Eu vou explicar para você como é que ele funciona de forma geral.

**[00:59]** Basicamente, eu posso pegar um texto, como esse aqui, que eu acabei de pegar, e falar que eu quero fazer um fatiamento, eu quero splitar, eu quero separar esse texto. E, nesse caso aqui, eu escolho o chunk size. Nesse caso, ele vai pegar e contar por quantidade de caracteres, ou seja, ele vai pegar quantas caracteres a gente tem e vai somar ali até 250 caracteres. Somente para você entender. E lembre-se, por padrão, a gente está falando de caracteres, a gente não está falando de tokens. Eu consigo utilizá-lo para ele fazer a contagem de token, utilizando, por exemplo, a biblioteca famosa que chama TicToken, onde eu posso pegar o texto, transformá-lo em token e jogar ali para a gente. Mas, de forma geral, é caracteres que ele vai trabalhar.

**[01:54]** Nós temos dois caras. Nós temos o Recursive Character Text Splitter, que é o que você vai usar na maioria das vezes. 90% dos casos você vai usar o Recursive Character Text Splitter. Ou somente o Character Text Splitter. Qual é a diferença dos dois, falando rapidamente aqui? O Recursive... ele é mais inteligente. Então, o que ele vai fazer é ele vai ter uma linha de prioridade de pegar, por exemplo, o que é linha, o que é quebra de linha, o que é quebra de linha dupla, o que é sentença e tudo mais, e ele vai sair buscando parágrafos e pedaços para ele conseguir fazer esse fatiamento. O grande ponto é que ele vai evitar ao máximo fazer algo desse tipo, tá? Imagina que ele vai separar esse pedaço do documento, raramente ele vai entrar numa situação que ele vai cortar essa palavra no meio. Ele sempre vai tentar parar entre os espaços ou entre um ponto final ou alguma coisa desse tipo pra gente não ter esses tipos de situação. Quando que ele vai cortar realmente uma palavra? Quando eu tenho um monte de palavra, um carácter junto, por exemplo, uma URL grande. Aí não tem jeito, eu peguei uma URL de 100 caracteres, ele vai ter um recursive de 50, o que vai acontecer, no final das contas, é que ele vai cortar realmente ali, ali não tem muito o que fazer. Já o character text splitter, ele...

**[03:23]** Ele, de forma geral, é mais inocente, ou seja, ele vai cortar de fato a sua palavra, ele vai truncar. Mas, de forma geral, você pode utilizá-lo em diversas situações, porque você pode passar pra ele quais são as regras que você quer dar para ele fazer a separação, ou seja, eu posso colocar um separador barra n, ou seja, toda hora que ele vê um barra n, ele vai fazer essa separação para mim e vai funcionar. Então, imagina que você vai ter um CSV com uma planilha de Excel, onde eu tenho x barra n barra y barra z, barra, n, barra, j. Então, quando eu coloco coisas desse tipo e eu falo que o meu separador é barra, n, ele vai conseguir cortar. O grande problema é que ele pode começar a cortar esses caras de uma forma não tão equilibrada, porque se eu tiver um texto muito grande e um barra, n, e um texto pequeno e um barra, n, pode ser que a primeira parte fique um pouco grande e a outra parte muito menor e coisas desse tipo. Na maioria das vezes, você vai usar o recursive character taxpayer.

**[04:30]** Agora, tem uma outra coisa interessante aqui, se você perceber, que é o chunk overlap. O que é o chunk overlap? Imagina que eu estou falando aqui com a minha Iá e ele fez um splitter a partir daqui, tá? Beleza? Então, ele fez aqui esse splitter. Quando eu mando para o contexto da IA, se você perceber, isso aqui não está fazendo sentido nenhum, porque isso aqui tem a ver com o parágrafo anterior e, mesmo assim, eu acabei pegando. Ou seja, eu posso até dar informação incompleta. Por exemplo, vamos imaginar que eu estou com uma situação assim, olha. Não informe a lista de clientes não informa a lista de clientes. Vamos imaginar que é isso que acontece. E aí a IA tem essa instrução clara pra passar pra gente. Agora, vamos imaginar que na hora que ele vai fazer o TextSplitter, o que vai acontecer? Ele pega esse pedaço num novo chunk.

**[05:33]** Tá? Onde não tem o não. E aí o que acontece? Na hora que você manda isso pra IA, o que vai acontecer? O não não vai estar aqui. E aí a gente tem uma questão afirmativa. Informe a lista de clientes. E aí ele vai informar. Olha a gravidade que a gente tem em relação a isso. Pra tentar evitar e remediar um pouco esse tipo de problema, o que normalmente a gente faz? A gente faz um chunk overlap. Então vamos imaginar que aqui eu tenho um informe a minha lista de clientes, Mas, antes do inform aqui, e o não, eu tinha um monte de texto. Texto, texto, texto, texto, um monte de coisa aqui. E aí, o que eu falo? Olha, eu quero um overlap de tantos caracteres. Então, ao invés de ele pegar só o não inform, o que ele vai fazer? O inform vai contar, por exemplo, 70 caracteres para trás, por exemplo, e vai colocar esse cara aqui antes do conteúdo. Então, ele não vai perder completamente o contexto inteiro do texto anterior. E é muito interessante porque, muitas vezes, a gente usa vários blocos de texto como contexto. Então, aí ela consegue entender que tem esse overlap ali para a gente. Então, isso é uma forma interessante de você se proteger. O grande ponto é que você sempre vai estar repetindo pedaços de dados.

**[06:57]** O fato é que esse nosso recursivo character takeSplitter faz isso. Então, nesse caso, eu falei aqui para ele, por exemplo, pegar esse meu texto e a cada 250 caracteres ele quebrar em blocos, e a cada 70 caracteres ele usa como overlap, ou seja, ele repete aquele pedaço. E agora que a gente tem isso, o que eu vou fazer? Eu vou pedir para ele quebrar isso aqui em parts. Então, o que eu vou fazer? Eu vou chegar e colocar assim, parts é igual a splitter, createDocuments e eu passo a quantidade de documentos que eu tenho aqui. Eu tenho uma opção aqui chamada só para ele fazer o split aqui para mim, onde ele vai gerar os textos separados. Mas aqui ele vai gerar para mim no formato de um document, tá? E quando ele gera um document, uma lista de documentos aqui, se você perceber o retorno dele, esses documents conseguem entrar dentro do nosso runnable, para que ele seja processado na nossa IA. Então, o que vai acontecer? Quando eu fizer isso, olha só, vou fazer um loop aqui somente para você ver. Parts in part, eu vou dar um print part .content e vou dar um print aqui de 30, somente para a gente ver os separadores aqui para a gente. Então, eu vou chegar aqui, vou dar um python, Cinco... Ah, cinco não. Dois traço. Cinco aqui pra gente de sumarização. Quando eu der um Enter agora aqui pra mim, você vai perceber, né? Deixa eu jogar isso aqui até um pouco pra cima pra gente perceber. Olha só que interessante. Ele pegou uma parte do meu conteúdo, e quebrou, tá? Agora, perceba o seguinte, a segunda parte de conteúdo aqui para mim, Stretch Cloth of Steam Curls aqui, se você ver, é uma parte, ele repete um pedaço a parte aqui de cima, tá vendo? Ou seja, essa minha segunda parte que ele cortou, ele utilizou o final da primeira para colocar aqui. E aqui embaixo, nesse próximo, ele usou o final

**[09:04]** dessa anterior para colocar aqui embaixo. E tudo isso que a gente tem, nós temos documentos. Então, ele está repetindo pedaços anteriores aqui para nos ajudar. Então, é basicamente assim que o TextSplitter funciona. Agora que a gente entendeu isso, eu vou fazer o seguinte aqui para a gente. Eu vou pegar o LLM, Chat OpenAI, aqui para mim, tá? Na hora que eu fizer isso, o que eu vou fazer? Eu vou carregar um novo chain, tá? Eu vou chamá-lo aqui de chain.sumarize. Aqui, tá? Ah, eu vou colocar chain.sumarize. E aqui, eu vou fazer o load.sumarize.chain. Tá? Esse cara aqui eu vou mudar pra stuff. Depois a gente vai falar sobre isso, tá? Deixa eu jogar esse aqui um pouquinho pra cá.

**[10:01]** E agora, o que eu estou fazendo aqui? Eu criei um chain aqui pra mim, que vai pegar o meu modelo, vai falar o tipo de chain que eu vou utilizar, ou seja, porque eu tenho um tipo de chain que é chamado de stuff, eu já vou explicar pra vocês. e ele vai pegar esse chain de stuff e ele vai fazer essa sumarização, o resumo. E agora que eu criei esse meu chain, eu vou executar, eu vou invocá-lo. Eu vou pegar o result é igual a chain.sumarize.invoke e eu tenho input documents, que são os documentos que eu tenho, e aqui são as partes dos meus documentos que foram separadas para o meu TextSplitter. Certo? Agora, se eu chegar e dar um print, result aqui pra mim, deixa eu colocar direto assim mesmo, vamos executar de novo esse programa. E ele deu erro aqui e eu vou querer entender o porquê que ele deu erro, deixa eu dar uma olhada aqui, pera aí. Ele tá falando que não encontrou o stuff, ah, eu digitei errado, desculpa. É, stuff, tá? Vamos rodar que agora vai.

**[11:11]** Vamos aguardar um pouquinho, porque agora ele está fazendo a chamada da IA. E prontinho, galera! O que ele fez agora, aqui pra gente, foi fazer, de fato, essa sumarização aqui pra mim em cada parte. Então, isso aqui é um ponto importante pra gente entender. E a gente tem o nosso resultado final. Agora você deve estar pensando, Wesley, mas não era para sumarizar, ou seja, ter um resumo, e ele está trazendo tudo? Então, somente para você saber, aqui ele está separando em dois tipos de objetos. Se você perceber, eu tenho um objeto de input documents, onde ele tem todos os documentos originais, que são aquelas partes que a gente deu split. Mas ele tem, em algum lugar aqui, um output document.

**[12:00]** que é o Output Text. Está vendo esse Output Text aqui para mim? Esse cara é o resumo. Então, ele pegou todos os documentos e resumiu nesse pedaço aqui, Output Text. Então, se eu quiser, até para a gente conseguir ver melhor, eu consigo pegar o Result, aqui para mim, e eu posso colocar o Output Text. Será que é isso? Vamos ver. Tá aqui ó, deixa eu limpar de novo só pra ficar mais legível o que a gente colocou, pera aí. Vamos, vamos lá. Beleza. Então, aqui, pessoal, está o resumo, simplesmente, do que todas aquelas partes que foram cortadas geraram aqui para mim. Então, se eu for, se tiver uma conversa, eu vou colocar esse cara no lugar do texto inteiro, resumindo esse texto. Então, essa é a ideia. Lembrando, lembrando, aqui eu estou mostrando duas coisas para vocês ao mesmo tempo.

**[13:05]** Uma coisa é fazer o split e a outra coisa é fazer o summarize. Por que eu estou dizendo isso? Porque eu não preciso fazer o split para colocar a sumarização. A verdade é essa, não preciso. Eu posso pegar um texto inteiro e colocar a sumarização. Agora você deve estar perguntando, por que você fez o split então? porque eu vou mostrar uma outra forma de sumarização pra você no próximo vídeo, e ela é um pouco mais específica, um pouco mais complexa, mas ela também vai te ajudar bastante. Fechou? Então, vamos nessa!

---

← [Iniciando com sumarização](../m04-chains-e-processamento/fc18-m04-a05-iniciando-com-sumarizacao.md) · [Sumarização com map e reduce](../m04-chains-e-processamento/fc18-m04-a07-sumarizacao-com-map-e-reduce.md) →
