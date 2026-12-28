---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 3
titulo: "Criando caso de upload de upload das imagens parte 1"
duracao: "14:04"
status: transcrita
conteudo_id: 12142
video_id: "ffbbabc0-e157-4cd1-af6d-fe34063c8bbe"
temas: []
---

# Criando caso de upload de upload das imagens parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Sobre CQS e DAO nos use cases](../m22-video-casos-de-uso/f344-m22-a02-sobre-cqs-e-dao-nos-use-cases.md) · [Criando caso de upload de upload das imagens parte 2](../m22-video-casos-de-uso/f344-m22-a04-criando-caso-de-upload-de-upload-das-imagens.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuamos aqui com o nosso code free, que está surgindo do catálogo. Então, na última aula, nós discutimos aí sobre o CQS, e a gente vai trabalhar com esse modelo aqui para o vídeo, dado a complexidade desse agregado, para que os nossos casos de uso de command não tenham preocupação em como que ele vai retornar os dados, como que ele vai recuperar esses dados. Fica quem quer fazer alguma coisa, faz com o get lá e com o list. São operações básicas aí do vídeo. Então, nessa aula, nós vamos construir o caso de uso de upload das imagens. Eu vou separar imagens dos vídeos, que elas vão ter algumas diferenças. Mas, no final das contas, acaba sendo o upload. Então, bora aqui para o VS Code.

**[00:46]** Eu não preciso criar um caso de uso para o banner, para o thumbnail e para o thumbnail-ref. Eu posso criar um caso de uso que faz o upload das imagens e ele trabalha com os três tipos. O que o usuário quer fazer é o upload. Não precisa necessariamente saber que eu estou fazendo... Tem três casos de uso separados. Não tem um. Seria duplicação de código totalmente desnecessária. Então, eu vou acabar criando aqui a pastinha. O upload, imagens, mídias. Então, vamos criar aqui o caso de uso, que vai ser o upload. Eu, com a ideia de update, upload.

**[01:36]** Então, upload, image, mídias, ponto, use case, ponto, test. Está no plural. A gente pode trabalhar com os vários tipos de mídia. Vamos fazer aqui a mesma coisa que a gente está acostumado. Upload, image, mídias, use case, que vai implementar o use case. E a gente vai ter o input e o output. Beleza. A gente já sabe aqui que o output, nesse caso, eu não vou retornar os dados complexos do vídeo.

**[02:21]** Vai ser apenas o ID. Então, eu vou determinar aqui o meu upload, image, mídias, output. Output vai ser apenas o ID do vídeo. Então, a gente vai acrescentar ele aqui. E aí, na verdade, aqui eu coloquei class, que é type só, não precisa de class. Pronto. E vamos criar o input. O que a gente precisa para poder fazer o upload das imagens? Então, eu vou criar o upload, imagem, traço, mídias, ponto, output, ponto, test.

**[03:14]** Então, vai ser uma classe. Upload, image, mídias, input. Vamos pensar. Eu preciso do vídeo ID, porque eu preciso saber qual é a relação, com qual vídeo ele está relacionado. A gente vai ter que ter o arquivo, que, por enquanto, eu vou colocar em x, e como isso vai acabar sendo genérico para os três campos de imagem que eu tenho, nós podemos passar aqui um build, que vai ser uma string. E aqui seria... Poderia colocar, ou vai ser banner, ou vai ser thumbnail, ou vai ser thumbnail-half.

**[04:05]** Thumbnail-half. Seria isso. Então, vamos colocar algumas validações aqui nesses caras. Vou pegar aqui do upload, para poder fazer a validação... aqui do ID. Apesar que o vídeo ID vai ser validado, o que eu vou fazer é colocar aqui, ele vai ser validado como parâmetro. Depois a gente vai olhar como ele vai ser feito, mas eu poderia colocar... isso aqui, se eu quisesse. Precisa ser uma string.

**[04:55]** E precisa não estar vazio. Aqui, por exemplo, no update, a gente até não fez isso. Então, eu vou te retirar, para poder manter o mesmo padrão. Ele poderia ter, né? Vou deixar comentado, só como lembrança. Talvez o vídeo ID seria interessante colocar aqui em cima. Já no caso do field, ele não pode ser vazio. Eu poderia fazer uma validação de uma faixa de valores com o isIn. Então, ele tem que ser banner, thumbnail, thumbnail-half. O que ele está achando aqui, como que o isIn... Ele pegou desse colider, nem vi. Então, aqui, class validator.

**[05:43]** Pronto. E agora, a questão do file. O que a gente vai receber aqui? O que seria aceitável trabalhar dentro do caso de uso? O que a gente deve ter cuidado na hora de trabalhar com esse caso de uso? O que nós estamos... Inclusive, deixa eu pegar já o input e jogar para cá. A gente deve tomar o devido cuidado para poder trabalhar ou evitar trabalhar com tipos de bibliotecas. Porque o Node.js trabalha com arquivos. Eu precisaria apenas pegar o tipo file para poder lidar com o meu arquivo.

