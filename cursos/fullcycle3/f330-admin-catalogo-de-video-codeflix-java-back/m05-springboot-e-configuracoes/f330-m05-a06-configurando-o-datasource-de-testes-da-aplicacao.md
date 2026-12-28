---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Springboot e Configurações"
aula: 6
titulo: "Configurando o datasource de testes da aplicação"
duracao: "07:02"
status: transcrita
conteudo_id: 8412
video_id: "beb7f257-1ab0-4cca-8a0e-302ddf15712d"
temas: []
---

# Configurando o datasource de testes da aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Springboot e Configurações](f330-m05-springboot-e-configuracoes.md)

← [Configurando o datasource de dev da aplicação](../m05-springboot-e-configuracoes/f330-m05-a05-configurando-o-datasource-de-dev-da-aplicacao.md) · [Configurando o datasource de produção a aplicação](../m05-springboot-e-configuracoes/f330-m05-a07-configurando-o-datasource-de-producao-a-aplicacao.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada, a gente configurou a aplicação para se conectar no ambiente de desenvolvimento, no ambiente development, com um MySQL que está rodando em algum lugar, que no caso é a nossa máquina local através do Docker. Na aula de hoje, eu vou ensinar pra vocês a configurar o banco de dados em memória que utilizaremos no teste. O porquê disso? Porque o teste, hoje, a gente já tem até ferramentas como o testcontainers, que mais pra frente eu vou gravar uma aula também utilizando e mostrando pra vocês como é que funciona, mas ainda não é tão comum, você vai ver na maioria das empresas utilizando um banco de dados em memória pra testar, e normalmente a gente usa o H2, que é basicamente, ele implementa vários comportamentos de vários bancos diferentes, como Postgres, Oracle, MySQL, e aí a gente usa esse cara, essa biblioteca, ao invés de ter que realmente conectar com um MySQL rodando em algum lugar. Então, é muito mais rápido e menos trabalhoso. Quando vai executar o teste, o Spring sobe o H2 em memória, a gente utiliza esse banco de memória e depois a gente droppa toda essa informação sem que a gente tenha que ter alguma infraestrutura à parte. É muito comum essa solução no mercado. Então, vamos lá, o que a gente precisa fazer? Primeiro a gente tem que ir no build.gradle e a gente vai adicionar uma nova dependência, que é a dependência justamente do H2. Então, a gente vai vir aqui embaixo e adicionar aqui, como um testruntimeonly

**[01:41]** com .h2database H2. Então, esse cara aqui já vai trazer pra gente, no ambiente de teste, no classpath de teste, o H2 e a gente vai começar a poder utilizar. Para isso, a gente precisa vir aqui em resources e a gente vai criar um novo YAML, que é uma configuração específica pra quando a gente rodar a aplicação com o profile de teste. Então, vamos vir aqui, eu vou criar um novo arquivo aqui, application-test.yaml. Beleza, e aí o que que a gente vai colocar aqui nesse application-test? Nesse cara, a gente não vai ter como reutilizar, a gente vai ter que sobrescrever o data source do Spring, porque a gente vai configurar algumas outras coisas aqui nele, como, por exemplo, o driver class name. Então, eu copiei com ele aqui um snippet, mas eu vou explicar passo a passo cada um. Então, lembra desse Spring data source? Nesse cara, a gente tem o nosso application, a gente configurou aqui o Spring data source. Mas, por padrão, aqui o Spring interpreta como MySQL, e aqui agora a gente não tá usando mais o MySQL, a gente tá usando o H2. Então, a gente precisa dizer que o driver que a gente vai utilizar é o driver do H2. Aqui a gente tá passando a senha e o username, root12456, aqui é indiferente, e a URL também muda. A URL agora, a gente tá apontando pra um H2, e a gente tá dizendo que o H2 vai ser em memória, por isso que

**[03:23]** tem esse memo aqui. A gente também pode utilizar o H2 como uma persistência num arquivo. Eu até deixei um comentário aqui do lado, vou quebrar a linha pra vocês enxergarem, é possível persistir em um arquivo, alterando de main, admin test, para file 2.h2dev, o local do arquivo. Ele vai passar a persistir no arquivo, ao invés de deixar apenas em memória. Mas aqui é indiferente, então aqui é o nome do nosso schema, e a gente tá dizendo pro H2 que eu quero que ele execute no modo MySQL e database to lower igual a true. Então, aqui a gente configurou que o ambiente de teste ele vai usar esse H2. Aí a gente tá dizendo aqui pro JPA pra ele fazer um defer data source initialization, então ele não vai iniciar o data source agora, ele vai iniciar mais tarde. E a gente tá dizendo também aqui pro Spring configurar pra gente o H2 e habilitar o console. O que que é esse console? Esse console é pra que a gente consiga abrir o browser e ver as informações, como se fosse um workbank do H2. E a gente tá falando aqui em qual path que é, que no caso é um path barra H2. Quer ver como é que funciona? Pra vocês verem como é que funciona isso aqui, eu vou fazer o seguinte. Ao invés de usar esse cara, ao invés de deixar como test runtime only, por hora, eu vou colocar como implementation. E aí eu vou subir a aplicação aqui, vamos vir aqui no main, e ao invés de ser development eu vou colocar test. Ou seja, a gente vai subir a aplicação no profile de teste. Então ela tá subindo

**[05:06]** aqui. Beleza, ela subiu, ele até adicionou um log novo, tá vendo? Ele configurou o H2 console em barra H2. E se a gente vier aqui no navegador, deixa eu abrir uma aba e trazer pra cá. E vier entre localhost 8080 H2, ele vai abrir o console embedado, que a senha é 123456, como a gente configurou. Se a gente der um connect, a gente vai entrar aqui, aí tem os esquemas, tem tudo aqui, as configurações padrões do próprio banco, users. Então a gente já começa a ter um banco de dados. No caso é um H2, isso aqui normalmente a gente acaba nem utilizando, porque justamente a gente só usa o H2 pra teste. Então deixa eu voltar ela aqui, então vai ser voltar pra test runtime only. E agora a gente já começa a ter um banco em memória quando for executar o teste. Inclusive a gente até pode executar o teste aqui, e vamos executar o main da nossa aplicação e vamos colocar ela como profile test. Deixa eu copiar aqui esse cara, só que aqui a gente vai setar o active profile para test, e aqui a gente volta pra development. Então ao executar esse teste, ele vai subir o Spring, setando o profile para test, então profile test, deixa eu colapsar aqui, e ele configurou o H2, então o nosso banco em memória já

**[06:51]** está pronto para ser utilizado em todos os nossos testes integrados. Combinado? Espero que vocês tenham gostado, e por hoje é isso. Até logo.

---

← [Configurando o datasource de dev da aplicação](../m05-springboot-e-configuracoes/f330-m05-a05-configurando-o-datasource-de-dev-da-aplicacao.md) · [Configurando o datasource de produção a aplicação](../m05-springboot-e-configuracoes/f330-m05-a07-configurando-o-datasource-de-producao-a-aplicacao.md) →
