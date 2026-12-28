---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 87
titulo: "Testando update do video com relacionamentos alterando os relacionamentos"
duracao: "09:34"
status: transcrita
conteudo_id: 10158
video_id: "58f3a2e7-fd4a-419a-98f3-7c1ace2b307b"
temas: []
---

# Testando update do video com relacionamentos alterando os relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando update do video sem relacionamentos adicionando relacionamentos](../m16-videos-use-cases/f336-m16-a86-testando-update-do-video-sem-relacionamentos.md) · [Implementando a remoção de relacionamentos](../m16-videos-use-cases/f336-m16-a88-implementando-a-remocao-de-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula que a gente vai dar para o segmento, então, com os nossos testes, né? A última vez a gente fez o teste aqui, que era o Update Videos, esse aqui, Update Videos Without Relations, With Relations, né? Atualizando os vídeos sem relacionamentos com relacionamentos, né? Criando relacionamentos novos ali para eles. Só um pequeno probleminha aqui que eu acabei de ver. Só o nome aqui que ficou realmente, né? O nome antigo. Boa? Então eu vou pegar esse carinha aqui, vou duplicá-lo, e a gente vai criar um teste agora, que é, e se eu tiver um vídeo que já tem relacionamentos, né? Então vai ser Update Vídeo, nossa, Update Vídeo With Relations To Other Relations, ok?

**[00:46]** Para outros relacionamentos. Aproveitar um vídeo que já tem relacionamentos para outros relacionamentos. O resto aqui vai bater, né? Só que aqui eu vou pegar Get Valid Vídeo With All Properties. Lembrando que esse With All Properties, se a gente vier aqui, ele já vai, coloca a banner, coloca a thumb, etc, mas isso já não muda nada para a gente. O que a gente quer é isso aqui. Ele já vai criar ali o nosso vídeo com alguns categorias e alguns gêneros, ok? Então a gente precisa só verificar, né? Se eu gero esse cara já com relacionamentos. Após eu atualizar, será que ele vai realmente pegar esses novos relacionamentos? Vai estar certinho? É isso que a gente vai ver nesse teste. Inclusive o teste já está praticamente pronto, porque é o que a gente testou da outra vez, a única diferença é que agora o vídeo vai, a gente já tinha relacionamentos antes. Vamos rodar esse cara para ver.

**[01:34]** Vamos rodar esse carinha. Ah, que boa! Ele realmente já atualizou para os novos relacionamentos, né? Para o novo formato. O novo formato não, a nova configuração de relacionamentos. Então realmente ele tirou, arrancou os antigos. E agora o último teste, então não precisa nem quebrar a outra aula, porque foi rapidinho esse. Vamos fazer o último teste que é e se eu agora quiser atualizar esse cara para não ter mais relacionamentos, né? Tipo, quero arrancar os relacionamentos que ele já tem. Update with relations to no relations. Agora é mais fácil, na Update with relations, removing relations.

**[02:28]** Removing relations. Falta aqui, belezinha. É isso que a gente vai fazer, remover os relacionamentos. Então o que eu vou fazer? Eu vou pegar aqui, a gente já tinha esse cara. Criar um com relacionamentos. A gente não precisa de mais nada disso aqui. Nosso input aqui, ele vai acabar sendo somente uma lista vazia. Uma lista vazia. E uma lista vazia. Sabe o que ele está reclamando aqui? Initialize new instance of list T that is empty and has the full initial capacity. There is no target type for new. Ah, ok, ele já pegou, né? Estava dando erro, mas aqui ele já conseguiu.

**[03:15]** Então, ok, vou criar aqui listas vazias e passar para esse cara. E vamos ver como que ele vai se comportar, né? E aí aqui no vídeo Repository Setup, eu fui no setup ali do vídeo, realmente vai trazer esse vídeo, que já tem relacionamentos e eu quero passar para as listas vazias. O genre, eu já não preciso mais desses caras, porque, em tese, nem para ele chamar, né? Porque eu não vou ter nada. Então, esses carinhas aqui, eu já não preciso mais. É para nem chamar esses caras, né? Output await use case vai executar esse cara, beleza. Aqui o vídeo repositório vai verificar como é que ele chamou. Esses carinhas aqui, na verdade, eu vou verificar se não chamou, né? A verificação, porque eu não quero que ele chame, eu não quero que ele chame um monte de dados nesse caso. Então, eu vou fazer o seguinte.

