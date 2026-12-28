---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 1
titulo: "Boas-vindas ao módulo de infrastructure de video"
duracao: "01:08"
status: transcrita
conteudo_id: 9652
video_id: "11f91ec4-997e-4716-bea6-56bc3c287b78"
temas: []
---

# Boas-vindas ao módulo de infrastructure de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Implementando o caso de uso de listagem de vídeo](../m23-use-cases-video/f330-m23-a13-implementando-o-caso-de-uso-de-listagem-de-video.md) · [Criando a entidade jpa de video](../m24-infrastructure-de-video/f330-m24-a02-criando-a-entidade-jpa-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e bem-vindos a mais um módulo, um módulo muito aguardado por vocês, ou pelo menos por mim, porque é um módulo que traz muito conteúdo novo. A gente sai um pouquinho da mesmice que a gente veio aqui dos vários CRUDs e vamos ter uma integração agora com o Storage, com o GCP, o que já é uma coisa nova, e além disso uma integração com o RabbitMQ, a nossa ferramenta de mensageria. Então tem bastante coisa nova, a gente vai basicamente toda vez que armazenar um vídeo, salvar o vídeo, na mesma transação vamos emitir um domain event, que é basicamente uma mensagem no RabbitMQ para chegar ao microservice que vai fazer o encoding daquele vídeo em um formato mais amigável e vamos ter a resposta também desse outro microservice através do RabbitMQ, então esse cara é um módulo muito especial que a gente vai aprender bastante coisa, bastante coisa nova e eu estou muito ansioso para começar, então bora lá?

---

← [Implementando o caso de uso de listagem de vídeo](../m23-use-cases-video/f330-m23-a13-implementando-o-caso-de-uso-de-listagem-de-video.md) · [Criando a entidade jpa de video](../m24-infrastructure-de-video/f330-m24-a02-criando-a-entidade-jpa-de-video.md) →
