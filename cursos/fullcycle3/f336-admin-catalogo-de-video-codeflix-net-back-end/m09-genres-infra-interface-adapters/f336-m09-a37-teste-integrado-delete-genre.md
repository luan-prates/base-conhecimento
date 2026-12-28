---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 37
titulo: "Teste integrado delete Genre"
duracao: "11:16"
status: transcrita
conteudo_id: 8608
video_id: "7cf88892-968c-4124-8e13-7c85f3ca9869"
temas: []
---

# Teste integrado delete Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado verificando o parâmetro CategoryIds opcional do input do UpdateGenre.mp4](../m09-genres-infra-interface-adapters/f336-m09-a36-teste-integrado-verificando-o-parametro.md) · [Teste Integrado DeleteGenre quando não existe o gênero](../m09-genres-infra-interface-adapters/f336-m09-a38-teste-integrado-deletegenre-quando-nao-existe-o.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na tala que a gente vai dar o start aí no nosso próximo use case, né? Os testes integrados do nosso use case Delete Genre. Beleza? Então vamos lá. Vou pegar aqui a solution, né? Aqui a gente tem o Delete Genre. Aqui nos testes a gente vai criar também, né? O nosso Delete Genre. A gente já tem o Create, já tem o Get, já tem o Update. E agora vamos criar o Delete, então. Aqui. Delete Genre. Belezinha. Aqui nesse Delete Genre eu vou adicionar, então, uma classe. Que vai ser o nosso teste, né? Delete Genre Teste. Só espera carregar. Delete Genre Teste. Belezinha. Ok. Ela pode ser public mesmo. Public. Vou apagar essa galera aqui que apareceu que eu não vou usar.

**[00:47]** Ok. E vou criar também, né? Add. Um novo carinha. Que vai ser Delete Genre Teste Fixture. Teste Fixture aí. Ok. Delete Genre Teste Fixture. Também vou colocar esse carinha como public. Remover todos esses carinhas aqui. Belezinha. E esse carinha aqui vai herdar do nosso Base. Na verdade, Genre Use Cases. Genre Use Cases Base Fixture. Vamos ver. Ok. Vai herdar desse carinha. Belezinha. E a gente vai também ter o nosso Delete Genre Teste Fixture Collection, né? Vai ser uma public class. Fixture. Collection.

**[01:33]** Opa! Collection. Beleza. Que vai herdar da nossa aqui. Collection Fixture. Collection. Fixture, né? Generic aqui vai ser desse cara. Não vai ter nada por enquanto. Ok. Ok. Excellent. Aqui é uma Collection Definition, né? Então vamos lá. Collection Definition. Collection Definition aqui. Name of. E a gente manda o nome do nosso teste aqui. Perdão. O nome da nossa Fixture, né? Belezinha. Vamos então lá para o nosso teste já fazer o setup dele também. Bom, aqui no nosso teste a gente avisa que vai usar a Collection que a gente acabou de criar. Collection, né? E aqui a gente passa... Opa!

**[02:18]** Na verdade aqui eu estou viajando já. Name of. É antes, né? Já ia colocar dentro o name of ali. Nada a ver. Bom, ok. Vamos trazer ele do nosso XUnit. Esse carinha. Belezinha. E agora sim. A gente tem aqui a classe DeleteGenerateTest. Ok. Tudo certo até aqui. Public class. DeleteGenerateTest. Certo. A gente vai ter a nossa Fixture, né? Que a gente acabou de colocar aqui. Então vai ser um private readonly. Private readonly. Nossa Fixture. Fixture. Underline. Fixture. Perfeito. Temos aí esses carinhas. Ok. A Fixture. Tudo pronto então. Nosso setup pelo menos está ok. Agora a gente parte então para escrever de fato o nosso teste aí. Ah, perdão, né? Na verdade o nosso setup está ok. Falta uma pequena coisinha.

