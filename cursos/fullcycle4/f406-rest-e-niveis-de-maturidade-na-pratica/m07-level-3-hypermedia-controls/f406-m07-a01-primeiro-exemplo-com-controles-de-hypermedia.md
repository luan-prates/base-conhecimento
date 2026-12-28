---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 3 - Hypermedia Controls"
aula: 1
titulo: "Primeiro exemplo com controles de hypermedia"
duracao: "14:42"
status: transcrita
conteudo_id: 14857
video_id: "ccd81d46-e8fd-427e-bf5a-e9b0521dc98b"
temas: []
---

# Primeiro exemplo com controles de hypermedia

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 3 - Hypermedia Controls](f406-m07-level-3-hypermedia-controls.md)

← [Implementação do verbo OPTIONS e CORS](../m06-level-2-http-verbs/f406-m06-a17-implementacao-do-verbo-options-e-cors.md) · [Chegando a glória do REST](../m07-level-3-hypermedia-controls/f406-m07-a02-chegando-a-gloria-do-rest.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua essa saga aqui no nosso curso de REST. Agora vamos para a implementação do nível 3. Nós vamos começar fazendo a implementação de um recurso. Então vamos lá para o nosso HATOS, o HATOS. Agora você já sabe que tem várias pronúncias. Eu vou pegar aqui o próprio caso do produto, porque é o lugar que nós já adicionamos um resource para poder organizar a forma para poder padronizar o retorno, porque nós temos os dados e nós temos os metadados. Então vamos pensar que nós temos a opção de colocar assim, eu tenho lá os dados na hora que eu estou criando um produto, por exemplo, eu tenho lá o id que foi criado e tenho o produto. lá o id que foi criado e tem o produto.

**[00:51]** Uma opção seria colocar os links utilizando esse underscore links, que é um padrão que a comunidade acaba utilizando, esse underscore que significa que não é um dado que representa os dados do produto, do recurso. Ele é algo que são os metadados. Então, eu prefiro, quando eu trabalho dessa forma, não significa que sempre eu faço dessa forma, mas quando eu tenho controle sobre o formato das APIs, eu prefiro jogar os links para os metadados, porque metadados me abre uma flexibilidade para poder adicionar outras coisas que eu queira. Eu deixo aqui os dados apenas para os dados comuns, mas vão ter APIs que vão jogar os links aqui.

**[01:42]** Isso aí é a forma de padronização da API. Como eu falei, não existe um padrão. Então, vai ser assim aqui com esse mera links que a gente vai acabar fazendo. Que vai acabar tendo uma melhor, vamos dizer assim, organização. Então, se a gente olhar inclusive para esse recurso de produto, nós já estamos meio que trabalhando com os controles de Hypermedia no momento que eu coloco ali um location que vai retornar a representação da criação do novo produto. É já eu manifestando uma forma dessa API ser navegável. Apesar da gente ter feito isso lá no 2, no header, mas ele entra aqui também nesse nível 3. Então, o que eu poderia fazer aqui é o seguinte, por exemplo, eu vou colocar aqui um selfie, e aí vou até apontar uma outra outro tipo de organização, porque aqui no readme, na hora que a gente estava mostrando na aula anterior, nós vimos esse tipo de organização, porque aqui no Readme, na hora que a gente estava mostrando na aula anterior, nós vimos esse tipo de organização aqui que é o tipo que vai de encontro com algo que a gente vai falar depois, que é o Jason Hall.

**[03:08]** vocês vão entender, mas esse carinha aqui, ele é o rel do link. E a gente está passando ele como a key do objeto. Então, você vai encontrar algumas APIs que vão fazer a seguinte... a seguinte organização. É exatamente isso aqui. Ao invés de colocar o rel como a chave do objeto vai colocar ele como um item do objeto então eu não vou ter a diferença, aqui eu tenho um array e aqui eu tenho o rel a diferença é que muda a forma de manipulação mas então aqui nós vamos trabalhar A diferença é que aqui muda a forma de manipulação. Mas então aqui nós vamos trabalhar com o self. E aí a partir do self eu passo aquele mesmo endereço ali de cima.

**[03:58]** E vou colocar aqui o método. O método vai ser get para que eu possa interagir. Se eu quiser pegar os valores desse produto. Se eu quiser colocar o application JSON, eu posso, porque o type faz parte também. Então agora, deixa eu ver se eu estou rodando aqui a minha API. Beleza. Vamos para criar um produto. Cadê a criação do produto tem que pegar um link é um toque em primeiro nessa não pega o toque que vem o outro vai dar ruim então vou criar aqui o produto e agora tem lá os meus links, parte de self e outras coisas.

**[04:48]** Então eu vou acrescentando conforme eu quero, então tem que entender o que eu quero representar nesse recurso, porque a partir de agora penso assim, eu tenho que disponibilizar um acesso a ele, então nós podemos ter exatamente o que tem aqui, eu coloquei justamente o exemplo que nós podemos colocar de update só que aqui o método não é put, é patch e aqui a exclusão com delete. Show de bola. Então agora é na hora de criar aqui o nosso querido produto. Está aqui um link referente ao próximo estágio dessa manifestação aqui que foi a criação.

**[05:41]** E as outras duas ações. aqui que foi a criação e as outras duas ações e não aqui nessa nesse REST Client, mas a gente colhe tantos benefícios em relação a isso, se você estiver por exemplo testando no Postman ou outras ferramentas na hora que você clicar, dá pra gente colocar o endereço completo aqui também você poderia clicar e ele já vai abrir pra você ali, vai ter que só mudar o verbo, enfim. Então a gente tem uma autodescrição. Então aqui é um bom lugar também para poder mostrar isso, mas também um outro bom lugar é o próprio lidar com as orders. Eu tenho aqui a parte de orders, a gente não refatorou essa parte aqui, vamos mudar aqui ela só para ficar mais claro, aqui eu col passar aqui nos dados, eu vou ter a order e payment.

**[06:53]** Então eu faço aqui um next passando esse resource. Vamos só checar se isso aqui está, antes de continuar, se está correto. Então, vou criar aqui um produto. Do produto, vou criar um cart. Do cart, vou adicionar um item. E vou criar a order. Lá, pronto. Então, eu tenho aqui a order. E tenho o payment dentro de data. Em mera eu não tenho nada, porque ele não é obrigatório. Mas aqui é muito interessante, porque eu posso colocar logo de cara o self.

**[07:39]** O self é algo que faz parte da web, você vai encontrar isso em âncoras e etc, eu já posso colocar aqui uma referência para que eu consiga consultar essa order, então faço ali um get para barra orders barra o id, mas eu poderia ter aqui situações como cancelar, como pagar essa order. E esse payment, ele poderia ser totalmente condicional, porque a partir do momento que eu passei aqui o meu método de pagamento, eu posso pagar por boleto ou por cartão. Isso aqui não convém as questões do curso.

**[08:26]** Uma vez que eu tenho o order status, esse status aqui pode estar como pendente, confirmado ou cancelado. Se eu ver que o status está pendente, significa que alguma coisa aconteceu ou eu estou pagando por boleto, que boleto vai ser compensado depois, ou meu cartão de crédito não passou então, eu poderia muito bem, quando eu ver essa determinada restrição só nesse caso adicionar aqui um endereço para que eu possa fazer o pagamento porque até não gerei essa adicionar aqui um endereço para que eu possa fazer o pagamento. Porque até não gerei esse endpoint aqui, mas enfim, poderia ter um orders barra o id da order barra payments.

**[09:22]** Eu quero fazer um novo pagamento, então poderia ser exatamente assim, com o verbo post. Então, quando eu tenho o retorno dessa API, além dos dados da ordem, eu sei se ela foi paga, se não foi paga, eu já tenho acesso aos dados dela, eu posso cancelar ela, não quero mais, ou posso fazer o pagamento, ou posso fazer outras coisas. Isso aqui dá um outro panorama. E talvez você esteja se perguntando assim, ah, mas vai só retornar os links para a API ser mais transparente do que está acontecendo? Na verdade, a gente colhe muito mais benefícios do que isso. Da própria documentação, e para quem é de front-end, o que as pessoas acabam fazendo?

**[10:10]** Sei lá, você gera os seus HTTPs lá com o seu JS no front-end, vai ter um lugar lá que vai colocar a variávelzinha, que vai guardar o endereço da API, que é localhost na porta 3000. E a todo momento, o que você fica fazendo no seu código? Fica concatenando coisas da URL. Porque você já tem que pegar todo esse formato e jogar dentro da sua aplicação. Então, um problema que vai acontecendo conforme essa API vai se modificando e as coisas vão sofrendo transformações, tanto no próprio conteúdo quanto nos próprios endereços, APIs surgem em novas versões.

**[11:05]** lá no seu front-end e sair mudando num monte de lugares, e aí você tem que testar todos esses lugares, você não testou, vai causar uma série de bugs, imagina se o pagamento deixa de funcionar, exatamente porque o seu endereço está incorreto. Então, quando eu trabalho com os controles de HyperMedia no REST, imagine que você recebeu essa order aqui, e você vai usar o endereço do próprio self para poder dar acesso, para redirecionar para uma próxima página, para poder pegar esses dados ou usar o próprio payment e só enviar os dados. O que você vai ter que fazer é conhecer, quando tem que enviar os dados, qual é o formato desses dados. Mas uma vez que você torna isso aqui, então, dinâmico lá no seu front-end, se mudar o endereço, você não vai ter que mudar nada no seu front-end.

**[11:54]** Consegue entender exatamente? Mas não é só por conta do dinamismo, é todo o desenho que essa API tem. Então, isso aqui é web, né? A gente está permitindo que essa API seja navegável. O front-end está aproveitando essa navegação. O cliente está aproveitando essa navegação. Então, nós temos aqui essa parte. Vamos até fazer aqui um... Como sempre, quando eu salvo, ele vai excluir todos os dados lá por conveniência, então vamos só criar aqui um produto, um carrinho, um item e uma order. Então agora eu tenho a minha order e tenho as, inclusive eu coloquei errado, porque eu tenho que colocar links aqui.

**[12:46]** Então aqui vem parte de links. Eu posso incluir outras coisas nos meus metadados também. E quando a gente começa a olhar para isso aqui sendo feito, nós conseguimos entender o quão não é simples criar uma API REST full de fato. Criar uma API REST usando os conceitos do REST conforme for conveniente para nós não é difícil, mas criar uma API desse nível aqui e manter ela durante um tempo é uma baita de uma responsabilidade. Agora ela está retornando aqui os links do que a gente pode fazer e como fazer também. E você não precisa ficar necessariamente limitado a isso aqui não, pessoal.

**[13:35]** A gente conseguiria até adicionar informações aqui, por exemplo, eu tenho aqui o post para fazer os pagamentos. A minha API poderia fornecer aqui uma outra informação de pegar um JSON esquema. Grave isso. Dependendo do nível da sua API, você poderia fornecer ali um JSON esquema que vai ser igual a um XML esquema. Talvez o XML esquema seja mais conhecido. Você fornece o formato dos dados que você aceita para aquele endpoint ali. Então, uma vez que você fornece esse JSON Schema, você pode tanto usá-lo para poder validar os dados que você recebe e também deixar que os seus próprios clientes já validem também os dados que estão sendo enviados para poder otimizar essa comunicação.

**[14:29]** Então nós podemos ir o quão além for necessário também. Show de bola. Então maravilha, pessoal. Vamos continuar nossa saga, a gente vai organizar um pouco melhor essas Hypermedias ali. É isso aí e até a próxima.

---

← [Implementação do verbo OPTIONS e CORS](../m06-level-2-http-verbs/f406-m06-a17-implementacao-do-verbo-options-e-cors.md) · [Chegando a glória do REST](../m07-level-3-hypermedia-controls/f406-m07-a02-chegando-a-gloria-do-rest.md) →
