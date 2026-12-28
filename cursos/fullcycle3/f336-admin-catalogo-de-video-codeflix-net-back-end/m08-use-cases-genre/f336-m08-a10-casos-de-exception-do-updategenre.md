---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 10
titulo: "Casos de exception do UpdateGenre"
duracao: "11:17"
status: transcrita
conteudo_id: 8299
video_id: "36bb5f9a-84f7-4a34-b33d-47585c902edf"
temas: []
---

# Casos de exception do UpdateGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Iniciando implementação do use case UpdateGenre](../m08-use-cases-genre/f336-m08-a09-iniciando-implementacao-do-use-case-updategenre.md) · [UpdateGenre com IsActive opcional](../m08-use-cases-genre/f336-m08-a11-updategenre-com-isactive-opcional.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar para o segmento aí, né, com as nossas implementações e os nossos testes referentes ao use case do Update Genre, né, a atualização aí do nosso gênero, ok? E, bom, a gente já fez aqui o Update Genre Test, o teste do update normal, né, o update comum que dá certinho. Beleza, isso aí está rodando, né, a gente já fez. Agora a gente vai fazer os updates que podem dar erro, né. E o primeiro deles é o update aonde o nosso repositório não encontra o ID, né, não encontra aquele agregado referente àquele ID, né, aquele gênero referente àquele ID. Então eu vou dar um aqui, throw when not found.

**[00:49]** É para jogar exception quando não encontrar. E eu vou chamar esse cara exatamente igual, throw when not found, ok? Então, bom, isso aqui é quando o nosso repositório dá o get e não achar é para chegar um exception aqui. Então para esse carinha eu vou até pegar um pouco mais leve aqui. Eu não vou precisar desses carinhas, eu vou precisar somente do nosso setup aqui do get, né, a unit of work aqui eu não preciso porque eu não vou precisar validar lá depois, eu vou tirar esse cara daqui, vai ter menos coisinhas que a gente vai precisar aqui então, esse cara volta para cá, ok? Nosso example-genre eu não preciso, eu preciso somente de um ID, né. Então eu vou colocar aqui um example-id que vai ser na verdade um guide.newGuide, ok?

**[01:41]** NewExample eu não preciso, não preciso? Na verdade aqui só para eu ter algo, né. Aqui eu vou um boolean qualquer, vai ser true mesmo. E aqui, na verdade esses carinhas aqui como eu não vou validar eu já posso colocar direto no meu input aqui também. Só para ficar menos, para ficar menorzinho, né. Pode vir direto aqui, aqui pode ser true só para identificar. O nosso exemplo-id, posso colocar o exemplo-id até lá dentro já, fazer isso aqui. Aqui dentro do input que vai estar o exemplo-id, na verdade vai ser o guide.newGuide, ok? Esse carinha aqui, na verdade aqui eu vou dar o isany mesmo, porque ele não precisa ser específico.

**[02:30]** Qualquer um que chamar eu quero que ele jogue o exception, ok? Vai ser o isany. E aí, aqui eu dou um true-async, vai ser um newNotFoundException. NotFoundException, né. E a mensagem que eu quero que ele dê aqui vai ser generalNotFound, e aí o id do general aqui. GeneralNotFound, e aqui o nosso id do general, que vai ser... É, na verdade a gente vai precisar do id sim, porque eu vou precisar dele na mensagem, né. Eu vou precisar verificar se a mensagem realmente está vendendo.

**[03:16]** Então eu vou voltar aqui e colocar o var exemplo-id igual esse carinha, beleza? Então eu pego o exemplo-id aqui e mando ele aqui. Exemplo-id, opa, exemplo-id, belezinha. E aqui exemplo-id também. Beleza. E chegou apenas confirmar como que é a mensagem que o nosso repositório manda por default. Eu vou só aqui na camada de infra pra gente confirmar a mensagem. Repositório. Category. Tal. NotFound.

**[04:01]** Bom, então a gente vai seguir. Então aqui vai ser general. Tal. NotFound. O id vem primeiro aqui. General. Tal. NotFound. Ok? E lá embaixo exemplo-id. Altei até aqui. UserCase. Tá belezinha. Já coloquei para ele soltar o exception. E aí o que eu vou testar é se esse exception que vai dar vai chegar aqui por fora certinho igual a gente passou ali. Bom, esse carinha aqui então agora vai ser uma action, né? Então vamos usar aqui. Var. Opa. Var action vai ser igual a. E esse carinha aqui eu uso ele como expressão, né? Opa.

**[04:47]** Vou ter que marcar aqui é um async aqui, né? Async. Ok. Await. UserCase. Handle. Vou fazer assim para ficar mais fácil de ver. Ok. E aqui eu não preciso de mais nada disso aqui. Na verdade eu até quero verificar se ele chamou o get, né? Na verdade eu não preciso verificar se ele chamou o get não, né? Porque ele vai dar o exception no get. Então se ele deu o exception é porque está correto. O que eu preciso verificar é se esse action. Choose. ShowAsync. E o que ele vai mandar? NotFoundException. Ok. WithMessage. E aí eu passo aqui a mensagem, né?

