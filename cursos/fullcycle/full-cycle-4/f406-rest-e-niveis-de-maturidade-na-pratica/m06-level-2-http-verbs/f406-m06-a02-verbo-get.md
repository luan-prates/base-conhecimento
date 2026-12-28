---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 2
titulo: "Verbo GET"
duracao: "09:55"
status: transcrita
conteudo_id: 14794
video_id: "b9b528c0-97bf-4965-9d68-ab32907d3680"
temas: []
---

# Verbo GET

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Introdução aos verbos HTTP](../m06-level-2-http-verbs/f406-m06-a01-introducao-aos-verbos-http.md) · [Verbo POST](../m06-level-2-http-verbs/f406-m06-a03-verbo-post.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuamos essa saga aqui no nosso curso de REST. Agora vamos para o outro verbo mais conhecido, mais simples de utilizar, que é o GET. O GET é muito simples, você vai querer recuperar alguma coisa do servidor, mas no caso de uma API REST, não somente JSON, você pode recuperar um arquivo, um PDF, uma imagem, qualquer formato de mídia que a sua API vai disponibilizar para os clientes. Mas o que a gente tem que lembrar logo de cara pro GET é que ele é idepotente e que ele é safe. Ou seja, que ele é seguro. Você não vai fazer alterações de estado no seu recurso com esse verbo. E tem APIs que utilizam ele para poder fazer isso.

**[00:48]** E tem essa separação de getPost justamente para isso, tá? Justamente para isso. Eu posso usar lá no meu HTML um method get no form, desde que o seu form seja pra poder fazer uma consulta agora se você tá criando um novo recurso, não posso fazer uma chamada, não não pode fazer uma chamada, tá? senão você não está trabalhando com a semântica dos verbos, os verbos cada um tem a sua seu devido significado eu posso alterar estados na borda da minha aplicação ou seja, logs ali, coisas vão acabar alterando eu vou registrar o log de acesso daquela chamada ali o próprio servidor web vai fazendo isso às vezes a sua aplicação está fazendo algum tipo de rastreamento mas no recurso em si não se altera nada, você só devolve o dado requisitado pelo cliente.

**[01:52]** No caso da nossa API, nós não temos nenhuma mudança a fazer, tá? Nós não temos nenhuma mudança. Por quê? Sempre quando nós usamos aqui o get, tem aqui o get, no caso do customer, né? Tô pegando pelo id, tô pegando um recurso só, posso pegar uma coleção de recursos como um só. Aí tem a criação da categoria, enfim, tudo aqui está devidamente correto. Tá? Queria mostrar também como que eu fiz algumas implementações, só pra gente poder conversar sobre isso, porque quando eu tô querendo pegar alguns recursos, uma coleção de recursos, eu posso querer passar um filtro, e é isso que está acontecendo no caso aqui, por exemplo, do Customer, eu posso consultar o Customer passando uma paginação, é importante que você não retorne todos os recursos, se você tem muitos recursos você não pode deixar a sua API aberta para que você retorne todos de uma vez.

**[03:11]** Uma, porque dificilmente o cliente vai querer tudo isso de uma vez e você vai usar muito CPU e memória para poder lidar com isso, além da latência de rede e vai fazer com que o seu servidor diminua a capacidade de atender outras solicitações. Então, paginação é algo quase que básico, né? A não ser que você tenha um universo tão pequeno ali de recursos que não tem problema nenhum. Você não precisa passar essa paginação, né? Então, quando a gente vai criando aqui um novo recurso, eu posso consultar de forma paginada, então estou passando aqui a página 1 com limite de 10 por página, se eu passar a página 2, ele desse cenário aqui da paginação, porque quando eu tenho vazio não significa que eu não tenho nada, né significa que eu passei a página que não tem nenhum registro eu não tenho página 2, eu tô lidando aqui com 10, né, se eu tiver lidando com 1 aí sim, eu tenho 3 páginas no caso, né, e eu não sei que eu tenho 3 páginas no caso, né?

**[04:27]** E eu não sei que eu tenho três páginas, até que eu olhando pelo total, aqui pelo limite eu consigo fazer essa conta, mas é aquela história da gente ter um retorno melhor também. Então, eu vou deixar aqui 1,10. Eu acabei implementando isso dentro dos serviços, então todos os serviços, alguns vão ter somente a paginação, como é o caso aqui de Customer ou de Pro ou de produto vai ter um filtro mais específico é aquela história de você receber o page, o limite e fazer aí a festa com o seu framework da forma que você quiser, eu não estou aqui pra poder ensinar essa parte mas recebendo aí você faz a consulta, no caso do TypeRM é muito simples porque ele tem esse find in count e aí eu passo aqui onde que eu quero começar do registro e isso aqui é o offset lá na no SQL, né e aqui é o limite eu tenho que lembrar de que eu já fiz alterações aqui pra não fazer um Ctrl Z maluco.

**[05:27]** No caso de passar essas informações, sempre a gente está usando ali a Carry String. Acho que eu já tinha mostrado no caso aqui a Admin, né? Admin Customers. É muito importante que você valide isso, né? Isso é completamente implícito, eu não estou comentando muito disso no curso. Se você está recebendo esses parâmetros, poxa, o pessoal pode passar qualquer coisa aqui para tentar fazer alguma coisa maliciosa na sua aplicação. Então, vamos sempre validar o que eu não estou fazendo aqui, verificar se é inteiro e etc. o que eu não estou fazendo aqui, verificar se é inteiro e etc, não preciso ah, se ele passou lá um XPTO a SDF, eu poderia converter isso aqui para 1 ou não retornar um erro enfim, aí depende da forma que a API vai trabalhar mas aqui eu já estou pegando direto daquel string e passando para cá no caso dos produtos acho que eu tenho na verdade o product routes, permite fazer a consulta com a paginação, pelo nome do produto, e também pelos slugs, né?

**[06:35]** Eu posso fazer aqui uma consulta mais específica, né? Eu estou usando aqui um R vazio, que aí se eu tiver o nome, ele vai fazer um R like. Se eu tiver as slugs, vai fazer um R in com o slug. Vai passar lá os valores e etc. E aí chama o find and count. Enfim, a gente não está aqui para poder mostrar essa parte, mas aqui eu estou usando esse relations para que ele pegue os produtos com relacionamento específico para já retornar os dados, retorno o produto e o total, então cada rota ali já pega o retorno aqui do serviço e já acaba retornando lá. Então, isso sempre faz parte do jogo de você passar esses filtros, você às vezes tem aqui muitos Carry Parameters para que você possa satisfazer a sua busca. No caso aqui do produto, eu teria bem maior.

**[07:27]** Aqui no caso dos slugs, se eu tivesse vários slugs, eu coloco aqui XPTO1, XPTO2, XPTO3 e etc. Lembrar que esse user ID eu estou colocando só para aquela questão que a gente fala de cache. Porque uma vez que eu tenho um verbo que é idepotente, ele já é um candidato para cache. E aí, se ele é seguro, é mais candidato ainda. Então, o principal verbo que é cacheado, para que a gente tenha performance, é o get. Vamos fazer uma reflexão. O que você acha? O que é mais utilizado na sua API? Consulta ou escrita? Claro que algumas APIs podem ser mais escritas, mas a maioria das APIs no mundo são leitura. O problema está na leitura.

**[08:14]** Consulta o tempo inteiro ali e a sua API não está aguentando. E aí nós temos, obviamente, uma série de boas práticas para melhorar isso. Tem questão de banco de dados, que não é assunto desse curso, para melhorar isso, tem questão de banco de dados, que não é assunto desse curso, mas o cache é um dos assuntos aqui, no caso, do HTTP e do REST, um dos pilares, inclusive, que vão nos ajudar a diminuir essa carga de trabalho. Então, se eu tenho um get todo bonitinho, que não está ligado a um estado, ele é status, eu posso fazer cache se eu tiver lá a minha malha de servidores, eu tenho lá o proxy reverso, tenho o load balancer aqui na frente dele, posso fazer cache aqui no load balancer, posso fazer cache aqui também, como tem o cache da nossa app, posso fazer o cache local aqui no Load Balancer, posso fazer cache aqui também, como tem o cache da nossa app, né?

**[09:06]** Posso fazer o cache local aqui no caso. Mas esses dois caches aqui são caches que vão utilizar o protocolo HTTP para que a gente obtenha performance. O problema da API é ela conseguir servir muita leitura, né? Muitas vezes é 10 para 1, 20 para 1 ou algo desse tipo. Então, quando você tem um bom design, você consegue fazer esses caches. Agora, se você tem um get que muda estado, como eu vou fazer cache disso? Eu não tenho certeza do que está acontecendo. Quando você tem um get que é stateful, como você vai fazer cache disso? Vai complicar muito a sua vida. Então, show de bola, pessoal. Não tivemos que fazer modificação nenhuma, então. A gente vai ter que implementar, avançar os outros verbos restantes.

**[09:52]** Vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Introdução aos verbos HTTP](../m06-level-2-http-verbs/f406-m06-a01-introducao-aos-verbos-http.md) · [Verbo POST](../m06-level-2-http-verbs/f406-m06-a03-verbo-post.md) →
