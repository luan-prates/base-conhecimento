---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 2
titulo: "Registrando serviço do storage"
duracao: "15:18"
status: transcrita
conteudo_id: 12160
video_id: "e7739cd3-d5d8-461c-b508-87445816200f"
temas: []
---

# Registrando serviço do storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Criando módulo Nest do Video](../m24-video-api/f344-m24-a01-criando-modulo-nest-do-video.md) · [Registro provisório do DomainEventMediator](../m24-video-api/f344-m24-a03-registro-provisorio-do-domaineventmediator.md) →

## Transcrição

**[00:00]** Salve dez, beleza? Continuando a nossa saga aqui no nosso CodeFlix, ativando o catálogo, vamos pegar agora os vários artefatos que o nosso módulo de vídeo precisa ali para poder rodar. A gente já fez a criação do módulo e aquelas coisas padrões que eu mostrei na última aula. Então, a gente tem que registrar ali o serviço de storage que conecta lá com o Google Cloud, o App Service e outras configurações. Então, eu vou mostrando isso pouco a pouco para ficar bem claro o que é necessário. Nessa aula, nós vamos fazer o registro ali no Nest do serviço do storage. Na verdade, é o que a gente já viu muito aqui no curso, mas eu quero fazer isso junto porque esse módulo de vídeo tem a sua devida complexidade.

**[00:50]** Eu poderia... A ideia do Nest é sempre quando a gente quiser criar um módulo para poder concentrar coisas correlacionadas ali. Mas, por causa do storage, eu não vejo motivo no momento para que a gente possa criar um módulo para ele. Eu poderia criar. Eu gosto de jogar coisas que são padrões que não tem muito motivo para poder criar um módulo no módulo shared. Ele serve justamente para isso. Então, nós temos aqui esse carinha. Vamos colocar aqui providers e lá no provedor de serviços do vídeos, quando é necessário usar o storage, nós estamos utilizando ele nos dois casos de uso de upload.

**[01:44]** Na verdade, até vi aqui que o caso de upload da imagem eu até esqueci de registrar, depois eu tenho que acrescentar ele aqui. Então, a gente está usando o serviço como storage. Então, a gente vai colocar aqui um objeto para poder registrar via provide o nome que é necessário e uma factory para poder criar esse serviço. Então, a factory que vai ser uma arrow function e vamos ter aqui o inject. Obviamente, o nosso serviço de storage depende ali das variáveis de ambiente. Então, nós vamos ter que acessar o config service para poder capturar essas duas variáveis de ambiente.

**[02:36]** Então, config service aqui. Beleza. No final das contas, nós queremos criar aqui um Google Cloud Storage passando o storage e o bucket que vai ser armazenado as imagens. Então, primeira coisa, eu preciso pegar as credenciais para poder montar lá aquela parte do SDK do Google Cloud Storage. Então, a gente vai pegar a variável aqui do config service e eu quero só relembrar como eu defini ela aqui. Ela está definida também no... Eu coloquei no env, está vazia, mas eu coloquei. Então, a gente está pegando as credenciais exatamente dessa forma, copiando só para poder evitar problema. E o bucket, que vai ser também...

**[03:26]** Vai vir de uma variável, mas aqui está errado o nome que a gente está colocando assim. Então, agora eu preciso montar aqui o storage. Vai ser igual a new storage, que eu estou importando lá da lib. Aí eu poderia colocar aquele SDK como a gente está usando, Google Cloud Storage SDK. E aqui eu tenho que passar as credenciais. Então, passa ali credentials. Beleza. Então, isso aqui é o nosso serviço. Bem simples. Agora, um detalhe é que esse storage, do jeito que ele está aqui, ele não é acessível no momento lá no vídeo.

**[04:18]** É porque os dois módulos, para que eles possam conversar, uma opção seria colocar o shared module aqui. Mas nesse caso, não tem motivo para eu poder importar ele em cada lugar para se tornar global. Aí a escolha, isso aqui pode mudar com o tempo, porque eu posso querer estripar esse serviço aqui, criar um módulo de Google Cloud, Google Cloud Storage Module, por exemplo, ou poderia até criar um Google Cloud Module, porque depois se eu quisesse agregar outras coisas do Google Cloud, e aí eu registro esse serviço lá, ele não ficaria global, eu importaria ele, por exemplo, o Google Cloud Module aqui, ficaria apenas local também no vídeo.

**[05:16]** Seria uma opção também. E é uma opção bem interessante. Espero que vocês tenham ciência dessas alternativas, dessa forma que a gente está criando o global mesmo. A gente já usou isso aqui, não já? Deixa eu só... Eu já expliquei já o que eu usei lá no banco de dados, não é? Então, se tornar global, todo mundo vai ter acesso. Aí eu preciso chegar no config service, ou melhor, no config module, e acrescentar a configuração para essas duas variáveis. Então, vamos colocar aqui... Vou colocar debaixo. Primeiro, vamos colocar um...

**[06:05]** config... google-schema-type. Aí a gente vai ter as duas variáveis. Agora, o detalhe aqui, e o credentials, ele não é um string. A gente vai lidar com ele como objeto, porque o config service já vai ter que capturar aquele JSON em texto, cadê? JSON em texto, e converter ele para um objeto aqui. Por isso que é bom ter esse config service, porque ele já cuida dessas coisas, a nossa aplicação não interessa, ela não quer saber de onde está vindo isso, ela só quer usar as informações.

**[06:52]** Então, a gente vai configurar aqui o nosso schema. Aí exatamente o que o Google... ou melhor, o que o Copilot colocou aqui, ele vai ser um strict schema map, passando aqui o type, a gente já viu isso aqui. Aí aqui, o que vai acontecer? Esse camaradinha, quando a gente está puxando ele lá, do env, na verdade ele não vai vir como objeto, a gente vai transformar no momento que ele é lido. Então, aqui a restrição, ele tem que ser uma string, ele é requerido, mas tem que ser uma string. A gente vai fazer a conversão depois.