**[04:01]** Verify, não verify all mais. Verify, aí eu passo aqui para esse cara. x.get, get ids list by ids, ok. E aqui, eu levo para um times.never, times.never. E aqui, o que eu vou colocar, é que esse cara aqui, ele pode ser chamado com qualquer lista de ids, each. Porque aqui, eu só quero ver se não foi chamado. Então, independente, né? E aqui vai ser um guide, ok. E aqui também vai ser um each.isany. E aqui, é um selection token, e ok. Beleza, eu vou passar esses carinhas para baixo aqui, só para dar uma organizada melhor. E não deve ter sido chamado nunca, ok.

**[04:47]** Os demais ali para baixo, serão a mesma coisa. Porque, né, eles seguem exatamente a mesma estrutura, a mesma interface, etc, então vai bater. Aqui também eu quero testar se não chamou, do mesmo jeito. Ok. Aqui, o que estava... Ah, na verdade, está dando erro, está assumindo o erro. Só confirmar aqui. Eu mantenho o canal convert from system.guide to system. Generic list. Ah, na verdade, né? É uma lista, na verdade, de ids. Na verdade, eu achei que eu já estava colocando uma lista de ids. Vamos lá. Estou indo substituir, substituir, e substituir esse cara aqui também. Tá, agora já está tudo certinho. Acredito eu, mas ele está reclamando aqui. Detalhe, pelo menos...

**[05:34]** Ah, já deu certo. Ok, então não quer chamar. E aí, no vídeo repositório, eu quero que ele chame o update. E aqui tem que estar vazio, né? Então, aqui o que eu farei vai ser o seguinte. Agora, só vou verificar aqui. Tem que ter... Empty. Snooper. Empty. Ah, não, mas não é esse cara, não. Mas a gente faz o count, então, né? Sem problema. Count equals zero. Ok, mesmo apelo aqui. Categories. Count equals zero. Ah, e esse aqui é o último, né?

**[06:21]** Vamos só ver o que ele deu de ruim aqui. Identify expected. Ah, acho que era só um pequeno erro aí, mas já foi. Só igual a gente está fazendo nos outros ali, colocar os parênteses, né? Facilita um pouco, talvez. Não muda muita coisa. Então, vamos lá. Vamos lá. Não muda muita coisa, mas como já colocamos ali nos outros, vou colocar aqui também. Ok. Então, agora ele tem que chamar, sim, sim, né? Tem relacionamentos aqui. A gente vai verificar se é o que ele foi chamando mesmo. Se chamou uma vez esse cara, e onTimeOfWork, verificar se também foi chamado uma vez. E aí no output aqui, mesma coisa. O genres aqui. A gente pode fazer genres.

**[07:07]** Categorias should be empty. Be. Be empty. Opa. Should be empty. Ok. Categorias should be empty também. And cacheMembers should be empty. Ok. Então, esses carinhas devem estar vazios, ok? Aqui tem que ser chamado pointsVazios também.

**[07:55]** E aqui a gente passou. Então, ok. Nosso teste aqui é, poxa, recebi um vídeo com alguns relacionamentos. Então, eu quero que chame o update sem relacionamentos, né? Eu quero que ele remote os relacionamentos do vídeo. E o output também esteja sem relacionamentos, né? Vamos ver o que esse carinha está passando. Vamos lá. Ih, esse carinha deu um erro aqui. Vamos ver o que foi? Ok. É, o update ali, ele deu zero times, né? Algo que a gente pode fazer, só pra gente pegar o erro certinho, é antes de chamar aquele carinha de cima ali, chamar esse cara aqui, que o erro dele pode vir melhor pra gente verificar, Antes de verificar os mocks, a gente verifica o output, porque o erro dele vai ser um pouquinho mais fácil de ver.

**[08:54]** Então, vamos lá. E na verdade ele vai demonstrar certinho, porque provavelmente se o repositório foi errado, o output aqui veio errado também, e aí vai ficar mais fácil da gente ver. Ih, olha lá. Output generous to be empty, né? Mas encontrou alguns aqui, que na verdade, né, é os que ele mandou mesmo, é os que a gente gerou lá no início. Então, o que a gente tem que verificar é que provavelmente aqui no nosso update vídeo, não está acontecendo essa verificação que a gente esperava que acontecesse, que é a verificação também do vazio, que é o que a gente vai implementar na próxima aula então, beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Abração, valeu!

---

← [Testando update do video sem relacionamentos adicionando relacionamentos](../m16-videos-use-cases/f336-m16-a86-testando-update-do-video-sem-relacionamentos.md) · [Implementando a remoção de relacionamentos](../m16-videos-use-cases/f336-m16-a88-implementando-a-remocao-de-relacionamentos.md) →
