---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Criar controllers de categorias e testes com TDD"
aula: 3
titulo: "Usar spies do phpunit no controller de listagem"
duracao: "02:08"
status: transcrita
conteudo_id: 7847
video_id: "a8d0b8d0-b769-4a57-9a64-05de255e62ee"
temas: []
---

# Usar spies do phpunit no controller de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Criar controllers de categorias e testes com TDD](f338-m08-criar-controllers-de-categorias-e.md)

← [Finalizando controller de listagem das categorias e tdd](../m08-criar-controllers-de-categorias-e/f338-m08-a02-finalizando-controller-de-listagem-das-categorias.md) · [Criar teste de integração no controller de listagem das categorias](../m08-criar-controllers-de-categorias-e/f338-m08-a04-criar-teste-de-integracao-no-controller-de.md) →

## Transcrição

**[00:00]** Uma promessa que eu falei que ia fazer e não vou deixar passar, que é justamente fazer o SPIAS ali para verificar se realmente está chamando o método correto lá do nosso use case. Então, para voltar aqui no nosso teste, vou vir dentro de testes, nosso unit, app, htp controllers, temos aqui o nosso categor controller. Eu vou validar que ele realmente está chamando o nosso meta execute, ou seja, o nosso índex aqui ó, está chamando o meta execute, lá do nosso controller, ou seja, do nosso use case. Então, primeira coisa que a gente vai fazer, eu vou SPIAR o nosso use case, então eu vou criar esse mock novamente, lá embaixo, mock do use case, mas aqui eu não vou criar um mock, vou simplesmente SPIAR ele, certo, da mesma forma, aqui eu preciso também ter um meta execute, vou deixar a variável com esse nome aqui mesmo, não tem problema, pega e abriu, ok.

**[00:57]** Então, a gente já tem o nosso mock, o nosso use case, aqui o nosso controller tem que criar de novo, se não criou ele de novo, não tem necessidade não, eu posso simplesmente pegar o nosso controller e agora a gente passa o nosso mock use case, deixa eu colocar o agora que eu passo ele, legal, não precisa do nosso response, e agora eu vou simplesmente validar que foi chamado o meta execute, ou seja, o nosso índex do controller que chamou o meta execute do nosso controller. Então, passo o mock use case, e aqui eu vou verificar se realmente chamou o meta execute.

**[01:42]** Ctrl Alt R, e está passando da mesma forma, então agora eu estou garantindo que realmente está chamando o meta execute. Se você quiser garantir que realmente está chamando, ver se o nosso teste está pegando certinho, olha aqui, o primeiro fixo está chamando o meta, por exemplo, execute 2, você vai ver que não vai passar porque, obviamente, o nosso meta do índex do nosso controller chamou o meta execute do nosso use case, é isso que eu preciso. Então é isso aí, e bora para a próxima.

---

← [Finalizando controller de listagem das categorias e tdd](../m08-criar-controllers-de-categorias-e/f338-m08-a02-finalizando-controller-de-listagem-das-categorias.md) · [Criar teste de integração no controller de listagem das categorias](../m08-criar-controllers-de-categorias-e/f338-m08-a04-criar-teste-de-integracao-no-controller-de.md) →
