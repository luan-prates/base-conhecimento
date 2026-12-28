---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 21
titulo: "Teste e2e de validação do video"
duracao: "04:16"
status: transcrita
conteudo_id: 9213
video_id: "c201e069-1605-41c0-81d0-2fdd3d9ad377"
temas: []
---

# Teste e2e de validação do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Deletar arquivos após os testes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a20-deletar-arquivos-apos-os-testes.md) · [Implementar a validação de videos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a22-implementar-a-validacao-de-videos-no-laravel.md) →

## Transcrição

**[00:00]** Agora, então, o que a gente vai fazer? Nós vamos cuidar da parte de validação, mas antes disso eu vou escrever o nosso teste e eu vou validar algumas coisas bem importantes. Então, para seguir a mesma dinâmica de testes aqui, eu vou começar com o meu comentário. Lembrando que trabalhar com testes dessa forma é simplesmente para mostrar vários cenários diferentes, mas o motor do PHP não consegue interpretar isso daqui de forma direta. Então, no final dos sonhos é um pouco mais lento trabalhar com esse tipo de notation aqui. No PHP 8 já tem uma notation assim, que fica melhor, porque já é o próprio PHP valido e tudo mais. A gente já consegue trabalhar dessa forma, com atributos.

**[00:45]** Enfim, eu só queria mostrar se existem essas possibilidades, deixa eu deixar aqui o comentário. Então, o que a gente vai testar agora? Eu vou testar nossos validations. Então, Start, Validation. Por enquanto não está validado. Então, o que a gente espera? Eu espero que tenha um erro, mas não um exception, eu espero que contenha erros. Ou seja, eu espero que esteja todo um tratamento de erro de devolva, status code correto e tudo mais. Então, para a gente fazer o nosso teste, eu vou copiar aqui o nosso request, exatamente como está aqui. Então, eu vou fazer o nosso teste, só que no data eu vou enviar os dados vazios, ou seja, vai dar vários erros de validação.

**[01:34]** Então, se eu passo os dados vazios dessa forma aqui, eu espero que esse nosso response, o status code, pode passar o status code, mas eu vou esperar que este seja este aqui. Não foi processado, é um erro de 4.2.2. Então, é isso que eu espero do meu API quando eu passo dados incorretos. Ou seja, nesse caso aqui eu estou passando informações que são obrigatórias de forma correta. Se eu rodo esse teste aqui agora, vai falhar. Se eu rodo aqui, vai falhar. Vejo que tem uma série de erros aqui, porque a gente pode ler, é importante ler esses erros. Vejo que foram 4.2.2, mas retornou 1.500, porque a gente passou dados para lá e esses dados não foram validados.

**[02:21]** Eu espero que no meu controle já existam esses dados. Então, tem uma série de erros. Isso porque já não passou. O que mais que eu posso fazer? Eu posso verificar se essa estrutura, que é um response, para eu saber exatamente quais campos falharam. Olha, quais são os campos que eu preciso passar para ter um cadastro mínimo de um vídeo? Então, eu vou passar um JSON, um assert, um JSON estrutura. E quais são os erros que eu espero? Aqui nesse assert JSON estrutura, a gente pode utilizar um assert JSON validation errors. Então, eu quero que se tem um erro de validação, ele já pegue as estruturas de erros do próprio lado, retorne dentro de errors, etc.

**[03:08]** E eu quero verificar se lá dentro. O que é que eu preciso passar aqui para criar o mínimo de um vídeo? Que é o que a gente precisa passar aqui. São essas informações. Vou copiar aqui. Beleza. Vou remover tudo isso daqui. Então, eu espero que retorne para mim um título. Ou seja, quando eu não passo lá, se eu falo, espero que retorne um erro de título, de descrição, de ano, de duração, de rating, opnet e categories. A gente chama isso de categories ID, de anos ID, cast members ID, tanto faz, enfim. Então, está aí. Então, eu espero que esteja esse tipo de erro. Então, com isso, o nosso teste para garantir que essas informações aqui serão enviadas, está pronto.

**[03:58]** Se o código agora, obviamente, vai falhar, porque aqui o nosso vídeo é o controle, eu não tenho nenhum tipo de verificação. Eu simplesmente pego esses dados e simplesmente crio o nosso DTO de entrada, passo para o nosso use case e deixa acontecer. Então, o que a gente vai fazer a partir da próxima aula é criar, efetivamente, a nossa validação, a nossa SQLite Validator. Então, é isso aí e bora para a nossa próxima aula.

---

← [Deletar arquivos após os testes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a20-deletar-arquivos-apos-os-testes.md) · [Implementar a validação de videos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a22-implementar-a-validacao-de-videos-no-laravel.md) →
