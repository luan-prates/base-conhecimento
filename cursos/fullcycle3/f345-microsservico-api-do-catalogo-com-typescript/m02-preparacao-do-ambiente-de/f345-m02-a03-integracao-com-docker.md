---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Preparação do ambiente de desenvolvimento"
aula: 3
titulo: "Integração com Docker"
duracao: "09:58"
status: transcrita
conteudo_id: 13753
video_id: "ea4d4937-73c0-4963-9e17-7da7af80f32e"
temas: []
---

# Integração com Docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Preparação do ambiente de desenvolvimento](f345-m02-preparacao-do-ambiente-de.md)

← [Criando projeto](../m02-preparacao-do-ambiente-de/f345-m02-a02-criando-projeto.md) · [Integração com Dev Container](../m02-preparacao-do-ambiente-de/f345-m02-a04-integracao-com-dev-container.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos aqui no nosso API do catálogo. Agora vamos adicionar ali a configuração de Docker, que a gente vai desenvolver o nosso projeto todo dentro de um container Docker, como a gente fez lá no nosso primeiro microserviço. Nós vamos usar, a princípio, eu vou deixar esse asterisco aqui, porque vão ter muitas novidades em relação a como a gente vai trabalhar com o Docker e a ferramenta chamada de testcontainers, que vai mudar um pouquinho do nosso ambiente. A princípio vai ser idêntico lá do primeiro microserviço. Então, nós vamos copiar a configuração e rodar aqui tudo bonitinho. Eu não vou trabalhar com o DevContainer nessa aula, só vou criar a configuração do Docker e deixo aí você decidir o que você quer usar, mas a gente vai recomendar a utilização do DevContainer.

**[00:47]** Então, bora lá. Para ficar bem claro o que eu estou fazendo, eu vou pegar aqui o meu projeto. Cadê o meu projeto? Está aqui. Vou até tirar essa parte. Toda a questão das imagens que eu utilizei, literatura recomendada, está tudo dentro do código-fonte. Então, a gente vai pegar o Docker Compose e o Dockerfile. Depois a gente pode copiar mais coisas. Então, vamos copiar esses dois para cá. Pronto. Para deixar bem claro isso que eu tenho utilizado nos meus projetos, vou colocar aqui Dockerfiledev porque depois a gente vai ter o project, então fica bem claro.

**[01:39]** Eu vou deixar esse Docker Composedev aqui dessa forma, apesar que aqui no outro projeto a gente tem aqui um Docker Compose principal, mas a gente vai utilizar o DevContainer, então a gente vai ter um de teste e um de dev também. Então, vou sempre prefixar. Então, aqui eu vou desseparar o MySQL. Wrapped MQ eu também não vou ter. Observabilidade, nós podemos deixar o Filebit Collector aqui com essa configuração. Tenho já a configuração do host docker internal.

**[02:25]** Essas duas aqui de datas, acho que a gente não vai precisar disso. Vou remover. Então, aqui eu vou fazer diferente. Vou falar que o Dockerfile vai ser dockerfile.dev porque eu estou apontando o Dockerfile separado e o contexto é ponto para ele poder pegar aqui da própria... Na verdade, quando o contexto é ponto, eu não preciso passar, posso omitir. A porta, apesar de dentro do container estar rodando a 3.000, vou colocar fora 3.001 porque a outra aplicação já está utilizando 3.000. Eu só posso ter um processo alocado em uma porta. O volume já está ok. Então, é exatamente isso. Aqui no Dockerfile, eu não vou fazer mudança nenhuma. A única mudança vai ser o 21.7.1.slim, que é a versão do Node mais atualizada.

**[03:19]** E aqui, é importante que a gente tenha o CLI devidamente compatível. Tome cuidado com isso. Tirou o projeto com o CLI 10.3.2. Então, eu vou fixar exatamente essa versão aqui para a gente não ter nenhum tipo de surpresa. Então, ok. Vamos fazer essa primeira configuração. Vamos rodar. Nesse caso, eu vou ter que sempre fazer com o "-f", para poder rodar esse projeto. Então, vamos fazer aqui o docker-compose up. E ele já vai dar um erro logo de cara porque eu não tenho aqui o start.sh. E voltando aqui para o nosso projeto, no start.sh, bom que a gente não tem outras configurações, porque isso aqui é para dev.

**[04:15]** Então, eu vou acabar colocando aqui um ponto docker. Aí, joga esse arquivo lá para dentro. Aí, aqui eu vou colocar um start.dev também. Deixar mais claro isso aqui. E aqui, start.dev. Aí, obviamente, ele deu o erro ali. Então, eu tenho que fazer um chmod no arquivo. Que vai executar direto, senão a gente vai ter problemas. E eu posso fazer, na verdade, devo fazer, usando a minha NodeMods, e deixar que ele gere a NodeMods dentro do próprio container.

**[05:02]** A NodeMod já está sendo gerada. Vai ser bem rápida, porque eu já tenho o lock. Então, aqui eu posso fazer o mesmo comando novamente. É normal esses comandos ficarem maiores. A gente não tem que se importar, porque tem um... Se acostumar sempre a fazer um Docker Compose Upgrade, use makefiles, tá? Pode criar um makefile aqui na raiz. Se quiser, depois eu crio uma aula para vocês. Pode criar um makefile para fazer os comandos com makerun, alguma coisa, esses comandos se tornam menores. Então, vamos fazer aqui um app-bash, por enquanto. Depois a gente vai acabar... O que ele deu? O que ele mostrou aqui? Ah, sim!

**[05:49]** A partir de uma versão do Docker Compose, eu não preciso mais do version. O version é obsoleto, ele vai conseguir lidar. Então, eu já posso remover isso aqui também. Então, vamos executar aqui npm start 2.dev. E ele... Parece que ele deu erro. Aparentemente, sim. Vamos fazer o npm install direto aqui. npm run start 2.dev. Pronto. Mas acontecem erros aí na hora de fazer a instalação, alguma questão de internet, enfim.

**[06:37]** Então, deixa eu abrir aqui uma aba para que a gente possa testar. Oxi, não pode 3.001. É isso que a gente precisa, tá? Então, essa aqui é a configuração básica de Docker que você pode usar em outra IDE, pode usar aqui no VSCode se você não quiser trabalhar com o DevContainer também. Então, você está bem livre para isso. Mas eu já avisei que, como você já viu no módulo anterior, o DevContainer só vai trazer vantagens. Mas a gente vai acabar colocando aqui um outro camaradinha para teste. Isso aqui vai nos ajudar mais à frente em relação ao TestContainer, tá? Inclusive, o VSCode analisa umas coisas estranhas aqui. Não sei qual extensão que ele está olhando.

**[07:26]** Eu vou ter... Eu posso ter um Docker Compose para vários ambientes. Por que que a gente quer um Docker Compose para vários ambientes? Por que que a gente está fazendo dessa forma? Eu acho que você já vai entender a ideia. Quando eu estou falando de desenvolvimento, eu estou falando de levantar o container do Node, levantar o container do LogicSearch, levantar o container do Kafka também para poder brincar com o consumidor. Então, eu levanto ali tudo que eu acabo necessitando para poder rodar aquele projeto, testar no browser, enfim, para poder brincar com ele. Mas, em muitos momentos, a gente vai acabar trabalhando, às vezes, dias, horas, só testando. E aí, como nós vamos usar esse TestContainer, porque ele vai gerenciar a criação dos containers, eu vou precisar apenas do app.

**[08:17]** Então, é justamente para a gente poder usar menos recursos da nossa máquina. Porque se eu estou só testando a aplicação, eu preciso usar apenas o app. Se eu estou só testando a aplicação, eu posso não rodar, porque com o Kafka vai ter várias coisas. Eu tenho o Kafka Connect, tenho o próprio Kafka, tenho o Zookeeper, tenho a aplicação administrativa. Claro que dá para usar profiles, a gente tem várias opções para você poder rodar somente alguns containers, mas a gente vai conseguir apenas rodar o Node. Ah, mas aí eu quero mudar lá, quero testar a minha aplicação. Beleza, então, você roda outro container para poder subir tudo. Com o Docker, a gente consegue fazer essas mudanças. E essa mudança de um ambiente para o outro aqui, ela é normal.

**[09:08]** E eu estou incomodado aqui com o VS Code me trolando com esses services aqui. Talvez por conta de teste ele está pegando alguma coisa. A gente vai ver isso mais à frente, vai ficar mais claro. E a gente vai configurar o DevContainer na próxima aula. Você vai ver que a gente consegue fazer uma separação desses ambientes ainda de uma forma fácil, integrada com a própria IDE. Mas esteja livre para poder usar o que você quiser no final das contas. Se quiser desenvolver rodando o terminal dessa forma, você está usando o Bash, está perdendo muita coisa, mas você está usando o Docker pelo menos. Então, essa aqui é a configuração básica que nós precisamos, pessoal. Show de bola. Então, vamos continuando a nossa saga e a próxima tem o DevContainer. É isso aí.

**[09:56]** E até a próxima.

---

← [Criando projeto](../m02-preparacao-do-ambiente-de/f345-m02-a02-criando-projeto.md) · [Integração com Dev Container](../m02-preparacao-do-ambiente-de/f345-m02-a04-integracao-com-dev-container.md) →
