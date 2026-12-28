---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 15
titulo: "Teste do relacionamento com genres no use case CreateVideo"
duracao: "05:51"
status: transcrita
conteudo_id: 9833
video_id: "f960b73a-6eb1-4727-beae-5e9dabea43db"
temas: []
---

# Teste do relacionamento com genres no use case CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando a validação do relacionamento com as categorias](../m16-videos-use-cases/f336-m16-a14-implementando-a-validacao-do-relacionamento-com.md) · [Implementando no use case Create Video o relacionamento com genres](../m16-videos-use-cases/f336-m16-a16-implementando-no-use-case-create-video-o.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, nessa aula aqui eu vou dar continuidade, né? E a gente vai partir, então, pra fazer exatamente o que a gente fez com as categorias, porém, agora com gêmeros. Beleza? E bom, na verdade, na última aula, né, eu tava tendo um problema com esse carinha aqui, né? Acho que, na verdade, já tô gravando muita aula hoje, aí. Ainda deve tá bem tarde, aí. Melhor a gente se errar, né? Porque depois que eu fui verificar, depois da aula, poxa, era porque eu tava invertindo aqui, né? Perdão. Eu tava colocando o Verified Unlocked antes de, de fato, eu chamar, né? Porque, por mais que esse carinha aqui esteja aqui nos assertions, é ele que tá chamando, né? Ele que tá executando a action. Então, agora, ele tá dando certinho aqui. Quer ver? Se eu vier aqui no nosso teste, e executar, todo mundo vai passar agora.

**[00:50]** Vamos lá. Ok. Todo mundo passando. Beleza. E bom, aqui, pelo menos, a parte ali do Categories está ok. Vamos partir, então, pra Gêmeros. Vai ser exatamente a mesma dinâmica, né? Eu vou pegar aqui o nosso primeiro Category, Create Video with Categories. Vou copiar esse cara. Na verdade, ele vai ser o Create Video with Gêmeros, agora. Create Video with Gêmeros. Gêmeros IDs. Gêmeros IDs. Ok. Create Video with Gêmeros. Create Video with Gêmeros IDs. Beleza. E aqui, o Example Category de IDs, na verdade, vai ser Examples IDs, né?

**[01:38]** Só pra ficar mais genérico, pra os próximos testes a gente conseguir utilizar. Inclusive, aqui tava minúsculo, né? Mas, boa. Vou gerar aqui os cinco itens, né? Agora, a gente já tá ali com o nosso Video Repository. A gente já sabe, agora, que a gente vai precisar de um carinha a mais. E aí, a gente já pode fazer a validação junto aqui, né? Então, a gente já pode andar um pouquinho mais rápido com esse cara. Então, a gente já sabe que a gente vai precisar do nosso Gêmeros. Gêmeros Mock, também. Então, eu vou vir aqui. Category Repository Mock. Vou criar o nosso Gêmeros Repository Mock. Gêmeros Repository Mock. Ok? Vai ser um novo Mock. Gêmeros Repository Mock.

**[02:32]** Gêmeros, na verdade, né? Gêmeros Repository Mock. E eu vou precisar, também, receber um Gêmeros Repository Mock nesse cara. Aqui, logo após o Category. Gêmeros Repository Mock.object. Ok? Receber esse cara, também. Aqui, em vez de ser o Category, vai ser o Gêmeros. Gêmeros Repository Mock. Que vai me retornar os IDs, né? Eu também tenho... Na verdade, o Gêmeros ainda não tem o GetIDsList vai IDs, né? A gente vai criar esse cara lá na interface. Belezinha. Aí, o UseCase aqui também tá dando ruim, porque ele não espera ainda, né? Esse cara. E aí, no Input aqui. Em vez desse cara ir como Categories.

**[03:17]** Se eu vir aqui, né? Ele tá no Categories. Eu vou passar ele, na verdade, no GêmerosIds. Vamos lá. Esse carinha. E aqui, eu também vou receber o GêmerosIds. Deixa eu colocar aqui embaixo. Vai ser uma lista de vídeos mesmo. Vai ser o GêmerosIds. GêmerosIds. Ok? Vamos voltar aqui. Na verdade, voltar aqui, né? E aí, eu passo aqui também o GêmerosIds. Deixa eu ver. GêmerosIds. Ok. Tá dando ruim, né? Porque ainda não tem. Mas aqui, então, eu falo que esse cara vai ser Gêmeros. E não... GêmerosIds. Dois pontos, né? Eu aviso que esse carinha eu tô passando no parâmetro GêmerosIds.

**[04:03]** Beleza. Vou dar o Handle. Ok. E aí, ao final, eu preciso verificar aqui se, na verdade, foi o Gêmeros. Que veio, né? E aqui, em vez de categoria Id... Vou colocar somente Id, pra simplificar. Ok. E aqui, em vez de categoria Repositório, vai ser o GêmeroRepositório. GêmeroRepositórioEmoji. Ok. GêmeroRepositórioEmoji. Vai verificar se chamam todos, né? Bom, vou guardar. Vou guardar na persistência. E verificar se o Gêmeros, que me retorna... Na verdade, o Gêmeros que é passado, né? Pro repositório. Se o vídeo tem o Gêmeros, que eu passei ali. Tá ok. Isso aqui.

**[04:49]** Use case.createVideo. Belezinha. Chamar o Handle com Input. No Output aqui, também preciso verificar se o Gêmeros, que veio aqui... Ok. Gêmeros. Cadê o Gêmeros? É, na verdade, não tem, né? Gêmeros. Ids. Ainda não tem. Ele tem o CategoriesIds, que eu vou confirmar se o CategoriesIds veio nu, de fato. CategoriesIds should be nu. Só pra garantir que ele vai vir sem nada. E o GêmerosIds vai vir com os Ids. Que é o que a gente vai fazer, né? Ainda. Mas, ok. Então, o teste tá ok. Esse aqui é o teste do nosso Create Video with Gêmeros.

**[05:36]** Belezinha. E, bom, tá dando seis minutos essa aula. Eu vou cortar ela, né? Só pra gente separar o teste da implementação novamente. E na próxima aula a gente parte pra implementação. Beleza? Obrigado, não, por estar comigo. E até a próxima aula. Valeu, hein? Abraços.

---

← [Implementando a validação do relacionamento com as categorias](../m16-videos-use-cases/f336-m16-a14-implementando-a-validacao-do-relacionamento-com.md) · [Implementando no use case Create Video o relacionamento com genres](../m16-videos-use-cases/f336-m16-a16-implementando-no-use-case-create-video-o.md) →
