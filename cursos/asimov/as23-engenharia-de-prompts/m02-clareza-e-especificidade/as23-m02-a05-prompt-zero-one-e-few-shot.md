---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Clareza e Especificidade"
aula: 5
titulo: "Prompt Zero, One e Few-Shot"
duracao: "08:25"
status: transcrita
conteudo_id: 798
video_id: "7eb15ecd-4ba7-4c8a-8c6f-17f27b047451"
temas: []
---

# Prompt Zero, One e Few-Shot

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Clareza e Especificidade](as23-m02-clareza-e-especificidade.md)

← [Delimitadores e Saídas Estruturadas](../m02-clareza-e-especificidade/as23-m02-a04-delimitadores-e-saidas-estruturadas.md) · [Quiz – Clareza e Especificidade](../m02-clareza-e-especificidade/as23-m02-a06-quiz-clareza-e-especificidade.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos, meus caros, a mais uma aula aqui do nosso curso. Continuamos no primeiro aspecto, no nosso primeiro princípio de adicionar clareza e especificidade aos nossos prompts. E agora a gente vai falar sobre uma técnica que é muito comentada One and Few-Shot Prompting, em inglês, isso. Não tive uma tradução para português, não sei como fazer então vamos continuar chamando de One-Shot e Few-Shot. Tem muita gente que acha que sabe sobre Engenharia de Prompt simplesmente por conhecer essas técnicas de One-Shot e Few-Shot. Mas Engenharia de Prompt é sobre conhecer os princípios, os fundamentos. No fundamento está adicionar clareza e especificidade. As técnicas são o de menos, a forma vai modificando. As técnicas vão modificar com o tempo, mas você tem que entender bem os princípios.

**[00:48]** De qualquer forma, de qualquer maneira, a gente tem que ensinar algumas técnicas que são correntes, que estão sendo muito utilizadas. Por isso a gente fez essa aula. Mas acredito que para vocês que já estão entendendo o princípio essas técnicas já começam a ficar muito claras e muito óbvias. Vamos lá para a nossa aula. Então, Prompt de Zero, One and Few-Shot. Primeiro, o que é Zero-Shot? Eu só explico Zero-Shot porque senão não faz tanto sentido ter One-Shot e Few-Shot. Zero-Shot é como se fosse uma tentativa. Zero tentativas, quer dizer, é um prompt sem tentativas, sem exemplos para ficar mais claro. É quando eu simplesmente faço um prompt e peço uma resposta. É o prompt mais comum possível.

**[01:35]** É o Zero-Shot, é o prompt básico. Por exemplo, classifico um texto como neutro, negativo e positivo. Texto, eu acho que as férias estão ok. Sentimento, daí vem a resposta neutra. Beleza, Zero-Shot é um prompt simples, sem exemplos. Agora, o que é o One-Shot Prompt? Então, One-Shot é quando eu dou um tiro, ou uma tentativa, ou um exemplo. Então, neste caso, este caso aqui até eu me deparei com ele quando estava preparando o material e eu achei engraçado. Por isso eu trouxe para vocês. Um Watpu, uma palavra inventada, é um animal pequeno e peludo nativo da Tanzânia. Um exemplo de uma frase que usa a palavra Watpu é estávamos viajando na África e vimos estes Watpus muito fofos.

**[02:20]** Então, ou seja, estou dando um exemplo, One-Shot. E a partir disto eu dou uma instrução. Realizar um Far Doodle significa pular para cima e para baixo muito rápido. Um exemplo de uma frase que usa uma palavra Far Doodle é e peço para o prompt, para o modelo completar. A criança estava tão animada, começou o Far Doodle de alegria. Ou seja, One-Shot é basicamente dar um exemplo para o modelo para que ele consiga reproduzir. Vocês podem ver que neste exemplo, ele criou frases basicamente do mesmo tamanho. E ele soube utilizar aquela palavra no meio da frase conforme foi feito no exemplo anterior. Ou seja, o modelo aprendeu algo com o exemplo que eu dei. É outra forma de adicionar contexto. E o que seria um Few-Shot?

**[03:07]** É quando eu dou mais de um exemplo para o modelo. Então, One-Shot eu dou um exemplo, dou uma tentativa, uma forma de responder. E no Few-Shot eu dou alguns. Few é alguns em inglês. Então, neste caso aqui. Em qual país se fala a seguinte frase? Olá, que tal? E daí a resposta foi Espanha, bandeirinha da Espanha. Em qual país se fala a seguinte frase? Hello, gentlemen. Daí veio England e a bandeirinha da Inglaterra. Em qual país se fala a seguinte frase? Wie geht's? Ele respondeu Alemanha com a bandeirinha da Alemanha. Pode ver que até na verdade ele deu uma erradinha aqui nessa resposta. Porque ele deveria ter respondido Deutschland, né? Alemanha e Alemão. Porque aqui foi England em inglês, Espanha em espanhol. Mas, enfim, limitações no nosso modelo.

**[03:52]** E ele conseguiu trazer exatamente a formatação que a gente pediu, né? Que é o nome do país junto da bandeirinha. A partir destes múltiplos exemplos. Mais um exemplo de Few-Shot. Isso é incrível. Positivo. Isso é ruim. Negativo. Uau, esse filme foi incrível. Positivo. Que programa horrível. E o que o modelo vai nos trazer se eu responder negativo? A partir destes exemplos aqui, ele já sabe a forma que eu gostaria de ter essa resposta. Ele já sabe que vai ser ou positivo ou negativo. Dei a input pra ele e ele respondeu certinho. Isso aqui é um exemplo de Few-Shot. Dei alguns exemplos pra modelo. E a formatação do Few-Shot pode ser feita de várias formas diferentes. Aqui eu dei um exemplo de formatação com duas barras.

**[04:40]** Eu posso fazer da seguinte forma também. Texto. Dois pontos. Isso é incrível. Sentimento. Positivo. Texto. Dois pontos. Isso é ruim. Sentimento. Negativo. Texto. Uau, esse filme foi incrível. Sentimento. Positivo. Texto. Que programa horrível. Sentimento. E o modelo responde negativo. A partir dos exemplos que você aprendeu. A formatação do Few-Shot pode ser feita de diversas formas diferentes. E uma coisa que é muito interessante. Olha como esses modelos são inteligentes. Aqui eu dei alguns exemplos. Mas alguns exemplos errados pro modelo. Então eu falei. Isso é incrível. E dei um sentimento de negativo. Deveria ter sido positivo, não? Texto. Isso é ruim. E dei um sentimento de positivo.

**[05:26]** E depois aqui eu dei um exemplo certo. Uau, esse filme foi incrível. Sentimento. Positivo. E agora passei o texto. Que programa horrível. E ele me retornou com sentimento negativo. Então ele consegue entender a formatação. E ele consegue não se confundir com os exemplos errados que eu dei. Isso é muito interessante como ele é esperto. E quais são as limitações do Few-Shot Prompt? Aqui eu vou mostrar um exemplo pra vocês. Onde não funciona Few-Shot Prompt. Neste caso o modelo tem que fazer um exercício de raciocínio. Ele tem que entender o problema e resolver aquele problema. Então o problema é o seguinte. Os números ímpares neste grupo somam um número par. 4, 8, 9, 15, 12, 2, 1. E eu dei a resposta correta.

**[06:11]** A resposta é falsa. Ou seja, somo os números ímpares e vejo se essa soma é par. Agora, os números ímpares neste grupo somam um número par? Deve ser 17, 10, 19, 4, 8, 12, 24. A resposta é verdadeira. E essas respostas são corretas. Mandei aqui a última informação pra ele. Os números ímpares neste grupo somam um número par? 15, 32, 5, 13, 82, 71. A resposta certa era falsa. E ele deu uma resposta verdadeira. Ele errou. Por quê? Porque Few-Shot Prompting não auxilia o modelo a raciocinar melhor. A pensar quando ele tem que fazer algum tipo de conta. Seja matemática, seja qualquer tipo de raciocínio. E pra isso não faz sentido adicionar exemplos como este.

**[06:58]** O que ele vai tentar fazer? Provavelmente ele vai tentar achar alguma ligação entre o falso e começar por um número par, por exemplo. O verdadeiro e começar com 17. Toda vez que começa com 17, ele vai achar que é verdadeiro. Ou algo assim. Ele vai achar formas de identificar naqueles exemplos se a resposta é verdadeira ou falsa, mas que não fazem sentido. Porque ele tem que raciocinar. Ele tem que fazer a conta. Ele tem que fazer uma conta primeiro e depois chegar à soma e verificar se é par ou não. Para esse tipo de exemplo. Então, raciocínio. Onde exige raciocínio. Onde exige que o modelo faça alguma conta específica. Não adianta fazer Fill Shot Prompt. Daí a gente vai para outras técnicas mais avançadas onde a gente adiciona tempo para o modelo pensar.

**[07:44]** Precisamos de raciocínio, nós precisamos de tempo para pensar. Que daí é o modo seguinte depois aqui de clareza e especificidade. Espero que vocês tenham entendido. Então, o One Shot é dar basicamente um exemplo para o modelo. Fill Shot é dar alguns exemplos para o modelo. Mais de um, naturalmente. E é isto. O que a gente está fazendo? Dar exemplos. O que a gente está fazendo é aumentar o contexto. Aumentar o número de informações que o módulo tem para utilizar na hora de dar uma resposta. Lembrando que para questões de raciocínio. Onde ele precisa pensar, fazer uma conta matemática, algo do tipo. Não adianta utilizar Fill Shot Prompt. Espero que vocês tenham gostado. Nos vemos na próxima aula.

---

← [Delimitadores e Saídas Estruturadas](../m02-clareza-e-especificidade/as23-m02-a04-delimitadores-e-saidas-estruturadas.md) · [Quiz – Clareza e Especificidade](../m02-clareza-e-especificidade/as23-m02-a06-quiz-clareza-e-especificidade.md) →
