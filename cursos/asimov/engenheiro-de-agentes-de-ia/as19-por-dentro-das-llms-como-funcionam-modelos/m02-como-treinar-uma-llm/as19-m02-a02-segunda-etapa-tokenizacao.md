---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Como treinar uma LLM?"
aula: 2
titulo: "Segunda etapa – Tokenização"
duracao: "06:46"
status: transcrita
conteudo_id: 65441
video_id: "1800c124-0848-4f87-8328-e750b37fa207"
temas: []
---

# Segunda etapa – Tokenização

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Como treinar uma LLM?](as19-m02-como-treinar-uma-llm.md)

← [Primeira etapa – Processar toda a internet](../m02-como-treinar-uma-llm/as19-m02-a01-primeira-etapa-processar-toda-a-internet.md) · [Terceira etapa – Realizando o pretraining](../m02-como-treinar-uma-llm/as19-m02-a03-terceira-etapa-realizando-o-pretraining.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** Beleza, agora é na segunda etapa. Imaginem que a gente acabou de processar toda a internet e a gente tem aqui um grande arquivo de texto. No meu caso aqui, eu tenho alguns parágrafos, mas no caso de um treinamento de uma rede neural, de um modelo de linguagem, a gente vai querer que esse arquivo seja gigantesco, contendo milhares, dezenas de milhares de terabytes, contendo toda a informação da internet, que é onde a gente vai treinar o nosso conjunto de dados. O próximo problema que fica é, cara, legal, eu tenho texto aqui. O que faz sentido, porque eu estou treinando um modelo de NLP, de Processamento de Linguagem Natural. Só que o computador, vocês sabem que ele não enxerga as coisas dessa forma, ele traduz em texto para a gente, assim, que é a forma como nós lemos. Mas as operações dentro da máquina aqui, são feitas assim, em binário, onde cada instrução aqui seria um simples liga e desliga dentro de um transistor do processador.

**[00:50]** Então o próximo passo é a gente fazer algumas transformações nesse conjunto nosso de texto aqui, para que o computador consiga compreender esse texto aqui à sua forma, e que isso daqui encaixe na forma como essa rede neural aqui vai processar esses dados. E é aqui que a gente entra no processo de tokenização, que é de transformar textos no que a rede neural consome em si, que são os tokens. E como que se dá esse processo? Ele é relativamente simples de se entender. O primeiro passo é a gente pegar esse documento de texto aqui e aplicar o que a gente chama de UTF encoding, onde nós vamos transformar tudo isso aqui em binário. Toda essa informação aqui está sendo lida pelo computador, na verdade, dessa forma. Só que se vocês repararem, eu tenho aqui uma quantidade de caracteres, que eu não sei qual é, mas vamos supor que a gente tenha aqui, cara, mil palavras, cinco mil letras, cinco mil caracteres.

**[01:43]** Vamos supor que seja isso, tá? Quando a gente vem para binário, olha o tamanho desse arquivo binário. Olha como a gente pegou e reduziu a quantidade de símbolos, porque antes aqui eu tinha muitos símbolos diferentes, não sei quantos símbolos, mil símbolos, mas ao mesmo tempo eu aumentei muito o comprimento da minha sequência. Então, eu não quero ficar nesse extremo aqui, isso aqui seria complexo demais ser processado pelo computador. Então, a próxima estratégia é a gente começar a fazer alguns agrupamentos. Então, toda vez que eu faço um grupo de oito bits aqui, eu passo a ter um byte. E a coisa mais interessante é que as possibilidades totais de grupos de oito bits, que é dois elevado na oito, ou 256. Então, se eu pegar grupos de oito em oito bits, eu reduzo minha sequência total por oito e aumento a quantidade de símbolos de dois para oito.

**[02:34]** Então, eu teria algo como isso. Eu posso representar esses grupos aqui, toda vez que eu encontrar esse grupo aqui, por exemplo, 0, 1, 0, 1, 0, 1, 1, 1, eu acho que faltou um aqui, esse grupinho aqui. Eu vou dizer que esse grupinho de oito aqui vai se chamar zero. O próximo grupinho seria esse grupo de oito aqui, toda vez que eu encontrar esse grupo vai ser um. E agora eu posso ter várias ocorrências de um. Reparem que a gente tem aqui, por exemplo, um espaço, eu tenho um aqui, um aqui e assim por diante. Agora sim, esse aqui é o um quando ele está sozinho. Todas as ocorrências de um, de dois. E olha o tamanho dessa sequência, ela caiu bastante, ela caiu para um oitavo do tamanho dessa sequência aqui. Então, essas são duas sequências de operações que a gente faz, que permite que o nosso computador leia esse texto aqui de uma forma que ele consiga compreender.

**[03:23]** Mas não imaginem isso aqui como números, não seria um número zero, nem um número um. E sim, identificadores únicos, são IDs únicos para aquela sequência de caracteres. E existe uma próxima e última etapa desse processo, que se chama Byte Pair Encoding Algorithm. Que a gente vai tentar localizar pelos grupos mais comuns de sequências de bytes. Então, vamos pensar, por exemplo, aqui o 947. Reparem que a sequência 947, ela aparece algumas vezes aqui na nossa sequência. Se eu pegar o 310 e 23, por exemplo, apareceu duas, três vezes. Então, a lógica desse algoritmo é tentar substituir por sequências que são as mais comuns possíveis e criar novos indicadores. Porque aqui a gente está com uma sequência relativamente longa ainda, muito maior do que essa sequência aqui.

**[04:12]** Mas a gente tem 256 caracteres. E ao substituir as sequências mais comuns por novos indicadores, que agora nós vamos chamar de tokens, a gente aumenta de novo a quantidade total de símbolos únicos que o nosso sistema tem. E a gente reduz mais um pouco o tamanho dessa sequência. E é esse processo de bytes para binário, para bytes e para tokens, que seriam os grupos comuns de bytes, que leva o nome de tokenização. E é isso que o nosso modelo de linguagem enxerga. E a melhor forma de explicar isso é usando esse app aqui, o Tick Tokenizer, onde eu posso colocar um texto, como por exemplo, Olá, como vai você? E ele mostra para mim como que um chat GPT da vida, por exemplo, está enxergando esse texto.

**[04:58]** Ele criou aqui uma série de tokens, olá, vírgula, como vai você? E essa sequência aqui, 89191, seria o identificador único que ele encontrou nesses grupos de pares aqui. Ele substitui isso aqui por um outro indicador. E esse aqui é o indicador que eu estou vendo, o número 89191. Esse aqui é o 11, que é vírgula, reparem que ele é bem comum, aparece várias vezes. Como já não é tanto, vai você? E o ponto de interrogação também é relativamente comum. Então, o chat GPT, ele não enxerga isso, esse texto. Ele está enxergando esses números aqui. E ele quebra nem sempre por palavras. Se eu pegasse uma palavra grande, por exemplo, procrastinação. Às vezes ele pega a mesma palavra aqui e quebra em três tokens diferentes.

**[05:46]** Então, a palavra procrastinação é quebrada em três tokens. Isso aqui não faz muito sentido para a gente olhar por que ele quebra dessa forma. Mas é só para vocês entenderem que é a forma como o algoritmo dele fez para poder transformar texto em algo que ele consiga utilizar. E agora eu vou voltar um pouquinho no Transformer. Porque, na verdade, o que ele está tentando fazer, o que esse Transformer consegue resolver, que as RNNs antigas não conseguiam, é medir quais são as relações estatísticas entre essas sequências de token. Ele consegue ver que, por exemplo, o token 1481, quando ele está precedido destes tokens aqui, talvez a probabilidade dele aparecer aqui seja mais alta e vice-versa. É assim que ele gera texto para a gente. É medir as relações estatísticas de sequências de textos através desses indicadores únicos.

**[06:33]** Esse é o processo de tokenização. Espero que possa ter ficado claro. Ele é um conceito um pouco técnico, mas eu tentei trazer aqui da forma mais acessível que eu consegui, gente. Mas se não ficou alguma dúvida, deixem aqui nos comentários que a gente ajuda vocês.

---

← [Primeira etapa – Processar toda a internet](../m02-como-treinar-uma-llm/as19-m02-a01-primeira-etapa-processar-toda-a-internet.md) · [Terceira etapa – Realizando o pretraining](../m02-como-treinar-uma-llm/as19-m02-a03-terceira-etapa-realizando-o-pretraining.md) →