**[05:34]** Que é o que a gente colocou ali. Generate. Opa. GenerateId. NotFound. Ok. E aqui a gente coloca o cifrão, né? E aqui a gente passa o id. Que vai ser o exemplo id. O exemplo id. NotFound. E aqui eu preciso de uma wait. Beleza. Então aqui ele vai dar o exception, né? ShowAsync. Ok. E vai ser com essa mensagem. Belezinha. Vamos até ver se já está funcionando. Ou se a gente vai ter que implementar isso. Claro. Acredito eu que já vai até estar funcionando. Na verdade eu acabei usando o mesmo aqui.

**[06:21]** Show. Na verdade. ShowWhenNotFound. Cadê? Unistests. Application. UpdateGemma. ShowWhenNotFound. Vamos usar ele pra ver? Ok. Belezinha. Ele realmente já lançou esse exception aí. Deu certinho o que a gente precisava. Ele lançasse e chegar até o exception exatamente igual aqui por fora. Chegou. Beleza. Outro caso aí que vai dar exception também é aquela exception de domínio, né?

**[07:08]** Onde eu não posso aceitar caracteres, na verdade, espaços em branco, né? E se for invasiva. Então é isso que eu vou fazer aqui agora. Esse cara vai virar um Terry. Ok. DisplayName. ShowWhenNameIsInvalid. ShowWhenNameIsInvalid também. Ok. Melhorar aqui o GenreRepository. Seguir. Na verdade, esse eu quero que ele traga, sim. Eu quero que ele faça o GET. Então eu vou acabar pegando aqui o exemplo desse carinha aqui. Até aqui. Eu quero que ele realmente traga, sim, o nosso carinha.

**[07:59]** Então vamos lá. Eu quero, sim, que o GET consiga achar. Então para o GET conseguir achar tem que ter um ExempleGenre aqui. E aí nesse ExempleGenre eu faço o setup do GET para trazer esse ExempleGenre aí. Ok. Então beleza, né? Application. Update. ShowWhen. Invade. Aqui ele está reclamando porque como é um Terry, né? Eu preciso dos InlineDatas. Então, InlineData. Eu vou passar o primeiro a vazio. Assim. O segundo carinha vai ser uma sequência de espaços em branco. E o terceiro vai ser um NULL. E aqui eu falo que eu vou receber o name, né? String. Notable. Name. Beleza. E aqui eu vou passar o name para o nosso input.

**[08:45]** Input. Vou pegar o id. E o name aqui. Invade. Ok. Aqui ele está reclamando, né? Eu vou só forçar ele a aceitar. Falar que não é NULL, mas vai ser NULL sim. Mas só para forçar mesmo. Esse carinha eu transformo em Action. E eu preciso verificar se ele vai dar um exception. Que vai ser aquele exception. Só confirmar o nome, né? O exception de EntityValidationException aqui. Vai ser. EntityValidationException. Vamos trazer aqui do domain mesmo. Ok. E o que ele vai trazer aqui vai ser name. Name. Should.

**[09:31]** Not. Be. Empty. Or NULL. Ok. Vamos ver se isso aqui está certo. Vamos rodar. E falhou. Vamos ver por que esse carinha falhou. A mensagem esperada era Name should not be empty or NULL, né? E o que veio é Name should not be empty or NULL. Só que sem o ponto. Ok. Vamos lá então. Rodar novamente. Rodar todos aqui. E foi.

**[10:18]** Passou. Então, ok. A gente já fez aqui o teste com a nossa exception de domínio. Quando o nome é invalid, né? E aí a nossa própria entidade dá esse exception. E também quando a gente não encontra ali a nossa agregação, né? No repositório. Quando a gente dá um GET pra atualizar ela. Então, bom. Esses são os dois casos aí que poderiam dar exception. A gente já testou eles. Que são os casos que não são o, entre aspas, caminho feliz, né? São os caminhos aí que podem dar falhas aí pra gente. Então, bom. Tá testado. Tá belezinha, né? Não precisou nem implementar. Já tá ok. Tá ok. E, bom. Na próxima aula a gente entra também em um ponto que é o meu update. Eu não necessariamente sou obrigado a passar sempre o nome e o Exactive, né? Eu posso omitir o Exactive. E quando eu omito, eu quero que ele não altere nada.

**[11:05]** Ele só altere o nome. Ok? E é o que a gente vai fazer aí na próxima aula, então. Esse teste aí. Beleza? Bom. Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Iniciando implementação do use case UpdateGenre](../m08-use-cases-genre/f336-m08-a09-iniciando-implementacao-do-use-case-updategenre.md) · [UpdateGenre com IsActive opcional](../m08-use-cases-genre/f336-m08-a11-updategenre-com-isactive-opcional.md) →
