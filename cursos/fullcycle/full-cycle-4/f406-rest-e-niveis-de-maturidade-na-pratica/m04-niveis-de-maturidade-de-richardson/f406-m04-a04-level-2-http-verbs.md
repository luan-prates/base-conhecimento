---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Níveis de Maturidade de Richardson"
aula: 4
titulo: "Level 2 - HTTP Verbs"
duracao: "08:04"
status: transcrita
conteudo_id: 14751
video_id: "7aecd8d9-e194-4a70-b988-d91a51494a43"
temas: []
---

# Level 2 - HTTP Verbs

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Níveis de Maturidade de Richardson](f406-m04-niveis-de-maturidade-de-richardson.md)

← [Level 1 - Resources](../m04-niveis-de-maturidade-de-richardson/f406-m04-a03-level-1-resources.md) · [Level 3 - Hypermedia Controls](../m04-niveis-de-maturidade-de-richardson/f406-m04-a05-level-3-hypermedia-controls.md) →

## Transcrição

**[00:00]** Salve, beleza? Continua nossa saga aqui no nosso curso de REST. O nível 2 diz respeito aos verbos HTTPs. Também isso não é complicado de saber. A gente sabe que hoje existe uma variedade de verbos. Você encontra uma série de materiais de como usar esses verbos. Então, a questão do nível de maturidade 2 é que a nossa API tem que fazer um bom uso dos verbos HTTP. Mas não é somente isso. Não é, ah, vou colocar post, put, pet e tal nas operações de CRUD que eu estou fazendo aqui. Ela vai muito mais além. A questão é que lá no começo da web, antes da versão do protocolo HTTP 1.1, só tínhamos o GET e o POST.

**[00:50]** Depois foram criados outros verbos. Inclusive, GET e POST continuam sendo os dois verbos mais utilizados, porque, por padrão ali, o HTML só suporta os dois. Hoje acaba suportando outros, mas antes o HTML, se você colocasse outros verbos ali, não suportava. Mas só essa separação de GET e POST é interessante, porque quando eu estabeleço um GET, não é só que eu estou querendo pegar um dado ou o estado de um recurso, ali de customer de produto, de categoria na verdade eu estou falando que essa operação é uma operação idempotente quando eu chamo ela, eu não estou fazendo nenhuma transformação de estado do lado do servidor quando a gente fala assim, toma cuidado porque eu estou fazendo nenhuma transformação de estado do lado do servidor. Quando a gente fala assim, toma cuidado porque eu estou fazendo uma chamada para a minha API, ela tem rastreamento, tem outras coisas, então eu tenho dados sendo gerados ali, mas naquela chamada de get, eu quero fazer um get barra customers, quero fazer um get barra products, não vai causar nenhuma transformação principal em cima desse recurso.

**[02:07]** Eu garanto isso, posso chamar mil vezes que eu não tenho nenhuma transformação. E aí, não vou usar o get também para poder causar nenhuma mudança de estado no meu recurso. Enquanto com o post já é totalmente diferente. Por quê? Inclusive, quando não se tinha os outros verbos, a ideia em cima do post, vou até escrever isso aqui, não sei se você já parou para pensar em relação ao verbo post na verdade o post não era ele não era usado somente pra poder criar alguma coisa, né? o post era faça o que você quiser porque se às vezes você quiser fazer uma consulta através do post, é possível e você vai encontrar muitas APIs no seguinte formato assim, você quer pegar um...

**[03:10]** você quer pegar os seus produtos, você quer fazer ali um get, ou melhor, você quer fazer um post, mas é porque a sua consulta desses produtos é bem complexa. Então, a API coloca aqui um underscore com carry e aí você passa um JSON complexo para poder fazer essa busca porque também o GET tem uma limitação. Você não pode passar nada no BORROW da request. Então, se você tem um JSON muito grande, às vezes pode não suportar, ou pode ficar inviável de você transitar isso na URL também no BOR e vai ser bem mais fácil. Então, a questão do POST era que faça o que você quiser.

