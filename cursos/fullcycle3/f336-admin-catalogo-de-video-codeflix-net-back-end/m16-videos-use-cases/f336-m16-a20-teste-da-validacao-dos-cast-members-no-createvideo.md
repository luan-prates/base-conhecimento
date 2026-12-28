---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 20
titulo: "Teste da validação dos cast members no CreateVideo"
duracao: "04:37"
status: transcrita
conteudo_id: 9838
video_id: "409a2eb2-247c-4791-97a2-342934b5902d"
temas: []
---

# Teste da validação dos cast members no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a19-implementando-o-relacionamento-com-castmembers-no.md) · [Implementando a validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a21-implementando-a-validacao-dos-cast-members-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui, a gente vai partir, então, para fazer o teste, né, daquela questão das validações. Igual a gente fez nas últimas aulas. Vou pegar esse teste aqui e dar uma copiada nele. Ok. Vamos lá. E novamente a gente vai ter... Esse aqui eu acho que a gente já pode até descomentar. Ctrl-K-U, né, pra descomentar. Ai, tá dando erro ali por causa do que esse cara já tem. E aqui vai ser o... Mesma coisa aqui.

**[00:49]** Belezinha. Vamos descomentar esse carinha aqui também. Ok. Beleza, tudo certo. Vamos lá pro nosso carinha, né. Nosso GetIdListById, esse carinha não existe. A gente vai ter que criar. Mas aí a gente cria na fase de implementação. Vai ser o CastMembers mesmo. Setup é aqui. Só que ele não vai retornar todos, né. Novamente, a gente vai escolher um. Vai ser o RemoveIt. Var RemoveIt. RemoveId. Vai ser igual. E aí a gente põe o nosso ExampleId. E a gente pega o terceiro, né. Que vai ser o índice 2. Pegando aqui o índice 2. A gente vai... RemoveId. A gente vai remover esse cara.

**[01:35]** E aí pra remover esse cara do nosso retorno do mock. A gente vai dar o FindAll. Já filtrando os que são diferentes desse cara. Diferente, né. E o nosso RemoveId. Então só o RemoveId que não vai voltar. Tudo que for diferente vai retornar nesse filtro aqui. E vai retornar no nosso mock. Perfeito até aqui. Vou passar no Input, né. Que são os CastMembers mesmo. CastMembersId. O ExampleId. Vou mandar todos. E aí o que eu espero aqui, na verdade, né. É que... Na verdade aqui vai ser uma Action, né. Então aqui... Action igual, né.

**[02:20]** E aí eu posso chamar esse cara. Do handle, né. Já passamos a isso. E aí esse cara aqui. Ele vai... O mock que eu posso verificar de fato. Se ele foi chamado. Ah, na verdade o vídeo mock não vai ser chamado não, né. Posso verificar o CastMember na verdade. E aí o que eu farei. Action. Should. Translating, né. ShouldTranslating. E vai ser novamente um Related. Related. AggregateException. E aí é aquela mensagem. WithMessage. E aí a mensagem a gente copia ali de cima. Aqui, lembrando que a gente tem Downgrade. Downgrade.

**[03:05]** E aí o WithMessage a gente pega lá no nosso último carinha de teste. Que vai ser esse aqui. Tchã, tchã, tchã. Colocar aqui. Related. General. Mas agora é CastMember. CastMember. ID ou IDs não encontrados. E aí a gente passa o ID específico. Bom. Acho que o teste é esse, né. Vamos ver aqui. Tudo certinho. Related. CastMember. ID ou IDs not found. Perfeito. É isso mesmo. Então, bom. Já não vai rodar, né. Porque aqui a gente não tem esse cara ainda. Na verdade, né.

**[03:50]** Vai estar dando aí cinco minutos de aula. Eu vou estar fechando, né, essa aula. Porque a validação em si, ela vai demorar um pouquinho. Então pra aula não ficar muito grande, né. Vou fechar aí. E aí depois a gente vai dar validação na próxima aula. E fechou o CastMember também. Ok. Então, bom. Perfeito aqui. Esse é o nosso teste, né. A gente está passando mais um para os IDs. Gerando cinco aqui. Removendo um dos itens. Aí no retorno a gente dá um removed. Remova aquele cara que foi removido. Retorna somente o restante. E aí é pra ele dar uma exception, né. De que não encontrou e tal. E é isso aí, então. Na próxima aula a gente parte pra implementar essa validação. E fechar a parte dos relacionamentos. Beleza? Bom. Obrigadão por estar comigo mais uma aula. E até a próxima.

**[04:35]** Valeu, hein. Abração.

---

← [Implementando o relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a19-implementando-o-relacionamento-com-castmembers-no.md) · [Implementando a validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a21-implementando-a-validacao-dos-cast-members-no.md) →
