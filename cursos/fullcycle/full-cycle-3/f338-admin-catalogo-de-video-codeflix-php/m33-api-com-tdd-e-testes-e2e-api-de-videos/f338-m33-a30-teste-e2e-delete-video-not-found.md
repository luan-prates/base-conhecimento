---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 30
titulo: "Teste e2e delete video not found"
duracao: "01:25"
status: transcrita
conteudo_id: 9222
video_id: "26c791f0-2eb6-497a-9731-f96e957faa6b"
temas: []
---

# Teste e2e delete video not found

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a29-deletar-video.md) · [Boas vindas ao módulo de refatoração de videos](../m34-refactor-api-videos/f338-m34-a01-boas-vindas-ao-modulo-de-refatoracao-de-videos.md) →

## Transcrição

**[00:00]** Para finalizar aqui o nosso delete, as verificações dele, o que a gente vai fazer? Aqui no nosso vídeo API test, eu vou verificar se eu tenho deletado um vídeo que não existe. Ele realmente está instaurando um exception de 404? Não instaurando um exception, não tem que instaurar um exception, ele tem que retornar um 404 pra mim. Então a gente vai verificar isso agora. Vamos criar aqui um novo teste. Vou até duplicar isso daqui. Chama de destroy not found. Chama de should be not found except. Ou seja, ele está esperando not found except. Não vou criar nenhum vídeo no banco. E aqui eu vou passar um valor fake. Então eu vou passar aqui um fake. Eu não espero no content, não espero nada disso daqui. É o que eu espero aqui. Que o status code, nesse caso, seja um response.

**[00:46]** Status code not found. É isso que eu espero. Vou verificar a mensagem, enfim. Não faz pra mim a mensagem, o que é importante pra mim é que retorne o status code de 404. Vou rodar esse teste aqui e passou de primeira. Para desencargo de consciência, a gente vem aqui e roda todos os testes do arquivo. Passou também certinho. E pra ficar mais tranquilo ainda, rodo todos os nossos testes. Vamos aguardar aqui. Acredito que vai passar todos, assim eu espero. E voilá, passou. Faz o que a gente precisa e bora pra nossa próxima aula.

---

← [Deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a29-deletar-video.md) · [Boas vindas ao módulo de refatoração de videos](../m34-refactor-api-videos/f338-m34-a01-boas-vindas-ao-modulo-de-refatoracao-de-videos.md) →
