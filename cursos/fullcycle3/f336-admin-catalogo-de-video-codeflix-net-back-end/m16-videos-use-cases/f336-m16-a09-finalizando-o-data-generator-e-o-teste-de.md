---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 9
titulo: "Finalizando o data generator e o teste de validação do CreateVideo"
duracao: "09:32"
status: transcrita
conteudo_id: 9767
video_id: "470cdbc8-1ac1-4e39-801b-afd5a25debce"
temas: []
---

# Finalizando o data generator e o teste de validação do CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Iniciando um data generator para os testes de validação do use case](../m16-videos-use-cases/f336-m16-a08-iniciando-um-data-generator-para-os-testes-de.md) · [Refactoring to mapping do retorno no CreateVideo](../m16-videos-use-cases/f336-m16-a10-refactoring-to-mapping-do-retorno-no-createvideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Bom, nessa aula aqui a gente vai dar para o segmento, então, né? A gente tinha feito ali o nosso teste de MPGenerator, né? Com dois casos de problemas ali na validação e a gente vai dar para o segmento com os próximos dois casos que são validação muito grande, né? Então, eu vim aqui no nosso teste Unitary, Application, nosso Video, Create Video, né? A gente tem a testfixer aqui e eu tenho aqui, né, o nosso GetValidDescription e GetValidTitle, né? E aí eu vou criar um GetTooLongTitle e um GetTooLongDescription, né? GetInValidTooLongDescription, GetInValidTooLongTitle. Ok? A gente vai criar esses dois caras. Então, vamos criar aqui, junto com o title mesmo, criar um segundo cara que vai ser um Get, né?

**[00:50]** Get In, opa, já até tem aqui, né? InValid TooLongTitle. Ok? E aí aqui, eu posso fazer o que, né? Eu posso só criar esse cara muito grande, né? Vou pegar ele. Deixa eu só tirar essa linha aqui. Vou pegar ele e eu sei que o title tem um limite de 256. Então, eu vou colocar 300 aqui. Ok? E, bom, vamos lá também para Description, né? Ah, a gente até já tem, né, um GetTooLongDescription. Não tem um GetTooLongTitle? Talvez. Ah, a gente até já tem. Então, estou viajando, né? Deixa eu tirar esse cara daqui. A gente já colocou, né, lá no nosso teste da entidade.

**[01:36]** Então, vamos voltar aqui. E aqui vamos lá, na verdade, para o nosso teste. O DataGenerator, na verdade, né? A gente tem aqui dois casos, né? Vamos criar o terceiro, então. Vamos ver aqui. Case 2, né? Aí, esse cara aqui vai ser um Picture.GetValidDescription E o title, que na verdade vai ser TooLong. Vamos ver aqui. GetTooLongDescription Opa! TooLongTitle. GetTooLongTitle E depois a gente vai ter um GetTooLongDescription Vai ser o próximo. Vamos ver aqui.

**[02:22]** Ok. E aqui, então, vai ser o GetValidTitle ValidTitle Cadê o GetValidTitle? E aqui o GetTooLongDescription GetTooLongDescription Ok. Esse vai ser o Case 3. E agora a gente aumenta que a gente tem quatro casos aqui. Só vem aqui e coloca quatro casos. Belezinha? Posso retornar dessa maneira aqui, né? Ao invés do PutList. Só ver aqui se eu consigo dar um GetEnumerator. Eu consigo. Então, beleza. Aqui o que eu farei vai ser Que, como a gente já havia falado, né? Pra eu usar o Class Member Data Na verdade, o Class Data, né? Eu preciso guardar aqui do IEnumerableDeobj Objeto. Ok.

**[03:12]** IEnumerableDeobj E aí eu venho aqui, né? Implemento a interface desse cara Que a interface dele vai ser aqui embaixo. Ele vai ter o GetEnumerator, né? E esse GetEnumerator aqui. O que eu falei? Será esse aqui? GetEnumerator Ok. E aqui esse GetEnumerator aqui Que retorna Enumerator de Objetos Vai ser esse cara aqui. Eu pego todo esse carinha aqui. Vamos pra essa parte. Ok. Venho aqui e mando bala com esse cara. E aqui ao invés de retornar assim Eu retorno .GetEnumerator E beleza. Ele vai retornar esse cara aqui. Times. Esse times aqui É o que eu vou receber de parâmetro, né?

