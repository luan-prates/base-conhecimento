---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 16
titulo: "Gerenciamento de Recurso - Como usar no Docker Compose"
duracao: "03:35"
status: transcrita
conteudo_id: 591
video_id: "2ee3dbb4-22ba-4884-b5cc-a435412497f1"
temas: []
---

# Gerenciamento de Recurso - Como usar no Docker Compose

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Gerenciamento de Recurso - Gerenciamento de Memória na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a15-gerenciamento-de-recurso-gerenciamento-de-memoria.md) · [Quiz 11](../m26-quiz-11/dp05-m26-a01-quiz-11.md) →

## Transcrição

**[00:00]** Bom, você aprendeu então como gerenciar CPU, como gerenciar memória, aprendeu os conceitos, mas eu tenho certeza que agora na tua cabeça tá, pô, beleza Fabrício, a gente fez via linha de comando, como é que eu faço isso no Docker Compose, né? Então, vamos ver como fazer isso. Novamente eu tô aqui com o meu Docker zerado, Docker Container LS, tá lá, sem nada. Se eu vir aqui, ó, e rodar a aplicação, ela não está funcionando. E aí eu vou fazer o seguinte, eu vou vir aqui no VS Code com o Compose que eu já estava utilizando para o restart e para o health check. E aqui eu vou adicionar as informações do Compose. A primeira coisa que eu posso colocar aqui é o CPU-7. No CPU-7 eu vou determinar aí quais processadores que eu vou utilizar, quais cores. Aí eu coloco aqui CPU-7, posso colocar aqui o 0, por exemplo. Lembrando que isso aqui não é obrigatório, isso não precisa, inclusive eu não recomendo que você coloque ali, a não ser para casos muito específicos.

**[01:07]** E o próximo aqui é o MemSwapLimit, onde você define a memória swap. Vamos botar aqui 512 MB, por exemplo. E agora, na hora de especificar CPU e memória, você vai utilizar aqui um campo chamado deploy. O campo deploy, ele tem ali algumas informações mais refinadas de execução de container com o compose. Então, dentro do deploy, você vai ter muito mais informações. Você pode habilitar as capa bits, enfim, muito mais informações aqui. a gente vai ver mais sobre o deploy aqui quando eu evoluir aqui no curso e quando a gente foi falar de Docker Swarm, mas dentro do deploy eu tenho aqui os resources, que são os recursos e aqui as limitações de recursos, onde eu consigo colocar CPUs, colocar aqui 0.5 por exemplo e aqui a parte de memória e aí eu posso colocar 512 MB de memória vou até fazer o seguinte vou colocar aqui menos enfim pode botar 5 enfim, eu vou colocar aqui e aí sim eu vou estar trabalhando da mesma forma que eu fiz ali com os comandos e aí eu venho aqui, docker compose up, menos d, ele vai fazer aqui o deploy, certo?

**[02:40]** da minha aplicação, deixa terminar aqui beleza, executou pul, beleza, ok se eu vir aqui agora dá um refresh, tá lá tô com o simulador do caos, eu posso estressar aqui a minha CPU estressar aqui a minha memória que aí vai ter o mesmo comportamento que eu vou estar definindo da mesma forma que eu fiz lá com a linha de comando então agora você sabe como executar com linha de comando e também utilizando o doc a compouso de novo cara se você utilizar o seu ambiente de desenvolvimento com essas limitações cara o seu cenário vai ser muito mais muito mais parecido com ambiente real e você vai conseguir executar a sua aplicação, desenvolver a aplicação de uma forma muito mais eficiente, sabendo qual vai ser a performance real da aplicação no ambiente de produção.

---

← [Gerenciamento de Recurso - Gerenciamento de Memória na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a15-gerenciamento-de-recurso-gerenciamento-de-memoria.md) · [Quiz 11](../m26-quiz-11/dp05-m26-a01-quiz-11.md) →
