---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 9
titulo: "Testes do caso de uso de pegar uma categoria"
duracao: "01:24"
status: transcrita
conteudo_id: 11565
video_id: "f9cf82df-dbbf-46a2-b74f-fbcd5a072af5"
temas: []
---

# Testes do caso de uso de pegar uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a08-caso-de-uso-de-pegar-uma-categoria.md) · [Criando abstração para output de Categoria](../m08-categoria-casos-de-uso/f344-m08-a10-criando-abstracao-para-output-de-categoria.md) →

## Transcrição

**[00:00]** Salve, testes. Beleza? Continuamos a sessar aqui o nosso CodeFlix, o nosso admin do catálogo. Agora, vamos ver os testes desse caso de uso de pegar uma categoria. É bem semelhante também à questão da exclusão ali. A gente tem aquela questão lá do erro do Not Found. Quando captura, vamos avaliar os dados. Então, bora lá para o nosso VS Code. Primeiro, o teste unitário. Então, acrescentei aqui nas duas pastas o teste de integração e o teste unitário. A gente tem o repositório em memória. O nosso caso de uso recebendo esse repositório. Então, avalio ali se eu passar um UID válido, se ele vai retornar um erro. Nesse caso, eu passo um UID válido, mas não existe no banco de dados, ele vai retornar o Not Found. Caso contrário, a gente faz ali a chamada.

**[00:49]** E aqui eu estou fazendo mais uma vez um Spy com Find By ID apenas para a gente poder confirmar ali e documentar. Está sendo chamado Find By ID, é dispensável para a gente poder fazer essa consulta e depois se avalia os dados. No teste de integração, a gente vai usar o SQLite, aquela mesma dinâmica. Verifica também o Not Found que a gente tem que testar com o banco de dados e faz ali o retorno da categoria. Então, tudo o que a gente já viu aqui nas aulas. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Caso de uso de pegar uma categoria](../m08-categoria-casos-de-uso/f344-m08-a08-caso-de-uso-de-pegar-uma-categoria.md) · [Criando abstração para output de Categoria](../m08-categoria-casos-de-uso/f344-m08-a10-criando-abstracao-para-output-de-categoria.md) →
