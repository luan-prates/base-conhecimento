---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 8
titulo: "Criando classe base de testes usecasetest"
duracao: "05:52"
status: transcrita
conteudo_id: 8707
video_id: "9f18260e-553d-42bf-9b47-2c00534430a4"
temas: []
---

# Criando classe base de testes usecasetest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Cobrindo com demais cenários de teste o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a07-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Testes unitários do caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a09-testes-unitarios-do-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje ela vai ser uma aula onde a gente vai corrigir um comportamento que passou despercebido aqui no nosso... enquanto a gente criava os casos de uso e também passou despercebido enquanto a gente criava os casos de uso de categoria, né? Que é o que? Que é o before-each aqui limpando os mocs, né? Limpando, resetando os mocs para garantir que um teste não interfira no outro, tá? Como a gente esqueceu dessa... nos casos de uso do gênero e eu lembro também que a gente esqueceu nas categorias, tá na hora da gente fazer algo com que a gente não esqueça nunca mais. Vamos lá, o que a gente vai fazer? Vamos criar uma nova classe aqui na raiz chamada UseCaseTest, tá? Beleza.

**[00:52]** Esse cara, ele vai ser um cara abstrato, tá? Esse cara ele já vai ter a ExtendsWithMockitoExtension, tá? Para que a gente não tenha que ter esse... essa mutação em todos os testes e a gente também vai ter agora o comportamento de limpar, né? Que é basicamente, ó, vamos fazer ele implementar o before-each callback e aí vai ter aqui before-each e a gente basicamente vai fazer o seguinte, ó, moquito.resetGetMocs Quem que é esse GetMocs? Esse GetMocs ele é um public...

**[01:42]** Não é public não, né? Pode ser só abstract GetMocs e aí ele vai retornar aqui object, uma lista de objetos e aí a gente vai aqui passar o toArray, legal. E o que que a gente vai fazer com esse cara, né? Por que que esse cara nos ajuda? Porque todas as nossas classes agora vai estender de UseCaseTest. Vamos ver aqui na prática, ó, vamos começar com os dois de gênero, vamos limpar, eu vou estender UseCaseTest e aí ele vai pedir para implementar o método aqui que é o GetMocs. Vou usar o IntelliJ aqui então pra... é... pra colocar aqui. Ah, não criou. Implement, legal. E a gente vai retornar uma lista off, CategoryGateway, GenreGateway, legal. E esse cara a gente pode deixar ele lá em cima, tá?

**[02:47]** Vou subir aqui. Ah, e vamos colocar aqui, foi de bola. Esse cara a gente também não precisa mais porque já tá na classe Py ali. Bacana, vamos fazer agora a mesma coisa pro Create, né? Então deixa eu colocar aqui esse cara, vamos colocar aqui Extend UseCaseTest e vamos remover esse cara aqui de cima e vamos otimizar os auto-imports e identar o código. Legal. Vamos rodar todos os testes agora aqui da camada de Application pra gente garantir que tá tudo funcionando como esperado, né? Como antes. Legal, os 30 passaram. Agora vamos aproveitar e já vamos fazer a mesma coisa pra categoria, né?

**[03:32]** Então já estamos com a mão na massa aqui ó, Extend UseCaseTest. A gente tira esse BeforeEach e coloca esse cara, só que agora ele só tem um único gateway aqui que vai ser esse CategoryGateway. Organizar os auto-imports, vamos limpar e identar o código, né? Lembre sempre de, salvou a classe, terminou de digitar, executa o comando de OrganizarAutoImport. Pega esse vício que esse é um vício muito bom. Aqui a gente vai fazer a mesma coisa, vamos colocar esse cara, Extend UseCaseTest, tira isso aqui. Organiza o auto-import, tá vendo? Ele até fala ó, RemovedSetImport, Added, 4. E agora executa o comando de identar o código, beleza.

**[04:21]** Então vamos pro próximo. Retrieve. Get primeiro. Vamos tirar esse cara, colocar Extend UseCaseTest e tirar esse cara, OrganizarAutoImport, identa o código. Legal. List. Tira esse cara existente. Extend UseCaseTest, tira aqui de cima, OrganizaAutoImport e identa o código. Legal. E agora vamos pro último que é o Update. Vamos lá pra cima. Substituir esse cara aqui. Extend UseCaseTest, limpa esse cara, OrganizaAutoImport e identa o código.

**[05:12]** Tô de bola. Bom, vamos executar agora todos os testes, né, uma vez que a gente alterou esse comportamento. Todos os testes passaram, não teve nenhuma alteração assim grande em tempo de resposta. E agora a gente garante que quando criarmos o próximo teste, a gente só Extend UseCaseTest e a gente não vai esquecer mais de limpar os mocs. E qualquer outro comportamento que tiver que ter, pra gente não esquecer, a gente pode colocar aqui agora nesse UseCaseTest, né, que faz todo sentido. Bom, espero que vocês tenham gostado dessa diquinha rápida aí. Vejo vocês na próxima aula.

---

← [Cobrindo com demais cenários de teste o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a07-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Testes unitários do caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a09-testes-unitarios-do-caso-de-uso-de-delete-de.md) →
