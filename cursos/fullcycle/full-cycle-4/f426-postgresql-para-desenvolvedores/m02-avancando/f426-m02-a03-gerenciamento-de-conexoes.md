---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 3
titulo: "Gerenciamento de conexões"
duracao: "02:53"
status: transcrita
conteudo_id: 18695
video_id: "149b58dd-d63b-4812-8814-90d5174a6214"
temas: []
---

# Gerenciamento de conexões

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Hands on 2](../m02-avancando/f426-m02-a02-hands-on-2.md) · [Pooling](../m02-avancando/f426-m02-a04-pooling.md) →

## Transcrição

**[00:00]** Vamos lá então, pessoal. Vamos começar o nosso terceiro módulo aqui do curso de Postgres e vamos falar um pouquinho sobre gerenciamento de conexões. Eu acho que gerenciamento de conexão talvez seja o calcanhar de Aquiles de muitas aplicações. Se você já teve um servidor saturado por quantidade de requisições, Provavelmente por não fazer um gerenciamento de conexões ou fazer um mau gerenciamento de conexões. Eu acho que no Postgres é muito importante esse tema pelo que a gente falou lá no nosso módulo 1. No módulo 1 a gente falou um pouco sobre alguns conceitos e sobre alguns processos e a gente aprendeu que cada conexão no Postgres é um processo dedicado.

**[00:58]** Então, é muito importante a gente saber lidar com esses processos. A gente vai falar um pouquinho aqui de connection pooling, porque ele é obrigatório de ser utilizado em uma aplicação que utiliza o Postgres. Então, antes da gente ir para essa parte do connection pooling, vamos falar um pouquinho de por que é um desafio o gerenciamento de conexões. Exatamente por ser um processo dedicado, como a gente falou lá no módulo 1. O custo de criar e destruir um processo é muito alto. Então, em uma aplicação web moderna, se a gente for pegar lá, vamos lá, uma HTTP, o tempo de vida de uma requisição HTTP é de milissegundos. É muito rápido.

**[01:51]** Se você abre uma nova conexão para cada uma dessas requisições, o overhead de criação e destruição de processos no backend satura o servidor muito rápido. Então, para uma aplicação que precisa escalar para muitos usuários, você vai bater no limite de conexões. Vai ser a primeira coisa que vai te travar. Vai ser um gargalo na sua escalabilidade. Então... O fato de a gente ter um processo dedicado, o fato disso exigir processamento no back-end para cada abertura e fechamento de conexão, leva a gente às necessidades que a gente vai falar aqui para frente, né? Principalmente do connection pooling, que eu acho que é um dos mais importantes, e do PID Bouncer também, a gente vai falar um pouquinho aqui. Tá bom?

**[02:44]** Então vamos ver como que a gente resolve esse desafio aqui. De gerenciamento de conexões no Postgres, a ver se no próximo vídeo.

---

← [Hands on 2](../m02-avancando/f426-m02-a02-hands-on-2.md) · [Pooling](../m02-avancando/f426-m02-a04-pooling.md) →