**[06:29]** Mas o Nest tem a sua forma de trabalhar, a Express e outros frameworks. E a gente acabaria passando determinados tipos e aí a gente ficaria com aquela dependência do tipo de personalidade de arquivo e o que a gente deve evitar. Então, vou acabar criando um tipo personalizado. Não preciso nem pegar diretamente o do Node.js lá que tem outras coisas que a gente não precisa. Eu quero pegar apenas o que é necessário. Apenas o que é necessário para nós. E aí vem a sua experiência e maturidade de colocar... De entender o que é necessário. De extrair as informações que são necessárias. Vamos colocar esse tipo de dado de arquivo como um neutro aqui na parte de Application In Common.

**[07:20]** Por que eu estou fazendo isso? Porque ele vai servir também para o upload do MP4. Então, vou chamar esse cara de FileMedia.input... Apesar que eu coloquei aqui traço. A gente poderia mudar, na verdade, esses carinhas para ponto. Então, aqui vai ser uma classe com FileMedia.input O que eu preciso saber? Eu preciso saber o nome original do arquivo. Claro, foi feito o upload sem o nome original dele. Quais são os dados?

**[08:08]** E esses dados vêm num tipo Buffer. Eu já falei um pouquinho dele aqui. É o tipo Buffer do próprio Node. Preciso saber qual é o MIME Type. A gente não valida isso tanto para a imagem quanto para o vídeo. E preciso saber qual é o tamanho. Então, olha só. Eu sei o nome. Tenho os dados, que eu posso mover ele para onde eu quiser. Sei se ele é uma imagem, se ele é um vídeo, qual é o tipo de vídeo, qual é o tipo de imagem. E sei o tamanho. Preciso de mais alguma coisa? Então, vou colocar aqui as validações. Isso aqui é um DTO que eu posso validar com o Class Validator. Então, ele precisa de ser uma String. E também não pode ser vazio, obviamente.

**[08:56]** Se eu estou fazendo o loopload do arquivo, eu tenho que passar isso aqui. No caso do Buffer, ele não pode ser vazio. E eu posso exigir que ele seja um Buffer. Então, eu posso usar um Instance passando o próprio Buffer. Se for algo diferente, ele já vai dar um erro. Para o caso do MIME Type, ele não pode ser vazio. E tem que ser uma String. O MIME Type acaba sendo uma String. E o Size acaba sendo também um IsNotEmpty. E o Size sempre é um inteiro. Então, ele tem que ser um IsInt. Maravilha. Então, já criamos. Eu tenho que colocar aqui do Class Validator. Cuidado, tem algumas coisas ali do SQLite que ele tem, SQLite TypeScript.

**[09:45]** Se você importar aqui depois, uma dica enorme na hora de fazer os testes e validações. Então, agora eu volto para cá. A gente vai chegar, então, no vídeo, o input do nosso upload e falar que ele é do tipo Media File Media Input. E aqui, como ele é uma outra classe, para que o Nest Validator valide ele, tem que colocar um ValidateNested porque senão ele não vai fazer a validação. Beleza. Então, agora vem o Constructor. Vamos colocar aqui Constructor. A gente tem que delimitar as propriedades.

**[10:33]** Então, vou ter um Type com o mesmo nome, mas com Constructor Props. Então, a gente vai receber aqui o ID, a String e o Media File Media Input. Então, aqui a gente faz aquela análise se não tiver props. Aí, a gente posiciona o Video ID, o Field e o File. Se a gente quiser até passar também um Constructor aqui, daria, né?

**[11:22]** Se eu colocar um Constructor, vou colocar aqui um Export Type. Aí tem todas as informações. Deixar o Compiler te fazer aqui o posicionamento. Então, eu recebo ali o tipo e coloco todas as informações aqui. Então, fica livre aí para poder fazer a implementação conforme a gente quiser. Eu poderia colocar aquela validação embaixo aqui também, aquele Validate que a gente está criando, mas eu vou colocar somente nesse Input aqui.

**[12:10]** Então, a gente vai ter o Class Validate Upload Image Media as Input e aí eu faço aqui o Static Validate passando o Input com Validate Sync. Return Validate Sync passando as informações. Maravilha! Então, eu recebo aqui o meu Input que já está especificado ali.

**[12:56]** Claramente, vou ter uma promessa sendo executada aqui. Então, vamos receber esse Input e fazer o nosso processamento devolvendo uma promessa com o Output em questão. Pronto, né? Agora ele vai falar que eu preciso retornar alguma coisa. Enfim, esse aqui é o nosso caso de uso. Eu vou deixar para poder fazer a lógica dele na próxima aula, mas eu queria que isso aqui ficasse bem claro. Então, olha como que não é complicado trabalhar com o Upload. Vá redesenhando, vai testando que você vai chegar no modelo que vai ser suficiente.

**[13:43]** Fora o Class Validate, que são as validações, eu não tenho preocupação nenhuma em como que esse Upload vai ser tratado lá no NERD, pode ser tratado de N formas. Nosso caso de uso tem que ser responsável por lidar com isso com o mínimo de interferência possível. Então, vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Sobre CQS e DAO nos use cases](../m22-video-casos-de-uso/f344-m22-a02-sobre-cqs-e-dao-nos-use-cases.md) · [Criando caso de upload de upload das imagens parte 2](../m22-video-casos-de-uso/f344-m22-a04-criando-caso-de-upload-de-upload-das-imagens.md) →
