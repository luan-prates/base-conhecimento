---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Criação de monolitos modulares"
modulo: "Conceitos essenciais"
aula: 1
titulo: "Introdução"
duracao: "05:04"
status: transcrita
conteudo_id: 16821
video_id: "76c99f02-7826-4e3a-8c50-b9db54662a0e"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Criação de monolitos modulares](../f421-criacao-de-monolitos-modulares.md) › [Conceitos essenciais](f421-m01-conceitos-essenciais.md)

[O que é Monolito](../m01-conceitos-essenciais/f421-m01-a02-o-que-e-monolito.md) →

## Transcrição

**[00:00]** Fala galera, beleza? Sejam bem-vindos a mais um curso aqui do FullCycle. Eu queria falar com vocês agora sobre monolitos versus arquitetura modular. Já deve ter ouvido falar muito sobre monolitos, não sei se já trabalhou com isso, espero que não porque dá bastante dor de cabeça, brincadeiras à parte. Mas a gente vai aprender aqui um pouquinho de quais são as partes positivas e quais são as partes negativas de você trabalhar com monolito e fazer um paralelo de como você começa a mudar o monolito para uma arquitetura modular. Durante a minha carreira eu fiz isso inúmeras vezes, participei de vários projetos gigantes. para a gente fazer quebra de monolitos em microserviços e passando por um grande esquema onde você sai de monolito e passa por algumas fases antes de chegar ao microserviço. Então quero compartilhar aqui com vocês um pouco do conhecimento adquirido mais tudo que a gente tem na literatura que pode ajudar a gente aqui, beleza? Então vamos em frente!

**[00:50]** Qual que é o nosso principal objetivo aqui dentro desse treinamento. A gente compreender com profundidade a diferença entre um monolito tradicional e um monolito modular. A gente vai começar por isso vocês começarem a entender o que a gente chama de modulito é uma coisa entre um monolito e uma parte mais modular do sistema para depois a gente ir encaminhando para uma parte mais de micro serviço nos próximos treinamentos que a gente vai ter pela frente. Mais do que uma distinção técnica, isso tem uma grande diferença, tá? Que influencia diretamente na forma como a gente trabalha, no poder de entrega e no poder de divisão de topologia dos times, tá bom? Então tudo isso a gente vai aprender aqui pra vocês entenderem porque é importante você começar a fazer essa mudança dentro da sua arquitetura.

**[01:37]** Então, aqui a gente vai conseguir abordar um pouquinho como que a gente faz para evoluir o nosso software ao longo do tempo e a gente consegue melhorar o nosso tempo de resposta a mudanças no mercado, nosso time to market. Então, como que a gente consegue responder a isso de uma forma mais estratégica começando devagar, que não adianta nada você pegar um monolito gigante de uma empresa de vários anos ou com um monte de passivo tecnológico e querer mudar tudo do dia para a noite para microserviços. Possivelmente você vai demorar muito tempo, possivelmente você vai frustrar muita gente, possivelmente você vai falhar porque você não vai saber quebrar direito os contextos dele. Então é mais interessante você fazer isso de forma faseada normalmente, tá bom gente? Então vamos lá!

**[02:23]** Para vocês que me conhecem, sejam bem-vindos de novo a uma aula comigo. Para quem ainda não me conhece, deixa eu me apresentar aqui rapidamente. Sou Natan Pasquarelli, sou gerente de engenharia no Banco Itaú. Trabalho há mais de 15 anos lá no Banco Itaú, já trabalho há muito tempo na área de tecnologia. Como escrito aqui, estou há mais de 20 anos trabalhando com TI, sou fundador do Eurekalabs, se você ainda não conhece, é o Eurekalabs.com, tem como objetivo formar líderes diferenciados, líderes que estão pensando num futuro mais promissor, um futuro sustentável, onde a gente pensa não só nas entregas do dia a dia, não só no poder de entrega, mas na formação de time, na formação de pessoas melhores do que nós e na formação de uma sociedade que consiga evoluir ao longo do tempo. Então a gente está pensando numa liderança, não aquela liderança um pouco mais tonta do dia-a-dia, mas uma liderança sim que é propositiva e consegue mudar as coisas para um lado onde a gente acredita que faz mais sentido na nossa liderança, principalmente em tecnologia. Beleza, gente? Então dá um pulo lá no Eurekalabs, tem um pouco de conteúdo gratuito e também tem os cursos focados aí para quem quiser evoluir sua visão de gestão.

**[03:31]** Eu sou criador também do natanpf.com, um site simples onde eu compartilho algumas ideias, alguns artigos sobre tecnologia, sobre liderança e sobre inovação também. E ali tem algumas pessoas que também compartilham. Um site onde a gente tem muitas trocas de ideia, tá bom, gente? Então, mais de 20 anos trabalhando com o TEI, mais de 8 anos em cargo de liderança e tô indo acho que pra 9 anos trabalhando com cargo de liderança, desde tech lead, coordenador, gerente. Agora como gerente liderando times normalmente entre 70 pessoas, às vezes chegando a 107 pessoas. Fica mudando um pouquinho ao longo do tempo, mas eu tô sempre por aí. Bom, quer me conhecer um pouco melhor? Tá aqui meu LinkedIn, Natan Pasquarelli Freitas, me adiciona. Esse curso não é só sobre a gente passar o conhecimento, mas é sobre a gente se conectar. Então, se conectem comigo. Aumenta a sua rede de relacionamento, isso é sempre positivo pra todo mundo. Pra você e pra mim, isso é positivo. Então, me adiciona lá no LinkedIn. Me adiciona no Instagram, se você quiser ver um pouquinho da minha vida. É super aberto, tô aqui pra trocar com vocês.

**[04:37]** eu passo um pouco do dia a dia, como eu trabalho com TI e como eu sou aficionado por TI muita coisa de tecnologia lá você vai ter que ver também, fora quando eu viajo, quando eu faço minhas coisas pessoais aí você vai ter que me aturar viajando por aí e vamos lá, sou fundador do Eureka Labs, como eu falei que você pode procurar no LinkedIn ou no Instagram, arroba Eureka Labs com Camudo, beleza? Bom, agora que a gente já se conhece, agora que eu já te falei qual o objetivo da nossa aula, vamos começar?

---

[O que é Monolito](../m01-conceitos-essenciais/f421-m01-a02-o-que-e-monolito.md) →
