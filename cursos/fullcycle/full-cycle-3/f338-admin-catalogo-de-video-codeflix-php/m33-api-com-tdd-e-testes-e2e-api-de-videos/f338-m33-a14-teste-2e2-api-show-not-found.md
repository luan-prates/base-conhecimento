---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 14
titulo: "Teste 2e2 api show not found"
duracao: "02:03"
status: transcrita
conteudo_id: 9157
video_id: "5fec8444-7e9f-4b31-aa53-10f4d52fbe8f"
temas: []
---

# Teste 2e2 api show not found

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste 2e2 api show](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a13-teste-2e2-api-show.md) · [Teste 2e2 e implementar o store da api](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a15-teste-2e2-e-implementar-o-store-da-api.md) →

## Transcrição

**[00:00]** Agora, o próximo teste que a gente pode, não só pode, mas deve fazer, é justamente também para verificar, por exemplo, se eu tento recuperar um vídeo pelo ID errado, um vídeo que não existe, ou pelo ID errado, enfim, então eu tenho que ter uma response de 404. É o que a gente vai testar agora. Vamos começar com o nosso novo teste, vou abrir aqui o function, comande show not found, ou simplesmente, not found, comande show not found, como eu não coloquei o sufixo test, vou declarar ele como teste, beleza, vou copiar esse mesmo exemplo aqui de cima, esse endpoint, que eu tenho aqui, eu vou passar um valor fake, porque eu não vou ter nenhum registro no banco, então eu tenho um fake ID, ou invalid ID, quanto faz, beleza, logo, este response, a gente já tem todo esse tratamento, por exemplo, lá no nosso camada de repositório, quando eu não encontro o registro, ele estoura um exception, essa exception sobe para a camada de domínio, assim como tem que ser, lá no kernel do larval, lá no nosso handler, a gente intercepta isso, essa exception, modifica a exception customizada, e gera o erro 404, então logo, se eu fizer aqui um assert, poderia fazer uma satisfação 404, ou, fazer aqui um responde, not found, vejo que isso aqui é um 404, vejo a documentação, 404, acertou

**[01:44]** no not found, ok, então estou testando justamente esse comportamento também, para verificar se a minha camada de repositório, estourou essa exception, subiu para o domínio, e a gente interceptou isso lá no nosso handler, com ctrl alt f, vou dar todos os testes do arquivo, e funcionou com sucesso, é isso aí, e, bora para a nossa próxima aula.

---

← [Teste 2e2 api show](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a13-teste-2e2-api-show.md) · [Teste 2e2 e implementar o store da api](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a15-teste-2e2-e-implementar-o-store-da-api.md) →
