---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Chains e processamento"
aula: 7
titulo: "Sumarização com map e reduce"
duracao: "06:29"
status: transcrita
conteudo_id: 16534
video_id: "f5ccc749-4084-4d8b-a423-5065ebdaead2"
temas: []
---

# Sumarização com map e reduce

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Chains e processamento](fc18-m04-chains-e-processamento.md)

← [TextSpliter e Sumarização](../m04-chains-e-processamento/fc18-m04-a06-textspliter-e-sumarizacao.md) · [Criando pipeline customizado de sumarização](../m04-chains-e-processamento/fc18-m04-a08-criando-pipeline-customizado-de-sumarizacao.md) →

## Transcrição

**[00:01]** Bom pessoal, somente para você saber agora o que eu fiz. Eu peguei o meu documento anterior da sumarização, do exemplo 5, e eu dupliquei para o exemplo 6, mas eu fiz uma única mudança nesse cara. A mudança que eu fiz aqui foi o seguinte, ao invés de eu chamar aqui de Stuff, eu chamei aqui de MapReduce. O que esse camarada vai fazer? Então deixa eu aqui no Scaledraw que eu fiz um esqueminha para você conseguir entender. Então, o negócio é o seguinte, vamos imaginar que eu tenho um livro, e esse meu livro tem diversos capítulos, e cada capítulo desse tem muito conteúdo. Então, o que acontece? Se eu usar a sumarização do tamanho de stuff, que é quando você preenche algo, ou seja, você pega um monte de coisa e coloca, nesse caso, na nossa janela de contexto, ele sumarizar, a gente pode ter algumas situações. Uma situação é que, se esses meus documentos forem muito grandes e eu tentar colocar tudo de uma vez, talvez eu encha demais a minha janela de contexto.

**[01:04]** E aí eu poderia estar tentando usar um modelo mais simples, etc, e eu não tenho contexto suficiente. Mas, mesmo assim, vamos imaginar que eu tenho o capítulo de um livro 1, que tem muito conteúdo, o 2 tem pouquinho, o 3 tem bastante. Quando eu pedir para a IA resumir isso para mim, o que vai acontecer no final das contas? ela pode ter um comportamento de trazer mais informações do capítulo 1 do que da do 2, do que da do 3, etc. E tudo mais. Então, pode ser que isso fique um pouco desequilibrado. Pode ser, porque tem que ser testado, tá? Mas, tem uma coisa que é importante você entender. Se eu tenho muito documento, não vai caber eu fazer uma sumarização com tanta coisa grande assim. Então, o MapReduce faz algo bem interessante. O que ele faz? Ele pega o capítulo 1 e faz o resumo do capítulo 1. Ele pega o capítulo 2 e faz o resumo do capítulo 2. Ele pega o capítulo 3 e faz o resumo do capítulo 3. E, depois, ele pega e faz o resumo do resumo dos três capítulos. Entendeu? E, daí, eu tenho essa sumarização. Então, eu tenho duas opções. Uma opção é pegar tudo, como fizemos utilizando o Stuff, e daí simplesmente rodar isso aí e ele vai fazer uma sumarização geral. Quando eu tenho muitos documentos e etc., o que você vai fazer? Você vai usar o MapReduce. Pontos importantes do MapReduce. Ele vai fazer uma chamada aqui para resumir uma parte, vai fazer uma chamada para reduzir a outra aqui, e depois disso, ele vai fazer uma outra chamada dos três. Então, isso aqui gasta mais e é mais lento. Então, é importante você entender.

**[02:47]** Obviamente que o exemplo que a gente tem aqui é muito pouco documento, então, obviamente, o stuff aqui para a gente seria mais do que o suficiente, mas tem casos que o MapReduce pode trabalhar. Agora, tem uma coisa interessante aqui também, é a verbosidade. Por padrão, a verbosidade do loadSummarizeChain aqui, etc., é falsa. Por quê? Porque ele vai trazer para mim o input text, o input document, colocando as partes originais, e ele vai trazer o output para mim, que nem a gente viu agora. E está tudo bem. Agora, se eu coloco o verbose igual a true, vamos ver o que vai acontecer agora aqui para a gente. Eu vou executar esse camarada aqui, 6, E olha só o que ele vai fazer em relação à parte verbosa. Então, vamos entender aqui para a gente entender o que ele está fazendo aqui. Tudo que está em verde, basicamente, é o que ele está usando aqui para fazer o processo de sumarização.

**[03:50]** Então, entrando no novo chain, ele está ali meio que trazendo o seu prompt. Escreva um sumário conciso do seguinte, e aí ele pegou a minha parte 1 aqui para mim. Daí, o que ele vai fazer? faça um sumário dessa parte, depois dessa parte aqui para mim. Depois dessa parte aqui para mim. Depois dessa parte aqui para mim. Ou seja, aqui ele vai fazer o sumário dessas partes. Então perceba que ele está andando aqui para sumarizar todas essas partes aqui para mim. E daí ele está aqui finalizando o chain. entrando aqui na LLM, e depois ele está colocando agora. Entre e faça a sumarização.

**[04:39]** desses caras aqui, entendeu? Por quê? Porque esses caras aqui são já o resultado da sumarização anterior, entendeu? E daqui ele trouxe para mim o resultado do que eu estava querendo aqui nesse meu caso. E aqui ele trouxe os textos que eu estava precisando. Então, funciona mais ou menos nessa pegada que eu coloquei aqui para vocês. Então, quando eu coloco dessa forma, fica para mim muito mais claro de como tudo isso aqui está funcionando. E dessa forma, a gente conseguiu ter essa nossa sumarização. Então, toda vez que você colocar verbose ali, true, você consegue ver o que realmente ele está trabalhando e como ele está pedindo isso aqui para LLM, e daí ele vai fazendo essa chamada aqui para a gente. Então, basicamente, essa ideia de sumarização é algo importante. Existem diversas estratégias que você não precisa pedir para ele sumarizar toda hora, Então, tem muitas rotinas, muitos processos que você pode fazer que, conforme a pessoa vai falando e você vai tendo uma interação, automaticamente ele já inicia uma sumarização, se ele achar necessário, caso estiver chegando a um certo limite. Ou você pode fazer, inclusive, até...

**[06:04]** jobs que fiquem verificando ali no banco de dados, tamanhos e rodando essas opções de sumarização, tá? Então, tem diversas formas, diversas estratégias, mas independente disso, né? O nosso foco aqui é você ter uma... iniciar com o lang chain, é importante você saber que essa opção existe e não ser algo muito diferente ali pra você. Maravilha? Então, é isso aí, galera!

---

← [TextSpliter e Sumarização](../m04-chains-e-processamento/fc18-m04-a06-textspliter-e-sumarizacao.md) · [Criando pipeline customizado de sumarização](../m04-chains-e-processamento/fc18-m04-a08-criando-pipeline-customizado-de-sumarizacao.md) →
