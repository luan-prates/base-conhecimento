---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Springboot e Configurações"
aula: 2
titulo: "Adicionando o springboot na camada de infrastructure"
duracao: "09:54"
status: transcrita
conteudo_id: 8408
video_id: "4074a59d-976a-4392-90df-2cc18730d1f7"
temas: []
---

# Adicionando o springboot na camada de infrastructure

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Springboot e Configurações](f330-m05-springboot-e-configuracoes.md)

← [A camada de aplicação na arquitetura limpa](../m05-springboot-e-configuracoes/f330-m05-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) · [Configurando os profiles do springboot](../m05-springboot-e-configuracoes/f330-m05-a03-configurando-os-profiles-do-springboot.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai incluir o Spring Boot aqui para a nossa aplicação. Você conhece o framework Spring Boot? Na verdade o framework é o Spring, o Spring Framework. E dentro dele tem um módulo, tem um tubemódulo que a gente chama de Spring Boot, que é basicamente uma biblioteca que fez o Spring Framework explodir de uma maneira estonteante, de uma maneira fora da caixinha. Por quê? Porque o Spring Boot veio com ele a ideia de ter que ser algo autoconfigurável. Antigamente, antes do Spring Boot, a gente precisava fazer as configurações de todas as bibliotecas na mão. Então você tinha a configuração de Hibernate, configuração WebMVC, configuração do banco de dados.

**[00:49]** Com o Spring Boot a gente não precisa mais nada. A própria biblioteca, os starters, você vai ver muito esse termo, Spring Boot Starter alguma coisa, esse Starter alguma coisa se encarrega de trazer as classes de autoconfiguração para que a gente só precisa configurar um property ou outro e isso, por padrão, facilita muito e diminui o boilerplate que a gente precisa ter que fazer para começar a usar o framework. Então foi por isso que o Spring Boot tornou o Spring Framework algo muito famoso. E na hora de hoje, vamos incluí-lo aqui. Então, vamos lá. O que a gente precisa para incluir? Vamos vir aqui no nosso pacote de infrastructure, no build.gradle e incluir aqui algumas alterações para que o framework comece a subir com a gente na nossa aplicação. A primeira alteração é vir aqui e colocar o plugin application do Gradle.

**[01:43]** Esse plugin torna a nossa aplicação uma aplicação Java para que a gente possa executar esse módulo como se fosse um Java app. Então, ele vai trazer algumas configuraçõezinhas para a gente. O segundo cara é incluir o Spring Framework aqui como plugin. Esse cara, e a gente já vai até usar a versão mais recente, que é a 267, esse cara traz com ele as versões das bibliotecas mais recentes e algumas tasks importantes, que vocês vão ver, que é a task, por exemplo, do BootRun e do BootJar. Bacana? Junto dele, a gente vai trazer aqui o Dependence Management Plugin. Esse cara é um plugin para que a gente inclua as dependências que o Spring utiliza, as versões das dependências que o Spring utiliza, automaticamente para a gente, nas nossas dependências aqui embaixo, para que a gente não tenha que ficar lidando com as versões manualmente. Aqui embaixo, a gente vai simplesmente excluir esses dois caras de teste, porque a gente vai incluir agora as dependências do Spring. E quais são? A primeira delas é o Starter Web.

**[02:56]** Esse Starter Web é o Starter que configura todo o módulo WebMVC para a gente. E por padrão, ele traz o Starter do Tomcat. Por padrão, ele usa um servidor embedado, que é uma versão do Tomcat em container. E é um servidor bacana, mas ele é um servidor que deixa um pouco a desejar, comparado com outros servidores mais performáticos, como, por exemplo, a versão do JBoss em container, que é o Undertow, que é o que a gente vai utilizar aqui. Combinado? Ele tem, com base em vários testes de performance, o Undertow vem performado muito melhor que o Tomcat. E agora, para configurar os testes, a gente vai utilizar o StarterTest, que é o Spring Boot StarterTest, e ele vai trazer as dependências de teste que a gente precisa e fazer as auto-configurações básicas para a gente.

**[03:47]** Com isso, agora a gente já tem a versão, as dependências mais básicas. Vai faltar agora, aqui no build.gradle, uma última coisa, que é configurar a taskbootjar. Essa configuração é obrigatória? Não é. Mas como estamos usando aqui multimódulos do Gradle, é interessante a gente configurar. Por quê? Porque sem eles, o jar resultante final, o artefato final, ele vai ficar dentro aqui de infrastructure, com um nome que é um nome default Spring, que não é tão interessante. E para vocês verem como que fica, eu vou até comentar aqui, que a gente vê junto essa alteração. Vou executar o bootjar. Bacana, e aí vocês vão ver que aqui dentro de infrastructure, build, libs, ele gerou esse infrastructure 1.0 snapshot.jar. Está vendo? Ele gerou o nosso jar aqui. Só que não é aí que eu quero gerar.

**[04:45]** Eu quero gerar na pasta build da raiz da aplicação. E aí para isso, a gente tem que sobrescrever o bootjar aqui. Ele vai gerar aqui na raiz da aplicação, dentro da pasta build e da pasta libs. E o nome vai ser application.jar, não mais aquele nome com aquela versão infrastructure. E aí se você for ver, agora sim ele gerou onde eu gostaria. Bacana, então aqui do nosso arquivo Gradle é isso. Agora o que a gente vai fazer para rodar o Spring na nossa aplicação? Primeiro de tudo, a gente tem que vir aqui no nosso main class e anotá-lo com SpringBootApplication. Essa anotação é super importante, porque fala para o Spring que ele precisa já configurar algumas coisas. Então enableAutoConfiguration e algumas para que ele configure. É super importante isso aqui. Sem essa anotação, pode ser que a sua aplicação não suba. Com certeza não vai subir.

**[05:44]** O que mais a gente precisa aqui? A gente precisa chamar o SpringApplication.run, passando os argumentos. Só isso? Não. Além disso, a gente tem que passar uma classe que ele vai utilizar para executar reflections em cima dessa classe e pegar as configurações. E vai ser com base nessa classe que ele vai entender as configurações que ele precisa usar na hora de subir. Então a gente vai criar uma classe, WebServerConfig.class e vamos criá-la dentro do nosso package Configuration. Dentro de InfrastructureConfiguration, a gente vai ter essa nova classe, que é essa classe que a gente vai passar para o Spring configurar os bins por padrão. E o que a gente precisa de anotação aqui? ArrobaConfiguration, para o Spring entender que essa classe é uma classe de configuração, que ele vai ler os métodos aqui e entender como bins que ele vai gerenciar. E o ComponentScan. O ComponentScan vai dizer para o Spring qual é o package padrão que ele vai precisar examinar para varrer classe por classe, procurando as classes que tem as anotações que ele usa para gerar um bin.

**[07:03]** E o que é o bin do Spring? Nada mais é que uma classe Java, a qual ele vai instanciar e gerar provavelmente um singleton, dá para configurar isso, mas usar para injetar em outras classes que dependem dessa. Então isso é um bin do Spring. Beleza, com base nisso agora a gente pode importar aqui. E se a gente executar a nossa aplicação, como eu vi aqui com o botão direito, run como um simples application, ele vai subir e está pronto. Está vendo? O Spring Boot está rodando e ele até logou algumas informações úteis aqui para a gente. Então a primeira delas é o logo do Spring, está na versão 2.67. Aqui embaixo ele fala que a gente está usando o Java 17.02, processo de agital. Ele está falando que não setamos nenhum profile, então ele está usando um default.

**[07:59]** A versão do undertow é 2.2.17 final, a versão do JBoss é XneoIO, JBossThreads, undertow na porta 8080, então nosso serviço está na porta 8080 e demorou para executar 2 segundos. Então ele já tem o básico aqui. Ah, e se eu quiser executar de uma outra maneira, a gente pode vir aqui no Gradle, tem aqui na aplicação, a gente pode executar aqui, boot run. Ele vai executar de uma forma bem parecida, mas com uma tarefa do Gradle, e não como um Java app igual eu executei aqui. Ah, e se eu quiser rodar pelo terminal, também dá. Pelo terminal a gente consegue vir aqui, Gradle, boot run, da mesma forma.

**[08:50]** E aí ele vai executar da mesma maneira que no terminal, igual a gente executou na test do Gradle, que a gente viu. Opa, pera aí, deixa eu ver onde a gente está aqui. Ah tá, aqui é a versão do Java que eu estou usando. Então, java-version, quando vocês vierem para o terminal, nunca esqueçam de ver isso. sdk use java 17.0.2 open. Beleza, agora sim a gente consegue executar o nosso boot run aqui no terminal.

**[09:43]** É sempre importante olhar, então ele startou da mesma maneira, startou até mais rápido. Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [A camada de aplicação na arquitetura limpa](../m05-springboot-e-configuracoes/f330-m05-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) · [Configurando os profiles do springboot](../m05-springboot-e-configuracoes/f330-m05-a03-configurando-os-profiles-do-springboot.md) →
