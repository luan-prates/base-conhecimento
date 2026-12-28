---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Cast members"
aula: 8
titulo: "Criar graphql e teste e2e de cast members"
duracao: "07:44"
status: transcrita
conteudo_id: 11447
video_id: "52619327-a7cc-4737-a74a-732a20ca7692"
temas: []
---

# Criar graphql e teste e2e de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Cast members](f339-m16-cast-members.md)

← [Criar api e teste e2e de cast members](../m16-cast-members/f339-m16-a07-criar-api-e-teste-e2e-de-cast-members.md) · [Boas-vindas ao módulo de videos](../m17-videos/f339-m17-a01-boas-vindas-ao-modulo-de-videos.md) →

## Transcrição

**[00:00]** agora pra zerar aqui esse nosso capítulo, o que a gente vai fazer? bem simples, vamos lá criar o nosso GraphQL de TaskMembers então a gente tem os testes, eu poderia testar com uma ferramenta, enfim mas como a gente já tem um teste manual que faz isso manual dico, porque a gente não utilizou nenhum pacote eu vou reaproveitar ele, então vem aqui dentro de GraphQL, nós já temos o teste aqui vou pegar aqui o de general, a dica até agora, tanto faz, whatever Ctrl-Shift-S, talvez carente com o nome de TaskMemberGraphQLTest TaskMember, perfeito porque onde tiver general, eu vou dar um ctrl-h e colocar TaskMember onde tiver general, eu coloco TaskMember beleza, onde a variável tiver sim, que eu não acho interessante particularmente, não particularmente, é uma boa prática do PHP, a gente coloca TaskMember eu vou pôr aqui no meu case beleza, agora a gente confere TaskIntoEnd, TaskMember, beleza, tem aqui as nossas possibilidades, daqui a pouco eu confiro aqueles values ali e agora que manda pra gente esses dados aqui, que a gente está retornando tem um id, um name, então isso vai retornar id e um name um id, um name, e isso vai retornar id e um name executivo, no caso eu quero um type na verdade, eu vou passar um ctrl-h aqui, onde tiver executivo, eu coloco type o que muda de uma, é basicamente isso

**[01:41]** beleza, acho que o resto está tudo ok, esse valor aqui já tem que ser um valor real aqui eu tenho que ir lá no nosso dump qualquer um, vou pegar esse segundo aqui, esse penúltimo aqui, a gente tem todas as informações, então eu pego aqui o nosso id, com o id que eu mandei aqui, tem que retornar ali, o nome é esse daqui o nome é este, beleza beleza, é só isso, vou dar uma conferida aqui, tudo certo então o teste está criado, teoricamente tudo certo, agora vamos lá criar nossas implementações do GraphQL, então eu ando em gapp, graphql carries, vou usar aqui, preparar de general, então eu vou copiar de general aqui com o ctrl-v, general eu coloco pra class members e agora aqui a gente muda as informações, então eu coloco class member carry, aqui eu coloco class members carry, vamos mudar aqui o tipo, tem que ser esse tipo primeiro já que já começamos por ele, então aqui já temos o tipo, esse tipo aqui vai ser o nosso class member type, vamos mudar aqui o arquivo onde tiver general a gente coloca class member onde tiver general a gente coloca class members

**[03:30]** class members conferida geral, o idname, aqui a gente tem o type vou deixar uma descrição aqui melhorzinha beleza, está ok errada ainda, até agora a gente coloca class members feito, o tipo aqui está ok e vamos aqui pra implementação implementação vamos começar por esse aqui o nome aqui é class member onde tiver general então teste em class member já está nosso class member as aqs, graphql nosso class member talvez esse nosso tipo a gente deixou com esse cara mesmo tipo aqui é o name, class member, perfeito então aqui tem que ser exatamente igual como a gente espera, enfim e aqui, onde tiver general a gente coloca

**[05:11]** class member isso aqui está ok aqui está tudo certo esse segundo aqui e vamos fazer o nosso replace, onde tiver general a gente coloca class member onde tiver general a gente coloca class member clique com as coisas feito tudo certo e agora registra esse cara eventualmente der algum cache de configuração, basta limpar os caches regulares que funcionam, então a gente vem aqui no nosso arquivo a gente configure no graphql e vamos declarar as coisas vamos declarar aqui também o nosso type nosso class member feito class member não está encontrado esse número aqui ficou certo class member type class member type está certo aqui passamos de novo class member type beleza não declaramos o nosso type agora a gente tem que declarar

**[06:51]** os carries nós temos os class members então aqui é o nosso class members esse cara está vindo, certinho, legal esse aqui é o class member class member está abrindo certinho, está abrindo, perfeito então agora é testar será que passa de primeira? se passar vai ser um grande efeito então alt e fq que é a minha tecla de atalho e passou legal, então funcionou de primeira bem feliz por conseguir fazer isso funcionar de primeira, então foi bem fácil aliás esse capitulo em si é bem fácil trabalhar com class members aqui então é isso aí e bora continuar

---

← [Criar api e teste e2e de cast members](../m16-cast-members/f339-m16-a07-criar-api-e-teste-e2e-de-cast-members.md) · [Boas-vindas ao módulo de videos](../m17-videos/f339-m17-a01-boas-vindas-ao-modulo-de-videos.md) →
