---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 4
titulo: "Sobre os eventos e o RabbitMQ"
duracao: "02:13"
status: transcrita
conteudo_id: 9207
video_id: "95d81d98-b1c5-4679-806c-dcb33915b242"
temas: []
---

# Sobre os eventos e o RabbitMQ

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Novo modelo de validação](../m15-domain-video/f336-m15-a03-novo-modelo-de-validacao.md) · [Sobre o storage dos arquivos](../m15-domain-video/f336-m15-a05-sobre-o-storage-dos-arquivos.md) →

## Transcrição

**[00:00]** Fala pessoal, beleza? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui a gente vai falar um pouco também sobre os eventos de RAPTMQ que a gente vai estar trazendo, não necessariamente nesse capítulo, mas nessa parte de vídeos que a gente vai estar fazendo daqui pra frente, ok? Então o que vai acontecer? Por que a gente vai utilizar os eventos e o RAPTMQ e até trazendo um pouquinho aí de conceitos de arquitetura orientada a eventos, né? Na hora que eu subir um vídeo ali, na hora que eu criar um novo vídeo ou eventualmente eu estiver atualizando algum vídeo, eu vou salvar na nuvem o meu Venu P4 e eu preciso soltar um evento avisando para o serviço de encode de que eu subi o meu vídeo. Então eu solto um evento lá para o serviço de encode ficar sabendo, ser notificado sobre isso e começar a encodar aquele vídeo e daqui a pouco esse serviço de encode vai me retornar uma mensagem também, vai me retornar um evento, vai soltar um evento ali que eu vou estar escutando, avisando de que, poxa, processei, tá processado, tá aqui o link. E aí eu venho aqui e atualizo aí o meu vídeo. Então, né, essa aula aqui é só pra dar um destaque nisso aí, a gente vai trabalhar um pouco aí com o RAPTMQ, foi uma decisão arquitetural de utilizar o RAPTMQ pra essa parte dos eventos, né? E quando a gente subir um vídeo ou quando eu atualizar um vídeo, a gente vai precisar avisar, né, soltar um evento ali avisando para o mundo externo que um vídeo foi cadastrado e aí outros serviços que quiserem escutar aquele vídeo ali, vai, perdão, escutarem aquele evento, vão saber e vão executar o processo que eles precisam executar. E aí, eventualmente, o encode vai acabar soltando o evento também que a gente vai escutar, que é vídeo encodado, e a gente vem aqui e atualiza. E bom, um ponto aí legal da gente falar também é que a gente vai trabalhar com conformação de recebimento de mensagem, né? Ou seja, pra

**[01:42]** garantir que a mensagem nunca vai se perder no meio do caminho, a gente vai trabalhar com a garantia de entrega, né, e a conformação de entrega. Então, sempre que eu soltar o evento, né, eu vou esperar receber uma conformação de entrega ali, né, do RAPT. Ok? E bom, essa aula era mais pra dar a visibilidade disso aí, vai ser muito massa aí, que a gente vai trazer nos próximos capítulos, né, nessa parte de vídeo. Então, pra gente já dar essa visibilidade e já se preparar aí, que vai ser muito massa, beleza? Muito obrigado por estar comigo nessa aula e até a próxima. Abração. Valeu!

---

← [Novo modelo de validação](../m15-domain-video/f336-m15-a03-novo-modelo-de-validacao.md) · [Sobre o storage dos arquivos](../m15-domain-video/f336-m15-a05-sobre-o-storage-dos-arquivos.md) →
