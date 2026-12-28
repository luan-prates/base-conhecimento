---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 16
titulo: "Teste 2e2 store validar estrutura"
duracao: "01:50"
status: transcrita
conteudo_id: 9159
video_id: "7fbffd3a-3168-4750-8394-02a49768c21d"
temas: []
---

# Teste 2e2 store validar estrutura

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste 2e2 e implementar o store da api](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a15-teste-2e2-e-implementar-o-store-da-api.md) · [Teste e2e upload de arquivos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a17-teste-e2e-upload-de-arquivos-no-laravel.md) →

## Transcrição

**[00:00]** Embora a gente já fez boa parte dos testes no nosso processo de criação, passando as informações básicas do vídeo, o que a gente pode fazer? Tem que testar a estrutura também, porque em todos os casos ele sempre devolve o data e dentro do data as informações. Então, eu vou validar essa estrutura que está me retornando também, algo importante. Faço um response, acerto, vejo a estrutura, passo uma estrutura, aqui dentro do data vamos ter o nosso index, propriedade, realize it, fix, ctrl alt f, e passou com sucesso, a gente validou também a estrutura.

**[00:47]** Vou fazer mais uma validação de banco, a gente já está verificando a quantidade, legal. Eu posso deixar essa aqui, mas vou comentar que eu vou fazer outra validação, eu vou verificar se o id que me retornou realmente existe no banco. Vamos aqui no index, acerto, database has, vou verificar se na tabela de títulos, eu vou passar um array, e vou verificar se existe um registro cuja coluna id bate com esse response que ele me deu. Então, pego o nosso response, JSON, e aqui eu vou pegar o que está dentro de data, id, ou seja, eu estou pegando o que está dentro de data, dentro do array de data, id. Ctrl alt f, valiou, e, óbvio, aqui eu coloco um ponto e vírgula, livro de principiante, ctrl alt f de novo, e passou com sucesso.

**[01:40]** Então, agora com isso a gente fez uma cobertura de testes bem interessante para o nosso processo de criação, a gente colocou a estrutura, status code, etc, lembrando que a gente passou dados básicos.

---

← [Teste 2e2 e implementar o store da api](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a15-teste-2e2-e-implementar-o-store-da-api.md) · [Teste e2e upload de arquivos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a17-teste-e2e-upload-de-arquivos-no-laravel.md) →
