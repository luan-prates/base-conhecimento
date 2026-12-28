---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Criando aplicação Nest"
aula: 1
titulo: "Organizando módulos e providers"
duracao: "09:44"
status: transcrita
conteudo_id: 15051
video_id: "2cb3c0a4-7e06-48fe-8653-982914410df1"
temas: []
---

# Organizando módulos e providers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Criando aplicação Nest](f345-m10-criando-aplicacao-nest.md)

← [Camada de aplicação do Video](../m09-camada-de-aplicacao-video/f345-m09-a03-camada-de-aplicacao-do-video.md) · [Criando ConfigModule](../m10-criando-aplicacao-nest/f345-m10-a02-criando-configmodule.md) →

## Transcrição

**[00:00]** Salve, dessa beleza? Continua essa saga aqui na nossa API do catálogo. Eu reservei esse capítulo para que a gente possa configurar agora o projeto Nest. Nós vamos fazer como nós fizemos no último micro serviço. Nós vamos ter ali a pasta Nest-modules e criar os módulos ali para a parte de categoria, cast member, gênero e vídeo. Então, nós vamos configurar essa aplicação Nest, deixar aquela configuração das variáveis de ambiente, como nós já vimos no microserviço anterior pronta, e também a questão do Elasticsearch para aí a gente poder começar a trabalhar com a captura dos eventos porque o consumidor vai acabar exigindo algumas coisas ali do próprio Nest, tá?

**[00:46]** Então, eu já fiz aqui a criação dos módulos, é no mesmo molde que eu fiz no microserviço anterior. Então, nós vamos ter o módulo de Categories, Cast Members, Genres e Vídeos. Em cada módulo que está aqui na pasta Nest Módulo, eu peguei, criei o arquivo do módulo, eu vou falar sobre isso aqui, deixa eu fazer uma coisa aqui, a gente já vai falar sobre esse for root e esse for feature também, mas tem aquele arquivo de providers que é basicamente colocar as dependências, então tem o repositório do Elasticsearch que fica aqui nesse central, mas tem o serviço com o nome se eu precisar utilizar, e veja só que a gente tem aqui aquele ElasticsearchService que a gente usou lá atrás mas agora nós temos que ter um uma inicialização dele, aí vem os casos de uso, cada caso de uso tem as suas dependências, a gente já fez isso aqui bastante, enfim.

**[01:54]** A ideia é justamente essa. Mas aqui já vamos falar agora desse for root e for fit. Pegando o caso do gênero e do vídeo, nos casos de uso de salvar vídeo caso do gênero e do vídeo, nos casos de uso ali de salvar vídeo, salvar gênero, nós vamos precisar dos relacionados para poder consultar se os IDs que a gente está recebendo existem na nossa base de dados. Então, nós podemos trabalhar de uma outra forma, mais elegante ainda do que a gente fez no microserviço anterior. Vamos pegar o caso aqui do gênero que depende ali de... Ele depende de categoria do repositório, né? Aqui no salvar, a gente tem que passar a dependência. No módulo anterior, nós tínhamos colocado aqui o arroba mod com importes passando categories mod.

**[02:54]** Mas quando você começa isso aqui, vem baseado no seu contexto. Não significa que essa forma que eu estou colocando aqui que você tem que fazer, mas é importante que a gente conheça. Provavelmente você já viu muito o uso de for root e for fit, nós já falamos disso também durante toda essa nossa saga, mas vai acontecendo que com o crescimento dessa aplicação, você vai tendo necessidades diferentes desse módulo quando ele é plugado, quando ele acaba de ser plugado aqui no AppMod, e quando ele precisa ser reutilizado em outros módulos. Porque, vamos pegar o caso aqui do CategoriesMod, por exemplo, do CategoriesModule, por exemplo, aqui no forRoot eu poderia ter, na verdade a gente vai ter, né, parte de Controllers, porque o AppModule vai carregar esses Controllers e vai disponibilizar ali as rotas para que essa API seja acessível. Agora, no forFeature, importar um Controllers é desnecessário porque a gente não vai usar um controllers no outro módulo.

