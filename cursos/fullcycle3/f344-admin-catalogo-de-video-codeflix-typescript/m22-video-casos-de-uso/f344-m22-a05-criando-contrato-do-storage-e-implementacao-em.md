---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 5
titulo: "Criando contrato do storage e implementação em memória"
duracao: "12:13"
status: transcrita
conteudo_id: 12144
video_id: "ededd8e3-6633-415a-8883-ba316025ecd2"
temas: []
---

# Criando contrato do storage e implementação em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Criando caso de upload de upload das imagens parte 2](../m22-video-casos-de-uso/f344-m22-a04-criando-caso-de-upload-de-upload-das-imagens.md) · [Teste do caso de uso do upload das imagens](../m22-video-casos-de-uso/f344-m22-a06-teste-do-caso-de-uso-do-upload-das-imagens.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando a nossa saga aqui no nosso Code Free, que nós tivemos no catálogo. Na última aula, nós terminamos de implementar o caso de uso de upload das imagens do vídeo. E nós vimos ali várias coisas interessantes, como esse caso de uso foi formado para poder satisfazer todas as imagens que nós temos no vídeo. E nós tivemos a criação ali do serviço de storage. A gente sabe que vai ser feito o upload no Google Cloud Storage, que foi o storage que nós escolhemos. Mas, no momento, nós não sabemos como isso vai ser implementado e nem interessa, porque nós podemos testar esse caso de uso utilizando uma implementação de armazenamento em memória. Como a gente fez para o repositório, eu consigo também fazer esse armazenamento totalmente em memória.

**[00:47]** Eu não tenho buffer, eu consigo armazenar tudo isso em memória. Então, o nosso objetivo é fazer essa construção em memória, vai ser bem legal. Então, eu vou chegar aqui na parte shared, porque isso pode servir para outros fazerem armazenamento também. E eu posso criar aqui a parte de storage. E vamos criar aqui uma classe. Primeiro, na verdade, seria interessante, na verdade, que a gente criasse o contrato. E a ideia é colocar o contrato na camada de aplicação, porque a aplicação vai ser o único lugar que esse storage vai ser armazenado.

**[01:37]** O repositório, eu não sei se eu já falei isso aqui no curso, o repositório tem muito a ver com o agregado. Ele, às vezes, pode ter um certo... Ele pode ser usado dentro do agregado. Inclusive, o Walgvern utiliza. Você pode dar uma olhadinha no livro do Walgvern. Ele utiliza o repositório dentro do agregado para poder fazer a geração lá dos IDs. Vai ter um método next, alguma coisa dentro do repositório, eles chamam isso dentro do agregado. Então, de certa forma, isso tem pessoas que veem diferente, não tem problema nenhum. Isso é apenas uma visão. Eu prefiro colocar os contratos de repositório no domínio, mas esses outros serviços, eles vão ser usados. Faz parte somente da camada de aplicação.

**[02:23]** Então, vamos colocar aqui em Application. Então, eu vou criar aqui... Como que a gente está criando as interfaces? Está criando .interface, né? Então, storage.interface.ts Eu vou exportar um istorage. Então, nós vamos ter o método store, que é o método que a gente está usando aqui para poder fazer o armazenamento. E eu vou colocar um método get também. O get, a gente passa ali o ID, que é onde ele está armazenado, e eu consigo fazer a recuperação. Então, é isso. O que eu preciso receber aqui no store?

**[03:09]** O objeto que eu quero armazenar, eu preciso do data, que é os dados que é um buffer, do MIME type e do ID. É justamente isso aqui. Como eu falei na última aula, o MIME type, ele é bom para quando a gente vai armazenar nesses serviços aí de cloud, porque ele muda ali como ele vai ser manuseado lá, tem preview e outras coisas interessantes. Então, aqui nós temos as informações básicas. Então, quando eu estou armazenando, eu não preciso retornar nada. Claro que isso aqui vai acabar sendo uma promise.

**[03:54]** Então, eu já vou colocar isso aqui como um promise void. E aqui, quando eu estou capturando, nós vamos receber basicamente os mesmos dados que estão sendo passados ali. Eu recebo aqui o dado como um buffer, depois a gente consegue escrever ali no tipo do arquivo que é necessário, jogar para uma requisição HTTP, dar acesso ao arquivo se a gente precisar. Ou só dar o link do próprio cloud, né? Posso gerar ali um link protegido durante um tempo, aí já entraria em outras coisas que a gente não tem que discutir nessa aula. Mas são essas duas operações. Então, eu estou pegando... Tem acesso aos dados MIME type, qual é o nome dele.

**[04:41]** O nome é apenas para poder ficar fácil de lidar, né? Então, isso aqui já está bom. Agora, aqui no storage, vamos pegar... Eu vou chamar ele... A gente vai criar um InMemory. InMemoryStorage.ts Então, vai ser uma classe... InMemoryStorage Implements IStorage Ele vai ser exigido aqui que a gente trabalhe com os dois métodos. Como a gente fez lá no repositório, nós criamos uma variável ali para poder fazer o armazenamento em memória e aqui a gente vai fazer a mesma coisa.

