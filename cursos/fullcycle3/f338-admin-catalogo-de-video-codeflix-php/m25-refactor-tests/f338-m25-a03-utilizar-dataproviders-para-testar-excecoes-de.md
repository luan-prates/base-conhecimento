---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 3
titulo: "Utilizar dataproviders para testar exceções de ids nos casos de uso"
duracao: "06:48"
status: transcrita
conteudo_id: 8718
video_id: "5870e395-e9d9-42f5-9f5d-4f3c28aa49e8"
temas: []
---

# Utilizar dataproviders para testar exceções de ids nos casos de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Testes unitários de exception de ids no caso de uso](../m25-refactor-tests/f338-m25-a02-testes-unitarios-de-exception-de-ids-no-caso-de.md) · [Corrigir assinatura do método storagefiles](../m25-refactor-tests/f338-m25-a04-corrigir-assinatura-do-metodo-storagefiles.md) →

## Transcrição

**[00:00]** E agora então a gente vai utilizar data providers, que é justamente pra gente não ter que ficar duplicando esses métodos aqui. Em outros testes a gente acabou fazendo isso, mas agora como a gente quer ter uma abordagem muito mais detalhista, então a gente vai sim trabalhar com data providers. Então, obviamente, eu não preciso duplicar isso daqui porque fica bem limitado. Se eu precisasse testar várias condições diferentes, ou seja, vários formatos, fica bem ruim. Então, o que eu posso fazer? Eu vou remover isso daqui, vou criar um método público, aí pode ser o nome que você quiser, pode não chamar de data provider, mas pode ser o nome que você quiser, data provider, ids, chamar de categoria ids, ou simplesmente ids. Vou falar que eu vou retornar um array, este método aqui, e aqui eu retorno um array.

**[00:49]** E agora entram os dados que eu quero retornar, ou seja, a dinâmica que a gente quer testar. Então, eu já criei o nosso método data provider, chamado data provider id, pode ser qualquer nome, não importa. O importante é que ele não tenha o prefixo teste, senão vai testar ele, não precisa testar, ele simplesmente vai prover dados. E aqui agora eu faço um comentário e passo aqui um arroba data provider, e eu falo qual método que é o provedor de conteúdo, ou seja, provedor de variáveis, de valores, para este aqui. Então eu falo que é o nosso método data provider ids. Então é bem importante isso. E agora eu posso receber os valores deste nosso data provider via parâmetro dinamicamente. Então, por exemplo, eu vou passar aqui um, eu quero receber um parâmetro chamado label, então eu passo um 1, por exemplo, até agora.

**[01:36]** Logo aqui eu tenho um label, posso falar que é um string label, beleza? Aí eu quero passar também os ids que eu quero testar. Então, no primeiro caso, eu vou testar aqui, vou passar no id 1, vou passar no array com os ids. Vou passar no array que a gente tem. Aqui eu não vou passar desta forma, vou passar os nossos values. Então eu vou chamar esta variável de array ids. Então, beleza. Vou receber o nosso label e o ids. Então, eu já tenho os meus valores. Vou receber o nosso label e os ids. Então eu já tenho estes valores. Então aqui o label é a mensagem que vai estourar aqui, olha. Deixa eu passar aqui paráscopas duplas. Aí o id, a gente tem que fazer um implode para fazer mais ou menos o que o nosso código lá faz, porque aí eu tenho que fazer um implode e colocar a vírgula.

**[02:29]** E é isso que a gente fez, olha, o nosso REST printf. Ok. Abri aqui o nosso mural. Aqui, olha. Preciso fazer mais ou menos isso. Vou só copiar aqui, olha, fazer um REST printf. Eu passo um REST printf. E agora eu passo os valores. Exatamente como está aqui. Então o primeiro valor vai ser o label. Então eu passo o nosso label. E o segundo, deixa eu quebrar isso aqui para ficar melhor essa visualização.

**[03:21]** O segundo valor que eu preciso passar aqui é os ids. Mas eu preciso um implode. Igual eu fiz aqui, olha. A mesma lógica. Se tiver apenas um, retorna apenas ele com um formato string. O implode ele converte para um array para string. E aqui então a gente pega os nossos ids. Então vai ficar assim. Categor. O id da categoria not found. Se tiver mais de uma categoria, categor. Categores, que vai ser o label que eu vou receber, que eu devo receber. Categoria, vírgula, um. Outra categoria e assim por diante. Eu vou colocar a vírgula, exatamente como a gente precisa. Mostra se a mensagem agora está ok, está dinâmica. E aqui eu passo o nosso id. Para o nosso mocked to. Beleza. Então a gente agora está simulando certinho. Vamos testar aqui agora só para ver.

**[04:07]** Eu vou dar um ctrl j aqui. Vou abrir o nosso bash. Pode vir aqui a nova terminal. E eu vou rodar aqui outra. Dessa forma. tender.bin.php.unit Vou mostrar algo importante. Teve uma falha aqui. Vamos ver por que. O que foi meu código? O que eu errei aqui? Contato provider. Ah tá. Como eu estou passando os valores aqui, porque tem que ser um array. Ou seja, para cada valor que eu vou passar, tem que ser um array. É um array ou uma matriz. Então tem um array, que é o que eu realmente tenho que retornar. E dentro dele eu retorno cada value. Então esse primeiro do lado aqui vale, por exemplo, a nossa variável label.

**[04:54]** E esse daqui vale os id's. Se eu precisasse passar um novo valor, passaria uma variável aqui. Passando um novo valor. Aí basta declarar essa variável com o tipo dela aqui. Beleza. Vou rodar aqui de novo. Tender.bin.php.unit. Rodo de novo. Nenhum erro. Maravilha. Mas o que eu queria mostrar. Deixa eu dar um ctrl l aqui para mostrar. É isso daqui. Veja que teve 424 seções. Agora que entra a grande mágica de providers. Então, por exemplo, posso fazer isso aqui. E passar várias combinações. Que a gente pode testar várias coisas de uma vez. Por exemplo, nesse caso eu vou passar apenas uma categoria. Agora eu vou passar. E placo no label. Ele tem que ser categories. E agora eu passo mais de uma categoria. Ou seja, mais de um id.

**[05:42]** Perfeito. E veja que a gente pode testar várias combinações. Aqui também eu posso passar categorias. E agora vai ter 4 ids, por exemplo. Passa um 2. Três. Quatro. E beleza. Então agora veja que eu estou passando mais dados. Ou seja, meu provider agora ficou dinâmico. Estou passando quantos dados eu quiser. Para simplesmente colocar mais provider. E o grande ponto agora. Se eu rodo aqui. Veja que tinha 424 seções. Se eu rodo de novo. Agora vai ter mais inserções. Agora veja que passou 46. Porque eu adicionei mais dois dados no nosso provider. Isso aqui agora torna o nosso teste muito mais fácil. E a gente tem um provedor que vai gerir conteúdo.

**[06:29]** Para esse cara daqui. Isso aqui faz muita diferença para a gente. Então perceba. Aquilo que a gente saia fazer vários testes. Para fazer praticamente a mesma coisa. Um provider. A gente resumiu isso agora. De uma forma extremamente dinâmica. E um possível, inclusive. Testar vários cenários. Isso que é muito bom para a gente. Então é isso aí. E bora para a nossa próxima aula.

---

← [Testes unitários de exception de ids no caso de uso](../m25-refactor-tests/f338-m25-a02-testes-unitarios-de-exception-de-ids-no-caso-de.md) · [Corrigir assinatura do método storagefiles](../m25-refactor-tests/f338-m25-a04-corrigir-assinatura-do-metodo-storagefiles.md) →