**[03:59]** Com o nascimento do REST, tendo outros verbos, put, delete, pet e options, então o post passou a ter uma carga menor. A gente ainda continua podendo fazer o que a gente quiser com o post, mas acabou sendo a responsabilidade dele, o objetivo dele acabou sendo a responsabilidade dele o objetivo dele acabou sendo mais criar um novo estado um novo estado de um recurso mas também em relação aos outros verbos como put aqui eu poderia ter um faça o que você quiser também porque você vai encontrar APIs que com put você tanto cria quanto atualiza, quanto faz consultas também.

**[04:49]** Então, o REST não é tão linear assim quanto a gente acha. Na verdade, quando a gente começa a estudar o REST e ver a maioria dos posts, nós temos uma visão bem limitada das coisas. Mas o ponto é que, pelo menos agora, nós temos uma diversificação e o verbo acaba dando ali um contexto para aquele recurso do que eu estou fazendo permitindo que se eu quero criar um novo produto eu só preciso fazer isso. Eu não preciso colocar um create product. Então eu torno a minha interface muito mais uniforme com interfaces de outras APIs da minha empresa e de outras empresas também e do mercado como um todo. A linguagem fica muito mais fácil de trabalhar. Você sabe que você vai pegar uma API REST lá, vai ter um recurso post e vai criar alguma coisa para você. Pode às vezes ter até alguma variação, mas é muito legal quando você chega no lugar e você já sabe o padrão que você vai encontrar, que você vai comunicar.

**[05:46]** Isso gera uma comunicação muito melhor. Então, a questão, justamente, numa API REST, é usar esses verbos de uma forma melhor. E aí, a gente poderia até ter uma separação, depois eu vou falar disso, mas enquanto o get é idepotente, os outros aqui é melhor. Desses, o get e o options são idepotentes, porque eu só estou lendo alguma coisa. Agora já os outros, eles não são idepotentes, eles não são seguros, que a gente fala, porque você está passando alguma coisa ali, ela vai causar uma transformação na máquina de estados lá da API. Vai ter alguma mudança no banco de dados, update nas tabelas ou qualquer coisa desse tipo.

**[06:31]** Você sabe, se você chamar várias vezes, você está causando uma nova transformação. Então, nós temos que ter essa separação aí, porque vai ficar mais fácil cachear, vai ficar mais fácil das pessoas entenderem, ó, eu posso chamar esse get aqui à vontade, não tenho medo de fazer isso. Então, isso é muito importante. No momento, vamos pegar aqui a parte da nossa API, inclusive eu vou até pegar aqui a tabela, né? A gente pode pegar a tabela sem consultar. Nós temos uma separação mais mínima possível. Aqui está aceitável, não ali nos níveis de maturidade, no nível de maturidade 2. Isso aqui não está aceitável para o nível de maturidade 2, mas está aceitável na questão que são os dois verbos mais básicos, pelo menos eu estou separando uma operação que não é segura de uma operação que é segura.

**[07:22]** Pelo menos tem uma separação aqui. Apesar que a gente não tem certeza, às vezes, aqui no carrinho, eu estou fazendo um get cart aqui, sei lá, será que está fazendo alguma coisa que eu não devia? Enfim, às vezes tem essas questões nas nossas APIs. Estou fazendo um get, mas o get está fazendo uma mudança de estado e a gente deveria ter certeza que é uma operação segura. Se está fazendo uma mudança de estado e a gente deveria ter certeza que é uma operação segura. Se está fazendo alguma coisa, então você está desvirtuando a semântica do verbo. Ele foi criado justamente, na verdade, ele foi criado com outro contexto e depois acabou virando um verbo dos verbos seguros que nós temos. Show de bola, pessoal. Então, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Level 1 - Resources](../m04-niveis-de-maturidade-de-richardson/f406-m04-a03-level-1-resources.md) · [Level 3 - Hypermedia Controls](../m04-niveis-de-maturidade-de-richardson/f406-m04-a05-level-3-hypermedia-controls.md) →
