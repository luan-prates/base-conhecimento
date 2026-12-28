---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 12
titulo: "Implementando o Search básico do CastMemberRepository"
duracao: "03:17"
status: transcrita
conteudo_id: 8959
video_id: "b44b2a64-9440-4ac8-82be-3ac20b8aa051"
temas: []
---

# Implementando o Search básico do CastMemberRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do search básico do CastMemberRepository](../m13-infra-castmembers/f336-m13-a11-teste-do-search-basico-do-castmemberrepository.md) · [Teste de listagem vazia](../m13-infra-castmembers/f336-m13-a13-teste-de-listagem-vazia.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E na última aula, a gente fez o teste aqui do Search, né? Nessa aula aqui, então, a gente vai estar na implementação do Search. O Search básico, né? Só vai trazer tudo ali por enquanto. Depois a gente vai para o Search mais aprimorados ali, né? Com mais outras questões. Então, vamos lá. Aqui, na verdade, é o Cache Member Repository, né? Vou abrir ele aqui. Beleza! E esse aqui é o nosso Search. Então, bom. Por enquanto, o Search é só de estágio mesmo. O que a gente faz, então? Eu venho aqui no Return. Return. Opa! Return, né? Aí a gente coloca os Cache Members aqui. As Not Tracking. .Fillist. E isso já vai ser o suficiente.

**[00:47]** Ah! Minto, minto, né? Na verdade... var item igual, né? Vou dar um await aqui. Await. E dar o Fillist Async. Fillist Async. Ok. Belezinha. E aqui a gente vai ter que colocar ele como sendo assíncrono, né? Async. E aí eu venho aqui. Escaleta Verginho Berkeley. A task that represents the sequence operation. Sim, a sequence operation. The task result contains list. Contains elements from the sequence. Ok. As Not Tracking. Fillist Async. E aqui eu vou retornar, na verdade, um Search Output.

**[01:35]** Então... Return new Search Output. Esse Search Output primeiro. CurrentPage. Eu vou pegar do próprio input. Input. CurrentPage. Pra InputPage. Depois... O próximo item é o PerPage. Que vai ser o Input. Pronto. PerPage. Ok. O próximo item é o Total. Então vai ser o Items.Total. Ah, na verdade a gente vai ser o Items.Total. É, na verdade aqui a gente está trolhando tudo, né? Então Items.Count. Ok. E o próximo item que a gente vai ter...

**[02:20]** Vai ser, de fato, os Itens. Como Read Only. Então vai ser Items.AsReadOnly. Ok. Vou só quebrar aqui, então. Esse carinha. E... ok. Bom, então é isso. Em tese... Vamos rodar aqui pra ver se agora vai passar o teste. Nosso teste aqui do Search. Run. E vamos ver. E belezinha. Ele realmente trouxe a listagem que a gente precisava. Por enquanto sem paginação, sem nada disso. A gente só listou tudo e trouxe ali.

**[03:05]** Belezinha. Ok? Nas próximas aulas a gente parte, então, pra listagem mais rebuscada ali com mais detalhes. Beleza? Muito obrigado por estar comigo nessa aula. E até a próxima. Valeu. Abração.

---

← [Teste do search básico do CastMemberRepository](../m13-infra-castmembers/f336-m13-a11-teste-do-search-basico-do-castmemberrepository.md) · [Teste de listagem vazia](../m13-infra-castmembers/f336-m13-a13-teste-de-listagem-vazia.md) →
