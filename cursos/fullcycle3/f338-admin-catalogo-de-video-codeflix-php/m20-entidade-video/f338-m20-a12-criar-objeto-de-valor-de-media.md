---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 12
titulo: "Criar objeto de valor de média"
duracao: "08:49"
status: transcrita
conteudo_id: 8212
video_id: "4be0f787-8efa-41d3-8a04-a8944a8878f4"
temas: []
---

# Criar objeto de valor de média

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Usando objeto de valor de imagem para thumbhalf](../m20-entidade-video/f338-m20-a11-usando-objeto-de-valor-de-imagem-para-thumbhalf.md) · [Usar o objeto de valor média na entidade de vídeo](../m20-entidade-video/f338-m20-a13-usar-o-objeto-de-valor-media-na-entidade-de-video.md) →

## Transcrição

**[00:00]** E agora então a gente vai criar o nosso outro objeto de valor, que é justamente o objeto de valor de mídia. E ele segue os mesmos princípios de imagem. Então, por exemplo, quando eu troco o vídeo, eu não troquei o vídeo, eu troquei o objeto de valor inteiro. Aqui é o mesmo conceito de endereço. Por exemplo, no apartamento A eu mudei para o apartamento B, eu não simplesmente mudo o apartamento, não mudo o endereço, ou seja, eu mudei totalmente o endereço. Não importa se está no A ou no B, esse ponto vai para cá também. Tanto é que o nosso vídeo aqui, a gente tem uma alteração bem importante nele, por isso que a gente vai trabalhar justamente com um objeto de valor. Porque o vídeo, a gente vai fazer o upload dele bonitinho, a gente vai mandar para um outro microserviço, que o microserviço vai fazer o encode desse cara, ou seja, vai dividir ele em vários pedacinhos, e ele vai devolver para a gente um novo PEF, ou seja, o PEF desse novo vídeo encodado.

**[00:52]** Logo, é um novo vídeo, é isso que interessa para a gente. Então, é um novo objeto de valor, que está ligado diretamente com a nossa entidade de vídeo. Então, vamos criar aqui o nosso novo objeto de valor, mas antes disso, já vamos criar primeiramente o nosso teste, vou copiar daqui, para a gente ter algo para trabalhar. Vou copiar o teste inteiro, depois eu tiro aqui, a gente vai testar o nosso PLObject de mídia, que é a mídia do vídeo. Lembrando que a gente vai ter duas mídias, vai ter a do trailer, a do vídeo e a própria mídia em si. Então, aqui eu não vou passar nada disso, essas verificações que é algo mais particular, para a gente testar. Beleza, vamos criar uma entidade normal, então o que eu vou fazer aqui, a primeira coisa, eu vou falar que lá a gente vai ter um atributo chamado, por exemplo, TrailerFile, e ele vai ser do tipo mídia, então eu vou passar o newMidia, vai dar erro porque esse mídia não existe.

**[02:00]** E nesse mídia aqui, ele vai ser um pouco mais delicado, eu botei aqui em cima, porque agora a gente já tem mais atributos, então já vou definir, inclusive, o comportamento desse mídia. Então, vou atacar, na verdade, com o por 1. Vamos aqui, vou trabalhar primeiramente o nosso objeto de valor, que é o mídia, precisamente o nosso TrailerFile, esse é o newMidia, onde não tem esse cara ainda, e aqui eu vou definir o que ele tem que ter. O que uma mídia vai ter? Vai ter o path onde vai ficar armazenado a mídia, exatamente como a gente fez lá na primeira imagem. Então, eu posso criar aqui, vai ter um path, eu vou chamar até de FilePath, vai ser do tipo frame, onde eu vou passar aqui onde ficou armazenado o vídeo, path-video.mp4, a gente vai sair apenas desse formato.

**[02:54]** Inclusive, tem umas questões de valoração que a gente vai ver depois, que vai ficar bem legal também. O que mais que um vídeo tem? Ele vai ter um status, porque, por exemplo, eu acabei de subir um vídeo, e esse processo de upload e tudo, ele pode demorar um pouquinho. Então, eu preciso trabalhar com esse status, porque eu estou subindo um vídeo, por exemplo, um vídeo de 500 gigas. Um filme pode ter isso ou mais. Então, logo, eu preciso trabalhar com esse status, isso é bem importante. Eu vou falar que lá tem que ter um newMidiaStatus. E esse newMidiaStatus aqui, como eu vou ter valores bem definidos, eu quero trabalhar com uma modelagem bem rica, logo eu vou falar que ele não é NULL. A gente não tem esse NULL ainda, então não vai dar erro. Eu já vou criar aqui a nova definição. Vamos ter que ter um enum. Posso só falar MidiaStatus enum, para saber que é um enum.

