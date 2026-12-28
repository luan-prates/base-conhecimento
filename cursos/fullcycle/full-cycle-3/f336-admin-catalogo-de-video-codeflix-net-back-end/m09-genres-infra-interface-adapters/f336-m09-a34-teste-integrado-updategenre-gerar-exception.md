---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 34
titulo: "Teste integrado UpdateGenre gerar exception quando id de categoria inválido"
duracao: "06:05"
status: transcrita
conteudo_id: 8605
video_id: "c5c088d1-8749-4891-bd44-f3f6c4934cb6"
temas: []
---

# Teste integrado UpdateGenre gerar exception quando id de categoria inválido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado UpdateGenre com relacionamento](../m09-genres-infra-interface-adapters/f336-m09-a33-teste-integrado-updategenre-com-relacionamento.md) · [Teste integrado do UpdateGenre quando o genre não existe](../m09-genres-infra-interface-adapters/f336-m09-a35-teste-integrado-do-updategenre-quando-o-genre-nao.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nesta aula a gente vai dar prosseguimento, né? A gente já fez aqui os testes tanto do nosso update de gênero a um update normal, um update com relacionamento, e agora a gente vai fazer o update com relacionamento que vai dar errado, né? Vai ser o update que a gente vai estar passando ali um ID de categoria para relacionar, e esse ID de categoria não existe, e a gente espera que retorne uma mensagem avisando isso, né? Então vamos lá, eu vou pegar esse carinha aqui, vou duplicar ele, vindo aqui em cima, update gênero shows when category doesn't exist, doesn't exist.

**[00:50]** Ok, ok, ok aqui também, perfeito então. Então aqui vai ser a mesma coisa, a gente vai cadastrar essa galera toda, né? Esse new related categories aqui, belezinha. Ok, for list, vou adicionar cada item, ok. Adicionei todos aqui. Belezinha, no meu input coloquei esse cara aqui, né? Esse cara de list aqui, na verdade eu vou acabar fazendo, né? Outro carinha aqui. Aqui vai ser o nosso list de guide, né? Que vai ser category, ids to relate, ok? Para relacionar, né?

**[01:42]** Beleza, e esse carinha vai ser igual ao carinha que a gente fez ali embaixo. E aí na sequência eu vou criar um invalid id, vai ser um guide mesmo, né? Invalid category id, que vai ser um lead, ponto. E o guide? Ok. Um guide aqui que com certeza esse cara não representa uma categoria, não é um id de uma categoria. Então, o que eu falei? Nosso category id desse carinha aqui de cima, vou dar um lead nesse novo guide aí, que não representa uma categoria, né? Só ver o que ele está dando aqui.

**[02:30]** Vou dar um lead, mas o que ele está reclamando? Vou pegar esse cara primeiro, colocar aqui. Esse carinha aqui é uma lista, né? Ah, tá. Ele reclamava só do parâmetro mesmo, né? Então deu um lead, belezinha, invalid category id, ok. E agora eu passo esse cara aqui para o nosso input. E esse cara agora, ele deu um id aqui, invalid, né? Aí beleza, vai executar. Eu já não preciso mais nada disso aqui. Esse carinha aqui eu já posso transformar ele numa task, né? Uma task não é uma function, vai ser então uma function, task, general module output, ok. E vai ser, aqui vai ser a action, igual esse carinha.

**[03:20]** E vai executar isso aqui, e isso aqui vai ser async. Beleza. Então aqui embaixo, no meu assert, eu quero verificar se esse action should choose async. Beleza. With message. Beleza, mensagem já já a gente vê. Eu espero que ele tenha lançado aquele exception, né? Que era invalid aggregate. Bom, vamos lá pegar certinho, né? Melhor. Ok. Na verdade eu posso até vir aqui no create, no create a gente fez algo bem preciso. Então eu vou vir aqui no create, vou pegar, se eu voltar para o final, esse cara, né?

**[04:08]** Calculated aggregate exception, e com esse carinha aqui. É exatamente o que eu acredito que vai retornar ali também, né? A validação vai ser exatamente igual. Eu pego esse invalid category ID, invalid category ID, aqui. E aqui eu faço o using desse cara, vamos ver. Ok. Vamos ver se ele realmente vai descer. Update genera throws when category doesn't exist. Se a categoria não existir, a categoria que está tentando ser relacionada ali, é para dar o exception certinho para essa mensagem. Vamos ver. E isso mesmo. Acabou que deu a mensagem exatamente igual. Bom, vamos só confirmar aqui se realmente está rolando tudo certinho, né?

**[04:54]** Colocar um ponto, então agora ele vai quebrar e falar, opa, não deu a mesma mensagem. Só para a gente garantir. E está aí. Perfeito. Quebrou, né? Vamos voltar aqui então. Então, perfeito. Nosso teste do erro quando tem uma categoria, né? Quando a gente tenta relacionar uma categoria inválida, o que acontece é que a categoria não está relacionada. Então, o teste do erro quando tem uma categoria, a gente tenta relacionar uma categoria inválida, está feito aí. Está validando bonitinho também. Está dando o exception, falando certinho aí da categoria que a gente adicionou que não está. Está quebrando tudo, não está adicionando nenhuma. E é isso que a gente precisa que ele faça mesmo. Beleza? Então, bom, mais um teste feito. Na próxima aula a gente vai partir para o teste também, um teste de um fluxo que não é o fluxo natural, um teste de erro, um exception que vai acontecer, que é quando a gente tenta atualizar um gênero que não existe.

**[05:51]** E aí tem que dar um exception ali de not found. Isso também é o que a gente vai testar. Beleza? Mas aí a gente faz na próxima aula para a gente separar certinho os assuntos. Beleza? Na próxima aula também a gente vai fazer esse teste. Muito obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu!

---

← [Teste integrado UpdateGenre com relacionamento](../m09-genres-infra-interface-adapters/f336-m09-a33-teste-integrado-updategenre-com-relacionamento.md) · [Teste integrado do UpdateGenre quando o genre não existe](../m09-genres-infra-interface-adapters/f336-m09-a35-teste-integrado-do-updategenre-quando-o-genre-nao.md) →
