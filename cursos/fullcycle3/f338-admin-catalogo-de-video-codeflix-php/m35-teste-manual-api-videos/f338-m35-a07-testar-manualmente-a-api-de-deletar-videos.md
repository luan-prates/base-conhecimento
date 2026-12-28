---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Teste manual API videos"
aula: 7
titulo: "Testar manualmente a api de deletar videos"
duracao: "01:39"
status: transcrita
conteudo_id: 9331
video_id: "09665ff4-fb89-4183-9e23-d99c0cef9812"
temas: []
---

# Testar manualmente a api de deletar videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Teste manual API videos](f338-m35-teste-manual-api-videos.md)

← [Testar manualmente a api de atualizar videos](../m35-teste-manual-api-videos/f338-m35-a06-testar-manualmente-a-api-de-atualizar-videos.md) · [Boas-vindas ao módulo de caso de uso de atualizar vídeo encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a01-boas-vindas-ao-modulo-de-caso-de-uso-de-atualizar.md) →

## Transcrição

**[00:00]** E para encerrar nossos testes manuais da nossa API de vídeo, o que é que eu vou fazer agora? Agora, eu poderia fazer o teste da listagem de um single video, a gente já viu que funciona com sucesso, tá aqui. Agora eu vou deletar. Então eu vou deletar este vídeo daqui, e eu vou deletar e tentar até mesmo depois verificar de novo, para ver se retorna 404. Abro aqui o nosso delete, vou passar um ID inválido, vamos ver se retorna 404, 404, perfeito, mando de novo, e, 204, no content, final que deletou com sucesso, se eu tento de novo já vai dar um 404, porque este arquivo não existe, se eu tento listar ele agora, ele não vai existir, perfeito, então veja que o nosso processo de delete também funcionou. Então com isso a gente zerou a nossa API.

**[00:46]** Agora o que eu deixo de lição, ou seja, o que eu deixo de tarefa para casa, que é importante para você fazer, faça todos os testes, não faça agora um teste com criação de vídeo, com mídia, sem mídia, avalie nossas validações, embora a gente fez uma cobertura de teste que garante todo esse comportamento, todas as validações, é importante você fazer esse teste manual para garantir esse comportamento, inclusive como a gente pegou um bugzinho, um bugzinho entre aspas, que é um problema do banco, porque não aceitava um valor inteiro, e no nosso teste como a gente roda com um banco de dados no SQLite, ele simplesmente aceitaria qualquer tipo, então a gente não teve um problema no teste, mas aqui no nosso teste real, no PUSMA, ele pegou. Então fica aí essa dica, fica aí esse desafio, que você comece essa cobertura de teste, e se eventualmente achar algum bug aí, o caminho para a solução é bem simples.

**[01:36]** Então é isso aí, e bora para as nossas próximas aulas.

---

← [Testar manualmente a api de atualizar videos](../m35-teste-manual-api-videos/f338-m35-a06-testar-manualmente-a-api-de-atualizar-videos.md) · [Boas-vindas ao módulo de caso de uso de atualizar vídeo encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a01-boas-vindas-ao-modulo-de-caso-de-uso-de-atualizar.md) →
