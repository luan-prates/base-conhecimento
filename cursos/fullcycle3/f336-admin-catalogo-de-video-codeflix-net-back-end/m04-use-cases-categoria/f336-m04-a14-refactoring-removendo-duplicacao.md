---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 14
titulo: "Refactoring removendo duplicação"
duracao: "08:39"
status: transcrita
conteudo_id: 7761
video_id: "3118f23d-814a-486d-aea4-74a0e3a8bdb8"
temas: []
---

# Refactoring removendo duplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [Implementação Use Case GetCategory](../m04-use-cases-categoria/f336-m04-a13-implementacao-use-case-getcategory.md) · [Teste de exception GetCategory](../m04-use-cases-categoria/f336-m04-a15-teste-de-exception-getcategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Bom, na última aula a gente terminou a implementação do nosso Use Case, do nosso Get Category. Ficou belezinha, a gente tinha feito os testes, testes passando, ok? Seguindo aí o TDD. E, então, o TDD é o ciclo dele. Primeiro é o Hatch, quebra. Segundo é o Green, passa no teste. Terceiro, refactoring. Vamos refatorar um pouquinho aqui para melhorar algumas coisas. Uma das coisas da Gatsby para refatorar é realmente essa reusabilidade do código, né? A gente viu lá que o nosso Get Category Output e o nosso Create Category Output ficaram exatamente iguais. Então, a gente vai resolver esse probleminha. Porém, antes, tem um outro probleminha também para a gente resolver aqui. No nosso primeiro Use Case, o Create Category, a gente acabou fazendo uma interface aqui, né?

**[00:46]** E acabou que o segundo, o Get Category, eu acabei não criando essa interface, né? Eu já fui direto no Get Category. Eu acho interessante criar a interface. Eu costumo criar antes até para ficar um pouquinho mais expressivo, até ficar certinho aqui. Então, a gente vai criar também aqui essa carinha. E só uma correção aqui na interface que a gente criou no Create Category é esse carinha aqui. Se a gente for ver, ele é redundante, né? Porque ele já vem aqui, o Easy Request Handle já implementa ele. Então, eu posso tirar ele daqui, beleza? E vamos criar também a interface para esse segundo carinha aqui. Eu vou adicionar, adicionar um novo item. Será uma interface que vai ser o Get Category.

**[01:34]** Ok, temos aqui a interface Get Category. Ela vai ser o seguinte, né? Ela vai ser Public Interface e Get Category. E vai herdar de E-Request Handler. Esse E-Request Handler com o Get Category Input. E retornando o Get Category Output. Ok, vou só dar um usinho aqui do mediator. Perfeito, ele já implementou, já soube achar o restante, né? Como ele já estava analisando em space, está tudo certinho. Bom, agora eu só vou mudar.

**[02:20]** Na verdade, Get Category é o nome desse carinha. Acho que o nome dele também é o Get Category. Boa! E aqui no Get Category, de fato, eu vou tirar esse carinha daqui que eu acabei colocando aqui. Eu vou fazer assim, então. E o Get Category. Aí fica bem mais legal. Inclusive aqui o mediator pode sair agora. Bom, perfeito. Isso não mudou nada em questões funcionais de comportamento. Então, se eu rolar os testes aqui, continua tudo passando belezinha. Vamos só confirmar. E aí a gente parte para estar trabalhando naquela duplicação ali. Removendo aquela duplicação de código. Ok? Bom, perfeito então. Tudo passando. Vamos remover a duplicação de código aqui.

**[03:05]** E o nosso objetivo é Create Category Output e Get Category Output estão com o mesmo Output. Isso aconteceu porque, por um destino arquitetural, a gente quis que sempre retornasse o estado completo ali da categoria. Claro que esse mapeamento, ele não vai mapear todas as propriedades aqui. Como a gente já está começando, ele está mapeando. Mas no futuro pode ser que vai ter muitas propriedades que não valham a pena e nem devem ser expostas para fora do Use Case. Devem ficar só do Use Case que está dentro. Ok? Então aqui é só o que a gente realmente vai expor. E conforme a gente decidiu, que a gente sempre vai estar respondendo com o estado ali com as propriedades daquela categoria. Na hora de criar eu retorno as propriedades dela. Na hora de Update, na hora do Get eu retorno as propriedades.