**[03:04]** Que é o nosso construtor. A gente vai gerar aqui o construtor. Mandar a bala com ele aqui. Beleza. Ok. Isso. Beleza. Bom. Aqui então a gente vai criar um fact. Na verdade a gente vai criar o primeiro método, né? Vai ser um public. Por enquanto a gente usa void mesmo. Public void. E esse carinha vai testar o DeleteGenerate. Então vai ser um DeleteGenerate. Primeiro a gente vai testar um DeleteGenerate bem tranquilinho. Ok. Perfeito. Vamos já colocar então fact, né? Esse carinha aqui o displayName vai ser exatamente o nome. displayName vai ser o nameof do nosso DeleteGenerate. nameof do nosso DeleteGenerate. Belezinha.

**[03:51]** E aqui o que a gente faz, né? Vamos ver. DeleteGenerate. Beleza. Também tem o nosso trait. Também vou colocar um trait aqui. Legal. Esse carinha é o nosso integration barra application. Aqui na frente a gente pode colocar também o nome do useCase. Então nosso useCase é o DeleteGenerate. DeleteGenerate. E traço useCase. Belezinha até aqui. Aqui a gente coloca um public. Na verdade, vamos por enquanto deixar public void, né? Esse carinha aqui eu vou pegar uma base lá no nosso carinha que a gente no createGenerate. Na verdade, perdão, no getGenerate, né?

**[04:36]** Porque o Delete vai mais ou menos ser parecido com o get. Esse cara aqui. Ok. Até que eu ajeitei aqui tudo o que eu precisava. Então eu vou usar esse cara mesmo. Um generate example list pra ter alguns gêneros ali. Coloquei 10. Aí expect de gênero. O que eu quero excluir, na verdade, né? Vou colocar target gênero aqui nesse cara. Vou chamar ele de target gênero. Ok. Então aqui eu devia a range. Eu dou um create ali ele, né? Dou um add range async e aí ele tá dando erro porque esse carinha vai ter que virar assíncrono. Retornando a task. Beleza. O task que eu preciso trazer lá do System Tracking. Ok. Então esses carinhas até que estão todos ok. Beleza.

**[05:24]** Save Changes, né? Adicionei lá os gêneros ali no meu repositório. Perdão, né? Na minha persistência eu dei o Save Changes pra comitar isso ali de fato no meu banco de dados, né? Que nesse momento aqui é em memória, né? Aí eu dou o General Repository. New General Repository. Vamos trazer o General Repository. Ok. General Repository aqui. Com o banco de dados, né? Eu faço que é um novo banco aí pra ele. Belezinha. Use Case. Aí o Use Case a gente vai importar aqui em cima. Vamos lá. Use Case. Vai ser igual aqui da infra. Em vez de ir pra infra eu vou pro Application. Aí no Application eu vou para os Use Cases. Use Case Delete Genera. Vou para a Genera.

**[06:10]** Delete Genera. E belezinha. Então é esse Use Case aqui. Delete Genera. Nosso Use Case Delete Genera ele recebe o General Repository e o Unit of Work imagino eu. Ok. Esses dois mesmo. E o Unit of Work. Então aqui eu posso só passar um novo Unit of Work aqui. Na verdade aqui também eu poderia só passar o nosso repositório, né? Então o que eu farei vai ser isso aqui. Vou pegar esse cara aqui. Passar aqui. Ok. Ah, na verdade o nosso DB Context que a gente vai precisar compartilhar. Vou pegar isso aqui. Aqui na verdade eu não vou ter esse cara mas eu vou acabar precisando do DB Context aqui. DB Context. Na verdade esse aqui vai ser o Act. DB Context. DB Context vai ser igual ao nosso experimento.

