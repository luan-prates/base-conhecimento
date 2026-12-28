---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 11
titulo: "Criando as undo migrations das entidades de video"
duracao: "02:52"
status: transcrita
conteudo_id: 9771
video_id: "56fe4885-e8f3-413d-b5a3-f1832805b3a3"
temas: []
---

# Criando as undo migrations das entidades de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Criando as migrations das entidades de video](../m24-infrastructure-de-video/f330-m24-a10-criando-as-migrations-das-entidades-de-video.md) · [Refatorando nome da tabela de category](../m24-infrastructure-de-video/f330-m24-a12-refatorando-nome-da-tabela-de-category.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a uma aula rápida, na verdade, porque faltou criar o rollback, o script de rollback, do nosso vídeo. Então, bora lá! Eu copiei aqui do vídeo, vou mudar pra U, só pra manter o mesmo nome, e aí eu vou apagar isso aqui, vamos usar aqui o drop, aqui drop também, beleza, aqui drop, beleza, aqui drop, drop, e drop, excelente. E só tem um detalhe aqui, a ordem, né, esse cara tem que ser primeiro, primeiro, depois vídeos, e vídeos por último, né, aí eu paro assim, inclusive a gente até pode testar, deixa eu abrir o meu datagrip aqui, vamos testar pra ver se não vai dar nenhum problema de constraint, mas eu acho que essa é a ordem correta, né, vamos ver aqui. Vídeo faz referência pra elas, e esses aqui faz referência para o vídeo e para a categoria, ok. Então, talvez, na verdade, esses dois aqui precisam vir depois

**[01:57]** do vídeo, aí agora sim, vamos executar aqui, deixa eu abrir uma nova, um console, pra esses caras, vamos executar, ver se vai executar com sucesso, não dá nenhum problema de constraint, ok, ok, ok, perfeito. Então essa é a ordem mesmo. Exit, eu vou dar um clean aqui, perfeito, e vou dar um migrate de novo. Excelente. Bom, é isso, né, script de rollback criado também.

**[02:48]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando as migrations das entidades de video](../m24-infrastructure-de-video/f330-m24-a10-criando-as-migrations-das-entidades-de-video.md) · [Refatorando nome da tabela de category](../m24-infrastructure-de-video/f330-m24-a12-refatorando-nome-da-tabela-de-category.md) →
