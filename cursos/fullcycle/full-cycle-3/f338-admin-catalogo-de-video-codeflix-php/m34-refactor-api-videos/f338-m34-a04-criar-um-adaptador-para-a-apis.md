---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 4
titulo: "Criar um adaptador para a apis"
duracao: "07:10"
status: transcrita
conteudo_id: 9318
video_id: "0ad4953a-5a21-4a5d-831c-c43031d6bb6b"
temas: []
---

# Criar um adaptador para a apis

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Refatorar response do caso de uso de paginação](../m34-refactor-api-videos/f338-m34-a03-refatorar-response-do-caso-de-uso-de-paginacao.md) · [Criando um resource default de api](../m34-refactor-api-videos/f338-m34-a05-criando-um-resource-default-de-api.md) →

## Transcrição

**[00:00]** Ok, agora aqui, nesse nosso user case de progenação, a gente já sabe exatamente o que retorna. Então, ele retorna uma classe que implementou a interface. Então, eu sei exatamente quais são os métricos que tem, o que que tem lá dentro, eu já sei. Então, a gente tem controle disso agora. Então, eu vou vim aqui, só dar um dd, só pra gente ver o que que tem aqui. Pra conseguir testar esse nosso índex do nosso controller, fabrica o nosso teste, o nosso vídeo API teste. Deixa eu vim aqui na nossa listagem. Deixa eu vim nesse de listagem. Esse aqui de paginação, nós temos aqui o que testa a paginação com o provider, etc. Deixa eu dar um ctrl alt r, e veja que a gente tem agora um pagination presenter, que é justamente uma classe, pra mim não importa qual classe é, mas que ela implementa uma interface. Então, logo eu sei que ele vai ter o método itens, vai ter o método to, o método total, last page, e assim por diante.

**[00:59]** Então, isso já dá uma garantia pra gente muito boa. E é exatamente isso que a gente vai precisar pra construir com o nosso presenter. Então, porque no presenter, no construtor dele, eu vou esperar algo que seja justamente a implementação da interface. Então, eu tenho, ou seja, o nosso presenter tem exatamente o tipo de certeza de dado que ele tá lidando. Algo muito importante. Então, eu vou vim aqui, eu vou criar o nosso presenter, vai ficar dentro de app. Não presenter, desculpa, adapter. O adaptador. Criar aqui o nosso adapters. Dentro de adapter eu vou criar aqui um API adapter.php. Eu vou implementar esse cara. Aqui nós temos todos os nossos adapters aqui dentro.

**[01:50]** E aqui nós temos o nosso API adapter. Eu poderia ter uma interface pra definir o padrão desse nosso adapter aqui, que eu conseguiria trabalhar sempre com o princípio de inversão de dependência, enfim. Mas aqui como um adaptador, eu vou precisar do construtor dele, eu nem preciso de seguir essa mesma linha. Então, o que eu vou fazer? Declaro aqui o construtor. Criar aqui o nosso construtor. E no construtor ele vai declarar aqui a nossa propriedade que eu vou ter. Qual propriedade que eu vou ter aqui? Vou deixar ela como privada. Ou private. Ela vai ser do tipo. É justamente esse tipo que a gente tem aqui. Que é o tipo que o nosso user case retorna.

**[02:35]** Que é o nosso pagination interface. Vamos falar que eu vou escrever um padrão do tipo pagination interface. Lembrando que esse cara aqui é o parquet que eu preciso dele. Ele tá lá dentro do nosso domain. Consigo utilizar sem medo algum. Eu chamo ele aqui de response, data, o nome que você quiser. Vamos chamar ele de response. Ou data. São os dados que a gente vai manipular aqui. Beleza. Eu vou receber esse cara aqui no construtor. E aqui dentro eu vou ter um método público. Chamado por exemplo de JSON. JSON. E qual que vai ser a ideia desse cara daqui? Basicamente a ideia dele é fazer isso que esse nosso controller faz. Ou seja, o que nosso controller faz? Ele retorna isso.

