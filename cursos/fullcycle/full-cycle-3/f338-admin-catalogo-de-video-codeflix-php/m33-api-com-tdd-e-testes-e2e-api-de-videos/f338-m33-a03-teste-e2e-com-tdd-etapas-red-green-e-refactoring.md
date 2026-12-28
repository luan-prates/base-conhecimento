---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 3
titulo: "Teste e2e com tdd etapas red green e refactoring"
duracao: "01:56"
status: transcrita
conteudo_id: 9061
video_id: "ec5354ca-9d43-46b8-a161-0ace41a7b88b"
temas: []
---

# Teste e2e com tdd etapas red green e refactoring

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e com tdd](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a02-teste-e2e-com-tdd.md) · [Testes e2e e implementar controller de listagem de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a04-testes-e2e-e-implementar-controller-de-listagem.md) →

## Transcrição

**[00:00]** seguindo o nosso princípio do TDD, o que que a gente tem que fazer agora? nós já temos o teste, o teste já está adaptado a falhar, então a gente está na etapa red nós já queremos aqui o nosso endpoint, um endpoint bonitinho para utilizar aqui o nosso video controller porém, a gente não tem esse controller ainda vamos criar ele simplesmente para fazer passar pelo teste vem aqui ó, cria um controller, PHPItem, meu aqui é 2PEN controller, nossos controles estão ficando dentro de app HTTP, controllers, dentro do suffix API API, ou seja, dentro do namespace API, com o nome de video controller o controller é criado com sucesso, a gente já está importando ele certinho estou na rota de postar e fechar que já está em paz, é exatamente isso que eu preciso e, eu lá no nosso video controller, 2PEN, video controller vou simplesmente fazer passar vamos criar a nossa etapa agora, o red, vamos simplesmente fazer um response take time, response, 3, 1 e passar um array vazio, só isso e nada mais isso aqui já está suficiente para mim, que ele já passa com status code de 200 está o status code de full, e é isso, vamos rolar aqui para ver se volta a passar veja que passou, só porque tinha resto líquido dos outros, deixa eu fechar aqui veja que passou bonitinho, a gente está na etapa green agora vem a etapa de factor, onde a gente vai refatorar aqui para realmente funcionar as coisas então por ora, eu queria simplesmente fazer passar pelo nosso teste e depois a gente tem que trabalhar agora no nosso controller

**[01:41]** ou seja, criar o construtor, definir tudo o que tem nele e a dinâmica vai ser semelhante aos outros controllers depois a gente pode simplesmente pensar formas de trabalhar com presenters adapters e coisas do tipo

---

← [Teste e2e com tdd](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a02-teste-e2e-com-tdd.md) · [Testes e2e e implementar controller de listagem de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a04-testes-e2e-e-implementar-controller-de-listagem.md) →