**[07:02]** Então eu pego aqui o Act. DB Context. Passo aqui para o nosso repositório. Também passo para o nosso Unit of Work. E passo também esse cara. Act. DB Context. Beleza. Vamos importar o Unit of Work aí também. Importado. E o nosso Input, o nosso Input vai ser o Delete Genera Input. Esse cara realmente recebe só uma ID que vai ser o Target ID. Ok. Agora eu vou dar o Use Case. .Random. Handle. Handle aqui. E aqui o primeiro que eu passo é o Input. O segundo é o Cancellation Tokens. Cancellation Tokens. .Noi.

**[07:48]** Cancellation maiúsculo. Importa eles. System Threading. Ok. Só está reclamando aqui que eu preciso dar o Await. E aqui a gente vai esperar o nosso Output. Ok. Aqui eu vou esperar. Então Output. Vai vir o Output. E o que eu preciso verificar na verdade não vai vir Output não. Esse cara em específico ele não retorna nada. Vamos só confirmar. Esse cara em específico não tem retorno. Ele só executa. Se ele executou é que deu certo. Então vamos voltar aqui. Vamos remover esse Output. Executar o nosso Use Case. Uma vez que ele executou eu vou então criar um DBContext aqui. var l assert DBContext que vai ser igual ao nosso Fixed .CreatedContext passando True para ele manter o estado que já existia.

**[08:44]** Ok. Então aqui eu tenho meu Assert DBContext. E eu vou tentar recuperar o carinha que eu mandei excluir aqui. Esse Target é o meu General ID. Beleza. Então vamos lá. var GeneralFromDatabase vai ser igual a o nosso Assert Assert DBContext. Find mesmo. E aqui eu passo o que eu estou procurando. Na verdade aqui eu posso passar o nosso Generals. Aí eu dou um Find pelo meu Target ID. Posso dar um Find Async aqui.

**[09:30]** Eu daria um Await aqui. GeneralFromDB e aqui eu faço um General GeneralFromDB should be should be nulo. Tem que ser nulo. Não pode existir mais. Eu excluí. Beleza. Vamos lá. Ok. Print Assertions. E bom. Acredito eu que é isso aí. Porque, bom, se eu estou excluindo eu preciso bater aqui e verificar que ele é nulo agora. Que não vai vir nada com esse Target ID. E é. Esse aí é o teste mesmo. Acredito eu que a gente não precisa testar nada aqui. Pelo menos não nesse momento.

**[10:16]** E vamos ver se está rodando bonitinho. Esse carinha, Delete General. Vamos abrir. Delete General. Vamos ver se está deletando mesmo. O que eu fiz aqui? Gerei 10 Generals. Peguei o número 5, o ID do Array. Salvei primeiro. Depois criei o desequilíbrio Delete General. O ID é o ID do meu Target. Que é esse carinha. Que é o quinto elemento aí. Na verdade é o sexto. Pensando que começou no zero. E eu dou um Handle. Então aí é para excluir. Então eu venho aqui e verifico. Não existe mais. É para ser nulo. E é isso mesmo que está acontecendo. Então está excluindo. Belezinha. Ok? Bom demais. Na próxima aula então a gente parte para fazer o teste de quando não existe. Tem que dar o Accept. Verificar se o Accept não está ok. E depois na outra aula a gente parte também para dar uma verificada na questão do relacionamento. A gente cria um General Guard que a gente fez aqui. Porém a gente cria relacionamentos, desde com categorias.

**[11:06]** E aí a gente exclui. E é para excluir tanto o General quanto os relacionamentos. Beleza? Bom, espero que vocês tenham gostado. Muito obrigado por estar comigo em mais uma aula. E até a próxima. Abração. Valeu.

---

← [Teste integrado verificando o parâmetro CategoryIds opcional do input do UpdateGenre.mp4](../m09-genres-infra-interface-adapters/f336-m09-a36-teste-integrado-verificando-o-parametro.md) · [Teste Integrado DeleteGenre quando não existe o gênero](../m09-genres-infra-interface-adapters/f336-m09-a38-teste-integrado-deletegenre-quando-nao-existe-o.md) →
