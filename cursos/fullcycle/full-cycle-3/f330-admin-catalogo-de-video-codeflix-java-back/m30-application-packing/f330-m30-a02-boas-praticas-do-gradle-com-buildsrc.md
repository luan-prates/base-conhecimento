---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Application Packing"
aula: 2
titulo: "Boas práticas do gradle com buildSrc"
duracao: "03:56"
status: transcrita
conteudo_id: 10306
video_id: "2ec736af-701d-4618-9e7e-b37fec713623"
temas: []
---

# Boas práticas do gradle com buildSrc

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Application Packing](f330-m30-application-packing.md)

← [Boas vindas ao módulo](../m30-application-packing/f330-m30-a01-boas-vindas-ao-modulo.md) · [Criando script nosso Java Conventions](../m30-application-packing/f330-m30-a03-criando-script-nosso-java-conventions.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje eu vou ensinar pra vocês a como separar arquivos de configuração do nosso script de build de informações de versão, coisas do gênero. Então, o Gradle, ele tem uma ferramenta conhecida como BuildSource, que é basicamente um diretório na raiz do nosso projeto e a gente usa ele pra colocar tarefas imperativas, tarefas e lógicas que são 5% relacionadas ao build e não muito a aplicação. E é uma forma da gente colocar lá essas lógicas e reutilizar em todos os sub-módulos que a gente tem, porque tudo que está nessa pasta ele consegue reutilizar, consegue ser reutilizado. Então, graças a ele a gente vai conseguir reduzir muita quantidade de código que está replicado em vários dos build.gradle pra um único arquivo e reutilizar no mesmo. Então, bora lá aplicar essa boa prática do Gradle no nosso projeto. Então, estamos aqui no nosso projeto, a gente vai, primeiro de tudo a gente vai atualizar o Gradle, ele está nas 7.4 aqui, vamos mudar pra 7.6 nesse arquivo gradle.properties e aí a gente vai, basicamente, depois que muda aqui a gente só dá um load aqui e aí ele provavelmente já começa a baixar aqui a nova versão do Gradle pra gente e vai funcionar bonito e bem feito.

**[01:43]** Enquanto ele baixa a versão, a gente já vai começar. Então, vamos aqui na pasta, a gente vai, opa, na raiz e a gente vai adicionar um novo diretório chamado build.src. Aqui, basicamente, a gente pode criar um novo arquivo chamado build.gradle. Então, esse cara, ele vai ser levado em conta em todos os lugares, na verdade, ele vai ser o primeiro arquivo, o arquivo mais importante que a gente tem para a build do projeto e com isso, esse arquivo interno aqui, que a gente tem, ele pode completamente morrer. Então, a gente pode deletar esse build.gradle e a gente vai usar apenas o build.gradle interno aqui. Então, o que a gente vai colocar aqui, basicamente? Primeiro, vamos declarar aqui, plug-ins, aqui em cima, pra gente trazer o plug-in de identificador groovy-gradle-plugin. E a gente também vai declarar aqui alguns repositórios, na verdade, o principal que é o Maven Central.

**[03:10]** Perfeito. Então, enquanto está fazendo o download aqui das coisas, é basicamente isso que a gente precisa fazer e isso aqui já está compliance, já é tudo o que a gente precisa para começar a aplicar as boas práticas de organização, de lógica, de build dentro do nosso projeto Gradle, quando principalmente temos muitos sub-modos. Então, esse é apenas o começo, na próxima aula a gente vai criar o primeiro arquivo de convenção, que se chama javaconventions, onde tem grande parte da lógica que a gente vai limpar daqui de dentro. Combinado? Então, espero vocês na próxima aula.

---

← [Boas vindas ao módulo](../m30-application-packing/f330-m30-a01-boas-vindas-ao-modulo.md) · [Criando script nosso Java Conventions](../m30-application-packing/f330-m30-a03-criando-script-nosso-java-conventions.md) →
