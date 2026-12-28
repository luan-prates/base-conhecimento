---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Níveis de Maturidade de Richardson"
aula: 5
titulo: "Level 3 - Hypermedia Controls"
duracao: "08:09"
status: transcrita
conteudo_id: 14752
video_id: "df8a0c22-c0fd-418e-853c-460246e6397a"
temas: []
---

# Level 3 - Hypermedia Controls

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Níveis de Maturidade de Richardson](f406-m04-niveis-de-maturidade-de-richardson.md)

← [Level 2 - HTTP Verbs](../m04-niveis-de-maturidade-de-richardson/f406-m04-a04-level-2-http-verbs.md) · [Introdução aos resources](../m05-level-1-resources/f406-m05-a01-introducao-aos-resources.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua nossa saga aqui no nosso curso de REST e agora nós chegamos no último nível, nível 3 ali dos níveis de maturidade do Richardson, que é a glória do REST, né, que é trabalhar com os Hypermedia Controls. no nível 2, já tá bom. Eu já estou trabalhando com REST, mas quando você pega a dissertação do Roy Fielding, ele está dizendo justamente lá que você precisa trabalhar com Hypermedia, com os controlos de Hypermedia na sua API para que você esteja trabalhando com REST. Então, a gente até está trabalhando com os conceitos, mas a gente não tem aquele RESTful que você está implementando os recursos à risca.

**[00:50]** Lembre-se que eu falei que você não é obrigado a fazer isso, não vai chegar uma autoridade da W3C na sua API. Às vezes pode até chegar alguém de auditoria que você tem que implementar esse nível aqui. Isso existe, tá? Mas muitas APIs vão parar aqui, vão se dar por satisfeitas. Na verdade, é uma pena. Porque quando você tem esses controles de hypermedia, você vai ter uma dinâmica totalmente diferente. E, na verdade, eu não quero já falar logo de cara aqui, a API tem que ter links e etc. A gente tem que entender o porquê que isso é importante isso é até o exemplo que é citado ali pelo Richardson vamos supor que a gente vá subir um arquivo lá para olha só, vou subir lá um arquivo para o Google Drive o Google Drive vai ter uma API eu vou subir lá pra S3, certo?

**[01:50]** Aí vamos supor que eu tenha lá, vou fazer um upload de arquivos com a API, eu tenho um files upload, aí eu passo ali, aí seria um content type multipart form data, que seria usado, né? Não seria JSON, não se usa JSON para poder fazer o envio, enfim. E aí eu passo ali os dados. Aí seria que, eu não quero colocar esse formato, né? Porque o formato é um pouco difícil de escrever na mão. Mas a questão é que eu passei isso aqui e aí eu tive a resposta. Vamos supor que ele me retornou um message com arquivo criado com sucesso.

**[02:41]** Legal, consegui subir o meu arquivo. Mas o que eu iria querer logo em seguida? Eu iria querer ter um link para poder acessar esse arquivo, né? E na minha resposta, eu perdi essa oportunidade de criar uma linkagem com o pós-criar o arquivo, com o acesso a esse arquivo. E aí que entra a HyperMedia. Eu poderia muito bem ter aqui uma parte de links. Por exemplo, links. E aí para que eu possa acessar esse arquivo, vai que eu subi ali um PDF da vida. Então seria barra, teria lá o s3.aws, etc, o bucket da vida, aí uma pasta com um arquivo .pdf.

**[03:42]** um arquivo.pdf. Então, agora, já na resposta, eu já tenho acesso a esse arquivo. Na verdade, não precisaria ser o self aqui no caso. Eu poderia colocar aqui file, tá? Depois a gente vai discutir sobre o formato que a gente vai trabalhar com o HyperMedia. Mas isso aqui já me dá acesso ao arquivo. E antes, isso inclusive é uma crítica do Richardson ali, eu tinha a S3 não fazendo isso. Você tinha que acessar lá a parte da web pra poder pegar esse link, etc. A sua API tem que ser autodescritiva, ela tem que conectar com outras pontas. Quer ver um exemplo da nossa própria API aqui? Deixa eu ver se ela está rodando.

**[04:33]** npm start, ou melhor, npm start, não, npm run deve. Vou pegar aqui, vou fazer um login, aí do login vou criar um customer, do customer eu vou criar uma categoria, da categoria crio produto, do produto acabo criando o carrinho com o produto, aí vai ter aqui o cookie que a gente está trabalhando com o cookie por enquanto. Aí eu tenho que colocar aqui embaixo. Deixa eu colocar lá no order de uma vez, né? Então aqui eu faço a criação do meu order, né? Vamos pegar esse retorno aqui. Ótimo, nesse retorno eu já tenho aqui os dados.

**[05:24]** Vamos imaginar que eu consegui pagar, isso aqui está pago, né? Mas eu poderia já ter também uma parte aqui de links, permitindo que eu acessasse esse arquivo, ou melhor, essa order logo em seguida. Então a minha API já retornou um hypermedia que eu consigo listar aquela order logo em seguida. Não preciso fazer uma outra consulta. Também às vezes não está pago, mas eu poderia ter aqui um payment. Um cancelar, sei lá, qualquer outra ação.

**[06:16]** Então, na hora que eu fiz esse pedido, eu já tenho uma navegação para outros pontos da minha API. Ela é autodescritiva. Isso aqui não... eu estou querendo dizer que você não vai documentar a sua API, que documentação é ruim, que documentação acabou. Não é isso. Mas isso aqui vai dar uma outra dinâmica. A web foi criada para ser uma máquina de estados conectada através desses hipertextos. E a gente perde essa oportunidade com as nossas APIs. Então, quando você tem algo desse tipo, e aí você começa a acrescentar também as suas paginações dessa forma, quem recebe essa informação sente o profissionalismo, você sente ali que é algo diferente. Quando você pega uma API que está retornando isso aqui, você vê ali que há preocupação de fazer você navegar mais fácil por essas informações, de deixar tudo mais transparente. E não só, ah, toma os dados aí e se vira lá na documentação ou vê outra coisa. E a gente tem vários outros benefícios, né?

**[07:12]** Com esse dinamismo, você não precisa ficar fazendo um monte de coisas lá no seu front-end ou quem vai utilizar tudo acaba sendo dinâmico, os endereços podem ser trocados, enfim. Nós chegamos justamente aqui, na glória do REST, com esse Hypermedia Controls. Então, vamos valorizar mais esse nível 3 aqui, porque se de fato você quer uma API REST, você tem que estar no nível 3. A questão é que você não é obrigado a chegar no nível 3. Mas se você quer ter uma API REST, você tem que chegar aqui. Vamos sempre lembrar desse post frustrado ali do Roy Field. Maravilha, pessoal. Então agora, nós vamos começar a passar pelos níveis.

**[07:57]** Agora vai ser codificação pra valer. Vai ser bem legal. A gente vai revisando e aprendendo novas coisas. E nós vamos fazer a nossa API ser REST. Então vamos seguir

---

← [Level 2 - HTTP Verbs](../m04-niveis-de-maturidade-de-richardson/f406-m04-a04-level-2-http-verbs.md) · [Introdução aos resources](../m05-level-1-resources/f406-m05-a01-introducao-aos-resources.md) →
