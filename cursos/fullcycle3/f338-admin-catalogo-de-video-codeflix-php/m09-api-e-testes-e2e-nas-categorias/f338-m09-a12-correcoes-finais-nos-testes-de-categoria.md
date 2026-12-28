---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 12
titulo: "Correções finais nos testes de categoria"
duracao: "04:42"
status: transcrita
conteudo_id: 7864
video_id: "5ea6692a-9296-4dc9-950a-33953fec4276"
temas: []
---

# Correções finais nos testes de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Teste e2e validar quantidade retornos api](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a11-teste-e2e-validar-quantidade-retornos-api.md) · [Teste manual api de categorias](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a13-teste-manual-api-de-categorias.md) →

## Transcrição

**[00:00]** O que que acontece com o nosso projeto agora? Como a gente fez muitas modificações, inclusive algumas modificações lá na nossa camada de application, na camada de domínio a gente não chegou a mudar nada, mas na nossa camada de application a gente mudou, a nossa SDK, e com certeza quebrou algum teste. Então o que que nós vamos fazer? A gente vai rodar os testes agora e vamos corrigir um por um pra ver o que quebrou, se tem algum erro no teste, algum erro na implementação, pra finalizar aqui então, efetivamente, o nosso módulo de categorias. Então bora lá. Então a primeira coisa que eu vou fazer é abrir o meu terminal, o Ctrl J aqui, vou abrir aqui o novo terminal, eu vou dar o próprio teste do largo, PHP, ação, teste, vamos ver, olha, eu vejo que quebrou alguns bons testes aqui, alguns bons erros, começando aqui pelo nosso index, justamente o nosso teste do controle, teste de estado do controle, ok. Então, o que que a gente vai fazer? Eu vou rodar aqui de novo, só que agora eu vou passar aqui, stop, on, fail. Pra gente ver quando, por exemplo, deu algum problema em algum teste, então vem aqui e manda parar.

**[01:09]** Então o primeiro teste que tem um erro aqui é justamente, aqui, cadê? Nosso index, o nosso categoria, controle antiteste. Então vamos abrir ele, não encontrou o fail, ok, e aqui a gente tem os detalhes do erro. Qual que é o erro? Olha, tá passando 7, é questões do nosso GTO, tá passando mais recomendações do que precisa, tá passando 7, passando 7 precisa de 8, legal, legal, então vamos lá resolver. Que é este GTO aqui, este, este mesmo, olha, o lixo categoriza, é, este GTO aqui mesmo, se eu copiar aqui pra ver se é o mesmo, CTRL-C, encontrar o personagem, CTRL-A e apertar. Vamos abrir aqui então, 1, 2, 3, 4, 5, 6, 7, 8, e aqui eu passei 7, então 1, 2, 3, 4, 5, 6, 7, mais um, e mato o erro.

**[02:34]** Vou botar um contraporte aqui, não vai. Vou botar aqui o nosso teste, boto de novo, e este passou, beleza. Vamos pro próximo agora, a gente tem aqui nesse teste, é o nosso teste de unidade do lixo categoriza e o unit test, perfeito. Vamos ver qual que é o erro aqui, marcas etc, pois no interface, comente page, certo. Vamos ver aqui, teste esse, eu tropei, pesquisa por esse cara, que é o nosso teste daqui, ele tá dando um erro exatamente por aqui mesmo, mas pode ter gente ali, ó, parent page, nosso paginete de interface, não foi especificado, parent page, esse cara aqui, certo, certo, certo, certo. Eu acho que a gente tem que dar um mark desse cara aqui, ó, botar o parent page, que a gente tem aqui um mark do pagination, ainda a gente não implementou o parent page, foi algo que a gente descobriu depois no teste em end-to-end. Vamos criar o nosso parent page, que vai retornar página 0, ok, bota aqui de novo, ó, acho que passou, todos os testes, bota de novo pra ter certeza, só dois erros, legal, bem simples, foi justamente aquelas alterações que a gente fez lá, e

**[04:21]** está aí, a gente corrigiu de forma mais fácil que eu imaginei, os testezinhos que estavam aqui, veja que foram erros no teste, já que a gente mudou a nossa implementação ao longo do nosso projeto aqui, justamente no nosso teste de end-to-end, e com isso quebrou os outros testes, no caso dois testes, foi algo bem simples, mais fácil do que eu imaginei, então, é isso, e tá ok o nosso projeto.

---

← [Teste e2e validar quantidade retornos api](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a11-teste-e2e-validar-quantidade-retornos-api.md) · [Teste manual api de categorias](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a13-teste-manual-api-de-categorias.md) →
