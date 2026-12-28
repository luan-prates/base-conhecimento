---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Dando tempo para o modelo pensar"
aula: 1
titulo: "Dando tempo para o modelo pensar (COT)"
duracao: "09:15"
status: transcrita
conteudo_id: 797
video_id: "b71d7841-f39b-4343-984c-c49bba3a9e07"
temas: []
---

# Dando tempo para o modelo pensar (COT)

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Dando tempo para o modelo pensar](as23-m03-dando-tempo-para-o-modelo-pensar.md)

← [Quiz – Clareza e Especificidade](../m02-clareza-e-especificidade/as23-m02-a06-quiz-clareza-e-especificidade.md) · [Prompts avançados: exemplos do Claude](../m03-dando-tempo-para-o-modelo-pensar/as23-m03-a02-prompts-avancados-exemplos-do-claude.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Meus amigos, bem-vindos a mais uma aula aqui no nosso curso. Nessa aula a gente começa então a explorar o nosso segundo princípio. Qual é o nosso segundo princípio? Dar mais tempo ao modelo pensar. Então, como é que a gente vai fazer isso? Isso é meio enigmático, né? E vocês vão entender que tem técnicas simples, mas muito eficientes para aumentar o tempo do modelo pensar. Lembrando, na nossa última aula a gente falou de Few-Shot Prompting. E a gente falou um pouco da limitação do Few-Shot. Quando exige um pouco mais de raciocínio, que o modelo faça alguma conta, por exemplo, matemática, o Few-Shot e técnicas de aumento de clareza, em geral, não vão auxiliar a termos respostas mais efetivas.

**[00:45]** Respostas melhores. O que a gente vai precisar, neste caso, para operações mais complexas, é aumentar o tempo de pensamento do modelo. Eu coloquei o nome da aula aqui como Dando Tempo para o Modelo Pensar, entre parênteses, COT. COT significa Chain of Thought em inglês, é cadeia de pensamentos. E é uma das técnicas mais conhecidas para aumentar o tempo de pensamento do modelo. A gente já vai falar dela em sequência. Então vamos lá, vamos começar a entender como a gente vai aumentar o tempo de pensamento do modelo. Primeira coisa, bem simples. Olha, este próximo que eu passei para ele, não tem como ele errar, é muito fácil. Determine se a solução do aluno está correta ou não.

**[01:31]** Pergunta, estou construindo uma instalação de energia solar, preciso de ajuda com contas e custos de finanças, o terreno custa 100 metros quadrados, e ali assim tem toda a questão. Qual o custo total do primeiro ano de operação? Essa é a questão que o aluno deve responder. E daí eu passei a solução do aluno, o dado de entrada, Cx é o tamanho da instalação em metros, custos, blá blá blá, e o custo total que o aluno chegou, 100x mais 250x mais 100 mil mais 100x, igual a 450x mais 100 mil. E essa resposta está incorreta. A resposta final deveria ter sido 360x mais 100 mil, se vocês quiserem resolver, fiquem à vontade. Mas resumo, o modelo deveria dizer que a resposta está incorreta.

**[02:16]** E vamos ver o que ele respondeu quando eu passei simplesmente este prompt. A solução do aluno está correta, o custo total para o primeiro ano de operação, em função do número de metros quadrados, é dada por 450x mais 100. Não, modelo, você errou. Por quê? Por que ele errou? Porque ele exigia, essa conta exigia um pouco mais de raciocínio lógico por parte do modelo. Mas a gente não forneceu ferramentas para que ele focasse nessa atividade dele que é raciocínio lógico. Agora a gente vai dar uma pequena ferramenta. É a forma mais simples de aumentar o tempo de pensamento do modelo. Se chama pense passo a passo. Realmente é só isso. No pense passo a passo, o que você faz?

**[03:03]** Simplesmente escreve pense passo a passo no final do prompt. Peguei e escrevi exatamente o mesmo prompt anterior e agora falei para ele pense passo a passo. Simplesmente isso. E olha qual foi a resposta. A solução do aluno está parcialmente correta. Na verdade não está correta, mas ele já melhorou, já não disse que está correta. No entanto, o custo total incorreto para o primeiro ano de operação em função do número de metros quadrados. O custo total incorreto. O aluno considerou corretamente os custos do terreno, dos painéis solares de manutenção, mas não somou esses custos corretamente. Olha que legal, agora ele está falando tudo certinho. O custo total para o primeiro ano de operação em função do número de metros quadrados seria, ele passou a conta, custo total 360x mais 100 mil.

**[03:50]** Portanto, a expressão correta para o custo total em função do número de metros quadrados seria 360x mais 100 mil. Você não acha isso incrível? Eu fiz até uma pausa dramática. Mas só o fato de a gente falar para ele. Cara, pensa um pouco antes de responder. Pense passo a passo. E ele já lembra que não tem que dar uma resposta imediata. Ele lembra que eu posso ver qual é a coisa mais adequada fazer antes de forma a criar um raciocínio. Isso é algo que é difícil de explicar. Até porque, como a gente falou, naqueles modelos de linguagem, eles estão usando bilhões de parâmetros. Eles não conseguem entender ao certo o que um input levemente diferente pode acarretar na resposta.

**[04:36]** É praticamente impossível. O que se faz? Você faz diversos testes a mostrar de forma a ver que esta solução, a princípio, melhora em 10% as respostas de modelos para exercícios como este. Exercícios inológicos. Então, não se consegue explicar por que, mas funciona. Isso é o mágico. Então, a forma mais simples, mais básica de aumentar o tempo de pensamento de modelo é para ele pensar passo a passo e você já vai ver respostas muito mais efetivas, muito mais qualificadas. Outra técnica que melhora. Melhora do que pensar passo a passo. É mais efetiva. Tem respostas mais consistentes. Se chama COT, Chain of Thought, que eu falei lá no início.

**[05:23]** Cadeia de pensamento. É mais ou menos isso, uma tradição que eu fiz agora para o português. E a base é a mesma. Então, tudo isso aqui é meu prompt inicial. E agora, ao invés de dizer pense passo a passo, eu digo a forma que ele tem que pensar. Quais são esses passos? Eu estou dizendo explicitamente para ele. Então, eu falei para ele. Elabore primeiro a sua própria solução para o problema. Depois, compare sua solução à solução do aluno. E verifique se ela está correta. Então, eu disse já. Modelo, siga esse passo a passo. Faça isso, depois faça isso, depois faça isso. E por final, me deu uma resposta. Já dei toda a cadeia de pensamentos, o Chain of Thought, que ele deve seguir. Isso aqui acaba sendo muito mais efetivo, obviamente, do que o pense passo a passo.

**[06:11]** E a resposta que ele me deu? Ele criou a solução, minha solução. Custo total... Deu o custo total, chegou na solução correta, 360x. Isso é outra coisa incrível também. É que esses modelos conseguem fazer contas matemáticas. Só isso já é algo realmente incrível. E olha o ponto que está chegando esses modelos de linguagem. Então, a gente chegou a 360x mais 100.000, que dá a resposta adequada. Agora, vamos comparar nossa solução com a solução do aluno. Nossa solução, 360x mais 100.000. E a solução do aluno, 450x mais 100.000. Portanto, a solução do aluno está incorreta. O custo total deveria ser 360x mais 100.000 e não de 450x mais 100.000.

**[06:56]** Perfeito, né? É exatamente esta a lógica, esta é a cadeia de pensamento que eu utilizaria caso eu estivesse resolvendo este problema. Caso fosse a mim instruído este prompt. Então, o que eu estou fazendo para o prompt? Estou falando, como é que eu pensaria essa solução? Como é que eu desenvolveria este raciocínio? Eu falo isso para ele dentro do prompt. Cara, eu vou elaborar primeiro a minha solução, depois eu vou ver se a minha solução está correta em relação... está batendo com a do aluno. Se não estiver batendo, eu falo para o aluno que a resposta dele está errada. Se estiver batendo, eu falo que está certa. Perfeito, foi isso que eu falei para o prompt fazer. Então, eu dou explicitamente como ele deve processar essa informação. E esta é a cadeia de pensamento.

**[07:42]** Quando generalizar passo a passo, quando utilizar a cadeia de pensamento? Muito simples. Se eu sei os passos que devem ser seguidos, eu sei, primeiro tem que elaborar a solução, depois tem que pegar a solução do aluno, depois tem que comparar a minha solução com a solução do aluno. Eu sei todos os passos para chegar no resultado final, eu passo os passos. Agora, caso que eu não saiba, eu não sei como solucionar aquele problema, eu não sei nem por onde começar, eu não sei qual é o início, o meio, o fim. Então, eu dou um pense passo a passo, que pelo menos vai auxiliar o modelo, lembrar ele que ele pode pensar com calma. Ele pode dar uma resposta com calma, não precisa dar a primeira resposta que surgir na mente dele. E isso é realmente muito impressionante, porque cada vez mais compara o funcionamento desse modelo ao funcionamento da mente humana. Em geral, se a gente dá as respostas assim, sem pensar, só a primeira coisa que dá na telha, a resposta não vai ser adequada.

**[08:33]** Quando alguém nos pergunta, ele faz aquele segundo silêncio, para, pensa, está processando, processou, dá a informação, provavelmente essa informação vai ser mais qualificada, natural. Modelos comporam da mesma forma. Só que você tem que ser sempre explícito com o modelo, tem que ser específico, tem que dizer o que você quer que ele faça, senão ele não vai fazer. Cadeia de pensamento, acredito que esse seja um bom apanhado, suficiente, e fique à vontade para fazer os seus próprios testes, lembrando que ela é muito efetiva, principalmente para questões de raciocínio lógico. Então é isso, nos vemos na próxima aula e até breve.

---

← [Quiz – Clareza e Especificidade](../m02-clareza-e-especificidade/as23-m02-a06-quiz-clareza-e-especificidade.md) · [Prompts avançados: exemplos do Claude](../m03-dando-tempo-para-o-modelo-pensar/as23-m03-a02-prompts-avancados-exemplos-do-claude.md) →
