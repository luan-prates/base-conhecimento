---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Springboot e Configurações"
aula: 5
titulo: "Configurando o datasource de dev da aplicação"
duracao: "08:27"
status: transcrita
conteudo_id: 8411
video_id: "7845208a-f6fe-4566-802e-cbba3351d342"
temas: []
---

# Configurando o datasource de dev da aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Springboot e Configurações](f330-m05-springboot-e-configuracoes.md)

← [Rodando mysql local com docker](../m05-springboot-e-configuracoes/f330-m05-a04-rodando-mysql-local-com-docker.md) · [Configurando o datasource de testes da aplicação](../m05-springboot-e-configuracoes/f330-m05-a06-configurando-o-datasource-de-testes-da-aplicacao.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada eu mostrei pra vocês como subir o MySQL local utilizando o Docker. E na aula de hoje a gente vai modificar, configurar a nossa aplicação para que ele se conecte ao MySQL. Então, a gente vai começar a introduzir o Spring Data JPA aqui dentro da nossa aplicação. Então, vamos lá. Vamos primeiro vir aqui no build.gradle. Então, a gente vai ter que incluir as dependências aqui. As dependências 1 do driver, que vai ser o driver do MySQL, que é a implementação aqui do Java, que implementa a especificação de comunicação com o MySQL. Então, esse é o driver.

**[00:45]** E a gente vai utilizar este carinha aqui, MySQL Connector. E a gente nem precisa especificar a versão, porque o próprio Spring Boot já faz para a gente. Então, MySQL, dois pontos, MySQL Connector Java. Aqui você vai ver como Implementation, por conta que a gente vai utilizar o Flyway depois, mas também é bastante comum você ver apenas como Runtime Only nos projetos, porque esse cara normalmente fica usado quando a gente vai executar. Mas é diferente, vamos deixar aqui como Implementation. E o que mais a gente precisa? A gente precisa do configurador do Spring, do Starter do Spring, que configura o Spring Data JPA.

**[01:30]** Esse cara é o cara que a gente vai utilizar. O Spring Data JPA é uma biblioteca do Spring que facilita a comunicação com as administrações Spring para persistir informação. Então, ele implementa o Repository Pattern e ele é basicamente um Toolset para que a gente se comunique com as administrações e o framework lide com a dor de cabeça, que é se comunicar com a camada de persistência. E o Starter é justamente para fazer a autoconfiguração, o Spring Boot Starter do Data JPA, ele vai autoconfigurar para a gente. Bacana? Vou dar um refresh aqui no Gradle para ele baixar as dependências necessárias. E o que mais a gente precisa modificar? A gente precisa vir aqui no nosso Application YAML para a gente começar a colocar algumas coisinhas aqui referentes ao DataSource.

**[02:26]** A gente vai dizer para o Spring como que ele vai se conectar com o DataSource e o DataSource é o MySQL. Então, basicamente são essas propriedades que a gente vai ter que incluir aqui no Application YAML por hora. Essas duas aqui. Então, a gente está falando que tudo que está dentro do contexto Spring, dois pontos, da raiz Spring, é para que o Spring utilize para configurações próprias. E a gente está configurando o DataSource dele, que é onde ele vai buscar a informação das propriedades para se conectar com o banco de dados. E aqui a gente, no caso, está falando que é um MySQL e a gente está especificando a URL, o Username e o Password.

**[03:15]** E aí, para montar a URL, eu estou utilizando aqui interpolação de variáveis de ambiente. Por quê? Porque isso aqui vai me permitir que configure muito mais facilmente e mais explicitamente as configurações do MySQL, do MySQL. E a gente vai vir aqui em Application Development e vamos configurá-lo aqui, nessas propriedades que vocês viram lá em cima. E quais propriedades são essas? Estas aqui. Então, a gente está configurando o Username que o Spring vai utilizar, o Password que ele vai utilizar, o Schema e a URL que ele vai se conectar. Então, é basicamente a configuração para o ambiente de desenvolvimento. A gente está configurando aqui no Application Development.

**[04:01]** E aí, a gente está justamente utilizando aqui MySQL URL, MySQL Schema, MySQL Username e MySQL Password. Utilizando a interpolação de outras propriedades é uma abordagem de várias. Normalmente, você não vê nos projetos utilizando interpolação. Normalmente, você vê sobrescrevendo toda a informação. Então, aqui está dentro da Application, a pessoa copia e cola aqui, por exemplo. E aí, só muda aqui a root, 123456 e a URL correta. É uma outra maneira, mas eu particularmente não acho que fica tão claro de ver quanto aqui. A gente está declarando umas propriedades à parte para o MySQL e utilizando ele aqui. Aí, a gente não precisa ficar reescrevendo essa propriedade do Spring toda hora.

**[04:47]** A gente deixa ela mais explícita. Feito isso, e já rodando, vamos certificar que o nosso querido Docker está rodando. Então, beleza, ele está rodando aqui. Vamos tentar executar a aplicação e ver o que vai dar. Então, agora, beleza, executando a aplicação. Ele já logou bastante coisa aqui para a gente. Logou sobre o Hikari, que a gente vai ver nas próximas aulas. Falou do Hibernate, falou aqui algumas coisinhas do JPA, Entity Manager Factory. Ou seja, ele auto-configurou para a gente toda a camada de persistência da nossa habilitação, utilizando o MySQL. E aqui tem alguns nomes-chave.

**[05:32]** Então, por exemplo, quem que é o Hikari? O Hikari é o Data Source Pool. Ele é o cara que gerencia o pool de conexões com o nosso banco de dados. Ou seja, na comunicação com o banco de dados, normalmente a gente tem uma conexão, que é basicamente o que a gente usa para transferir e receber dados. Só que ficar abrindo e fechando conexão a todo momento é muito custoso. Então, logo no início da aplicação, a gente inicia um pool de conexões, que a gente vai configurar nas próximas aulas. Essas pools de conexões vão ser reutilizadas para tudo o que a gente precisa fazer na aplicação, para que a gente não tenha que ficar abrindo e fechando o tempo inteiro uma conexão. Isso é muito custoso. Então, esse é o Hikari, o cara que administra as conexões. Quem mais que a gente tem? A gente tem o Hibernate.

**[06:18]** Quem que é o Hibernate? Para entender o Hibernate, você precisa entender o básico de como a gente trabalha com persistência aqui no Java. Então, há muito tempo atrás, existiu o Hibernate. Tudo começou com o Hibernate mesmo. E o Hibernate veio com uma série de anotações e classes que traziam um outro esquema de configuração de persistência para o Java. Antigamente, a gente só tinha o JTA, que é o Java Transaction API, e ele era um pouco verboso demais. Aí o Hibernate veio com uma abordagem diferente e ficou bastante interessante. Ficou tão interessante o que eles fizeram que o pessoal do próprio Sun, na época, do Java, eles criaram uma especificação em cima das anotações do Hibernate, e aí veio o JPA, que é basicamente o Java Persistence API.

**[07:18]** Então, aí veio a especificação de camada de persistência, que foi basicamente um fork de tudo que tinha no Hibernate. E aí, na próxima versão do Hibernate, a gente já veio utilizando o Hibernate JPA, que aí é basicamente o Hibernate implementando a especificação JPA, que foi criada com base numa versão dele anteriormente. Então, hoje a gente utiliza o Hibernate como um cara que faz toda a gestão da persistência, e ele implementa a especificação JPA, que é Java Persistence Application, que é a especificação nativa do Java. E essa especificação é justamente para que a gente possa ter outros, assim como o Hibernate tem outros caras, tem outros players, como o MyBats, e assim por diante. E o que mais que a gente tem aqui?

**[08:04]** Então, a gente já explodiu o JPA, o Hibernate, o Hikari, e eu acho que isso é o mais importante para que vocês entendam aqui agora. E aí, daqui nas próximas aulas, a gente vai customizar o Hikari para que ele tenha a máxima performance, e o Hibernate para que ele também tenha a máxima performance de microserviços escaláveis, combinado? Então, vejo vocês na próxima aula.

---

← [Rodando mysql local com docker](../m05-springboot-e-configuracoes/f330-m05-a04-rodando-mysql-local-com-docker.md) · [Configurando o datasource de testes da aplicação](../m05-springboot-e-configuracoes/f330-m05-a06-configurando-o-datasource-de-testes-da-aplicacao.md) →
