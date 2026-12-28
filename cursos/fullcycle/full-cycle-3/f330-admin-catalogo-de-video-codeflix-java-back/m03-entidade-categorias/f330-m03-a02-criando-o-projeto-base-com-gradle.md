---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade categorias"
aula: 2
titulo: "Criando o projeto base com Gradle"
duracao: "07:19"
status: transcrita
conteudo_id: 8267
video_id: "de5d2986-5271-4d26-ac0f-27cd5ee9ff1f"
temas: []
---

# Criando o projeto base com Gradle

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade categorias](f330-m03-entidade-categorias.md)

← [O conceito da pirâmide de testes](../m03-entidade-categorias/f330-m03-a01-o-conceito-da-piramide-de-testes.md) · [Configurando os submódulos do projeto base](../m03-entidade-categorias/f330-m03-a03-configurando-os-submodulos-do-projeto-base.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo a mais uma aula. E agora a gente vai criar o nosso projeto base para começar a codificar o nosso microserviço. Então, abra o seu IntelliJ. Eu quero que vocês abram ele. Uma vez aberto, a gente vai clicar aqui em New Project. Então ele vai abrir esta telinha aqui para vocês. E aí a gente vai gerar um novo projetinho. Beleza? Então, primeiro de tudo, vamos dar o nome a este projeto. Você pode dar o nome que você quiser. Eu vou colocar aqui FC3, catálogo do admin do catálogo. Beleza?

**[00:48]** E eu vou selecionar uma outra pasta aqui, que não é esta daqui. Deixa eu abrir o meu... vamos aqui, Browser, Full Cycle, GitHub, Code Education. Então eu vou colocar este projeto, vai ser uma nova pasta com este nome, contendo todo o conteúdo do meu projeto dentro deste caminho aqui. Beleza? FC3, admin do catálogo. Ok, então, a linguagem vai ser Java. A gente vai estar utilizando o Build System. Gradle, o que é o Build System? É o gerenciador de dependências e Project Manager. Então ele é o cara que vai disponibilizar as tasks para a gente buildar o projeto, para a gente limpar a cache, para a gente ver as dependências. Ele seria como se fosse um GoMod, como se fosse um NPM.

**[01:42]** Ele é um concorrente aqui do Maven, se você está acostumado com o Maven, aqui no mundo do Java. E vamos estar utilizando a JDK 17.02, que é a LTS mais recente, na versão mais, no patch mais recente. Aqui o Gradle DSL, então é o arquivo de configuração do nosso Gradle, o Build System, qual formato ele vai estar. Pode ser em Kotlin, pode ser em Groovy, mas vamos deixar em Groovy mesmo e adicionar um código simples. Além disso, a gente vai expandir o Advanced Settings aqui para customizar justamente o nome do grupo. E eu vou colocar aqui com .PoolCycle.Admin.Catalogo, beleza?

**[02:37]** E você vai clicar em Create, então ele vai pensar um pouquinho e vai abrir essa telinha aqui, bonita e bem feita para vocês. Feito isso, a gente pode dar uma olhada aqui no que foi gerado. Agora que não tem mais nenhuma barra de progresso aqui embaixo, eu sei que tudo já foi carregado, tudo já foi configurado. Inclusive, clicando aqui embaixo de tudo, onde está o meu mouse, tem a parte de Spaces, o TF8, algumas coisinhas. Aqui ele tem uma barra de carregamento, quando está carregando alguma coisa. Acima dele, essa outra barra aqui, é uma barra com vários utensílios.

**[03:22]** Então eu consigo ver aqui, por exemplo, o versionamento de controle, consigo ver um ToDoItem. Então esse ToDoItem é muito útil. Por exemplo, eu queria que isso aqui incluísse um ToDo, de um comentário. Fazer algo. Está vendo? Ele aparece aqui no meu ToDoItems. Temos aqui os problemas. Então, Project Errors, Recurrent Files. Então seria que eu, de repente, fizesse isso aqui. Está vendo? Ele vai falar que o print ali não existe. A linha de terminal, para a gente mexer no nosso terminal. A parte de Services, que a gente não vai usar. A gente não vai criar nenhum servidor ou serviço a parte. A parte de Build, que esse foi o cara que acabou de terminar de ser utilizado.

**[04:09]** Então a gente importou o projeto, esse cara andou pensando, está vendo? Fez toda a parte de Build e falou que está completo com sucesso. E a parte de Dependências. Então a gente consegue ver aqui todas as dependências deste nosso módulo aqui. Isso aqui na parte de baixo. Aqui na parte lateral, a gente tem Bookmarks. Então eu posso adicionar algum lembrete ou algo, para eu poder acessar rapidamente. E a parte de Estrutura, que é Structure, que eu consigo ver os métodos da minha classe. Conforme eu vou navegando pelas pastas, ele vai mostrando para a gente algumas coisinhas. Então eu entro no arquivo e ele me mostra a classe e os métodos contidos nela.

**[04:54]** Também é muito útil para procurar aqui dentro. Você pode digitar aqui se encontrar o método que você quer. Beleza, agora saindo daqui vamos para a parte de cima. Então aqui a gente tem toda a estrutura do projeto. Normalmente a gente deixa nessa aba Proceed mesmo. É a visualização padrão. E agora indo para o canto da direita aqui, deixa eu ver se vocês estão vendo. Beleza, agora vocês estão vendo. Aqui para o canto da direita, aqui a gente tem algumas coisinhas. Então seria Notificações, Suggestions, Eventos, Erros. E a parte de Gradle, que é o nosso Build Management. Então essa parte aqui é onde a gente tem as tarefas do Gradle. E podemos ver as dependências que vieram junto dele. Combinado?

**[05:39]** Então essa é a utilização básica do IntelliJ. Então vamos ver o que foi gerado aqui. Aqui no nosso novo projeto a gente gerou essa pastinha .gradle. Isso aqui é só uma pastinha cache, ele é ignorado. A gente gerou uma pastinha .ide, que é a parte do IntelliJ. Então isso aqui também é ignorado no .gitignore. Esse .gradle a gente vai comentá-lo. Ou melhor, a gente vai comitá-lo. Ele vem junto com a gente, essa pastinha. Então aqui a gente até o Properties, que a gente fala qual versão a gente está usando. Deixa eu pensar. Aí a gente tem a pasta .src, que é o source. Onde vai ficar o código fonte do nosso projeto. E aí o projeto Java padrão, dividido em main e test.

**[06:24]** E aí os pacotes aqui. Então Java. E aí se tivesse alguma outra linguagem, Kotlin, Scala. Vai tudo aqui embaixo dentro do main ou vai tudo aqui dentro do test. E a gente tem o nosso arquivo main aqui. Depois disso a gente tem o build.gradle. Então esse aqui é o arquivo de configuração do nosso build management. Então é aqui que a gente configura esse cara. Adiciona dependências novas, adiciona sub-módulos. Então a gente mete bastante aqui. E settings.gradle também é o qual a gente coloca coisas. Então aqui a gente, por exemplo, pode incluir sub-módulos. E aí é lá naquele build.gradle que a gente configura os sub-módulos. Então, acredito que é isso. Isso aqui é o básico.

**[07:09]** A gente já tem o nosso projeto base aqui. E na próxima aula a gente continua estruturando melhor o projeto dentro desse projeto base. Combinado? Então te vejo até a próxima aula.

---

← [O conceito da pirâmide de testes](../m03-entidade-categorias/f330-m03-a01-o-conceito-da-piramide-de-testes.md) · [Configurando os submódulos do projeto base](../m03-entidade-categorias/f330-m03-a03-configurando-os-submodulos-do-projeto-base.md) →
