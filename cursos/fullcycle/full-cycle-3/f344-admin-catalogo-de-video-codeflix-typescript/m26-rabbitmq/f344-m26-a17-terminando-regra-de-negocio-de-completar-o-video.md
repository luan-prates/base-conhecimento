---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 17
titulo: "Terminando regra de negócio de completar o video"
duracao: "15:41"
status: transcrita
conteudo_id: 12190
video_id: "605fc22e-c9fb-4eef-9b05-f3ad12d22a9e"
temas: []
---

# Terminando regra de negócio de completar o video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [ACK vs NACK vs UNACKED](../m26-rabbitmq/f344-m26-a16-ack-vs-nack-vs-unacked.md) · [Consertando erro no use case de processar o video](../m26-rabbitmq/f344-m26-a18-consertando-erro-no-use-case-de-processar-o-video.md) →

## Transcrição

**[00:00]** Salve das belezas. Continuamos acessando aqui o nosso CodeFlix, ou seja, do catálogo. Agora, vamos terminar o processamento ali do nosso consumidor para que ele acesse o caso de uso de Process, Audio, Vídeo, Mídias. Pegue ali o resultado e coloque ali o Completed. E vai mudar para Expublished, né? Aquela informação lá do vídeo. E a gente complete essa última regra de negócio que a gente tem para poder fazer aqui no curso. Então, bora aqui para o VSCode. Como esse Vídeos Consumers é um serviço, ele vai conseguir acessar o nosso caso de uso, que já está prontinho, caso de uso que não é complicado, mas, uma vez, também trabalhando com o DDD e com tudo mais, fica bem simples.

**[00:53]** Ele recebe ali o Event of Working, ele está registrado em Vídeos Providers. Então, vamos lá. Vou chegar aqui e vou colocar um construtor para a gente poder receber esse cara. A princípio, vamos colocar assim, ó. Pegou aqui, certo? Quando eu recarregar a minha aplicação, o valor chegou aqui, porque quando o Nest vai subir a aplicação, ele levanta os serviços, levanta o consumidor, então, chegou ali bonitinho. Então, vamos colocar o Process Audio, Vídeo e Mídia, que é do tipo... A gente registrou ele aqui dessa forma, né?

**[01:38]** Então, vamos só colocar o tipo dele aqui. O que eu errei aqui? Vou tirar essa chave. Pronto. Então, vamos colocar o console.log no disso. Tipo de bola. Aí ele vai recarregar. Vamos ver de onde que ele começou aqui, ó. Eu vou até recarregar mais uma vez, porque teve um erro na hora que eu salvei. Só pra ver se não deu nenhum problema. Então, beleza.

**[02:23]** Daqui pra baixo, ele identificou ali a mudança e mostrou todos os logs. Mas, cadê o console.log, né? Console.log não veio. Será que eu consigo continuar consumindo uma mensagem? Vamos até fazer aqui esse console.log do EasyCase aqui. Então, eu vou chegar lá no RAPTMQ. Passo qualquer coisa. Publico a mensagem. Vamos ver o que vai acontecer. A mensagem foi até consumida, mas olha só o que aconteceu. Undefined.

**[03:09]** Então, a nossa dependência não tem nenhum valor. Mas o que está acontecendo? Isso aqui é justamente por conta do scope-request. Lembra que eu falei que uma vez que alguém que depende de um serviço que é scope-request, ele acaba se tornando scope-request? Beleza. Então, esse caso de uso é scope-request também. Tem um problema. Mas a questão que o scope-request do Nest, o escopo da requisição, ele é gerado quando tem uma requisição. Ele considera quando eu tenho uma nova requisição chegando. E no caso do consumidor, pode ser que futuramente o Nest crie esse scope-request, ele valha também para outros contextos que não sejam HTTP, mas ele não existe aqui.

**[04:06]** Então, como ele não existe, a gente colocou essa dependência, ele não consegue passar ela para cá. Ele não consegue resolvê-la. Então, a gente não consegue pegar esse serviço dessa forma. Nós vamos conseguir usando o module-ref do Nest, que tem acesso ao módulo corrente que nós estamos, que é justamente o do vídeo. Então, importo aqui esse cara. Aí, como esse serviço agora do caso de uso, ele vai ser criado aqui em tempo de execução na hora que a gente receber a resposta, para poder até otimizar a execução, porque ele gera ali em tempo de execução, ele gasta um determinado tempinho.

**[04:57]** Eu não vou colocar a geração desse cara logo aqui no topo, porque eu vou deixar ele validar. Ah, validou, tudo bonitinho, beleza, tudo ok. Então, a gente vai lá e cria. Então, eu vou chegar aqui embaixo, eu vou chamar somente de use case, como eu estou dentro do próprio método. Aí nós vamos chamar o module-ref. Com o get a gente não vai conseguir também. Vamos até fazer aqui, console.log em use case. Beleza.

**[05:43]** Aí, se eu passar a mensagem, aqui como ele vai dar um erro, eu coloquei no lugar errado, porque ele vai quebrar, tem que colocar o use case aqui por enquanto em cima, para ver o resultado. Então, vamos lá. Eu vou publicar a nova mensagem e... Beleza. Vamos ver, eu tenho no aqui também, porque esse get, ele só consegue capturar serviços que são shared. Então, tem que ser resolve que consegue lidar com os scopes, request e o transient. Porém, nesse caso, resolve, ele vai tentar resolver, mas ele retorna uma promessa já com a instância do serviço.

