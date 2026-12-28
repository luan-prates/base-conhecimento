---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 17
titulo: "Implementando a busca textual"
duracao: "03:39"
status: transcrita
conteudo_id: 8964
video_id: "d19983e7-f7b7-4a45-94bc-9a755bd5616f"
temas: []
---

# Implementando a busca textual

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste de busca textual](../m13-infra-castmembers/f336-m13-a16-teste-de-busca-textual.md) · [Teste de busca ordenada](../m13-infra-castmembers/f336-m13-a18-teste-de-busca-ordenada.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar para o segmento, né, implementar a busca pessoal. A gente fez os testes, né, não estão passando. E agora a gente vai partir para a implementação. Então, eu vim aqui no Cache Member Repository. No Search, que é esse carinha mesmo que a gente está. Ok, True Skip a gente já tem, a gente vai continuar com ele. O Count aqui, a gente tem um As Not Tracking Count. Porém, dessa maneira, sempre vai contabilizar todos os itens que a gente tem. Agora a gente tem um filtro aí, né. Então, não vai ser mais possível a gente dar o Count assim. Então, vou tirar o Count daqui por enquanto. E aqui o Item, a gente já pega direto. O que eu vou criar? Vou criar, na verdade, antes um Carry. Vai ser o var Carry, que vai ser igual ao nosso Cache Member As Not Tracking.

**[00:48]** Cache Member As Not Tracking. E aqui eu vou fazer um Carry.Skip e assim por diante. Eu posso fazer assim, vai ficar melhor até. Carry, Skip, etc. e Don't Truly Chasing. Porém, aqui eu vou verificar então, né. If e se veio alguma coisa no Search Input. If Input.Search Na verdade, String.Is Null or Whitespace Input.Search Ou seja, na verdade, se ele não for, né. Se não for Null nem Whitespace, aí eu vou adicionar a minha Carry.

**[01:36]** Então, vai ser Carry.Where E aqui eu passo, né. x.Name x.Name.Contains E aí o item que eu estou buscando, que vai ser o Input.Search Ok, beleza. Aí eu adiciono esse carinha, Carry. E aí aqui eu trago os itens e também na sequência, né. Eu faço var.Count Igual a which Carry.CountAsync E aí eu tenho o contador aqui também, ok. Vamos ver se esse carinha agora passa, agora que a gente adicionou aí. Na verdade, eu já vou testar todos aqui para a gente ver que já está tudo certinho os outros também, né.

**[02:22]** Porque a gente alterou um pouco a estrutura aí da busca e só para a gente ter certeza. Ok, vamos ver. Opa, quebrou, vamos ver o porquê. Esperava um, né, no total, mas veio nove. Esperava três e sempre veio nove. Porém É, realmente não era para vir nove não no count. Vamos ver aqui novamente. Carry.Var Ah, entendi, entendi. Na verdade aqui eu deveria ter feito isso, né. Colocado Carry igual, né, Carry.Var Ok, então vamos lá novamente. Na verdade aqui mesmo.

**[03:08]** Vamos rodar esse carinha novamente. O restante a gente vê que todos passaram, né, exceto esse aqui. Vamos ver. Aí, agora passou bonitinho. Vamos rodar todos aqui novamente só para ver que está tudo certinho. Os outros continuam tudo ok. Beleza. Tudo passando então aqui, belezinha, né, todos passaram. E a busca pessoal está funcionando. Beleza, aí na próxima aula a gente parte então para os outros tipos de filtro. E aí a gente já fecha ali também a questão do nosso Search, aí do Cache Members. Beleza. Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu.

---

← [Teste de busca textual](../m13-infra-castmembers/f336-m13-a16-teste-de-busca-textual.md) · [Teste de busca ordenada](../m13-infra-castmembers/f336-m13-a18-teste-de-busca-ordenada.md) →
