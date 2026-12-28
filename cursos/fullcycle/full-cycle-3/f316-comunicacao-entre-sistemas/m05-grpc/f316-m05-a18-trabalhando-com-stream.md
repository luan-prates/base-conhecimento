---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 18
titulo: "Trabalhando com stream"
duracao: "09:06"
status: transcrita
conteudo_id: 9952
video_id: "0a37c3cf-a4b7-4972-a034-6aa548f79bbd"
temas: []
---

# Trabalhando com stream

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Buscando uma categoria](../m05-grpc/f316-m05-a17-buscando-uma-categoria.md) · [Trabalhando com streams bidirecionais](../m05-grpc/f316-m05-a19-trabalhando-com-streams-bidirecionais.md) →

## Transcrição

**[00:00]** Bom, pessoal, eu não sei se você está lembrado, mas a gente falou que o gRPC é uma ferramenta muito importante, principalmente quando nós estamos querendo mandar dados e receber essas informações, mas às vezes a gente quer abrir um canal de comunicação, ficar enviando vários dados para depois receber tudo de uma vez, ou vice-versa, legal? Então o que eu quero fazer agora aqui para a gente? Eu quero dar uma outra possibilidade para que nós possamos, por exemplo, criar uma nova categoria, mas eu quero trabalhar com stream de dados, então eu quero mandar para ele um monte de categoria, o canal de comunicação fica aberto, quando ele terminar de receber todas, o que a gente vai fazer?

**[00:49]** Ele cria ali para a gente, é basicamente isso que nós vamos fazer agora, e para a gente fazer isso, nós vamos ter que mudar um pouco esse padrão que nós estamos acostumados. Eu vou criar um outro serviço aqui para a gente, rpc.createCategoryStream, o que isso significa aqui para a gente nesse momento? Significa que eu vou enviar um stream de dados de categoria Request, e nós vamos ter no final das contas a nossa categoria Response aqui para a gente. Então isso aqui para a gente é importante, já que isso é importante, eu vou, não é uma category list, eu quero retornar apenas, ah não, é uma listagem de categorias mesmo, porque eu vou mandar várias e eu tenho que receber a lista das categorias que foram.

**[01:47]** Então acabei de colocar aqui, perceba, a principal diferença aqui é essa palavra stream, isso vai dizer que quem vai enviar os dados, vai enviar os dados em stream, e quem vai retornar os dados, vai retornar os dados tudo de uma vez. Então vamos lá, eu vou voltar aqui, rodar o meu proto. Ele vai criar um meu arquivo, um outro arquivo ali para mim, e se nós olharmos agora na nossa interface, você vai ver que eu tenho um createCategoryStream, e a assinatura dele agora está completamente diferente, olha só, a categoria, ele é receber um category server, service createCategoryStreamServer, olha que muito louco, como que a gente vai implementar isso?

**[02:41]** Se o nosso copilot não ajudar, a gente implementa na mão mesmo, e não tem problema nenhum, vamos que vamos. Vamos fazer o seguinte, então eu vou chegar aqui, vou colocar funk, olha só, ele está tentando já colocar aqui para a gente, mas não é essa assinatura, então vamos lá, eu vou colocar C, de category, service, e aqui vai ser createCategoryStream, e eu tenho que seguir aquela assinatura que a gente estava trabalhando, então eu vou colocar aqui um stream de dados, e agora o copilot já mudou, vamos ver se é isso aqui que ele está colocando, mas essa eu vou implementar na mão para garantir que não vai ter erro, então eu vou colocar aqui, category, service, server, stream, e vai retornar um erro aqui para a gente, legal?

**[03:43]** Como que isso vai funcionar pessoal? Se você perceber, eu vou querer ficar enviando várias informações, quando eu terminar de enviar tudo, ou seja, quando eu encerrar, o outro sistema vai receber e vai mandar o resultado para a gente. Como que eu consigo fazer? Primeira coisa que eu preciso, eu preciso criar uma lista das minhas categorias, então vou colocar categories, dois pontos igual a pbCategoryList, legal? E agora eu vou criar um loop infinito, por que que eu vou criar um loop infinito? Porque esse loop vai ficar responsável por mandar esse stream de dados para a gente o tempo inteiro.

