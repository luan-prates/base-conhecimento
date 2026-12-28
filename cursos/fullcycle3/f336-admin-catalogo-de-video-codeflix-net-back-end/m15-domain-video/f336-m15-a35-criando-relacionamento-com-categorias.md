---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 35
titulo: "Criando relacionamento com categorias"
duracao: "07:41"
status: transcrita
conteudo_id: 9612
video_id: "010b6656-e04b-455e-af18-10d180b22cb1"
temas: []
---

# Criando relacionamento com categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Finalizando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a34-finalizando-os-metodos-de-alteracao-de-status-da.md) · [Implementando RemoveAllCategories no agregado Video](../m15-domain-video/f336-m15-a36-implementando-removeallcategories-no-agregado.md) →

## Transcrição

**[00:00]** Fala pessoal, beleza? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula a gente vai dar prosseguimento na nossa entidade de raiz de agregação vídeo. E agora a gente vai adicionar o relacionamento com categorias. Vamos lá então, adicionar aqui. Primeiro a gente vai ter, igual a gente fez em outras raízes de agregação e entidades aí, que tinham relacionamentos, vai ser pelo ID. Então a gente vai criar um Add Category, né? Esse Add Category, ele vai adicionar uma categoria relacionada. Então vamos lá. Display Name aqui, Add Category, ok. Vou vir aqui, Add Category, também. E aqui, vou pegar um velho de vídeo mesmo, o restante eu não preciso. O que eu parei aqui vai ser...

**[00:46]** Bom, vou criar uma categoria aqui, pegar um Add Category, aí eu não preciso, né? Var Category ID Example, que vai ser igual a um Guide New Guide mesmo. Guide.NewGuide, ok. Belezinha. E aí o que eu farei? Eu vou vir aqui no meu velho de vídeo. Velho de vídeo, ponto, Add Category. Vou passar essa categoria. Category ID Example. E aí o que eu vou verificar vai ser duas coisas, né? Eu preciso que o meu Category ID Example esteja lá, né?

**[01:33]** Então eu vou vir aqui, velho de vídeo, ponto, Categories, ponto, Should Have Count. Tem que ter uma agora, né? E essa uma, Categories, zero, should be o Guide que eu passei ali. Should be, e aí eu passo aquele Guide. Category ID Example. Category ID Example, ok. E bom, é isso então, né? Vamos lá fazer o nosso Add Category lá na nossa entidade de vídeo, ok? Vamos só ver aqui se ele apareceu aqui já. Tá aqui, né?

**[02:19]** Add Category. Vamos lá então, a gente pode até já criar isso mesmo. Boa. Tá bom. Esse Add Category aqui, no fim das contas, o que eu farei? Eu nem preciso muito desse cara, né? Vai ser isso aqui. Underline Categories, ponto, Add. E aí eu passo o nosso Category ID aqui, né? Category ID. Ok? E bom, aqui a gente já sabe então que a gente vai ter um Category, né? Vamos criar ele aqui. Generate Field Categories. Deve ter criado aqui em cima. Aí, boa. Mas gerou tudo estranho, né?

**[03:07]** Vamos lá colocar ele pra baixo, vai ser um relacionamento. A gente vai ter dois carinhas, né? Esse Categories aqui, ele vai ser um List de Guides, né? Guides, ok? Categories. Belezinha. E ele também vai ter um cara public aqui, né? Que vai ser o quê? Ready-Only List. Ready-Only List de Guides. Que vai ser o Categories. Categories. E esse cara, ele nada mais vai fazer do que trazer esse cara, ponto, As Read-Only. Ok, aqui então, acho que tá tudo certinho. Quebrar uma linha aqui, separar uma. Ah, esses dois podem ficar juntos. Na verdade eu não vou nem fazer essa quebra de linha aqui não.

**[03:53]** Bom, eu vou ter o Categories, né? Que ele vai ser o nosso privado ali, que ele vai ter as categorias, né? E aqui pra expor vai ter apenas a listagem aqui do Categories, ok? Na verdade a listagem, né? Como um Read-Only List pra ninguém alterar por fora. E o que eu faria aqui logo que eu instanciar esse cara? Vai ser instanciar também o Categories. Categories. Igual. Só um nil aqui, né? Já basta. Já vai passar nessa artinha o que é o Categories, né? Que é uma lista de Categories. Então, beleza. E aqui o Edge. Ok, só dá o ponto e vírgula. E acredito eu que vai tá rolando. Vamos ver. Vamos lá.

**[04:54]** Vamos ver se tá rodando. Foi. E bom, Edge Categories rolando então. Tá belezinha, né? Bom, um outro carinha que a gente vai ter aqui, que é sempre legal a gente ter, é o Remove Categories, né? Na verdade, a gente pode remover uma categoria específica, né? Ou remover várias, né? Bom, vou chamar aqui primeiro, né? O Remove. Vai remover uma apenas, né? Remove Category. Ok. E aí o que eu faria aqui? Na verdade eu vou criar dois, né? Category Ideal, então, né? E Category Ideal. Ideal, né? E Category Ideal 2. Só pra...

**[05:39]** E aí eu vou adicionar esses dois caras. Que na verdade ainda vai ser parte do Arrange agora. Então, foi um. E vamos colocar o dois também. Ok, adicionei os dois. E eu vou vir aqui e remover o primeiro, né? Então, eu vou vir aqui nos dados de vídeo. Ponto. Remove Category. Vou pegar aqui, né? O nosso Category Primeiro. Que é o que eu estou removendo. E ao final eu quero, né? Que ele realmente tenha apenas um. E o inicial aqui seja o 2. E aqui tudo certo. Vamos só ver se o teste já apareceu. Já apareceu aqui, na verdade, como o Edge também, né? É o Remove Category. Remove Category.

**[06:26]** Belezinha. Vamos lá, criar esse cara. Que é pra remover uma categoria específica. Beleza. E esse cara também vai ser bem tranquilo. Vai ser apenas vir aqui. Verify Categories. Ponto. Remove. E aí eu passo, né? Só que não é Exit, é o Category Id. Eu venho aqui e passo esse cara. Bom, belezinha. É pra esses dois caras estarem ok. Vamos ver. Edge Category e Remove Category.

**[07:15]** Vamos lá. Opa! Beleza. Os dois ok. Bom, show. Acho que aqui... Bom, vamos encerrar essa aula. E na próxima a gente faz o Remove All Categories, só pra fechar a parte de categorias. E depois nas próximas aulas a gente parte também pro Cache Members e também pro Genres, beleza? Muito obrigado por estar comigo na sala e até a próxima. Abração. Valeu.

---

← [Finalizando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a34-finalizando-os-metodos-de-alteracao-de-status-da.md) · [Implementando RemoveAllCategories no agregado Video](../m15-domain-video/f336-m15-a36-implementando-removeallcategories-no-agregado.md) →