**[05:34]** E o Coparty já sacou a minha ideia aqui. Eu quero armazenar como um map, porque o próprio ID da posição do elemento no mapa pode ser o ID que fica fácil de recuperar ele depois. Então, é uma forma da gente armazenar. Mas aqui, como dado, eu quero armazenar o data e o MIME type. O data que vai ser um buffer e o MIME type que vai ser uma string. Iniciei o meu mapa. Então, na hora de fazer aqui o armazenamento, é bem simples. Eu faço um ThisStorageSet passando o objeto.id e eu passo o restante das informações.

**[06:31]** Estou aproveitando que o Copilot fez aqui, mas deixa eu ver. A informação não é obrigatória, então vou colocar aqui a interrogação. Então, eu não preciso de uma... de nada obrigatório. E aqui vai ter que ter um async, para ele tirar um erro. Então, faz apenas o armazenamento dos dois dados sob o id e aí fica fácil para poder recuperar. Então, eu vou tentar pegar aqui o meu... o dado da minha variável storage com o id. Se ele não existir, ele retorna um erro. Se ele não existir, ele retorna undefined, né?

**[07:17]** Então, se o meu arquivo não existir, nós podemos fazer aqui um erro. Um erro até personalizado. Não vou colocar um erro genérico. Posso colocar... File... Na verdade, vou colocar assim, File.id com a id tal, not found. E aí eu faço o retorno. Então, eu preciso retornar aqui. O data é File.data, o mimeType é igual a File.mimeType e o name vai ser igual ao id. Na verdade, eu até poderia chamar isso aqui de id, né?

**[08:07]** O id, se bem que eu já tenho. Então, eu não precisava retornar. Então, eu não vou nem retornar isso aqui. No princípio, eu acho que não tem necessidade. Então, vamos mudar, fazer uma mudança aqui. O id eu já tenho. Então, o que ele está criando aqui? O mimeType eu posso não ter. Então, vamos colocar aqui que o mimeType não é obrigatório. Ele está cheando com mais alguma coisa ainda. Aqui ele não é obrigatório.

**[08:55]** Tem mais alguma coisa que está incomodando ele. Aqui seria obrigatório, mas vamos colocar que ele pode estar como undefined. Aí, aqui. E, de certa forma, ele sempre vai ter, mas ele pode estar com valor indefinido. Agora, aqui. Tem o mesmo tipo do de baixo e o name que está sobrando. Tem mais alguma coisa que ele não gostou ainda. E é porque o nosso método aqui tem que ter um async que ele tem que retornar a promessa. Pronto. Então, fechou aqui. Um objeto... Ou melhor, um storage em memória mais simples ainda que o nosso repositório em memória.

**[09:41]** Eu vou pegar um teste que eu já tenho aqui para a gente poder brincar com esse cara. Repositório em memória. Vou colocar aqui uma pastinha testes. Então, vamos colocar aqui um inMemory.storage storage.spec.ts Um teste bem simples. Vou fazer o store. Então, posso gerar um buffer de qualquer dado que eu queira. Posso pegar um texto. Posso pegar qualquer tipo de informação. Gerei esse dado. Aqui a gente não tem que ficar preocupado. Ah, mas isso vai dar certo com arquivo. O arquivo vai ser um buffer.

**[10:26]** Não interessa como os dados estão lá. Então, a gente só gera o buffer. Gera um id qualquer. Um mimetype. Pode ser um textplane aqui nesse caso. Eu faço o storage. Aí depois eu quero ver se eu consigo fazer ali a captura. Vejo se os dados recuperados é igual ao que eu estou esperando. Porque se eu faço aqui o get ele vai pegar ali com... Vou ter aqui o data e o mimetype. Na hora que eu faço um get aqui eu tenho que tomar cuidado. Porque aqui eu estou fazendo o get da variável privada. Cuidado. Aqui o get vai considerar o name. Eu estava considerando o name na minha implementação. Não precisa. Vamos rodar aqui os textos. Aí passou os dois métodos. Então, eu fiz aqui o armazenamento.

**[11:13]** Fiz a captura. Comparei o buffer e o mimetype. É isso. Tenho aqui a implementação em memória. Se eu tenho implementação em memória fica muito mais fácil para eu poder trabalhar porque agora eu posso testar o meu use case aqui. Passando a implementação em memória. E veja. Isso aqui seria muito importante de fazer um teste de unidade. Eu tenho algumas lógicas aqui. Eu preciso ir para o teste de integração logo de cara. O teste de unidade aqui já vai garantir um comportamento básico. E aí na integração a gente pode até usar o o Cloud Storage.

**[11:58]** Mas show de bola pessoal. Então, nós temos aqui a implementação em memória. Vamos seguindo aqui para poder satisfazer essas necessidades aí de upload. É isso aí. E até a próxima.

---

← [Criando caso de upload de upload das imagens parte 2](../m22-video-casos-de-uso/f344-m22-a04-criando-caso-de-upload-de-upload-das-imagens.md) · [Teste do caso de uso do upload das imagens](../m22-video-casos-de-uso/f344-m22-a06-teste-do-caso-de-uso-do-upload-das-imagens.md) →