**[07:39]** O bucket name é uma string também, então a gente vai passar aqui o config Google schema. Mas a questão é, como que nós vamos fazer a conversão? Porque essa conversão não vai acontecer automaticamente. A gente vai utilizar aqui algo que eu vou colocar aqui em cima. Isso aqui é um padrão que se utiliza quando é necessário utilizar o JOI. Nós vamos estender como o JOI funciona. E eu vou ver quando o tipo de dado ele é um objeto.

**[08:33]** A ideia é essa. Quando a gente fazer essa identificação, na verdade aqui eu estou delimitando, eu estou delimitando um type object. Para ficar bem claro, eu estou estendendo porque a gente não tem aqui os tipos. Tem o boolean, tem o number. A gente está estendendo o tipo padrão object. E aí esse método aqui vai fazer um teste para que nós possamos ver se eu tenho que converter ele ou não. Então eu pego o valor, estou vendo ali se o começo do valor já tem uma chave. Se ele não tiver uma chave, eu vou retornar para ele poder usar o valor original.

**[09:21]** Caso contrário, nós vamos retornar aqui um objeto com o valor que é o formato que ele precisa, fazendo já um JSON Parse, convertendo ele para objeto. Caso contrário, eu não consiga fazer isso aqui, ele vai acabar mostrando ali um erro. Vou até jogar aqui um erro. Então a ideia é justamente fazer essa extensão. Aqui, ao invés de a gente usar Cadê o Google Cloud? Cadê o Google Cloud aqui? Ao invés de a gente usar JString, nós vamos usar o JSON.object.

**[10:13]** É como se a gente tivesse um tipo personalizado aqui. Agora ele vai ficar me apontando aqui um errinho em relação ao tipo que eu tenho. Ele está falando que esse carinha não está sendo utilizado, eu não preciso dele, vou desabilitar para essa linha. E aqui ele está apontando um errinho, que ele está falando que o tipo é incompatível, que eu estou retornando corretamente aqui. Aqui nesse caso, pessoal, eu vou fazer o seguinte, vou colocar um expectError.

**[11:02]** A gente pode fazer algum ajuste de tipo, mas the type is correct. Pronto. Ficou de bola. Agora, vamos fazer um teste aqui. O que eu vou acabar fazendo? Vou comentar por enquanto o VideosMod, porque não vai dar para carregar ele, mas o SharedModule está aqui. Então, vamos rodar o StartDev para ver o resultado dele. Então, ele está falando lá que o Google Cloud Credentials não pode ser vazio, então, vamos pegar aqui o Envy e colocar alguma coisa nele, colocar aqui alguma coisa também.

**[11:55]** Então, ao rodar, ele vai ter que dar um erro. Está vendo que o Credentials precisa ser do tipo Object. Então, vamos pegar aqui Na verdade, eu vou pegar as duas variáveis já de uma vez e aí, vamos rodar aqui a nossa aplicação. É bom a gente não sair dessa aula sem isso pronto. Então, está aí. A gente pode até chegar aqui no main, só para desencargo de consciência, depois que a aplicação está construída, eu posso fazer um get do ConfigService fazendo um get da nossa variável aqui.

**[12:45]** Console.log Então, na hora que ele iniciar a aplicação, ele já vai mostrar o resultado que se tem ali. Está aí. Então, tirando aqui o ConfigService em questão, é assim que a gente faz para poder fazer uma extensão. Voltando só para poder fechar essa parte aqui do Joy, que é uma coisa nova que foi acrescentada, a gente está estendendo ele e fazendo a extensão do Object. Porque o Object já é nativo do Joy. Mas o problema é que justamente quando eu leio do Env a gente nunca vai conseguir ler um objeto.

**[13:36]** A não ser que a gente tenha uma Lib que vai ler variáveis de ambiente, a gente identifica e converte, mas não vai ser o caso do .env que é a Lib que a gente está usando para poder ler essas variáveis, que é o que o Nest está usando por trás. Então, o que a gente estava justamente aqui fazendo é que já foi explicado, se eu identificar que ele não tem, é porque às vezes eu posso querer usar isso aqui para poder validar outras coisas. O Joy é uma ótima biblioteca para poder validar. Sempre quando eu identifico que ele tem a chave, ele vai passar o .if e ele tem que converter, passar o novo value. Eu tenho aqui o Schema também para poder acessar algumas informações do Schema e também fazer a lógica que eu preciso.

**[14:26]** Então, o objetivo desse método de fazer a coerção é justamente imaginar ele como se fosse o cara que vai converter, o cara que é responsável por pegar um valor e fazer algum pré-processamento nele, que é o que a gente está fazendo aqui. Então, isso aqui é muito importante. A gente está colocando toda essa questão dentro do ConfigMod. A nossa aplicação restante dela não tem nem ciência. O SharedMod só quer usar bonitão o Google Cloud Credentials e pelo tipo que a gente colocou, se eu tipar ali, eu já mostrei isso lá para trás no curso, eu já sei que estou pegando o objeto, não tem como me preocupar em mais nenhum lugar na minha aplicação.

**[15:15]** Show de bola pessoal! Então, vamos seguir na nossa saga. É isso aí e até a próxima!

---

← [Criando módulo Nest do Video](../m24-video-api/f344-m24-a01-criando-modulo-nest-do-video.md) · [Registro provisório do DomainEventMediator](../m24-video-api/f344-m24-a03-registro-provisorio-do-domaineventmediator.md) →
