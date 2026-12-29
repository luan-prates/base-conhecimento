---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Trace"
aula: 6
titulo: "Adicionando o o Jaeger"
duracao: "13:26"
status: transcrita
conteudo_id: 1242
video_id: "5d9d396a-e445-43ec-a589-2f52b6a97053"
temas: []
---

# Adicionando o o Jaeger

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Trace](dp19-m03-instrumentando-trace.md)

← [Instrumentação Básica](../m03-instrumentando-trace/dp19-m03-a05-instrumentacao-basica.md) · [Adicionando Propagation](../m03-instrumentando-trace/dp19-m03-a07-adicionando-propagation.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, pessoal, então agora vamos começar aqui a visualizar melhor esses dados de trace utilizando o IEG. Então, vamos setar aqui o IEG no nosso ambiente com o Docker e adicionar ele também como um exporter na nossa aplicação, beleza? Então, vamos lá. Vou voltar aqui para a aplicação. da aplicação e da mesma forma que foi na nossa aula de métrica eu vou adicionar aqui o IEG aqui na nossa solução na no nosso com pose eu já tenho aqui a estrutura do IEG o com pouso já tem aqui eu já estruturei né aqui já vou só copiar aqui e no caso o que que eu vou fazer aqui eu vou adicionar esse cara tá e eu vou disponibilizar esse projeto depois para vocês no final desse capítulo vai ficar disponível aí para vocês esse projeto que a gente tá fazendo aqui com as métricas com três com log e tudo mais no final do capítulo vai estar aí para vocês. Então não precisa se preocupar aqui com o Jäger e nada disso. Ponto muito importante.

**[01:08]** Aqui o Jäger ele está sendo utilizado como um laboratório. Ele é essa imagem que a gente chama de All-in-One, que é tudo em um. Onde eu vou executar aqui o Jäger da forma mais simples possível, utilizado para desenvolvimento e teste de conceito, para prova de conceito. Então, não utiliza esse setup em produção. Não utilize esse setup em produção. Isso aqui é muito importante. Isso aqui tem fim didático. Se você quiser saber mais sobre e é set up do IE em produção no cronaca o bernet se por aí vai cara é curso de IE lá eu mostro como fazer utilizando o Helme e tudo mais então aqui o objetivo é fim didático, certo? Então, eu vou adicionar aqui o IEG.

**[02:06]** E, além disso, eu preciso adicionar também aqui o exporter para trabalhar com o IEG. O IEG tem uma vantagem. O IEG já tem suporte ao protocolo do OpenTelemetry, o OTLP, que é o protocolo de comunicação padrão do OpenTelemetry, onde é utilizado também para o Collector. Mas a gente depois vai falar sobre o OpenTelemetry Collector, mas como ele já tem aqui a implementação do OpenTelemetry protocolo, o protocolo do OpenTelemetry, eu vou utilizar ele direto. Então, na verdade, aqui eu vou adicionar o exporter do próprio OpenTelemetry protocol, do protocolo do OpenTelemetry.

**[02:59]** Então, eu vou executar aqui o pip install open telemetry, open telemetry, traço exporter, traço otlp. Vou executar aqui, ele vai instalar, ok? E aí, eu já vou adicionar isso lá no requirements, na pip freeze botar aqui no src requirements, beleza e aí ele vai adicionar aqui ó lá, tá aqui cadê, cadê, cadê, cadê, aqui ó esse carinha aqui e aí, agora eu só vou adicionar aqui no meu código também essa configuração então junto aqui com o console exporter e o batch spam processo eu vou botar aqui também um from open telemetry aqui no caso não é ier não eu vou colocar aqui no caso exporte o tlp. Pronto.

**[04:10]** http vou botar aqui http poderia ser com já rpc também mas eu vou botar aqui o otlp spam export certo e aí agora que que eu vou fazer eu vou adicionar aqui na o meu end point eu poder me comunicar aqui com o i, aí eu vou colocar aqui OTLP endpoint, certo? Vou botar aqui pegando a variável de ambiente, e aí eu vou botar aqui o endereço, IEG 4318V13.

**[04:56]** Da onde que eu tirei essa URL? Aqui o IEG, o nome IEG, é porque eu estou declarando aqui ele como IEG. Eu vou utilizar a porta 4318 porque a porta http se fosse grpc seria 43 17 e aí eu vou botar aqui barra ver um barra três certo esse aqui vai ser o endpoint que eu vou enviar as informações utilizando o otlp exporter, e aí agora aqui embaixo, onde eu tenho aqui adicionando o span processo o que eu vou fazer? Eu vou adicionar mais um aqui eu vou ter, vou até botar aqui separado, o processor do console, certo?

**[05:44]** E aí aqui embaixo eu vou botar o processo do otlp certo E aí aqui eu vou botar também como um bet spam processo E aí eu vou utilizar aqui o spam export eu declarei aqui em cima da mesma forma que eu fiz aqui do console, só que aqui eu tenho que passar o endpoint, que é o endereço que eu vou enviar as informações. E aí aqui no caso, eu tenho o adspam processo, que eu vou botar aqui o console, e aí aqui eu vou adicionar também o otlp, dessa forma aqui, ok? Se eu quisesse tirar aqui o console, eu poderia, tá? Poderia tirar aqui sem problema nenhum.

**[06:30]** Eu vou deixar para vocês poderem ver depois, consultar, dar uma olhada, testar aí depois sem problema. Eu vou até fazer melhor. Eu vou deixar aqui comentado e aí quando eu subir o código, ele fica aí disponível para você assistir, para você alterar aqui caso você queira, beleza? Ok, então adicionei aqui, agora vamos subir aqui novamente o projeto, vamos rodar aqui o Docker Compose, cadê? Docker Compose Up, menos D, Build, Vou dar aqui o docker-compose. Cadê? Docker-compose-up. Menos D. Build. E aí ele vai construir de novo a imagem e vai subir o IEG. Deixa ele fazer o processo. Está executando o install novamente.

**[07:15]** E aí beleza. Olha lá. Ele está criando. Ok. Vamos só conferir aqui. Compose. PS. Está tudo rodando. Tudo certo. conferir aqui com o pose PS, está tudo rodando, né, tudo certo, e aí agora vamos verificar aqui, né, a aplicação de novo, aqui o A, aqui o B e aqui o C, agora vamos conferir também o IEG, e aí eu vou ver aqui localhost pegar aqui a porta nunca lembro nunca lembro que o nome da porta essa aqui ó 16 é 686 certo 16686 E aí aqui ó beleza criei aqui o IEG, né? O Jäger, ele tá aqui. E se eu verificar aqui agora o Jäger, né?

**[08:08]** Ver aqui, ó, ele foi criado com sucesso e ele tem aqui o service Jäger All-in-One, né? Que é ele mesmo, né? Ele tá pegando as informações dele mesmo. E aí eu posso ver aqui, ó, Find Traces. Ele vai mostrar os traces do próprio IEG. Certo? Aqui, todos os traces que foram criados nessas chamadas aqui do IEG. E aí, eu posso clicar aqui e ver as informações. No caso aqui, ele tem só esse spam aqui. Certo? Mas agora, vamos fazer o seguinte. Vamos fazer a chamada aqui no meu microserviço, aqui no meu app telemetria, e verificar ele fazendo a criação dos spans.

**[08:56]** Para isso eu vou vir aqui, teste request, send request, e aí, beleza, passou aqui, A, B, ok, e aí, agora, se eu vir aqui, ó, A, B, ok e aí, agora se eu vir aqui, se tudo deu certo, eu vou abrir aqui, ó olha lá, ó, beleza ele tem agora o service app A e o service app B, ele não tem o app C por quê? Porque o app C eu não coloquei aqui ainda, então aqui, ó app A, se eu botar o find trace, olha lá que maneiro. Olha só que foda. Eu tenho aqui, né, o meu trace, o trace aqui que eu criei a requisição. E aí, se eu abrir aqui, ó, inclusive me mostra aqui atrás, ó, tem aqui, ó, dois spans. Se eu entrar aqui, ó, ah, ó, eu tenho o Process Request e eu tenho o Send Request.

**[09:47]** E aí aqui, em cada um desses Spans, eu tenho as informações. Eu tenho o Cephs Version, eu tenho aqui a linguagem, eu tenho aqui o Open Telemetry, eu tenho aqui todas as informações da minha chamada aqui do spam. E aí, esse aqui é qual? É o Process Request, é o main, é o principal. Aqui dentro, você vê que aqui eu tenho também o Send Request, que é o child, que é o filho. Ele mostra aqui as informações aqui também. Então, eu consigo visualizar um spam dentro do outro da mesma forma que eu mostrei só que com a estrutura de Jason só que aqui eu vejo de forma visual se eu fizer uma outra chamada aqui ó se eu chamar aqui novamente com send request ele vai aparecer aqui se eu der aqui um refresh, olha lá ele vai mostrar aqui no caso ele mostra um só, mas vamos lá, espera aí vou botar aqui, agora foi ele estava me enviando as informações aqui eu tenho um request e aqui eu tenho outro request, eu tenho um trace e eu tenho outro trace inclusive ele mostra aqui a diferença de um para o outro.

**[11:08]** Ele mostra aqui a duração de cada um. 70 milissegundos e o outro 43 milissegundos. E se eu vir aqui o serviço... Espera aí. Aqui eu só tenho a operação. Aqui o service, o app B. Se eu vir aqui o find trace, eu tenho aqui o B também. O B, como o B não chama ninguém, se eu olhar aqui na configuração, o B não chama ninguém, o app destino não chama ninguém, ele não entra aqui na criação do outro spam. Deixa eu fechar aqui, ele não entra. Aqui, o app destino está vazio, ele não cria aqui o outro spam, né, deixa eu fechar aqui, ó, ele não entra, aqui, ó, o app destino, ele tá vazio, né, ele não cria aqui o outro spam, porque ele não chama ninguém, né, ele só processa a informação, então aqui, ó, né, ele só tem esse primeiro spam, só que, o que que acontece, a gente tem um problema aqui. Qual é o meu problema aqui nesse cenário?

**[12:05]** Eu falei que quando a gente trabalha com o Trace, a vantagem de utilizar o Trace, o objetivo é pegar todo o fluxo, toda a requisição passando por todos os microserviços, mostrando os spans do primeiro microserviço, da minha aplicação, e aqui das outras aplicações que vai passando o fluxo. E aqui, no caso, a gente não tem isso. Aqui, eu não tenho isso. Por quê? Porque o que faltou aqui? Faltou ter o correlation ID, ter o meu ID que simboliza todo esse fluxo, ter o ID sendo enviado do meu serviço A para o B, o meu microserviço B aqui entender que esse trace, esse fluxo, ele já foi criado para ele poder pegar a informação do trace principal e inserir aqui para poder fazer o casamento entre todos os spans, colocar tudo no mesmo trace. E aí, para isso, o que eu vou fazer? Eu vou utilizar o propagation, que vai propagar essas informações, a informação do meu correlation ID. Então, vamos fazer isso agora.

---

← [Instrumentação Básica](../m03-instrumentando-trace/dp19-m03-a05-instrumentacao-basica.md) · [Adicionando Propagation](../m03-instrumentando-trace/dp19-m03-a07-adicionando-propagation.md) →
