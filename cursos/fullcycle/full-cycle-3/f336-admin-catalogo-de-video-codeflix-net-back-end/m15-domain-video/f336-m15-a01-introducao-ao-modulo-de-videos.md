---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 1
titulo: "Introdução ao módulo de vídeos"
duracao: "02:43"
status: transcrita
conteudo_id: 9204
video_id: "2a25a8a2-50c7-4179-ae9c-782c2daf8bbe"
temas: []
---

# Introdução ao módulo de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Ajustes para ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a24-ajustes-para-ordenacao-no-endpoint-de-listagem.md) · [Sobre a entidade e raiz de agregação Video](../m15-domain-video/f336-m15-a02-sobre-a-entidade-e-raiz-de-agregacao-video.md) →

## Transcrição

**[00:00]** Opa! Fala, pessoal. Tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula e a mais um capítulo. Na última aula, a gente encerrou a parte de infraestrutura e API ali. Na verdade, a parte de API e testing end-to-end da nossa parte do Cache Member, e agora a gente entra aqui no... Vamos lá? No vídeo, que é o carinha que a gente tanto esperava, que é um dos carinhas que a gente vai mais utilizar, filtros, utilizar periféricos de infra, vai utilizar eventos, vai ser muito, muito bacana. Então, a gente já fez ali o nosso Category, a gente fez também o Genre, também o Cache Member, a gente já fez até aqui, e a gente parte, então, para o nosso vídeo. E o que a gente vai ter de diferente no vídeo? Se a gente relembrar aquele diagraminha que a gente fez lá no início, até aqui todos utilizaram o Create, Delete, Get, Upgrade, tudo ok, porém, no vídeo, a gente vai ter alguns carinhas a mais.

**[00:55]** A gente vai, por exemplo, precisar usar o Google Cloud Storage, para salvar o nosso vídeo. Também a gente vai precisar, não só o vídeo, como as imagens, as imagens da capinha, as tangs, etc. A gente vai precisar do nosso Google Storage, Google Cloud Storage, na verdade. A gente também vai precisar, na hora que a gente fazer o upload de um vídeo, a gente tem que mandar uma notificação para o nosso serviço de encoding. E esse serviço de encoding vai ser o responsável por encodar esse vídeo, transformar esse vídeo, que é um vídeo ali em MP4 comum, transformar isso em um vídeo preparado para streaming de vídeo, porque um arquivo MP4 é um arquivo só, não é um arquivo otimizado para streaming de vídeo. O streaming de vídeo já acontece, tem as faixas de resolução, tem N componentes ali, então a gente precisa do encoding para transformar um vídeo comum, MP4, em um arquivo ali, feito para ser streamado através de browsers, de TVs, etc.

**[01:47]** Ok? Bom, dito isso também, a gente vai utilizar o RabbitMQ, a gente vai utilizar o Google Cloud Storage, a gente já vê que vai ser um pouco diferente, um pouco não, vai ser bastante diferente das outras agregações que a gente trabalhou, Category, Genre, Cache Member, que foram muito massas, mas o que envolvia ali era mais o banco de dados, e realmente ali foi legal para a gente pegar bem a estrutura da Clean Architecture, as camadas ali, o fluxo de dependência, foi bem legal. Mas agora a gente parte para um desafio um pouquinho maior, que é trabalhar com o Rabbit, com mensageria, com eventos, utilizar também uma estrutura externa de storage, vai ser bem bacana utilizar isso tudo. Ok? E, bom, essa aula aqui era uma introdução, nas próximas aulas a gente vai pegar um pouquinho de cada parte dessa aqui, um pouquinho do Rabbit, um pouquinho também do Google Cloud Storage, para a gente falar um pouquinho deles, e também para a gente se preparar para partir para a parte prática daqui a pouco.

**[02:39]** Beleza? Bom, muito obrigado por estar comigo em mais uma aula, e até a próxima. Abração. Valeu.

---

← [Ajustes para ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a24-ajustes-para-ordenacao-no-endpoint-de-listagem.md) · [Sobre a entidade e raiz de agregação Video](../m15-domain-video/f336-m15-a02-sobre-a-entidade-e-raiz-de-agregacao-video.md) →
