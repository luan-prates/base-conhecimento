---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Application Packing"
aula: 5
titulo: "Definindo tasks específicas para cada tipo de teste"
duracao: "06:36"
status: transcrita
conteudo_id: 10303
video_id: "c8f3a6ed-7cbe-495a-bd89-f2ad04f82c3a"
temas: []
---

# Definindo tasks específicas para cada tipo de teste

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Application Packing](f330-m30-application-packing.md)

← [Medindo a cobertura de código com jacoco](../m30-application-packing/f330-m30-a04-medindo-a-cobertura-de-codigo-com-jacoco.md) · [Atualizando dependências](../m30-application-packing/f330-m30-a06-atualizando-dependencias.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na hora de hoje eu vou ensinar pra vocês a como criar tasks do Gradle customizada para rodar apenas alguns tipos de testes. Então, por exemplo, eu vou criar uma task que vai rodar apenas teste unitário. Eu vou ensinar pra vocês como fazer isso, integration, funcional a gente acaba nem tendo, mas a gente pode ter um end-to-end. Então, bora lá. Vamos abrir aqui o nosso build.src, Java Conventions, e aqui a gente vai trabalhar nele aqui embaixo. A gente vai criar, basicamente, três tasks diferentes. Então, task, pra definir uma task nova, chamada unit tests, ela é do type 2.teste, e ela vai ficar no group verification.

**[00:56]** E aí é basicamente use jUnitPlatform, e a gente vai passar aqui um cara chamado includeTags, que é basicamente unit tests. Simples assim. E a gente vai fazer isso para os três caras. Então, unitTest, integrationTest e end-to-endTest. Tudo vai ficar em verification, esse aqui é integrationTest e esse aqui é end-to-endTest.

**[01:42]** Beleza, então declaramos aqui as tasks, vamos dar um sync no Gradle aqui. Enquanto isso, ok. Enquanto ele está syncando, a gente vai fazer a segunda parte, que é criar essas tags. Lembra que a gente colocou que é includeTags? Então, a gente vai basicamente, a gente precisa basicamente vir em cada um desses caras, fazendo a mágica. Qual que é a mágica? Vamos fazer aqui no application, que a gente tem classes abstratas e vai ficar mais fácil de fazer. UseCaseTest, por exemplo. Esse cara, ele basicamente vai ter uma extensão nova aqui do jUnitJupyter, que é basicamente tag. E ele é um unit test, perfeito? Todos os caras que estenderem esse useCase, ele já vai automaticamente herdar essa tag. Então, todos os caras de application são testes unitários.

**[02:46]** Aqui dentro de Domain, se eu não me engano, a gente não tem nenhuma classe pi. Então, seria interessante a gente ter. Vamos criar aqui para facilitar. OutInsert, JavaClass, UnitTest. Ele vai ter essa tag. Ele não vai ter nada aqui, mas todos os caras vão estender de unit test. Então, vamos colocar aqui alguns. Vamos fazer tudo. A gente coloca de tudo. Fazer um tapadinho. Afinal, só sobrou bem menos. Então, beleza. Colocamos aqui em tudo. Vou fechar aqui todos eles.

**[03:39]** Beleza. Vou trazer isso aqui para a gente ir agora para a parte de infrastructure, porque a parte de infrastructure tem mais coisas. Então, end-to-end. A gente tem aqui end-to-end. Aqui a gente vai trazer esse cara, só que é o end-to-end test. ControllerTest. Esse cara é integration test. A MQPTest é integration test. JacksonTester é integration test. MySQLGateTest é integration test. E aí, todos esses caras aqui, eles basicamente estão com as notations, então a gente não precisa muito se preocupar. Esse cara aqui está com o integration test, eles já vão herdar. Beleza.

**[04:33]** Então, vamos dar um sync aqui no Gradle de novo, só por via das dúvidas. E aqui no verification, já vieram as nossas novas tasks. E aí, se a gente for executar, por exemplo, unit test aqui, ele vai escanear agora todos os testes que tem a tag unit test e rodar apenas esses testes. Então, olha como é bacana. E aí, por que isso é interessante? Porque muitas vezes a gente só mexeu na camada de application, só mexeu na camada de domain e só quer rodar os testes unitários mesmo. Mas eu quero rodar os testes unitários de ambos os caras, de ambas as camadas. Então, ele só vai rodar isso. Se eu vier aqui agora, eu vou só rodar o integration test.

**[05:20]** Então, vou mexer aqui na parte da injeção de dependência, mexer aqui na parte de componentização do Spring e eu quero rodar apenas o Spring, a parte dos testes integrados. Então, a gente vem aqui em integration test e roda apenas eles. Diferente do que a gente estava fazendo antes, que era basicamente vir aqui dentro de verification, raiz, e rodar testes. E daí ele rodava tudo, até os end-to-end, e às vezes a gente nem está com o docker de pé, então às vezes eu não queria rodar os end-to-end. Então, dessa forma é interessante por conta disso. Rodou aqui basicamente 319 testes, foi rapidinho. E se eu quiser rodar aqui o end-to-end, eu executo a task de end-to-end e ele vai rodar apenas esses testes end-to-end que são bem lentos.

**[06:07]** Então, basicamente é isso, galera. Espero que vocês tenham gostado, de uma maneira muito fácil. Fiquem à vontade para criar outras tags. Eu quero colocar a tag video, por exemplo. Só rodar teste de video, só rodar teste por gênero. Então, aqui não tem muita regra, vai de acordo com sua criatividade. E eu ensinei pra vocês agora essa parte bem bacaninha de como separar a execução dos testes. Então, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Medindo a cobertura de código com jacoco](../m30-application-packing/f330-m30-a04-medindo-a-cobertura-de-codigo-com-jacoco.md) · [Atualizando dependências](../m30-application-packing/f330-m30-a06-atualizando-dependencias.md) →
