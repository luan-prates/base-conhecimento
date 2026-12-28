---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 25
titulo: "Avaliando tool selection argumentos e trajetória"
duracao: "06:04"
status: transcrita
conteudo_id: 18804
video_id: "68c22d4b-23da-4aaa-991b-c0b294b2bbf2"
temas: []
---

# Avaliando tool selection argumentos e trajetória

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Criando o dataset de evaluation do agente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a24-criando-o-dataset-de-evaluation-do-agente.md) · [Criando gates de qualidade no CI](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a26-criando-gates-de-qualidade-no-ci.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? E aqui a gente entra no Evolve Agent Dataset. Da mesma forma como a gente fez lá com o Pipeline para a gente fazer o Agent, a parte dos Datasets do Reg, a gente tem agora com o Agente. Mas em relação ao nosso Agente, o que acontece? Vamos imaginar o seguinte, vamos imaginar a seguinte situação. Se eu faço aquela pergunta, quanto usamos de ingestão esse mês? E o agente responde, 1320 GB, 88% da cota. É a resposta perfeita, mas só que se ele tiver inventado esse número em vez de consultar o sistema, você não tem como saber isso só olhando a resposta. Ela é idêntica nos dois casos. O que separa os dois é a trajetória. Ou seja, o Get Current Usage, ele foi chamado ou não? Então, esse tipo de coisa muda completamente.

**[00:55]** Porque agora a gente tem outros critérios, se você for olhar. Que no final das contas, se eu pegar aqui meus... Acho que é score labels. Evolve agent, né? Score labels. Aqui, ó. Então, são esses caras que a gente vai usar. Agent tool selection, agent forbidden tools, agent argument match, trajectory match. Max steps, clarification, refusal, ticket creation, expected terms. Esses caras aqui vão ser os caras que eu vou dar, de forma geral, o score para que eu consiga fazer aquela medição que eu estava querendo. E se você perceber, todo esse cara aqui, de forma geral, acaba, muitas vezes, não usando o modelo.

**[01:44]** Porque, nesse caso, a gente tem um ponto bem determinístico no meio dessa história em relação ao critério. que eu vou olhar, eu consigo verificar claramente, eu não preciso de um juiz para me dizer necessariamente todos esses detalhes e ficar comparando, né? Então, esse aí é o ponto importante, tá? Então, a nossa ideia é quando a gente consegue determinar e entender quando a gente está trabalhando. Como que a gente faz isso, no final das contas, tá? É o Python -m AppEvolveAgent, tá? Então... O que vai fazer, no final das contas, é ele vai rodar esses caras, tá? E depois ele vai trazer quais são os casos que ele encontrou como se fosse, como que eu posso dizer, com as respostas. Então, se eu rodar aqui Python -m AppAgent, tá? Ele vai pegar, ele está resetando.

**[02:43]** Os nossos tickets de suporte para a avaliação, porque esses tickets eles ficam armazenados ali localmente, né? E agora ele está rodando o agente. E o interessante é que ele roda o agente, como a gente tem essas informações claras, a gente consegue de forma determinística saber o que deu certo, o que não deu certo, baseado naquele nosso dataset, tá? Então isso aí é um ponto importante, tá? Deixa ele aguardar aqui. Vamos lá, mais alguns segundinhos. Ele tem 20 caras para fazer análise, né? Então vamos lá. E pronto, agora ele rodou, né? Então vamos analisar os casos aqui, ó. Tool Selection, 18 de 20, ok?

**[03:36]** Forbidden Tools, 20 de 20, isso foi muito bom, ou seja, Ele nunca tentou chamar uma ferramenta que ele não gostaria de ter chamado. Argument Match, 3 de 5, ou seja... duas vezes o cara, Ele não conseguiu passar os argumentos certos na nossa ferramenta. Trajectory match, 18 de 20, ou seja, ele seguiu, ele não seguiu duas vezes esse cara. Max steps, 20, ok, clarification, 18 de 20, refusal, 0 de 3, Ticket creation, 18 de 20, expected terms, 8 de 8. E aqui ele traz onde que ele falhou, o agent tool selection, agent argument match. Ele trouxe quais são os casos que ele não colocou. E se eu chegar aqui e abrir o meu Lang Fuse, eu vou ter exatamente aquilo que a gente já viu, né? Ou seja, eu tenho as minhas notas.

**[04:28]** Aqui nos termos, basicamente a mesma coisa que a gente realmente já teve experiência anterior. Mas a diferença agora é que eu tenho trajetória, eu tenho os passos, eu tenho clarificação, eu tenho os argumentos, se eles foram passados corretamente, e eu consigo saber onde eu tive exatamente um determinado problema. Então, isso aí acaba fazendo uma baita diferença quando a gente vai trabalhar. Então, isso aqui... Vamos dizer, galera, vale ouro, porque é a forma de a gente conseguir realmente verificar se um agente está trabalhando decentemente aqui para a gente. Então, argument match, esse cara aqui não bateu. Então, a gente começa a ver e entender onde estão os nossos problemas e tudo mais. Galera, eu sei que é bastante coisa, mas, de forma geral, eu acho que o mais importante aqui nesse aspecto é você entender como que você avalia, quais são os pontos que são importantes.

**[05:26]** Esse tipo de informação é valiosa para você conseguir entender... como que o agente está trabalhando, que é um pouco diferente de quando a gente estava trabalhando com o REG, eu não estava preocupado pelas interações, pela ordem das coisas, porque eu tinha um pipeline fixo. Porém, o REG tem desafios diferentes de agentes e desafios diferentes de REG ali no final das contas. Mesmo sabendo que um agente acabou consultando e chamando um pipeline do REG para ele conseguir pegar informação. Então, as coisas estão juntas ali no meio de toda a história, de uma forma ou de outra. Fechou? Então é isso aí, galera, que eu queria trazer para vocês.

---

← [Criando o dataset de evaluation do agente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a24-criando-o-dataset-de-evaluation-do-agente.md) · [Criando gates de qualidade no CI](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a26-criando-gates-de-qualidade-no-ci.md) →
