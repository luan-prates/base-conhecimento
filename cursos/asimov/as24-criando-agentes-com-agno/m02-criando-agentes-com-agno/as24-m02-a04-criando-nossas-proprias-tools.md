---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Criando Agentes com Agno"
aula: 4
titulo: "Criando nossas proprias Tools"
duracao: "07:18"
status: transcrita
conteudo_id: 65695
video_id: "fa97fff3-2987-41c6-a832-969c6219c782"
temas: []
---

# Criando nossas proprias Tools

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Criando Agentes com Agno](as24-m02-criando-agentes-com-agno.md)

← [Criando nosso primeiro Agente](../m02-criando-agentes-com-agno/as24-m02-a03-criando-nosso-primeiro-agente.md) · [Usando o ChatGPT via API](../m02-criando-agentes-com-agno/as24-m02-a05-usando-o-chatgpt-via-api.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Transcrição

**[00:00]** Então beleza, a gente já conseguiu agora criar o nosso primeiro agente e dar algumas ferramentas padrões que já existiam lá no toolkit do Agno. Mas a próxima pergunta que fica é, o que a gente faz para criar as nossas próprias ferramentas e dar para o modelo de linguagem? É isso que eu vou ensinar vocês nessa aula. Então eu criei aqui um novo arquivo chamado onTools, a gente vai desenvolver algumas ferramentas próprias. Eu vou copiar aqui o modelo, o agente que a gente construiu no 1.1 e vou meditar a partir daqui. Então esse modelo aqui eu fiz para ele pesquisar a temperatura em Porto Alegre, mas eu vou dar uma nova tool para ele. Eu quero que ele tenha acesso a uma ferramenta que eu vou chamar de conversão de Celsius para Fahrenheit. Então eu quero que ele devolva para mim aqui a temperatura que ele obteve na internet de Celsius para Fahrenheit. Só que essa função aqui, reparem, está dando um errinho, porque ela ainda não existe.

**[00:47]** Então a gente precisa criar essa função aqui em cima. E olhem que fácil é fazer isso dentro do Agno. Tão simples quanto definir uma função. Então eu vou colocar aqui Celsius para Fahrenheit. Ele vai receber uma temperatura em Celsius inicial. Ela pode ser do tipo float. E aqui a gente faz a nossa operação, ele vai retornar a conversão. Se vocês não lembram da escola, a conversão é a temperatura em Celsius vezes 9 quintos mais 32. Simples assim. E essa função aqui já poderia ser passada para dentro do modelo de linguagem e teoricamente ele poderia utilizar ela. Mas não vai funcionar. Pelo menos não vai funcionar tão bem. Por quê? Porque esse modelo aqui não tem instruções sobre como que essa ferramenta funciona.

**[01:34]** Então toda vez que a classe do Agno é instanciada pela primeira vez, ele pega todas as suas ferramentas e coloca num prompt inicial para ele, dizendo assim, Oi, você é um agente do Agno, você pode executar funções e tem acesso a elas. E ele lista cada uma dessas ferramentas e passa uma descrição de o que elas fazem. Essa ferramenta aqui te permite pesquisar na internet. Para utilizar ela você deve passar um parâmetro query, que seria a busca que você quer fazer. Só que quando ele chega nessa função Celsius to Fahrenheit, ele não encontra nada. Porque a gente não colocou nada aqui. Então o Agno tem a capacidade de poder pegar uma simples documentação, que eu colocar na minha função aqui, automaticamente já passar isso aqui para o modelo de linguagem e ele já conseguir utilizar isso super bem.

**[02:20]** Essa é uma das vantagens de utilizar um framework, porque se não fosse feito assim, nós teríamos que fazer isso na mão por código, passando por diferentes modelos de linguagem. Às vezes o modelo da OpenAI usa de um jeito, o modelo da Grok usa de outro. Cada modelo tem as suas especificidades. O Agno padroniza tudo isso. Como é que a gente monta esse docstring aqui? Tem um padrãozinho que eu sugiro, que você sempre utiliza, que ele é bem fácil. Vocês vão colocar três aspas, que no Python permite que vocês façam a documentação docstring de uma função. E a gente vai começar explicando o que ela faz. Converte a temperatura em graus Celsius para Fahrenheit. Args, dois pontos. Vocês coloquem um tab e listem cada parâmetro desta forma.

**[03:06]** O nome do parâmetro, então temperatura em Celsius. O tipo esperado e o que é, o que significa aquilo. No caso aqui, os argumentos são temperatura em Celsius, que deveriam ser float, e isso é temperatura em Celsius. E isso retorna um float, temperaturas convertidas em Fahrenheit. Eu sei que parece bastante texto, vou ter que ficar fazendo isso toda vez na mão. Se vocês já utilizam o Cursor ou alguma biblioteca do VS Code para programar com agentes de A, esse processo aqui se torna bem fácil. No Cursor, eu dou aqui um Ctrl-K. Ele permite que eu converse com o modelo de linguagem aqui e eu posso dizer para ele assim, generate docstring. E ele já faz esse processo para mim automaticamente. Converte temperatura em Celsius para Fahrenheit, argumentos, float e assim por diante.

**[03:55]** Olha que simples. E está feito. Então, use suas ferramentas para pesquisar a temperatura de hoje em Porto Alegre, em Fahrenheit. Então, ele vai perceber que ele vai fazer uma pesquisa, vai voltar em graus Celsius, e ele precisa converter isso aqui para Fahrenheit. Vamos mudar isso aqui a 1.3, On Tools. Ele tem agora o Debug, que eu deixei ativo. Então, vamos ver se a resposta da pesquisa dele devolve alguma coisa em Celsius. Vai ficar bem legal se isso acontecer. Então, a pesquisa devolveu em Fahrenheit. A pesquisa não nos ajudou. Esse aqui é um site bem grande, vamos ver.

**[04:42]** Então, ele fez. Ele conseguiu fazer. Uma das pesquisas dele, ele encontrou que a temperatura atual... Isso aqui é toda a resposta da web dele. Quando ele chama o Tevli, o Tevli manda vários sites ao mesmo tempo, não é um site só. Um dos sites que ele encontrou, que eu não sei qual é, dizia que a temperatura dele era... Desculpa, que a temperatura de Porto Alegre estava em 22 graus. Acho que é por isso que ele utilizou. Mas tem várias de 18 aqui. Eu não entendi por que ele fez isso. E tem um detalhe também, gente, que às vezes eu estou utilizando um modelo pequeno, 70B. Ele não é um modelo muito inteligente. Então, às vezes ele comete erros de chamadas de função. Mas se vocês perceberem, modelos melhores que a gente vai instanciar depois, como os do GPT, como os do Cloud, não cometem esses erros aqui.

**[05:33]** Mas nesse caso, ele passou para o modelo aqui. Temperatura em Celsius, quer fazer a conversão, chamou-se a função. E ele passou que a temperatura de conversão é 22. A resposta da chamada da função foi 71. Então, ele devolveu para a gente como resposta aqui. A temperatura de hoje em Porto Alegre é 22 graus Celsius, o que equivale a 71.6. O que acontece? Ele chamou a nossa função, fez uma pesquisa na web, chamou duas vezes aqui, por algum motivo que eu não sei ainda, duas vezes a temperatura em Celsius com o argumento 22. Então, ele conseguiu chamar a função e montou uma resposta final bem bonitinha aqui. O usuário final não vai ver esse lixaredo todo aqui. Ele só vai ver isso aqui. A temperatura de hoje em Porto Alegre é 22 graus, o que equivale a 71.6.

**[06:21]** De 22 para 71, ele fez certo. O problema é que não sei de onde ele tirou esse 22, porque essa resposta que não deveria dar a entender para ele, que ele deveria ser 22. Então, funcionou. A gente conseguiu colocar uma função nova. Porém, este modelo não é bom o suficiente e ele alucinou agora. Ele teve um entendimento errado das respostas que essa função deu para ele. É por esse motivo que é recomendado que a gente utilize modelos melhores. O que são modelos melhores? Um GPT 4.1, um Cloud 3.5 para cima, um Gemini 2.5, até um DeepSeq poderia ser utilizado, mas os da LLAMA costumam errar a chamada de função e não são tão bons.

**[07:08]** Então, é uma dica que eu deixo. Nas próximas aulas, eu vou ensinar vocês a como utilizar o modelo da OpenAI, e a gente vai começar a aprender a dar conhecimento para os nossos modelos.

---

← [Criando nosso primeiro Agente](../m02-criando-agentes-com-agno/as24-m02-a03-criando-nosso-primeiro-agente.md) · [Usando o ChatGPT via API](../m02-criando-agentes-com-agno/as24-m02-a05-usando-o-chatgpt-via-api.md) →