**[06:35]** Então, vamos retirar esse script daqui. Beleza. Então, agora publicando de volta. Está aqui o nosso use case. Então, vamos pegar esse use case. Ele seria criado após eu ter certeza que está tudo válido. E aqui é simples demais. Eu faço um use case.execute o input que eu já tenho ali. Ele está validado, está tudo ok. Então, eu faço o await, não tenho que retornar nada para o consumidor. Maravilha. Aí, para poder brincar com isso aqui, nós simplesmente...

**[07:28]** Podemos gerar uma mensagem em um formato aceitável aqui. A gente tem um video ID, não tem? Eu tenho um video ID aqui. Eu vou até tentar fazer um patch ali só para poder pegar um ID válido. Então, a gente tem no momento... Pegar o banco de dados. O que eu get nosso não está considerando os objetos de valores. Então, nesse caso, eu tenho que considerar o banco de dados para poder avaliar essa mudança. Vou fazer aqui um teste em Windows.

**[08:15]** Consigo pegar uma SQL aqui. Deixa ele abrir o terminal, então. Faço menos o root, menos proot. Show tables, show databases. Use micro vídeos. E aí, nós temos as tabelas. Esse é justamente áudio, vídeo e mídia, né? Então, eu quero ver... Aqui o áudio... Vídeo, mídia. Nós temos aqui esses... Pilotes que estão pendentes, né?

**[09:02]** Todos estão ali do vídeo que a gente foi fazendo durante as aulas. Aí, vamos pegar... Exatamente... Aqui do vídeo ID. Só mudar para outra tela. Deixa eu fazer o patch de novo. O que eu fiz de errado aqui? Ah, é esse aqui.

**[09:54]** Então, eu vou pegar aqui... Onde o vídeo ID... É igual a... Esse aqui, que ele vai retornar apenas um registro. Então, ele está pendente. O encoded location é igual a NULL. A gente consegue ver por aqui se está tudo ok. Então, vamos fazer o seguinte. Nós vamos ter que gerar... Aqui uma mensagem JSON. Vai ter vídeo... Com um JSON... Filho. Então, tem que ter aqui o resource...

**[10:41]** ID. E... O que são os outros dados? Tem que ter o status. O status eu já posso colocar... Completed. E como que é? É o encoded folder. Deixa eu pegar aqui só para não errar. Encoded Video Folder. Vamos colocar aqui um valor... Sei lá, estou em vídeos... Se eu pegar o ID do vídeo... Eu acho que vai ser melhor. Vou colocar um próximo do que seria realmente.

**[11:29]** Seria ficar em vídeos... Mais o ID... E poderia colocar... MPEG-1. Seria exatamente aqui. Aqui não tem vírgula. Aqui tem vírgula, aqui tem vírgula. Eu pego esse ID aqui. Aí aqui vai ser o ID... Do vídeo. Vídeo. Deixa eu até pegar esse formato... E jogá-lo... Aqui para um... Markdown. Que a gente não perde esse cara, beleza.

**[12:17]** Então, maravilha. Vamos deixar tudo bonitinho aqui. E vou publicar a mensagem. Publiquei a mensagem. Vamos ver se aconteceu algum erro. O status precisa ser... Na verdade é... Completed. É bom validar os dados. Completed minúsculo. Isso faz total diferença. Publicuei a mensagem. No princípio não... Deu nenhum erro. Poderia até ter colocado um console log aqui. Mas se eu for colocar agora... Ele vai salvar de novo. E a gente não vai ter a surpresa.

**[13:03]** Então, vamos pegar aqui... O nosso... MPEG-DASH. E está aqui. Ele colocou o MPEG-DASH. Porém... Parece que ele duplicou a linha. Vamos fazer uma nova criação aqui. Se for esse detalhe... A gente acaba acertando no próprio... Easy Case.

**[13:51]** Então, voltando pra cá... Vamos gerar um novo vídeo. Na verdade eu não preciso gerar... Necessariamente os relacionamentos. É só um novo vídeo mesmo. Então, vamos criar aqui um novo vídeo. A gente vai ter... Esse ID daqui. Aí eu vou ter... O meu upload... Sendo feito. Show de bola. Então, a primeira coisa... Aqui numa SQL... Está ali o vídeo... Pending. Então, agora...

**[14:41]** Vamos ir pra cá... E... Vou passar os dois IDs aqui. E ele está gerando um trailer ali. Provavelmente eu cometi alguma gaffe... Ali no Easy Case. Depois eu vou verificar. Mas a gente está conseguindo consumir... Passando ali o valor bonitinho. Está completed. O trailer. Por algum motivo eu fiz alguma coisa. Ou talvez ali na modelagem de domínio. Está vendo que é bom... A gente testar as coisas. Mas, é isso aí pessoal. Conseguimos terminar esse arco aqui. Só falta fazer esse ajuste para o caso de uso...

**[15:27]** Ser executado aqui... De forma correta. E ele mudar lá o status para... Completed. No vídeo ou no trailer. Então, vamos seguindo a nossa saga. É isso aí. E até a próxima.

---

← [ACK vs NACK vs UNACKED](../m26-rabbitmq/f344-m26-a16-ack-vs-nack-vs-unacked.md) · [Consertando erro no use case de processar o video](../m26-rabbitmq/f344-m26-a18-consertando-erro-no-use-case-de-processar-o-video.md) →