**[04:00]** Mas eu acho que aqui eu já não vou receber parâmetro. Mas vamos ver, né? Times Igual 4 Ok É mais de 4. Aqui eu não vou receber parâmetro. Então deixa eu arrancar esse cara. Aqui a gente coloca essa TotalValidCases aqui Na verdade vai ser igual TotalValidCases Vezes 2 Beleza. Pra rodar duas vezes, né? Toda essa lista aqui. E fazer, né? Dois casos de cada um dos problemas possíveis. Então eu pego esse cara Vamos voltar Lá no nosso VídeoTeste. Cadê o VídeoTeste?

**[04:46]** Abri ele aqui VídeoTeste Vamos voltar lá no teste de erro De validação. E aí esse cara aqui Na verdade como a gente tirou, né? Esse cara vai ser o ClassData ClassData E aqui a gente vai ter apenas TypeOf Do nosso cara E aí ele já sabe que aqui vai ser Um Enumerator. Ele tem que pegar o GetEnumerator Tranquilinho. Vamos lá então Vamos rodar aqui Novamente E agora ele vai rodar, na verdade, 4 Casos, né? De falha de validação. Ok? Já deu. NotSupportedException SpecifiedMethodIsNotSupported Vamos voltar aqui SpecifiedMethodIsNotSupported ClassData Ok Será que eu precisava ter passado Algo a mais aqui pra ele?

**[05:52]** TypeOf Enumerator Ok Inverde aqui Será que ele deu erro no GetEnumerator? ReturnEnumerator RatesThroughLists Então, na verdade não era pra ele ter dado Aí, né? Ele vai retornar esse cara Bom Na verdade Eu acho que aqui É um Enumerator Os objetos aqui São uma rede de objetos, né? Ele tá dando um erro E EnumerableObject Porque eu tô Retornando esse Input aqui, né?

**[06:54]** Na verdade Ele é, né? Ele é um Objet aqui Vamos só ver aqui então Que esse cara aqui vai retornar É um ListObjectEnumerator ListGetEnumerator Que ele vai retornar vai ser um ListObject E é uma rede de objetos Que eu tô reclamando aqui em cima Ah, tá. Eu preciso também, né? Retornar aqui E acredito que aqui embaixo também Na verdade aqui já está Bom, vamos ver agora então Se vai dar certinho Boa, né?

**[07:42]** Pelo menos agora ele deu outros erros Mas aí também é porque eu acho que eu vacilei, né? Eu nem alterei as mensagens, né? Vamos ver aqui Na verdade é A gente já pega esse cara aqui Vamos ver aqui E aí é o do title, né? GetToLongTitle Então esse cara aqui vai ser o do title E aqui embaixo vai ser a description Description ShouldBeLessOrEqual É 4000, se não me engano E vamos lá de novo Vamos falar desse cara, vamos ver E belezinha, passando os dois testes Deu certinho E aí a gente consegue ver aqui como usar também O nosso Como class Passando o class type Fica até um pouco menor pra escrever Fica belezinha E aqui a gente já está fazendo vários testes Testando se a gente vê aqui A gente testou duas vezes A gente testou Oito, né?

**[09:04]** Foi duas vezes cada caso de erro Então isso já dá um alívio aí pra gente Já sabemos que a exception Tá vindo certinho, ok? E bom, na próxima aula a gente parte aí Na verdade eu acho que na próxima aula a gente faz um refactoring Ali no nosso use case Que se a gente ver lá ele está um pouquinho grande A gente faz um refactoring só pra melhorar um pouquinho a visibilidade dele Depois parte Pros outros casos de teste ainda do CreateVideo Beleza? Bom, muito obrigado por estar comigo e até a próxima aula Valeu, abração

---

← [Iniciando um data generator para os testes de validação do use case](../m16-videos-use-cases/f336-m16-a08-iniciando-um-data-generator-para-os-testes-de.md) · [Refactoring to mapping do retorno no CreateVideo](../m16-videos-use-cases/f336-m16-a10-refactoring-to-mapping-do-retorno-no-createvideo.md) →
