---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 8
titulo: "Iniciando um data generator para os testes de validação do use case"
duracao: "14:28"
status: transcrita
conteudo_id: 9766
video_id: "979ef325-ce39-4ef5-b441-b05a70e7fe55"
temas: []
---

# Iniciando um data generator para os testes de validação do use case

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando a validação da entidade video](../m16-videos-use-cases/f336-m16-a07-testando-a-validacao-da-entidade-video.md) · [Finalizando o data generator e o teste de validação do CreateVideo](../m16-videos-use-cases/f336-m16-a09-finalizando-o-data-generator-e-o-teste-de.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, nessa aula aqui a gente vai dar para o segmento, ainda que o nosso teste de... o teste que tem que dar throw, ele já está passando, passou no último teste. Porém, a gente está testando somente um caso, o caso aqui do título vazio. E a gente quer testar mais do que isso. Então, a gente vai criar um Data Generator para esse teste aqui. Vamos pegar aqui e criar um... CreateVideoTestDataGenerator, ok? Vou abrir aqui. Add, class. CreateVideoTestDataGenerator, ok?

**[00:48]** Belezinha, nossa classe aqui vai ser public. Vou tirar essas caras. Se eu não me engano tem que ser estática, né? Mas vamos confirmar. Vou pegar uma base aqui no nosso, se eu não me engano, o CreateCategory. Aqui a gente tem, né? CreateCategoryTestDataGenerator. E aí a gente tem aqui, né? Não precisa ser estático, né? Estático tem que ser apenas a classe aqui. Vamos pegar aqui um exemplo para esse cara, ok? Vamos lá. Vamos usar aqui. Aqui a gente gerou uma fixture, né? Que vai ser a fixture lá do vídeo. A gente pode pegar aqui a CreateVideoTestFixer. Vamos ver se a gente pega ela aqui. Vamos lá no nosso teste só para revisar aqui.

**[01:35]** É uma CreateVideoTestFixer, ok. New CreateVideoTestFixer, belezinha? InvertedBitInput, né? A gente vai acabar gerando aqui esse carinha vazio, né? TotalInvertedCases, né? A gente vai dar um punch aqui. TotalInvertedCases. É, na verdade. Beleza. Nossa fixture aqui. Aqui a gente fazia o seguinte, né? A gente pegava uma fixture e gerava cada um, né? Desse jeito. Mas a gente vai gerar um pouco diferente que essa. A gente vai vir aqui no nosso CreateVideoTest. Copiar esse cara aqui. New UseCaseInput. Inclusive, né? Esse cara aqui, agora pensando, a gente pode jogar ele lá para a nossa fixture, né?

**[02:25]** Que é um CreateValidVideoInput. Então vamos copiar esse cara aqui. Fazer o seguinte aqui. fixture.createValidCreateVideoInput. Belezinha? Vou vir aqui, né? GenerateMethod. Vamos lá para esse método. Método gerado. Aqui na nossa fixture. Eu venho aqui e faço isso, né? Então, return esse cara. Return. E aqui, na verdade, a gente já está na classe. Não precisamos mais desses caras. E aqui também. A gente não precisa mais desse UseCase, imagina. Vamos ver se eu estou certo.

**[03:14]** E aí eu mudo para uma Expression. Bom, belezinha. Estamos conseguindo gerar tudo aqui, né? Vou ver esse cara. Perfeito. Vamos voltar lá. Ok. A gente tem um outro cara que a gente usou aqui também para baixo. Mas é esse cara aqui. Cadê? Cadê? Esse cara, né? Ele parou de pegar os inputs ali. Object. Ah, na verdade, eu acabei deixando ele como Object aqui, né? Vamos usar aqui que é o createVideoInput. Beleza. A gente não precisava disso. Beleza, então. Agora já está tudo ok aqui.

**[04:01]** Nosso segundo teste, né? A gente faz a mesma coisa, porém aqui o Input, o Title, a gente consegue fazer o seguinte. Input.Title igual. A gente só muda o que a gente quer mudar. Deixa eu ver aqui. Title is not on here. It's only property or index creation boot title can only be assigned. Ah, sim. Bom, é. Na verdade, a gente vai acabar precisando atuar aí nesse cara assim, né? Eu acho que, vamos ver aqui se uma boa seria a gente colocar aqui. Poderia ser também a gente receber esses parâmetros.

**[04:47]** Mas, bom, na verdade, esse cara que a gente precisa, de fato, criar, né? Vamos deixar assim por enquanto, porque é o que a gente vai fazer agora realmente, né? Ah, bom. Vamos lá, então. CreateInput aqui vai receber vazio, né? A gente vai passar esse cara lá pro nosso teste. Vou pegar esse cara aqui. Vamos lá no nosso teste. Bom, o válido a gente deixa pra criar assim, né? Mas o inválido, realmente, a gente vai acabar tendo que ter assim esse cara. Ele é init only, né? A gente teria que acabar desestruturando aqui o nosso record, né? Colocando as propriedades pra gente conseguir fazer ele ser... Ele não ser imutável, né? Porque o record também é algo que eu não falei. É que o record, o padrão dele, o default, é ser imutável, ok?

**[05:34]** Então, bora lá? A gente copia esse cara aqui, então. Vamos lá pro nosso data generator. Esse aqui é o createVideoDataGenerator, né? InvertedInputList, beleza. TotalInvertedCase. Aqui a gente pode pensar em 4 total de casos inválidos, né? É, de fato, né? São 4 aí que a gente consegue pensar mesmo. Então, vamos lá. O primeiro aqui a gente vai criar o input. Que é aquele que a gente já criou ali. Aqui eu acho que eu não preciso mais disso, né? Deixa eu ver se eu consigo trazer, beleza. Ok. A gente vai trazer ele em branco, né? E aí a gente espera que aconteça todo aquele... Todos aqueles problemas, né? Toda aquela validação que a gente já tem ali.

**[06:22]** Ok, ok, ok, ok, ok, ok. Deixa eu só parar aqui. Beleza. Dá na hora de quebrar o programa. Perfeito. Tá beleza? Isso aqui é quando o título for inválido. Que vai ser, então, TitleIsRecarded. Vem aqui. TitleIsRecarded. Recard. Ok. E aqui a gente consegue fazer o mesmo, né? Deixa eu apagar esse cara. Na verdade, aqui. Colar esse carinha aqui. E aqui a gente deixa agora o título. E gera esse cara. Que vai ser o fixo.getValidTitle.

**[07:13]** Ok. E aqui os próximos, né? Serão os itens. Que são... Além, né? Que são grandes demais, né? Só que esses caras a gente vai deixar pra daqui a pouco. Daqui a pouco a gente faz esses carinhas aqui. E aí, por enquanto, só pra gente garantir que não vai quebrar. A gente vai colocar 2 aqui, né? Só pra ele gerar certinho de 2. Ok. Então, perfeito. Vamos voltar lá. Nosso createVideotest. E aqui, então. Nesse carinha aqui, ele já não vai ser mais um Infect, vai ser um Terry. Terry.

**[07:58]** Ok. E aí a gente vai ter que passar uns MindDatas pra ele. Na verdade, vai ser não o MindData, né? Mas vai ser o DataGenerator. Mas aqui também a gente vai receber 2 caras. Um que vai ser o Input, né? Vai ser o createVideoInput. Esse cara a gente vai chamar de Input. E a gente também vai receber o nosso... A mensagem de quem espera, né? Vai ser um String. Expected... Error... ExpectedValidationError. ValidationError. Ok? E aí aqui a gente vai colocar o nosso ExpectedValidationError. E ali em cima a gente vai tirar o nosso Input aqui da jogada, porque ele já tá vindo pela primeira Generator, né?

**[08:47]** Tá reclamando porque a gente não tem nada, né? Vamos só pegar aqui a base do nosso CreateCategory. Pra gente usar, a gente tava usando assim, né? Deixa eu botar aqui embaixo pra ver o que a gente usou. Esse cara aqui, né? MemberData. E aí a gente passa o nome. Aqui acabou que esse cara ficou com o MemberData, que a gente pega somente o método, né? Mas pode ser também, já resolve. Aí os parâmetros e o MemberType. Qual que é o tipo ali. Mas beleza. Acho que tem um cara que é o MemberClass, né? Vamos lá. Vamos nesse cara aqui. Deixa eu só ver qual que é o outro carinha.

**[09:33]** É Class, ClassBeira, né? E aí a gente precisa somente passar o NameOf da Class. Deixa eu ver se é isso mesmo. Type. Ah, na verdade é o TypeOf, né? Então vamos lá. TypeOf. A gente usou, deixa eu só pegar aqui. A gente usou, na verdade, foi lá no nosso... Nosso Genre, né? Se não me engano. Deixa eu ver aqui.

**[10:19]** Acho que foi no Category mesmo. Vamos ver o Update. DataGeneratorTest. MemberBeira, beleza. MemberBeira. É, a gente mais usou foi o MemberBeira, né? Tem a maneira que a gente usa? O... O nosso caminho sempre é com o MemberBeira. Mas eu acho que a gente pegou pra usar o MemberBeira em todos, né? Que é o Class. Aí eu passo qual é a Class. É o MemberType mesmo. Vamos voltar lá. Que é o Class. ClassBeira. Decidi pegar o ClassBeira. Só que aí a gente passa o MemberType aqui. Deixa eu ver. Member. Type.

**[11:09]** É, ok. Na próxima aula a gente confirma aqui. Eu confirmo pra vocês. Mas vamos trabalhar então com o nosso MemberBeira mesmo, né? Faz tempo. Pra ser sincero eu uso bastante o MemberData. Eu queria fazer diferente aqui. Mas na próxima aula a gente verifica isso aí. Mas aqui então... É, talvez fosse que eu tava pegando também uns caras nada a ver aqui, né? Category e tal. Mas vamos lá no nosso DataGenerator aqui. Que é o nosso CreateVideoTaskDataGenerator. Ok. E aí a gente bota aqui. GetInvertedInputs. Beleza. O parâmetro ali. Eu vou passar dois parâmetros só pra ele chamar os dois. E o MemberType aqui vai ser TypeOfThisGuy.

**[11:57]** TypeOfThisGuy. O que ele tá reclamando aqui? The type or namespace MemberType could not be found. Are you missing a directive? Deixa eu só ver. Ah, tá, eu incomodei, né? MemberData. Beleza. Agora vai pegar certinho. Enfim, agora ele vai detectar aquele comando e inserir os dois aqui. Vamos ver aqui se vai rodar. Se vai dar certinho. Esse cara, rodar. Opa, quebrou. Vamos ver aqui que quebrou.

**[12:42]** Two file tests. Expected exception 1 pra ser title is required. But title is required. Uai. Nossa, escrevi errado, né? Vamos ver o segundo. Expected to show name should be less than or equal to the description is required. Era, na verdade foi tudo lá pelo meu. Vamos voltar aqui então. MemberData, né? Type is required. Yeah. Required. Is required. Ok. E description is required. Description is required.

**[13:31]** Type is required e description is required. Vamos ver aqui no test data. Belezinha, passando. Bom, aqui a gente testou os dois required. E pra não ficar muito distante dessa aula, ficar com 10 minutos ali na média, né? A gente vai fechar essa aula por aqui. Na próxima aula a gente testa os dois métodos ali que são grandes demais, né? Que quebram a restrição aí de validação por terem mais caracteres do que a gente esperava, do que a gente colocou de limite. Ok? Então, na próxima aula a gente vai testar os dois. Ok? Então, na próxima aula a gente parte pra fazer esses dois carinhas aí. E a gente altera de MemberData pra ClassData também, né?

**[14:16]** Vou dar uma revisada só pra colocar ali também, pra fazer de um jeito diferente esse cara aí. E aí a gente depois parte, né? Pra dar um refactoring ali. Mas por enquanto é isso aí. Muito obrigado, abraço pra mim e até a próxima aula. Valeu!

---

← [Testando a validação da entidade video](../m16-videos-use-cases/f336-m16-a07-testando-a-validacao-da-entidade-video.md) · [Finalizando o data generator e o teste de validação do CreateVideo](../m16-videos-use-cases/f336-m16-a09-finalizando-o-data-generator-e-o-teste-de.md) →
