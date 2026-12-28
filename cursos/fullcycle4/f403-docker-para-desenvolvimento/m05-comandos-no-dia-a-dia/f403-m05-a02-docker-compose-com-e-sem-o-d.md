---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 2
titulo: "Docker compose com e sem o -d"
duracao: "02:11"
status: transcrita
conteudo_id: 14703
video_id: "ca46d7ef-7ec9-4534-948a-56b53b3fdb10"
temas: []
---

# Docker compose com e sem o -d

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Como resolver problemas gerais que acontecem no Docker](../m05-comandos-no-dia-a-dia/f403-m05-a01-como-resolver-problemas-gerais-que-acontecem-no.md) · [Docker compose run](../m05-comandos-no-dia-a-dia/f403-m05-a03-docker-compose-run.md) →

## Transcrição revisada pela plataforma

Continuando a nossa saga aqui no nosso Docker para desenvolvimento, agora eu quero falar sobre uma questão bem simples, mas que gera dúvida em muita gente e também, às vezes, a gente nem se toca de qual opção usar ali com o Docker Compose, que é a opção -d e sem o -d.

Então, vamos aqui para o VS Code.

Durante a maioria das aulas que nós fizemos aqui com o Docker Compose, eu acabei rodando o up. Não é porque eu estou necessariamente recomendando que você faça assim para o seu desenvolvimento. É justamente porque, principalmente na hora de gravar as aulas, eu quero ver se os meus containers estão subindo, e o up sem o -d já vai mostrar os logs de início.

Mas, num cenário em que você tem o seu Docker bem configurado, você tem ali os health checks, está tudo bonitinho, se você coloca o up, o único motivo que eu vejo é se você quiser acompanhar os logs que os containers vão mostrando ali. Mas você acaba perdendo esse terminal.

No dia a dia, eu prefiro fazer com o -d, para poder deixar esse terminal aqui livre, sendo que eu não tenho nada além para ficar olhando nos logs. Mas, se você tem um cenário ali que você vai ficar acompanhando os logs, até vai valer a pena rodar sem o -d.

Mesmo que você coloque o -d, você pode acompanhar os logs depois. A gente vai falar sobre esse comando, docker compose logs. Você pode ver todos os logs ou ver o log apenas de um container específico.

Então, isso vai da praticidade. Mas aqui você já libera logo o seu terminal, obviamente, e já pode sair fazendo outros comandos. Ele vai segurar a criação do banco, do Data Health, enfim, demorou alguns segundinhos, mas eu já posso fazer o exec, posso fazer outras coisas, enfim.

É uma dica bem simples, mas que convém falar aqui para vocês.

Vamos seguir a nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, 10, beleza? Continuando a nossa saga aqui no nosso Docker para desenvolvimento, agora eu quero falar sobre uma questão bem simples, mas que gera dúvida em muita gente e também às vezes a gente nem se toca de qual opção usar ali com o Docker Compose, que é a opção "-d", e sem o "-d". Então bora aqui para o VS Code. Durante a maioria das aulas que nós fizemos aqui com o Docker Compose, eu acabei rodando o up. Não é porque eu estou necessariamente recomendando que você faça assim para o seu desenvolvimento. É justamente porque, principalmente na hora de gravar as aulas, eu quero ver se os meus containers estão subindo e o up 100-d já vai mostrar os logs de cara. Mas num cenário em que você tem o seu Docker bem configurado, você tem ali os health checks, está tudo bonitinho, se você coloca o up, o único motivo que eu vejo é se você quiser ter... acompanhar os logs que os containers vão mostrando ali.

**[01:04]** Mas você acaba perdendo esse terminal. No dia a dia, eu prefiro fazer com o "-d", para poder deixar esse terminal aqui livre, sendo que eu não tenho nada além para ficar olhando nos logs. Mas se você tem um cenário ali que você vai ficar acompanhando os logs, até vai valer a pena sem o "-d". Mas mesmo que você coloque o "-d", você pode acompanhar os logs, depois a gente vai falar sobre esse comando, docker compose logs, você pode ver todos os logs como ver o log apenas de um container específico. Então isso vai da praticidade, mas aqui se já libera logo o seu terminal obviamente, e você já pode ir sair fazendo outros comandos aqui ele vai segurar a criação do banco da Tata Health, enfim, demorou alguns segundinhos, mas eu já posso fazer o exec, posso fazer outras coisas, enfim, então é uma dica bem simples, mas que convém falar aqui pra vocês.

**[02:07]** Então vamos seguir a nossa saga, é isso aí. E até a próxima.

---

← [Como resolver problemas gerais que acontecem no Docker](../m05-comandos-no-dia-a-dia/f403-m05-a01-como-resolver-problemas-gerais-que-acontecem-no.md) · [Docker compose run](../m05-comandos-no-dia-a-dia/f403-m05-a03-docker-compose-run.md) →
