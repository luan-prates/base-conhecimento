---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Deploy com Agno"
aula: 3
titulo: "FastAPI – nossa escolha para deploy"
duracao: "17:38"
status: transcrita
conteudo_id: 68098
video_id: "45d9acf4-9ab9-4e33-8b76-86f68f2fe372"
temas: []
---

# FastAPI – nossa escolha para deploy

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Deploy com Agno](as24-m03-deploy-com-agno.md)

← [O que você precisa saber para fazer seu deploy](../m03-deploy-com-agno/as24-m03-a02-o-que-voce-precisa-saber-para-fazer-seu-deploy.md) · [Guia de Instalação e Configuração de Deploy com Agno](../m03-deploy-com-agno/as24-m03-a04-guia-de-instalacao-e-configuracao-de-deploy-com.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos! E o nosso objetivo aqui vai ser criar uma API utilizando o framework do FastAPI. Qual a razão para a gente estar fazendo isso? Da mesma forma que da última aula nós vimos uma parte da teoria de como funciona uma API, é importante a gente entender o framework que a gente vai utilizar para construir essa API. Agora, a gente já tem os conceitos em mente e para que a gente avance nesses conceitos, temos mais de um framework que a gente pode utilizar. Nesse caso, estamos escolhendo o FastAPI, mas para que vocês fiquem cientes, também existem outros frameworks em Python que também é possível construir APIs, que são o django e o flask.

**[00:53]** E esses outros dois frameworks podem ser utilizados, mas o FastAPI se mostra uma ferramenta ideal para a gente construir a nossa solução de forma performática e rápida, diferente das outras duas opções que temos. Para vocês entenderem, o django é um framework robusto, mais engessado, mas ele conta com diversos módulos e extensões que fazem dele uma espécie de framework full stack, você consegue construir desde o back-end até o front-end, já de forma bastante pré-moldada, é como se você fizesse uma casa pré-fabricada, onde as paredes já vêm prontas, o teto já vem pronto e você encaixa as peças.

**[01:49]** O flask, por outro lado, é bem mais versátil, ele é bastante utilizado para você construir protótipos, você quer testar alguma coisa, você quer construir projetos pequenos, MVPs, e aí ele traz a facilidade perante o django porque ele é bastante flexível, ele não tem o engessamento que o django tem. E o que o FastAPI tem de diferencial frente ao django e ao flask? Ele foi feito para ser uma API first, ou seja, ele foi pensado, desenhado e desenvolvido para atender as necessidades de ser uma API performática. E por que o FastAPI é um framework melhor do que os outros para a nossa aplicação?

**[02:37]** Porque o FastAPI traz, desde a sua concepção, um suporte ao assincronismo, ou seja, a gente consegue rodar de forma assíncrona tarefas e também ele tem uma validação de dados nativa também através do PyDentic. Esses dois pontos já são muito importantes, já diferenciam muito o FastAPI, mas um ponto ainda mais importante que dá destaque é a documentação automática. O FastAPI traz uma documentação, um Swagger, onde cada linha de código que você desenvolve passando os endpoints, ele já automaticamente cria essa documentação. Então, diferentemente do django e do flask, onde você teria que escrever a sua documentação, o FastAPI nativamente já atribui e mostra em tela a sua documentação nativamente através de um endpoint exclusivo que o framework fornece.

**[03:42]** E a nossa escolha é a FastAPI porque se você olhar lá na documentação do Agno, você vai ver que a própria Agno já escolheu o FastAPI para ser esse framework de construção de API. Tanto que na versão 2.0 do Agno, que eles trouxeram o AgentOS, eles aumentaram e deixaram muito mais robusta a documentação dos endpoints dos agentes. E isso a gente vai ver mais para frente. E aí a ideia é que vocês vejam aqui na prática como é rápido e fácil utilizar a FastAPI porque esse foi o intuito dela de uma implementação e de uma usabilidade muito diferenciada das outras para ser melhor e de fato mais rápida.

**[04:29]** Então vamos aqui iniciar o nosso projeto, vou abrir o terminal. E aí aqui no terminal eu vou dar um init no nosso projeto. Aí ele já adicionou algumas pastas, essa main aqui eu vou apagar. Vamos ver a versão do Python 3.13, podemos deixar. Aí aqui no uv vamos adicionar um venv, o virtual environment foi criado, ele sugere que a gente inicie o nosso venv desta forma. Ativamos o nosso venv. Então está aqui o módulo 3. Agora vamos começar a instalar as bibliotecas.

**[05:15]** A nossa primeira biblioteca a ser instalada vai ser o AddFastAPI. Outra biblioteca obrigatória é o uvCore. Vamos instalar essas duas libs. Vamos ver se a gente já consegue criar uma FastAPI aqui. Eu vou criar uma pasta chamada aula3. Nessa pasta eu vou criar um exemplo. Primeira coisa que a gente precisa é importar o FastAPI. Então ele já sugeriu, eu estou utilizando aqui o cursor, então se você já fez a aula de cursor ou já utiliza, você sabe que ele faz esse autopreenchimento aqui.

**[06:02]** Então eu vou aceitar até aqui o final. E aí veja que após importar o FastAPI, eu instancio a minha classe FastAPI aqui na variável app. E essa variável já vai servir aqui como decorator para eu chamar os meus métodos HTTP. Veja que agora faz muito sentido. Tudo que a gente viu lá na aula 1, onde eu aprendi os métodos, e aí eu sei o que significa o GET. Por quê? Porque eu quero passar para o meu cliente, eu como servidor, eu quero mostrar para o meu cliente qual é o método que ele tem que utilizar para chamar os meus endpoints.

**[06:55]** Então lembra que apenas barra é a nossa home, é o nosso root. Então ao digitar o endereço, barra, nada depois, ou seja, endereço e utilizar o barra, ele vai estar acessando o nosso diretório aqui, root. E o que a gente quer mostrar foi, e o que ele sugeriu é retornar aqui o dicionário com a mensagem hello world. Então esse hello world vai ser a nossa primeira interação. Veja que ele já está sugerindo aqui, e aí o uvcorn é uma biblioteca do Python que utiliza C para gerenciar e criar o nosso servidor.

**[07:46]** Então vamos utilizar esse uvcorn, e o fato de ele utilizar uma linguagem de tão baixo nível por trás dos panos é um dos motivos que faz a nossa aplicação ser tão rápida, usando o FastAPI, diferenciando das outras. Então ao utilizar o uvcorn, ele está sugerindo aqui que a gente utilize o método run da biblioteca uvcorn. 000 representa o nosso próprio endereço, a nossa máquina local aqui. Por quê? Porque a gente não tem um endereço de IP público para disponibilizar. E a porta, a gente vai escolher a porta 8000. Lembra que normalmente os sites fornecem a porta 443.

**[08:32]** Para essa aplicação a gente vai fornecer a porta 8000. Então se a gente vier aqui em uvrun e rodar na pasta ala 3 o exemplo 1, veja que aparentemente o nosso servidor já está de pé. Local host, vamos abrir essa página. E aí você veja que recebemos a mensagem Olá Mundo no formato que a gente disponibilizou, que é o dicionário. Então ele não tem aqui, mas o método seria http dois pontos, barra, barra, o endereço.

**[09:20]** Aqui também pode ser local host sem problema nenhum. A resposta é a mesma. E aí a barra que é o endpoint do main. Ah, mas tu falou que já acessava, já criava uma documentação automática. E cria. Se a gente digitar aqui barra docs, e essa visualização aqui a gente chama de Swagger, onde conseguimos visualizar todos os endpoints e os métodos que cada endpoint responde. Então veja que eu posso vir inclusive aqui fazer um teste. E veja que ao fazer a solicitação para essa URL, o servidor retornou um código que é 200, a gente viu que é aquele código de OK, está tudo certo, voltando a mensagem Olá Mundo.

**[10:18]** O que vai acontecer, o que aconteceria se eu tentasse digitar aqui um caminho, um endpoint que não existe? A gente espera receber o status 404 que é o status de não encontrado. Vamos fazer um teste aqui, se eu digitar livro, por exemplo, vamos ver, livro, veja que não foi encontrado. Essa é uma resposta que se a gente vier em inspecionar, viar em network, vamos rodar aqui novamente, veja que é 404, um código de não existente. Ah, mas e se eu tirar? Bom, se eu tirar, eu recebo um código 200 que é o código de tudo certo. E como que eu consigo agora dar uma popularizada aqui na minha FastAPI?

**[11:07]** Veja que como é simples quando eu quero mostrar para o cliente, eu o servidor quero mostrar para o cliente quem eu sou, o que eu faço, para que é aquela API. Então veja que na própria classe aqui do FastAPI, eu consigo, olha só, ele já deu a sugestão, FastAPI já respondeu, ele já montou aqui para mim, que eu acredito que está certo, todos esses argumentos aqui que ele está chamando são argumentos existentes. Eu não estava, eu não tinha nada dizendo o que era e para que servia essa API. Agora veja que ao introduzir aqui título, descrição, versão, se eu rodar novamente, e eu vou atualizar a página, a documentação começa a ser criada com poucas linhas de código, alguns argumentos.

**[12:10]** Eu já consigo começar a criar a minha documentação. Isso aqui é perfeito para a gente ter agilidade no trabalho, ter entregas rápidas e com pouca margem de erro, porque isso aqui é feito automático. E agora para a gente dar uma populada e começar a entender como nossos endpoints vão funcionar e como a documentação vai responder a eles, vamos criar uma nova rota aqui, que ela vai ser também, vai precisar do método GET. E aí a rota vai ser, pode ser essa aqui que ele está sugerindo mesmo, que é o Olá, e veja que agora eu preciso de uma variável. Antes eu precisava apenas chamar o Home, agora ele precisa de uma variável na rota.

**[13:02]** E aí na função eu vou precisar passar essa variável. E aí veja que agora eu criei esse endpoint, esse endpoint está aqui no decorator, que vai ser atribuído a essa função de ler e dar Olá para o nome, e a mensagem retornada vai ser Olá e o nome que for passado como variável. Vamos ver aqui na prática como isso funciona. Para não ficar fechando e voltando, porque essas alterações só acontecem quando eu pauso aqui, cancelo a execução e volto.

**[13:48]** Existe uma forma de a gente fazer isso, que é utilizar o reload. Para isso a gente precisa passar como uma string e falar que o nosso app está no arquivo exemplo. Deixa eu ver se eu já consigo passar aqui mesmo. Eu já consigo ter essa variável aqui escrita reload true. Então eu passo essa string dizendo que o meu app está dentro do arquivo exemplo 1 e cada vez que eu modificar esse código automaticamente ele já vai fazer as alterações lá na página. Da outra forma eu precisava ficar pausando o servidor e subindo o servidor para que ele funcionasse e as alterações fossem aplicadas.

**[14:37]** Agora vamos fazer isso novamente. Vamos voltar aqui no nosso localhost. Vamos olhar nossa documentação. Olha só. Olha a nossa documentação e quando a gente olha para a nossa documentação a gente consegue enxergar que aquele endpoint hello name como variável que a gente criou no código, ele automaticamente se criou aqui na nossa documentação. E se eu quiser testar o meu endpoint, veja que eu preciso passar o nome. E o meu nome vai ser Mike. Quando eu executo ele vai dizer Olá Mike. Poderia ser Olá João.

**[15:25]** E ele vai retornar Olá João. Ah, como é que eu vejo isso no navegador? Veja bem, esse método está aceitando uma variável que está no próprio link. Ou seja, a informação da variável eu estou passando no link da URL. Eu estou passando o request na própria URL. E veja que aqui ele já fornece como seria a minha URL, já com a variável adicionada. Então, se eu copiar essa URL aqui e vier aqui para o meu navegador, veja que o meu navegador entendeu o que eu estou solicitando, fez o GET e adicionou o João.

**[16:13]** Se eu quiser trocar aqui, eu posso botar o nome que eu quiser e ele vai retornar o nome que eu quiser. Então, Olá João, veja que se eu tirar João e chamar só Hello, não existe. Ele deu como não encontrado. Vamos ver isso com um inspecionário para ver o que está acontecendo. Aqui na comunicação com o nosso navegador, eu fiz aqui uma chamada e ele retornou um 404 de não encontrado. Agora, se eu colocar Mike, ele retornou 200, dizendo que está tudo certo. A requisição foi satisfeita e printada na tela.

**[17:00]** Então, vejam a importância de nós entendermos como a ferramenta funciona. E entendendo a ferramenta, a gente consegue enxergar as aplicabilidades para soluções que a gente deseja fornecer aos nossos clientes. E uma delas é o nosso agente de AUSA do Agno. Mas você também poderia construir aqui, utilizando o FastAPI, endpoints que retornam dados de uma base de dados. Por exemplo, inclusive para fechar aqui a nossa aula, eu quero mostrar para vocês uma documentação da API de dados do IBGE. Vamos pegar aqui no site do IBGE, vou pegar um dado aqui de, por exemplo, pode ser o de nomes.

**[17:50]** E aí vocês vão ver que existe a documentação daquela forma que a gente viu no nosso código, mas de forma mais simplificada. Aqui veja que a documentação está um pouco diferente, mas segue os mesmos princípios. Ela informa qual é o método que a gente pode utilizar, qual é o protocolo HTTPS. Fornece aqui o caminho, o endereço web para a gente do servidor. E a partir daqui nós temos o endpoint. Então vamos entrar aqui no Swagger das estatísticas do PIX.

**[18:37]** E vamos tentar fazer uma seleção aqui. Vamos utilizar aqui a estatística transação PIX. Vamos tentar utilizar esse aqui. Vamos botar uma data, ele solicita que seja em string. Vamos botar uma data aqui, sei lá, 1 de 8 de 2025. O JSON é ordenado? Não. TOP, vamos botar TOP 100 aqui, só para ver o que retorna. Veja que retornou um valor zero. Mas, porque provavelmente não tinha valores para essa data, mas o status aqui foi 200.

**[19:26]** Se a gente botar, sei lá, uma outra data aqui qualquer, vamos ver se ele retorna alguma coisa. Não retornou valores, provavelmente deve estar faltando alguma outra informação ali naquele de baixo. Mas nesse aqui, se a gente pegar por chave PIX, o que isso significa? Estoque da chave PIX do último dia do mês. Por participante, aberto por pessoa física, pessoa jurídica, tipo de chave. Então veja que foi retornado aqui, a gente fez um GET e ele retornou aqui um dicionário, uma lista de dicionários aqui com as informações.

**[20:12]** Então veja que a partir dos nossos exemplos básicos, a gente já consegue fazer leituras aqui, entender o que sites e APIs do governo aqui já quer passar pra gente e a gente consegue navegar por cada parte da documentação, entender o que é o parâmetro, o que é o endpoint, o que é o método utilizado. Então esse foi o nosso objetivo até então. Na próxima aula a gente vai fazer um exemplo um pouco mais robusto ali de como implementar e criar uma FastAPI. A gente vai utilizar o método POST e vamos colocar um pouquinho mais de detalhes no nosso exemplo pra gente fixar bem o conteúdo e entender bem esse framework.

**[21:01]** Até a próxima aula.

---

← [O que você precisa saber para fazer seu deploy](../m03-deploy-com-agno/as24-m03-a02-o-que-voce-precisa-saber-para-fazer-seu-deploy.md) · [Guia de Instalação e Configuração de Deploy com Agno](../m03-deploy-com-agno/as24-m03-a04-guia-de-instalacao-e-configuracao-de-deploy-com.md) →
