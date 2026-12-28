---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 13
titulo: "Preparando testes para place order"
duracao: "10:21"
status: transcrita
conteudo_id: 9268
video_id: "ad8d9c3c-0ac8-4056-9f4f-63d576e13d26"
temas: []
---

# Preparando testes para place order

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Preparando transação para ser processada](../m09-checkout/f323-m09-a12-preparando-transacao-para-ser-processada.md) · [Criando test para place order não aprovado](../m09-checkout/f323-m09-a14-criando-test-para-place-order-nao-aprovado.md) →

## Transcrição

**[00:00]** Bom pessoal, o lance é o seguinte agora, a gente vai querer processar o pagamento e para isso, para a gente processar e fazer tudo isso, nós temos aquele método que executa e é esse método agora que a gente quer trabalhar. Então de forma geral, eu vou até copiar esse cara aqui que a gente vai usar de forma geral no execute, mas eu vou encolher esse cara e eu vou colocar esse cara agora aqui. E esse cara aqui, ele já tem aqui para a gente por padrão, deixa eu colocar o before all e etc, ele já tem aqui para a gente quando um cliente não é encontrado. Então o que significa? Significa que esse ponto aqui está coberto aqui para a gente.

**[00:50]** E agora a gente vai querer processar o nosso pagamento. Para a gente processar esse pagamento, a gente vai ter que fazer alguma coisa que é tentar fazer uma order, a gente vai tentar dar um place order aqui para a gente, porque no final das contas, fazer o pagamento é a gente fazer o place order. Então o que eu vou fazer aqui para a gente? O produto não é válido, etc, deixa eu só garantir que eu estou no lugar certo, show de bola, vamos ver só para ver se eu estou no lugar certo, describe execute method, esse cara aqui.

**[01:36]** Beleza, meu povo, então a partir daqui, é onde a gente vai querer fazer o place, alguma order aqui para a gente. Então o que a gente vai fazer para a gente dar um place order aqui? Eu vou dar um describe mesmo, porque place order é bastante coisa, então eu vou colocar aqui place an order, e nesse place order eu vou preparar agora meus dados que eu vou utilizar. Então a gente vai ter um client props que eu já tenho aqui, para a gente não perder tempo digitando, que é esse cara aqui, legal?

**[02:28]** E agora a gente precisa criar alguns vários mocs aqui, que é o nosso const moc client façade, e esse cara aqui, no final das contas, é o nosso find jest moc result value, e a gente vai passar aqui o nosso client props, aqui para a gente. Basicamente é isso aqui, onde a gente fecha esse moc client façade. Outra coisa que a gente vai ter que fazer, é mocar o nosso payment, então eu vou colocar aqui o moc payment façade, e eu não quero que ele faça o payment, eu quero apenas que ele processe, e esse process aí ele não vai fazer nada, então é só jest fn mesmo aqui e já era, porque não é com a gente, a gente pode mocar.

**[03:27]** Outra coisa que eu vou mocar, é o nosso moc checkout repository, porque a gente também vai mocar o banco de dados, e para isso a gente tem um método que é addOrder, que também não vai fazer absolutamente nada, aqui para mim também. Outra coisa que a gente vai fazer é o invoice, porque quando a ordem é aprovada, a gente vai ter um invoice, então eu vou colocar const moc invoice façade, e esse invoice ele vai ter um método create, e esse método create ele vai ter um moc, ele vai ter fn.moc result value, cadê o nosso querido, moc result value, e aqui ele vai ter, por exemplo, o id da nossa ordem de serviço, que nesse caso é 1i, aqui para a gente, show, então temos mocs aqui definidos, e agora a gente começa a brincadeira em cima desse cara, porque com esses mocs a gente já consegue executar esse nosso use case.

**[04:58]** Então vamos lá, a primeira coisa que eu quero fazer é criar agora aqui o nosso place order use case, então eu vou colocar const place order use case, é igual a new place order use case, e agora eu não vou injetar daquela forma, eu vou colocar moc client façade, esse outro cara aqui eu posso passar como nu, porque a gente não vai precisar, esse cara também a gente não vai precisar como nu, para checar produto, eu vou ter o moc checkout apple, eu vou ter o moc invoice, e eu vou ter o moc payment façade aqui também, basicamente são esses caras que eu vou precisar, porque que ele está dando ruim aqui para mim galera, porque eu não fiz a implementação ainda desses caras aqui, mas é isso que eu vou precisar então, pela primeira vez eu estou chamando os caras que eu estou realmente precisando para trabalhar, e agora eu preciso de algumas instâncias de alguns produtos, e eu tenho aqui para mim, um objeto com os produtos para a gente conseguir dar um fake nesses caras, que é esses produtos aqui, e agora que o bicho vai pegar, tudo isso que eu estou fazendo, não sei se você percebeu, é só a preparação para eu rodar os meus testes, e agora o que a gente vai precisar, eu vou mostrar aqui para vocês, eu acho que

**[06:45]** a gente tem que entender alguma coisa, eu vou dar um const moc validate products, eu tenho que ter esse cara aqui, porque? Eu vou validar, quando eu rodar o place order, ele vai passar em todas essas linhas de novo, então eu tenho que mocar tudo isso, não tem como eu escapar, e para isso, o que eu vou fazer também, eu vou rodar um spy nesse cara, porque que eu vou rodar um spy? Porque eu quero ter certeza que o validate products por exemplo, foi chamado, então eu posso colocar spy on, place order use case validate products, porque agora eu consigo saber que esse validate products foi chamado, outro cara que eu vou ter que fazer a mesma coisa, adivinha qual cara que é, eu vou dar um spy on, na realidade não é nem um spy on, eu tenho que fazer com que ele resolva esse resultado como nu, pela primeira vez, e agora sim, eu vou fazer o get product com o jest com a mesma pegada, vou colocar o spy on private method, o place order use case para get product, e aqui onde eu vou retornar

**[08:26]** o produto, mas aqui eu vou fazer o seguinte galera, aqui eu tenho que pegar os get products mesmo que eu vou ter, então ao invés de eu fazer isso aqui, eu vou fazer o seguinte, eu vou colocar ponto mock implementation, onde esse mock implementation eu vou receber o meu product id, que vai ser uma key of de um type of de product, porque daí eu consigo realmente saber qual é o tipo de produto que eu estou pegando, para garantir o tipo desse cara aqui, eu sei que pode parecer um pouco confuso essa parte, mas é uma forma de a gente conseguir trabalhar com isso no typescript, e daí eu dou um return em products, com o product id desse cara aqui para mim, então basicamente isso que a gente acaba fazendo, esse cara a gente não precisa, e esse cara é aqui, basicamente é isso que a gente tem, com isso aqui galera, eu acredito que a gente já consegue ir para o próximo vídeo, que é garantir que a ordem não passou, ou garantir que a ordem passou, tudo isso que a gente criou, tudo que nós fizemos, é somente para mockar todos esses elementos que a gente tem dentro do execute, para poder então processar o aprovado e o reprovado,

**[10:15]** é basicamente isso, próximo vídeo a gente segue daqui, um grande abraço e até mais. Legendas pela comunidade Amara.org

---

← [Preparando transação para ser processada](../m09-checkout/f323-m09-a12-preparando-transacao-para-ser-processada.md) · [Criando test para place order não aprovado](../m09-checkout/f323-m09-a14-criando-test-para-place-order-nao-aprovado.md) →
