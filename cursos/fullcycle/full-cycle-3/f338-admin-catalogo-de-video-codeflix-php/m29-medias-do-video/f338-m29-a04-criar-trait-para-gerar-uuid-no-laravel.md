---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 4
titulo: "Criar trait para gerar uuid no laravel"
duracao: "03:09"
status: transcrita
conteudo_id: 8910
video_id: "7f5f9bc2-b245-4121-a77a-66db112ca36b"
temas: []
---

# Criar trait para gerar uuid no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Using closures no laravel para gerar uuid](../m29-medias-do-video/f338-m29-a03-using-closures-no-laravel-para-gerar-uuid.md) · [Teste unitário do model de imagem do video](../m29-medias-do-video/f338-m29-a05-teste-unitario-do-model-de-imagem-do-video.md) →

## Transcrição

**[00:00]** O que é que a gente vai fazer agora? Algo bem legal. Na última aula a gente criou essa nossa lógica onde antes de a gente inserir um valor pelo ID, a gente escreveu um model booted, onde a gente monitora antes de escrever um valor, a gente pega o ID deste model e coloca e gera um ID para ele, automaticamente. Dessa forma aqui funciona, é legal, só que eu terei que fazer isso em todos os models que eu não estou recebendo esse ID da entidade, seja lá do nosso domínio, que no caso este caso aqui representa um objeto de valor. Então eu tenho este mesmo caso aqui no mídia e eu tenho aqui no nosso image, então eu tenho que repetir este mesmo processo, sem problema, de forma alguma, mas eu posso fazer uma forma que eu consiga garantir isso inclusive no teste, como? Através de uma trait, então vou criar uma trait, vou colocar aqui dentro de models, um arquivo, vai ficar traits, e eu vou chamar essa trait aqui, por exemplo, UID trait, e ela vai receber esse processo.

**[00:59]** Obviamente pode gerar esse seu ID através de um Observer, tanto faz, vamos definir o namespace dessa nossa trait, qual que é o namespace dela? Então namespace, app, models, app, models, traits, ela vai ser uma trait com o nome de UUID trait. Beleza? Aí o que que eu vou fazer? Eu vou dar um CTRL X nesse cara aqui, nesse corte que a gente fez na última aula, joga ele pra cá, pra nossa trait, perfeito? Tem que importar com o str, deixa eu tirar ele daqui, e joga ele pra cá, pra nossa trait, pronto, trait tá criada e a gente delegou pra cá. E agora qual que é o legal? Eu vou vir aqui no teste, pra fazer o teste justamente falhar, e eu vou falar, olha, esse model aqui, ele precisa utilizar a nossa trait, que é a UUID trait. Ele precisa utilizar essa nossa UUID trait.

**[02:08]** Não importou, deixa eu importar ele aqui então. Vou dar um use, opa, vou vir aqui no teste, e vou importar essa trait que eu tô utilizando. Use UUID trait. Perfeito, deixa eu rodar o teste, CTRL ALT F, tá falhando, porque eu não tô utilizando essa trait, e agora eu tenho que vir no nosso model, no nosso model mídia, e agora eu sou obrigado a utilizar o nosso UUID trait. Roda o teste de novo, e agora eu espero que passe. CTRL ALT F e passou. Maravilha, agora a gente tem uma trait que vai gerar UUID pra gente. Todo nosso model que não recebe essa ID do domínio, ele utiliza essa trait e tá feito. Isso resolve muita coisa pra gente. Isso aí, e bora pra nossa próxima aula.

---

← [Using closures no laravel para gerar uuid](../m29-medias-do-video/f338-m29-a03-using-closures-no-laravel-para-gerar-uuid.md) · [Teste unitário do model de imagem do video](../m29-medias-do-video/f338-m29-a05-teste-unitario-do-model-de-imagem-do-video.md) →