**[03:21]** Então, o nosso JSON vai converter para o JSON. Eu poderia ter, por exemplo, outro método. Chamado do XML. Do XML. E aqui ele faria a comunicação com o XML. Ou seja, ele retornaria os dados. Esse response daí vai em XML. Então essa é a ideia. Por ora, o que eu vou fazer? Vou copiar isso daqui. Que é o que eu quero levar lá para o nosso adapter. Clicar no ctrl-c para não perder esse código. Vem aqui no nosso JSON. E colo aqui. Beleza. É uma poada de erros, mas depois a gente resolve. Agora eu deleto aqui. E aqui no nosso controller, eu faço um new. Então, return.

**[04:06]** Return. New. E nós temos o nosso API adapter. E no construtor dela, eu passo esse response. Que esse response é exatamente um objeto da interface. Ou seja, um objeto de algum class que implementa a interface. Pronto, veja que a gente evoluiu bastante. E a ideia é que esse mesmo código aqui, a gente pode levar para outros lugares. Como eu quero que a resposta seja no formato JSON. Então, eu simplesmente vou aqui no JSON. Se eu quisesse que a resposta fosse XML. Então, XML. É só para exemplificar. Perfeito. Então, veja que deu uma enxugada bem interessante aqui nesse nosso controller. Nosso controller deu uma enxugada bem interessante.

**[04:52]** E essa mesma lógica que eu posso levar agora para outros. No caso, para outros controllers. Ou seja, tudo aquilo que a gente fez no código verboso, eu posso refatorar. Utilizando justamente isso aqui. E aqui agora a gente trabalha nessa dinâmica. Então, aqui no nosso JSON, eu vou ter que criar um default resource que ainda não existe. Para ter como... Esse adapter aqui eu vou escrever só para a parte de vídeo. Mas eu quero que ele sirva para a parte de categorias, de general, cast members e assim por diante. Então, eu vou chamar ele de default resource. Esse default resource ainda não existe, depois a gente vai trabalhar nele. Porque ele vai ter uma complexidade interessante. Quero trazer alguns cases aqui. E aqui, eu pego nossa data. Então, aqui ó. Chama de data, response, o nome que você quiser. Chama de response.

**[05:41]** Aqui a gente pega o nosso response. E agora acessa o nosso response com dis. Vou dar aqui. Com dis. Response. Então, pronto. O nosso adapter que converte os dados aqui para JSON. Utilizando inclusive o próprio recurso de API resource do Larvel. Tá pronto. E por que que eu estou utilizando aqui um API resource? Porque eu também poderia pegar esses dados e construir esse objeto JSON exatamente como eu quero. Mas, utilizando esse nosso resource de full do Larvel. Se um dia, através do contrato, dentro do nosso front-end ou back-end. Eu não quero mais retornar aquele data. Porque a gente retorna os dados dentro do data e dentro dele os dados. Eu não quero retornar mais aquele data. Então, basta a gente simplesmente mudar as configurações. Tem como fazer isso lá nos providers. Muda as configurações e remova o data.

**[06:26]** Ou não é data mais. Quer retornar com JSON. Json e dentro do J retorna re com os itens. Tá fácil pra gente. Então, a gente utilizou algo que o Larvel nos dá. E seguindo exatamente o nosso padrão adapter. Então, a gente criou um adapter. E agora a gente pode trabalhar com vários formatos. Aqui, como a gente tem o nosso response com todos os dados. Com os itens, o total e todas as informações que eu preciso. Eu podia criar aqui a nossa opção para converter isso para XML. Não vou fazer isso porque a gente não precisa. A gente trabalha com API. Mas, tem aqui a implementação. E agora a gente só precisa buscar meios para implementar. Então, na próxima aula a gente cria esse cara aqui. Com todas as particularidades dele. Então, é isso aí e bora para a nossa próxima aula.

---

← [Refatorar response do caso de uso de paginação](../m34-refactor-api-videos/f338-m34-a03-refatorar-response-do-caso-de-uso-de-paginacao.md) · [Criando um resource default de api](../m34-refactor-api-videos/f338-m34-a05-criando-um-resource-default-de-api.md) →