**[03:40]** Mas não preciso, e aqui fica um pouco mais difícil, porque a gente não tem um autocomplete, porque esse cara não existe. Então, quais são os status que a gente vai ter? Vamos ter aqui o pendente, o completo e o processando. Então aqui, eu vou passar um pendente. Vou definir já um tipo de status que eu tenho, sei lá. Inclusive, você pode fazer um teste para esse cara aqui, para ver se tem todos os tipos. Vai ter que ter o critério também. E, por último, o que a gente precisa nessa modelagem desse cara aqui, é ter também o vídeo já encodado. Vou chamar aqui o tipo encoded, que vai ser também do tipo escrente. Porque aqui no final, eu fiz o upload do vídeo, beleza.

**[04:25]** Fiz o upload do vídeo. Falar que o status dele está pendente e tudo mais. E eu mando esse vídeo lá para o microserviço de encoder, que é feito em boolem. Quando ele terminar de processar isso, ele me devolve esse cara daqui. Logo, eu vou ter esse valor, já que não é esse formato mais. Aqui é outro formato. Ele vai me devolver um novo path, ou o mesmo path, não importa. O path pra mim é importante que ele me devolve algo novo. Logo, aqui eu tenho um path, ou seja, um path onde eu armazenou, pode ser o mesmo aqui, encoded. Então, teste. Ok. Eu já defini como o nosso objeto de valor tem que ter. Esse aqui é o que ele realmente precisa ter.

**[05:10]** E outras coisas que ele pode ter também, é pra questão da modelagem em si. Quando a gente pensa em banco de dados, eu posso armazenar também o ID do vídeo. Mas não é algo que eu precise, pelo menos não neste momento. Porque quando eu peço o ID do vídeo, já é algo relacionado com a nossa camada de infra, que a gente vai precisar depois. Mas por hora, o que a gente precisa pro nosso objeto de valor, mídia, é isso. São esses três caras aqui. O path onde ele foi armazenado, o status e o encoder extension. Ou seja, a extensão quando ele foi encodado. Lembrando que esse cara aqui é opcional. Porque quando eu acabei de fazer o upload do vídeo aqui, eu não tenho esse cara ainda. Então eu fiz o upload, mandei pro meu microencoder, o microencoder depois me devolve esse cara. Com o que a gente utiliza o ReptMQ pra fazer essa comunicação.

**[05:55]** Tendo um microserviço e outro. Então vou bem aqui agora. Vou criar o nosso mídia. Antes de definir o name space dele. Mídia. E vamos definir o nosso mídia. Dentro de... O objeto de valor. Mídia. Aqui já para de dar erro. Foi que agora o nosso mídia existe, agora a gente definiu o nosso tribo. Então vai ter o nosso file path.

**[06:41]** File path, que é obrigatório informar. E mais. Mídia status, que vai ser do tipo enum. Mídia status. Que vai ser do tipo... Mídia status, que é o enum. Aí esse mídia status não existe, vamos criar ele também. Então a gente vem aqui, a gente já tem o nosso cluster. Onde a gente coloca o nosso enum. O nosso mídia status. Definiu o name space. Será que eu pedi um outro aqui? O nosso mídia status. E esse mídia status aqui eu vou trabalhar com o tipo inteiro. E os tipos aqui você pode simplesmente colar. Processando. Completo.

**[07:27]** E o pending. A gente vai processando o wi-fi quando estiver completo. E quando estiver pendente, pode ser pendente para a gente enviar do nosso encoder, ou seja, do nosso microserviço que a gente tem aqui. Para o microserviço de encoder. Aqui está tudo certo. Mídia status, importa aqui. Perfeito. Já não veio mais. Agora importa aqui o nosso mídia status. É que ficou errado. Ficou errado. E agora o nosso encoded path. E vai ser opcional.

**[08:13]** Opcional. Que é justamente o nosso encoded path. Não precisa nem deixar opcional. Pode testar simplesmente com o string vazio. Para não ter o valor de NULL. O que já atende muito bem. O nosso objeto de valor de mídia está pronto. E eu vou simplesmente dar o teste aqui. Só para ver se não vai quebrar nada. Pelo menos não tem. Beleza. Já não deu falha. É exatamente o que a gente precisa. A gente precisa fazer a definição do nosso objeto de valor. Dentro da nossa entidade de vídeo. É isso aí. E bora para a nossa próxima aula.

---

← [Usando objeto de valor de imagem para thumbhalf](../m20-entidade-video/f338-m20-a11-usando-objeto-de-valor-de-imagem-para-thumbhalf.md) · [Usar o objeto de valor média na entidade de vídeo](../m20-entidade-video/f338-m20-a13-usar-o-objeto-de-valor-media-na-entidade-de-video.md) →