**[04:29]** Então eu vou fazer o seguinte, olha só, for, e nesse meu for aqui, o que que eu vou fazer? Eu vou criar um category, error dois pontos igual, e eu vou colocar assim, stream.receive, então nesse momento a gente vai começar a receber os dados que a gente vai pegar para criar uma categoria, então a gente vai receber o stream de dados, legal? E eu vou fazer uma verificação, primeira verificação é, se o erro for igual a io.iof, ou seja, se chegou no final, e não tem mais nada para mandar, o que que a gente vai fazer?

**[05:15]** Nós vamos mandar todas essas informações, dando um send and close às nossas categorias, legal? Outra opção, se tiver algum erro, retorna a erro também aqui para a gente. Agora que nós já temos tudo isso, o que que eu preciso fazer? Aqui dentro eu preciso criar a minha categoria, legal? Então vamos lá, ele vai receber os dados, ele vai verificar se chegou no final, se não chegou ele sai, se não saiu, ele vai criar a categoria, então eu vou colocar category results, dois pontos igual, opa, vírgula error, dois pontos igual, c.category, e eu vou dar um create aqui para mim, legal?

**[06:05]** Se encontrar erro, ele sai, e agora o que que eu vou fazer? Eu vou dar um append nessa categoria que a gente acabou de criar, para encher essa nossa lista, legal? Como que eu faço isso? Vai ser o seguinte, eu vou dar um categories, ponto categories, append, legal? E eu vou precisar dar o resultado da categoria, que vai ser o id, o name e o description. Tudo isso baseado no quê? No objeto, categoria que a gente vai retornar, então perceba aqui, então basicamente eu estou pegando o result e preenchendo esse cara.

**[06:55]** E agora que nós já temos isso appendado, acabou. Então o que que vai acontecer? Ele vai enviando, vai criando, vai enviando, vai criando. Isso chega no fim, ele sai e envia finalmente todos os dados e fecha a conexão, legal? Então é isso que vai acontecer com o stream aqui para a gente. Vamos ver se vai funcionar e você vai entender a diferença do que eu estou falando agora, tá? Talvez você esteja um pouco curioso, curiosa, vamos lá, vou rodar, vou sair, entrar no Evans novamente, call, olha só, create category stream, tá vendo?

**[07:41]** Vou dar um enter e agora vai pedir o nome, eu vou colocar cat stream 1, descrição desk 1, olha agora galera, presta atenção, olha o que ele vai perguntar, outro nome, cat stream 2, desk 2, olha o que ele vai perguntar novamente, perceba que eu tenho os dados, tá vendo? São stream de informações, então vou colocar aqui, cat stream 3, desk 3 e agora como que eu faço para sair? Eu vou dar um ctrl d, quando eu der um ctrl d aqui para mim, ctrl d ou ctrl c, eu já te falo, ele vai finalizar, ele vai chegar aqui nessa parte e daí ele vai mandar tudo, então vamos lá, é ctrl d mesmo, mandou tudo e olha o resultado, foram essas categorias aqui para a gente, essa que ficou vazia provavelmente é que eu dei um ctrl c e ele pulou o nome, então ele deve ter criado com o nome vazio, mas tá aqui galera, começamos a trabalhar nesse formato, já estamos trabalhando com o stream, mas no próximo vídeo a gente vai fazer um passo a mais, tá?

**[09:04]** Vamos nessa? Então vamos lá galera!

---

← [Buscando uma categoria](../m05-grpc/f316-m05-a17-buscando-uma-categoria.md) · [Trabalhando com streams bidirecionais](../m05-grpc/f316-m05-a19-trabalhando-com-streams-bidirecionais.md) →