**[04:09]** Então a gente pode ter pequenas diferenças ou às vezes diferenças significativas entre o que eu vou exportar lá para o módulo root e para outros módulos submódulos. Então essa separação aqui é legal, poderia até se eu quisesse, como isso aqui está igualzinho, poderia colocar isso em uma variável para não ter que ficar duplicando, enfim, aí vem outros refinamentos, mas o ponto é que a gente usa então o for fit aqui dessa forma, e no app mod então cada um deles tem for root a gente deixa de usar o decorator o decorator vem como um modo padrão pra poder facilitar a vida, muitos módulos vão ter decorator mas isso aqui é o padrão que a comunidade criou inclusive eu acho que esse aqui do divide eu acho que eu não tinha refatorado, né?

**[05:07]** Se bem que o divide não está sendo importado em nenhum lugar, então deixa o divide aqui por enquanto como uma lembrança. Eu poderia refatorar ele também, né? Show de bola. Então aqui no caso do video module, tá vendo que ele tá importando os três for feature, que gente vai rodar agora a parte de dev aqui, porque nós vamos ficar levantando a nossa aplicação para ver se está tudo ok.

**[05:55]** Então, vai ser interessante ter o Elasticsearch já rodando, porque aqui na parte de dev não tem o Elasticsearch. Então, algo que eu já vou fazer aqui, eu vou voltar para o meu catalog no meu WSL. Quando eu faço isso aqui, obviamente ele vai destruir os containers, estou aqui com o Docker Desktop, mas ele vai demorar um pouquinho. Inclusive tem esse container aqui do Logic Search que ele vai ficar solto aqui por causa do teste container, então mata ele também. Então, agora eu vou fazer aqui um Open Folding Container, eu vou levantar a parte de dev que a gente já tinha levantado lá pra trás e obviamente quando eu rodar o npm start dois pontos dev ele vai dar erro e é pra dar porque eu não configurei ainda o Elasticsearch, a gente não configurou o que tem que ser configurado mas eu só quero ver se ele vai mostrar algum outro erro depois de a gente ter feito aqui a configuração dos quatro módulos. Então, deixa eu só ver se os containers subiram certinhos aqui. Então, eu tenho o Kibana, Elasticsearch e a minha aplicação. Então vamos fazer o npm run start dois pontos dev. Pronto. Então era justamente esse erro, eu queria que ele desse aqui, ele já foi logo na categoria ali, a gente não tem esse elasticsearch server, então a princípio está ok.

**[07:48]** ele acabou mostrando aqui um errinho em relação a que... A gente fez um search by criteria. Essa aqui é a questão de aulas tinha feito outro exemplo vou acabar fazendo aqui só pra ele não ficar chiando que é importante que a gente sempre rode sabendo que as tipagens estão ok, então é bom fazer essa mudança aqui na frente de vocês pra evitar qualquer questão isso aqui é excelente que ele tá dando erro o erro que ele tava mostrando é por conta que a gente tinha tirado, não tinha nem lembrado disso, a pasta aulas ali da compilação do TypeScript para não ter nenhuma surpresa.

**[08:53]** E aí isso aqui está no slint e ele está tentando forçar com que a gente acrescente lá. Então no arquivo aqui da raiz, no ignore patterns, eu acrescentei o arquivo para ele deixar de pentelhar. Eu só quero que ele dê os erros em relação ao Elasticsearch mesmo e desconsidera aquela pasta ali. Então ele começou a criar a aplicação aqui e deu os problemas. Então nós temos os nossos módulos com os providers, não tem controller, não tem nada. Nossos módulos com os providers, não tem controller, não tem nada. Não tem por que a gente criar isso aqui do zero. Já está pronto aqui e conectado com o app mod. O que a gente vai fazer agora é justamente conectar ali o Logic Search, colocar aquele config mod para funcionar. Aí a gente já fica mais livre para poder trabalhar com Kafka. Então vamos continuar nossa saga. É isso aí.

**[09:43]** E até a próxima.

---

← [Camada de aplicação do Video](../m09-camada-de-aplicacao-video/f345-m09-a03-camada-de-aplicacao-do-video.md) · [Criando ConfigModule](../m10-criando-aplicacao-nest/f345-m10-a02-criando-configmodule.md) →
