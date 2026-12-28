---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 5
titulo: "Sobre o storage dos arquivos"
duracao: "02:00"
status: transcrita
conteudo_id: 9208
video_id: "2beab6f0-237b-44f4-b37d-b389cf082358"
temas: []
---

# Sobre o storage dos arquivos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Sobre os eventos e o RabbitMQ](../m15-domain-video/f336-m15-a04-sobre-os-eventos-e-o-rabbitmq.md) · [Setup dos testes do Agregado Video](../m15-domain-video/f336-m15-a06-setup-dos-testes-do-agregado-video.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E ainda falando sobre as novidades que a gente vai ter nos próximos capítulos referente à agregação de vídeo, as features referentes ao vídeo, a gente vai ter o storage também. Eu vou subir imagens, eu vou subir vídeos, eu vou precisar de um storage para guardar esses caras. Então, a gente vai usar o storage do GCP, do Google Cloud Platform, que é o Cloud Storage, que é o Google Cloud Storage. Então, a gente vai estar usando esse cara para estar salvando os nossos arquivos na nuvem e vai ser bem massa, porque vai ser a primeira vez que a gente vai ter usado aqui, nas aulas da Full Cycle. Então, a gente vai trabalhar com esses caras, utilizando o Clean Architecture, vai mostrar certinho até onde que tem que estar ali as bibs do Google, aonde que não tem que estar. Então, a gente vai acabar segregando certinho as camadas e mostrando para você como trabalhar com o storage de uma maneira bem compliant, digamos assim, com o Clean Architecture, sem colocar código de bib ali no meio do seu use case ou algo assim. Então, vai ser bem massa a gente usar aí, beleza?

**[00:56]** E, bom, também a gente vai acabar fazendo o encodimento do vídeo e vai precisar guardar ali em algum lugar, vai ser no storage também, onde estão esses arquivos encodados, ok? Então, só trazendo aí para dar visibilidade, que vai ser bem legal, a gente vai trabalhar também com o storage, o storage lá no Google Cloud Platform e aí tem os análogos, a AWS tem o S3, a Azure tem ali o seu blog storage, o storage account e o blog storage, que é o análogo ao cloud storage do GCP ou S3 lá da AWS. Então, dá para a gente fazer uma analogia e a gente já vai saber como trabalhar com qualquer um desses terceiros aí, qualquer um desses cloud providers aí. Vai ser praticamente a mesma coisa, vai ser isolar ali, um gateway desse cara, nosso use case vai ter uma interface, ele vai acabar tendo uma interface aí desse gateway. Então, na hora que a gente chegar vai ser mais fácil da gente entender certinho, mas já trazendo aí para dar visibilidade que a gente vai trabalhar com esse cara e vai ser bem massa, beleza?

**[01:57]** Muito obrigado e até a próxima aula. Valeu, abração.

---

← [Sobre os eventos e o RabbitMQ](../m15-domain-video/f336-m15-a04-sobre-os-eventos-e-o-rabbitmq.md) · [Setup dos testes do Agregado Video](../m15-domain-video/f336-m15-a06-setup-dos-testes-do-agregado-video.md) →
