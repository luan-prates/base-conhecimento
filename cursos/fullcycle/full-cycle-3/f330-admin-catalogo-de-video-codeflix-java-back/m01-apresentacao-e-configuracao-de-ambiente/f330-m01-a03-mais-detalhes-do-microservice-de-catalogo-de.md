---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Apresentação e configuração de ambiente"
aula: 3
titulo: "Mais detalhes do microservice de catálogo de vídeos"
duracao: "02:02"
status: transcrita
conteudo_id: 8260
video_id: "3002b31c-9aa2-482f-a995-1e1e6ac603aa"
temas: []
---

# Mais detalhes do microservice de catálogo de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Apresentação e configuração de ambiente](f330-m01-apresentacao-e-configuracao-de-ambiente.md)

← [Diagrama C4 do projeto](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a02-diagrama-c4-do-projeto.md) · [Configurando o ambiente para java 17](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a04-configurando-o-ambiente-para-java-17.md) →

## Transcrição

**[00:00]** Bom, fazendo um deep dive aqui no C4 da nossa aplicação, né, do microserviço de administrador de catálogo de vídeo, a gente já tem uma outra picture. Aqui os containers, os componentes, são outros, né, então a gente tem a nossa aplicação, que a gente chamou de app, que vai ser o microserviço qual vamos estar construindo nesse módulo. Essa aplicação vai ser Java, né, 17, com Spring Boot, e como camada de persistência a gente vai estar utilizando o MySQL, um banco de dados muito confiável e que já é muito robusto há bastante tempo no mercado. Para armazenar os vídeos, os mp4s brutos, a gente vai estar utilizando o Google Cloud Storage, como um object storage, ele é análogo a outros como o S3 da AWS, que é muito famoso, mas aqui utilizaremos a GCP.

**[00:56]** Para se comunicar com o encoder de vídeos, como eu comentei na última aula, é um outro microserviço que vai converter o mp4 em pequenas partes e diferentes formatos para que cada device do assinante possa ler, essa comunicação entre a nossa app e o encoder vai ser feita via RabbitMQ, então a gente vai ter uma fila videos.new, que a gente vai mandar toda vez que tiver um vídeo novo a ser convertido, e vamos receber, de volta, uma novidade na fila videos.converted, onde a gente vai pegar esse arquivo e devolver para o Google Cloud Storage. É legal informar também que a gente vai ter um Kafka Connect, que vai utilizar o driver do Debian, que é um change data capture do nosso MySQL, então toda vez que houver alguma alteração no nosso MySQL, esse change data capture junto do Kafka Connect vai notificar uma fila e vai replicar essa informação para uma outra API, que vai ser o microserviço do catálogo em si.

**[01:56]** Então a gente tem bastante coisa, está muito completo, e bora por a mão na massa.

---

← [Diagrama C4 do projeto](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a02-diagrama-c4-do-projeto.md) · [Configurando o ambiente para java 17](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a04-configurando-o-ambiente-para-java-17.md) →
