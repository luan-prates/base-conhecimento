---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 7
titulo: "Teste do endpoint de delete"
duracao: "14:45"
status: parcial
conteudo_id: 8690
video_id: "c1c6821e-9193-4041-97da-ec5178200ad9"
temas: []
---

# Teste do endpoint de delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Trazer detalhes com relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a06-trazer-detalhes-com-relacionamentos.md) · [Implementando o endpoint de delete](../m10-genres-api-interface-adapters/f336-m10-a08-implementando-o-endpoint-de-delete.md) →

## Transcrição

> A legenda da plataforma termina em 08:09 de 14:45. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula a gente vai partilhar aqui o nosso próximo caso de teste, os endpoints, que é o endpoint de Delete. Então vamos lá, vamos seguir como a gente estava seguindo aqui. A gente vai aqui nos testes, nos nossos... Opa! Na verdade a gente já está aqui, né? Nos testes, só pegar o end-to-end. API, Genre. A gente já tem o GetGenre, vamos criar agora o teste para o DeleteGenre. DeleteGenre, ok? Então agora a gente vai fazer igual, fazer aquela estrutura base. Criar uma classe aqui, que vai ser a DeleteGenreTestAPI. Na sequência a gente vai criar também a DeleteGenreTestAPIFixer.

**[00:50]** DeleteGenreTestAPIFixer, ok? Então, vamos primeiro aqui trabalhar na fixer, né? Tirar esse cara daqui. Esse cara vai ser uma fixer pública, public class. Esse cara vai herdar da nossa atuação aqui, que é o GenreBaseFixer. GenreBaseFixer, ok? Aqui também eu vou criar a nossa collection, que vai ser uma public class. DeleteGenreTestAPIFixerCollection. Esse cara vai herdar da nossa eCollectionFixer.

**[01:39]** ECollectionFixer. Fixer, que a gente recebe por generica esse cara. E a gente passa esse carinha aqui. Ok. Tem aqui tudo certo. Aqui eu vou avisar também, né? Que esse carinha aqui é uma collection definition. E o nome dela vai ser o nome da nossa fixer. Belezinha até aqui. Então vamos lá para o nosso teste. O DeleteGenreTestAPI. Aqui vai ser public também. Aqui eu posso tirar a galera que não foi utilizada. Public class DeleteGenreTestAPI. Ok. Aqui eu vou colocar então a nossa fixer, né? Na verdade aqui é Collection.

**[02:26]** Collection. Eu trago esse cara, BlackUnit. Aqui eu dou o nameOf da nossa fixer. Belezinha. Aqui também eu já coloco, né? Que ele vai ter a fixer. Pode até ser private, né? Na verdade deve ser private. Vamos lá. Private. RedOnly. Nosso DeleteGenreFixer. Fixer. Beleza. Aqui a gente faz o construtor, mas... Eu queria colocar a nossa fixer aqui. Deixa eu ir pelo control. Será que vai ser mais fácil? GenerateConstructor.

**[03:11]** Fixer. Beleza. Passo ele para o modo expressão, porque por enquanto eu só preciso usar fixer mesmo. Beleza. Então até aqui. Agora a gente vai começar a escrever de fato o nosso teste. E o DeleteGenre, o que a gente vai fazer? Pensando aqui por alto, a gente vai inserir alguns registros, a gente vai chamar o endpoint delete e ao final a gente vai checar se aquele cara que a gente inseriu vai estar no banco. A gente vai dar um get naquele cara em específico e ver se ele está no banco. Ok? Então aqui vai ter um fact. Fact mesmo. A gente faz um spray name, mas por enquanto a gente não precisa colocar. Esse cara aqui a gente pode marcar um trait para ele também. Trait.

**[03:58]** E aí esse cara aqui se não me engano a gente colocou end-to-end, né? Deixa eu só ver como estão os traits aqui. End-to-end barra API. E aí depois genre barra get genre. Então ok. Então aqui vai ser end-to-end barra API. Barra API. E aqui a gente coloca genre. Traço. Delete genre. Deixa eu ver aqui se é isso mesmo. Teste API. Ok. End-to-end genre barra get genre traço endpoints. Genre barra delete genre traço endpoints.

**[04:51]** Ok. Ok então. É isso. Vamos aqui para criar o nosso método. Vai ser public mesmo, né? Então a gente deixa ele como void. E ele vai ser o que? Vai ser um delete genre mesmo. Primeiro a gente vai testar bem simples. Se a gente derretar um gênero. Ok. E aqui então eu posso já colocar o name of desse cara. Name of desse cara aqui. Beleza? Ok então. Public void delete genre. O que a gente precisa, né? Vamos até pegar o início conforme a gente fez no nosso get genre aqui. A gente pode aproveitar esse cara. A gente pode vir aqui. E a gente acabou inserindo. Ah, esse aqui é com os relacionamentos, né?

**[05:36]** Mas sem relacionamento aqui está bem simples. Então a gente vai pegar esse cara. Ok. Então eu copio esse cara aqui. Primeiramente, né? Criei ali uma lista de gêneros. Ah, na verdade eu tenho que trazer o domain entity aqui também. Ok. E esse cara a gente vai chamar de domain entity aqui, né? Só dar um alias pra ele. Belezinha. Alias dado. List aqui a gente precisa trazer o gênero. Belezinha. Exemplos de gêneros. Fixture, get, exemplo list de gêneros. Beleza.

**[06:22]** Target gênero, exemplo de gêneros. Aí eu vou pegar ali o quinto item, né? Também. Que está no índice 5. Na verdade vai ser o sexto item, né? Que vai estar no índice 5. Então eu pego ele. Aqui eu estou inserindo em search list exemplo de gêneros. Por que ele está dando ruim aqui? Porque é async task. Agora vai dar certo. Colocar o threading aqui. Beleza. Então agora o insert também está beleza. Ok. Aqui API response. Genre model update. Nesse caso aqui eu posso só dar um get que eu não vou... Enfim, eu não vou receber um objeto, né? Deixa eu ver como que está lá o get. Se a gente tem uma sobrecarga dele sem passar nada.

**[07:09]** Route e o objeto. Ok. Vou ter um outro get. Put. Post. O post aqui eu preciso passar. O put aqui também. O get the output aqui também. Delete. É verdade, né? Viajando, não é o get que a gente vai dar um delete. Então o delete já está ali. Porém ele tem um the output. Output. Get output. É, se for necessário, mas aqui não vai ser. Como que eu chamei? Vamos só ver aqui o nosso delete do category. Category. Delete category. E vamos ver como que está aqui chamando o delete.

**[07:56]** Delete. Óbjeto mesmo. Output. Porém aí eu acabei ignorando o output. Output. Delete.

---

← [Trazer detalhes com relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a06-trazer-detalhes-com-relacionamentos.md) · [Implementando o endpoint de delete](../m10-genres-api-interface-adapters/f336-m10-a08-implementando-o-endpoint-de-delete.md) →
