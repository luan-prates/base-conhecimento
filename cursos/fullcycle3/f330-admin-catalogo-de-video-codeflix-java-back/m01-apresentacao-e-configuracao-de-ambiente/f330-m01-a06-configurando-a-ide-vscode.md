---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Apresentação e configuração de ambiente"
aula: 6
titulo: "Configurando a IDE VScode"
duracao: "06:28"
status: transcrita
conteudo_id: 8263
video_id: "9c4d53c3-b222-496b-9496-2bc4fc91bf5e"
temas: []
---

# Configurando a IDE VScode

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Apresentação e configuração de ambiente](f330-m01-apresentacao-e-configuracao-de-ambiente.md)

← [Configurando a IDE IntelliJ](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a05-configurando-a-ide-intellij.md) · [Instalando o docker](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a07-instalando-o-docker.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Nessa aula eu vou ensinar pra vocês a como configurar o Java para ser executado na IDE VS Code. Aqui no nosso... na organização CodeEdu, que seja Code Education, a gente já tem um repositório que te ensina a configurar, um guia rápido para configurar o Java no VS Code. Quem criou foi o tutor Leonam, é um excelente guia, então ele vai ensinar desde você configurar o WSL2, caso seja necessário, e a gente recomenda muito que você instale, se estiver utilizando o Windows. A gente informa o que é o VS Code, o que é a JDK, como instalar o WSL2, a instalação do VS Code, ensinamos como instalar a JDK, que eu já ensinei por aqui. E por último, aqui a gente tem as configurações do VS Code para executar o Java. Então, eu vou clicar aqui em cada uma desses plugins, e falta inclusive mais um, que é este daqui, que não tem como, é super importante, e vou explicar cada um deles pra vocês.

**[01:17]** Então, o primeiro deles é o Extension Pack for Java. Então, esse cara, ele já foi criado pela própria Microsoft, então é um plugin oficial, onde ele já contém vários pacotes que a gente utiliza para executar o Java. Então, já tem o Debugger, já tem o Test Runner, já tem o Maven, já tem o Project Manager, e o Visual Studio em Telecode. Então, ele já tem tudo aqui instalado, você não vai precisar instalar manualmente cada um desses que está aqui, com exceção dos dois últimos. Então, eles já vão ver tudo nesse Extension Pack. Mas vamos passar um por um para ver o que é cada um deles. Então, acho que esse aqui acabou não abrindo aqui, então...

**[02:04]** O primeiro deles é o Language Support for Java by RedRat. Então, esse cara, ele dá suporte ao Java no VS Code, então ele é de suma importância. Ele permite com que a gente navegue entre vários métodos, navegue entre o código, navegue entre todos os packages de maneira muito tranquila, como se fosse no IntelliJ ou no Eclipse da vida. Então, um suporte aos padrões do Java. O segundo cara, ele é uma extensão da própria Microsoft também, então ela é uma extensão que ajuda a te dar autocomplete, basicamente. Então, muitas pessoas inclusive já tem por padrão instalado esse cara, então, só dá uma checada se você ainda não tem.

**[02:51]** O terceiro ou quarto cara é o Project Manager. Então, esse cara vai facilitar a criação de novos projetos, vai facilitar em alguns autocompletes e coisas que a gente tem aqui no mundo do Java, como, por exemplo, gerar um JAR e exportar, manusear algumas dependências, mas se eu não me engano, ele só manuseia tudo que é Maven ou nativo, inclusive, vou incluir um JAR nativo, então esse aqui é o Java puro mesmo. O TestRunner, então, ele é um executor de testes, ele por padrão suporta esses três caras, então, o JUnit4, que já foi depreciado, o JUnit5, que foi de nome Jupyter, e o TestNG, que é um outro framework de teste muito utilizado, principalmente, tem testes no JVM utilizando esse cara.

**[03:41]** Então, ele basicamente adiciona uma aba lateral para a gente suportar e executar os testes da nossa aplicação. O quarto cara é o Debugger for Java, então, esse cara é muito importante, porque é com ele que a gente vai conseguir debugar a nossa aplicação, fazer a depuração dela, então, parar em breakpoints, entender as exceptions, entender, avançar, continuar, pausar após um breakpoint, então, não tem como desenvolver uma aplicação de alto nível sem um depurador. O quarto cara é um suporte para o Gradle, então, o Gradle, ele é um gerenciador de dependência e um package manager, assim como, por exemplo, o NPM, assim como era o Bower, então, esse cara, esse plugin específico, ele adiciona suporte para entender as extensões .gradle, ele ainda não tem tanta magia, ele vai colorir ali o nosso arquivo de acordo com o...

**[04:37]** conforme se ele for um Gradle ou não. E agora sim, o último cara, que é o Gradle for Java, então, esse plugin aqui é quem, de fato, entende o Gradle e disponibiliza tarefas do Gradle, disponibiliza como executá-las, como listá-las, e assim por diante, então, esse cara sim é quem, de fato, é o nosso Gradle aqui, tá bom? Depois disso, a gente tem o Java Code Generators, então, essa biblioteca aqui, esse plugin, ele é um facilitador para gerar, então, getter setters, constructors, fluent setters, logger, debug, então, esse cara, ele meio que vai gerar dezenas de código para a gente, como se fosse um Lombok da vida, a diferença é que aqui, ele vai, de fato, escrever no arquivo por nós.

**[05:30]** Por último, temos o Lombok Annotations, então, o Lombok, ele é um plugin, ele é um... ele é um... ele acaba sendo uma biblioteca, né, que a gente usa na aplicação, mas ela não vai para o código final, então, ela é uma biblioteca que gera o código final e, justamente, ela precisa ter suporte porque ela é feita via anotação, e se a IDE não tiver o suporte para o Lombok, ele não vai entender alguns métodos que foram gerados automaticamente e por detrás dos panos pelo Lombok, que é um gerador de método e classes para a gente, então, esse cara é de sua importância também para que você não fique tendo problemas com o compilador na sua IDE. Então, isso é basicamente o que você precisa, tá?

**[06:18]** Uma vez que você tem tudo instalado, o seu VS Code vai funcionar muito liso e acredito que é isso, então, te vejo no próximo episódio.

---

← [Configurando a IDE IntelliJ](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a05-configurando-a-ide-intellij.md) · [Instalando o docker](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a07-instalando-o-docker.md) →
