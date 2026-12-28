---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Genre"
aula: 4
titulo: "Implementando o update"
duracao: "09:03"
status: transcrita
conteudo_id: 8221
video_id: "08083326-100f-4162-a404-4314c1718b02"
temas: []
---

# Implementando o update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Genre](f336-m07-dominio-genre.md)

← [Implementando o activate e o deactivate](../m07-dominio-genre/f336-m07-a03-implementando-o-activate-e-o-deactivate.md) · [Implementando a restriçãode nome vazio](../m07-dominio-genre/f336-m07-a05-implementando-a-restricaode-nome-vazio.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, na última aula eu falei que agora a gente ia partir para o update, e vamos, né? Mas, acabei vendo aqui, né? E aí eu havia falado da gente poder gerar ali já na Fixture uma categoria, perdão, categoria não, né? Uma gênera de exemplo, né? E olhando aqui, realmente, já seria legal criar, né? Porque aqui eu estou acabando de criar algumas aqui. Beleza, aqui eu estou testando a instanciação, então não é legal criar não, porque realmente quero testar, instanciar ela, né? Mas uma vez instanciada, né? Os demais testes aqui, eu não preciso testar, né? Tentar instanciar novamente. Eu vou copiar esse cara aqui. E vamos lá. Eu vou pegar aqui o nosso Genre Fixture.

**[00:48]** E vou criar um public Genre, né? Ele vai ser, na verdade, DomainEnt.Genre. E ele vai ser Get, né? Example, ExampleGenre. Beleza. E aqui a gente abre e fecha, e vamos fazer assim. E aqui eu dou um return nesse cara. Então vamos lá, return. DomainDomainEnt, né? Vamos aqui importar o DomainEnt. Using DomainEnt, que vai ser um alias para o Cycle.CodeClicks.Catalog.Domain.Ent.

**[01:39]** Ok. Beleza. Então ele já pegou aqui, né? Aqui, claro, não tem um fixture, né? Eu sou a fixture aqui nesse momento. E aqui o IsActive. Aí o IsActive, eu vou fazer igual a gente já fez ali, né? Eu vou passar preparando isso aqui também. DomainIsActive, que vai ser True por Default. Ok. Se eu não passo, é só True. GetExampleGenre. E aí a gente segue assim. Beleza? E ele já retorna esse cara. Então aqui, na verdade, a gente pode até simplificar um pouquinho também, né? Vai ser assim, GetVariableName. Tiro esse cara daqui. Coloco esse cara aqui. E aí eu não preciso nem desses carinhas aqui. Beleza. Aqui tá legal, então?

**[02:29]** Ok. Então aqui eu já tenho o GetExampleGenre. Aí eu não preciso dessas duas linhas aqui sempre, né? Eu posso vir aqui só VarGenre igual a Fixure.GetExampleGenre. Fixure.GetExampleGenre. E aí eu passo o IsActive. IsActive. Beleza. Aqui também a mesma coisa. E aí fica até mais fácil, né? Já gera ali automático. Aqui eu nem preciso do GenreName, né? Eu posso já passar Genre. Só pra garantir que ele não mudou nada de estado interno ali. Genre.Name. Aqui também Genre.Name. Genre.Name. Beleza. Ok, então. Bom, ali o certo que a gente já tinha feito, né?

**[03:14]** Só dei uma refatorada aí pra gente deixar ali na nossa Fixure os detalhes que a gente precisa do nosso Arrange. Deixar por ela. Nossa Search aqui tá belezinha. E vamos lá. Agora, então, a gente vai testar o Update, né? A gente já fez o Activate, o Deactivate. E agora vamos para o Update. Beleza. E no Update a gente vai receber somente um novo nome, né? Então, vai ser um Fact mesmo. Não preciso ir muito além. Deixa eu pegar aqui um Fact que a gente já teve aqui em cima. Vou pegar esse carinha aqui. Ok. Vamos colocar aqui. Explaining. Update. Vou colocar aqui Update. Update. Aqui também. Update. Beleza. Domain. Genre. Arrange.

**[04:01]** Ok. Gera um Genre ali. Aqui eu não preciso desses caras mais, né? Eu dei tudo fora. Data After. Esses carinhas aqui também podem sair. E aí, aqui eu já não posso falar que é True, né? Porque vai ter que ser, na verdade, o que veio no Genre. Genre. É. Na verdade, nem vai fazer sentido eu fazer isso. Porque eu acabo alterando ele, né? Então, acho até que eu fiz aqui uma loubeira que nem fez sentido, né? Isso aqui, nem vai fazer muito sentido eu ter feito isso. Porque o Genre, realmente, ele vai ser o que estava aqui. Então, na verdade, eu posso até apagar esse cara. E eu vou tentar somente o Deactivate mesmo. Olha o Deactivate e o Created Yet.

**[04:48]** Aqui também eu não preciso testar o nome, né? Porque, poxa, não faz sentido o nome ser igual ao nome dela própria, né? Eu vou testar somente se ativou, se desativou, né? E se o Created Yet continua, tudo ok aí? Beleza. Bom, vamos lá. Ok. Então, nesse cara aqui, no Update, né? O que eu preciso testar? O Executive não preciso testar, né? Porque, poxa... É, na verdade, eu poderia testar só para ver se ele não mudou, né? Se ele continua como estava antes, né? E o mesmo para o nome ali. Talvez eu possa testar se ele não mudou e se ele continua como estava antes, né? Para garantir. Então, eu posso até gerar aqui um novo Genre. Aqui, Genre. Vai ser barra fixa, né? Get Example Genre.

**[05:35]** Beleza. Aqui, o que eu vou fazer vai ser Genre.Update. Genre. Update. E nesse Update, eu vou gerar um novo nome. var newName vai ser igual a fixer.getValidName. Vou pegar o nome válido aqui. Então, eu vou dar um Update para o novo nome. E logo após eu dar o Update, eu quero que o Genre.Name deve ser igual ao novo nome. Ok. Should be newName. Beleza. E eu também quero garantir que o Exactive continuou do mesmo jeito que estava antes, né? Eu posso ver aqui, var oldIsActive igual a Genre.Exactive.

**[06:28]** E aí, eu verifico se ele não mudou nada no Exactive, né? Eu não queria que ele mudasse. Se ele continua com o Exactive como era antes. Então, beleza. Porque em tese, eu não mexi em nada de Exactive. Eu vou alterar apenas o nome. Então, eu tenho que manter apenas o nome. Esse cara aqui está quebrando, né? Realmente, era esperado. O Update aqui não vai nem rodar porque eu não tenho o Update ainda. Aqui também, eu poderia ter feito o teste com o nome também. Por exemplo, eu quero que o Exactive não mexa no nome. E aí, eu poderia fazer var oldName igual a... Opa, fixer não, né? Genre.Name. E aqui, eu faço um Genre.Name should be oldName.

**[07:17]** Daria para fazer isso também. Poderia ser legal. Só para eu garantir que ele atualizou somente o status, né? Ele não fez nenhum vacilo ali com o meu nome, né? De alterar o nome. Vamos lá. Ok. Daria para fazer assim também, né? Mas também não precisaria, né? Só fiz mais de exemplo mesmo. Poderia só testar. Bom, Deactivate tem que mudar somente o Exactive para falso. Então, também poderia testar assim. Pô, ele não está rodando por enquanto porque não existe o Update. Vamos lá fazer o nosso Update. Genre, né? E aqui, a gente vai fazer o nosso Update, então. Vamos lá. Public void Update.

**[08:03]** Só que esse Update vai receber um Name. String Name. E vai atualizar o nosso Name, né? Name igual Name. Ok, então. Vamos ver se ele vai passar. Vamos rodar tudo aqui que a gente alterou o status também. Vamos ver se está tudo belezinho. Perfeito. Tudo passou. Então, o Update, de fato, né? Ele fez o Update certinho. O Update que ele precisava fazer. E deu certo, né? O Update String Name alterou, de fato, o Nome. Beleza? Bom, por enquanto aí, nessa aula, vai ser isso aí. A gente vai focar no Update. Na próxima aula, a gente foca na questão das restrições. Beleza?

**[08:48]** Porque a gente tinha na restrição que o Nome não pode ser vazio. E nem nu, né? Consequentemente, não pode ser nu e nem vazio. Então, vai ser a restrição que a gente vai trabalhar aí na próxima aula. Beleza? Bom, obrigado, pessoal, por estar comigo mais uma aula. E até a próxima, hein? Abraço!

---

← [Implementando o activate e o deactivate](../m07-dominio-genre/f336-m07-a03-implementando-o-activate-e-o-deactivate.md) · [Implementando a restriçãode nome vazio](../m07-dominio-genre/f336-m07-a05-implementando-a-restricaode-nome-vazio.md) →