**[03:51]** Então, os dois Outputs ficaram exatamente iguais. Em cenários em que eu acabe retornando no Create, eu retorno somente o ID. Aí eu não teria esse cenário de igualdade assim. Ok? Então talvez eu não criaria aí uma classe comum de Output para os dois. Nesse caso aqui, como a gente tem esse cenário, a gente vai criar para não ficar duplicando o código. Até porque o motivo de mudança desse cara vai ser o mesmo. Sempre. Então, vamos lá. A gente cria um Column aqui, que vai ser o que é comum para esses carinhas de baixo, para as nossas Use Cases da categoria. Vou pegar aqui o exemplo desse Create Category Output aqui. E vamos criar um carinha aqui.

**[04:39]** Nosso carinha vai ser o Category Model Output. Vai ser o modelo de saída da categoria. Category Model Output. Belezinha. Category Model Output. A gente já tem ela aqui. Vou trazer o nosso carinha completo aqui. E aqui eu vou renomear esse cara para ele. Category Model Output. Perfeito. Eu vou renomear o construtor. Também vou renomear esse carinha aqui. Esse carinha que eu já não preciso falar que tipo dele. Enfim, é isso que a gente precisava fazer. Então, agora a gente tem um Category Model Output, que carrega aqui as propriedades da categoria.

**[05:26]** É um carinha criado no Column, ou seja, já fica evidente que ele vai ser reutilizado pelos carinhas de baixo, pelos Use Cases. Bom, perfeito. É isso que a gente precisava ter aqui. Então, vamos refatorar aqui, de fato, os nossos Use Cases. Eu vou pegar o Category Model Output. E vou passar aqui avisando, entre astas, avisando que as classes que agora mudou. Então, esse carinha, o retorno dele, eu já coloco que vai ser um Category Model Output. Ah, verdade. Na verdade, ele não reclamou aqui, porque a gente precisou sincronizar a New Space. Porque aqui, como eu usei um Ctrl-C, Ctrl-V, ele veio com Category Create Category. Quando, na verdade, é Category Column.

**[06:12]** Ele está no Column. Perfeito. Então, agora ele já vai reclamar aqui. Vou colocar. Reclamou. Então, eu dou Use In Column. Ok. O Request vai ter esse retorno. Agora, eu vou vir aqui na interface e colocar também esse retorno. Ele já entendeu aqui que está errado. Aquele Input já não está falando que vai ter o Output que estava. Ele está falando que vai ter esse Output aqui. Então, agora eu vou dar o Use nesse cara. Perfeito. Agora já está ok também. Bom, na verdade, agora o Create Category aqui já não precisa mais dele. Vamos apagar ele. Aqui embaixo também o nosso Get Category Output. Também já pode sair. O nosso Get Category Input.

**[06:57]** Eu já vou avisar para ele que ele vai retornar um Category Model Output. Vou dar Use In aqui. A nossa interface também. Já vou colocar nela aqui este carinha. Também já vou dar Use In. E perfeito. Aqui no nosso Get Category. Na verdade, na própria implementação também tem esse cara. Vamos lá. Aqui também na implementação eu falo que ele vai retornar esse cara. E aqui eu preciso fazer esse cara From Category. Então, aqui a gente refaturou. Colocando ele aqui como resposta. Pode ser uma assíncrona que vai retornar um Category Model Output. E aqui o Category Model Output From Category. E perfeito. Aqui também no nosso Create Category. Também vamos ter que alterar essa questão.

**[07:45]** A resposta vai ser um Model Output. E aqui também um Model Output. E eu dou Use In. Bom, perfeito. Então, acredito que agora está certinho. Vamos rodar o teste novamente para ver se realmente está certinho. Perfeito. Tudo passou. Então, nosso refactoring foi sucesso. Isso que é o bom de estar trabalhando com um TDD e ter testes cobrindo tudo. Na hora que eu faço qualquer alteração, rodo os testes e está tudo ok. Está perfeito. Nessa aula aqui a gente unificou o nosso modelo de Output. O nosso modelo da categoria, um modelo padrão de Output. A gente colocou ele aqui para a gente conseguir reusar. Entre os Use Cases que vão retornar aquele estado, as propriedades da nossa categoria.

**[08:35]** Então, foi isso. Espero que vocês tenham gostado. E até a próxima aula. Abração.

---

← [Implementação Use Case GetCategory](../m04-use-cases-categoria/f336-m04-a13-implementacao-use-case-getcategory.md) · [Teste de exception GetCategory](../m04-use-cases-categoria/f336-m04-a15-teste-de-exception-getcategory.md) →
