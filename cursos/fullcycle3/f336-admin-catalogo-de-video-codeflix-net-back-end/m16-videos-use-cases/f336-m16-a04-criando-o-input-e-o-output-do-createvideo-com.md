---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 4
titulo: "Criando o Input e o Output do CreateVideo com records"
duracao: "09:55"
status: transcrita
conteudo_id: 9762
video_id: "760f6bf7-fcf9-4d68-b894-20a0c98641e0"
temas: []
---

# Criando o Input e o Output do CreateVideo com records

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Iniciando os testes do Create Video](../m16-videos-use-cases/f336-m16-a03-iniciando-os-testes-do-create-video.md) · [Criando a interface do repositório do video](../m16-videos-use-cases/f336-m16-a05-criando-a-interface-do-repositorio-do-video.md) →

## Transcrição

**[00:00]** Opa! Olá pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nessa aula aqui a gente vai dar para o segmento então, né? A gente criou o set da última aula, ali, referente ao use case create video. Nessa aula aqui a gente vai partir então para criar de fato, né, o nosso use case create video. Bom, aqui na nossa application a gente tem a pastinha do use case. A gente vai criar uma pastinha video, né, para agrupar os use case video, ok? E aí a gente vai criar outra pastinha chamada create video, ok? E bom, aqui a gente já sabe que a gente vai ter algumas questões aqui. Primeiramente, a gente vai ter um output, a gente vai ter um input, e a gente vai ter a nossa interface, de fato, o nosso use case, né?

**[00:49]** Então, vamos primeiro começar com o nosso input e output, né, e a interface. Primeiramente, a gente vai criar o output. Eu acho que vai ser mais legal, né? Um outro ponto também, né, que a gente vai fazer um pouquinho diferente aí nessas próximas aulas, é que a gente vai mostrar como seria usando o record aí, tanto para o input quanto para o output, ok, do nosso use case. Então, vamos lá. A gente vai criar primeiramente o output. Output, ok. E, na verdade, né, create video output. Esse vai ser o nosso output. Create video output. Vou remover esses carinhas aqui. Esse cara pode ser public, sim, até porque outras camadas vão precisar dele.

**[01:38]** E esse cara pode ser um record. Record, ok. Então, a gente pode tirar esses carinhas aqui e fazer o seguinte, fazer esse record, já que no construtor a gente já falou que ele vai ter, né? E aí o output a gente pode puxar lá no nosso teste aqui, o que ele trouxe, né, o que a gente esperava dele. Vou fazer esse cara para cá e vou colocar esses carinhas só para a gente ver. Então, o que eu tenho ali? Eu tenho um guide, né, que é o ID. Também vou ter o nosso created at, que vai ser um date time. Date time created at, ok.

**[02:25]** Outro cara que a gente vai ter também legal é o title. Então, eu vou ter um string title. Também teremos o publisher, né, que vai ser um booleano. Publisher. Também a description que vai ser um string. Após o rating também. Aí o rating, a gente vai usar ele, por enquanto, como rating mesmo. Vai ser um tipo de rating. Ok. E além disso a gente tem your launchhead e opener. Então, o your launchhead vai ser um int mesmo. Your launchhead. E o nosso opener vai ser um booleano. Vou usar o opener.

**[03:15]** Bom, Jumpfoot é isso aí que a gente espera, né. Vamos falar um pouco aí dos records, né, esse carinha novo aí que entrou no C-Sharp há umas duas versões. Não é tão novo, mas também não é tão antigo. A gente não usa tanto. Na verdade, eu falo mais por mim, né. Eu uso bastante ele, mas eu uso muito mais classes, né. Ele já implementa algumas facilidades pra gente. Por exemplo, essa maneira que eu declarei aqui é muito mais tranquila, muito mais rápida e fácil. Eu já declaro construtor na criação da classe. Ele também já implementa a questão da igualdade por valores e não por referências. Isso também já é bem legal, né. Automaticamente ele implementa ali. Ele implementa várias outras coisinhas legais e ele é bem legal pra isso. A declaração de DTOs fica muito legal com ele, né.

**[04:02]** A gente não usou ali, mas porque boa parte das vezes a gente acaba vendo, né, não usando, mas também se a gente usar também ele traz algumas vantagenzinhas, né. Na verdade, no fim, vantagem de facilidade de escrita, né. Facilidade de escrita, facilidade de instanciação. Eu escrevo ele, poxa, olha aqui, muito, muito facinho, rapidinho, né. Então, a maioria das vezes é esse tipo de facilidade que ele traz pra gente. E na questão da declaração de DTOs, ele é bem legal pra isso. E na questão da igualdade por valor, né. Ele já traz isso, a igualdade por valor. Porém, nem sempre, falando na igualdade por valor, talvez você se pergunte, né, poxa, mas igualdade por valor, eu lembro do Value Object, né. Seria legal usar ele como Value Object? Seria, seria, mas o que eu mais vejo no mercado é que ele é mais usado pra DTOs. Value Objects continuam sendo bastante usados, classes, né.

**[04:51]** Claro, tem um lugar ou outro, uma empresa ou outra, uma pessoa que a gente troca ideia, que fala que tá usando os Value Objects, que estão usando o record pros Value Objects. E também é legal, é tranquilo também, né. No fim, se a gente dar uma inspecionada na Intermediate Language, Intermediate Language gerada, né, ele gera uma classe. Essa declaração de DTO que tá aqui, ela vai acabar virando uma classe que já implementa o Equal Table, se eu não me engano, o Equal Table, e ele já implementa um Equals que testa igual a gente fez lá nos Value Objects, porém, né, acaba com o record, ele tem certos pontos ali que a gente tem que ficar um pouco mais esperto, né, principalmente porque ele é um Sugar Syntax que gera alguns comportamentos que a gente não tá pronto ali, não tá esperando. Então, por isso que nos Value Objects eu sigo usando bastante a classe mesmo.

**[05:39]** E aí, nos DTOs da vida, eu uso bastante o record. Beleza? Bom, dito isso então, bora prosseguir aqui. A gente já tem o nosso Output aqui. Agora a gente parte lá pro nosso Input, né. Vamos voltar aqui. Create Video Output, e agora eu vou criar o nosso Create Video Input. Add Class Create Video Input. Belezinha? A gente novamente aqui, né, vai ser public esse cara, carinhas aqui a gente pode marcar todas. E beleza. Quebra esse cara, quebra esse cara. Ok. Ah, aqui eu já tô indicando algumas coisinhas, e realmente tava certo ali, né, o que ele indicou ele acertou.

**[06:27]** Que é o primeiro é o Title, depois vamos ver Description. Ah, vamos ver se vai gerar mais algum. Mas beleza, Title e Description são dois caras que a gente tem certeza que a gente precisa passar. Vamos saber novamente o que a gente fez lá pra gerar o Input? Vou vir aqui no construtor do nosso vídeo, identificar aqui o que ele precisa, e já leva lá pra nossa classe. Na verdade, isso também, né, nossa classe aqui, a gente vai acabar tendo um Record. Acabei, comecei errado aqui. Vamos lá de novo. Então, eu vou vir aqui nesse Class, e vai ser na verdade um Record. E o Record, ele pode também implementar o PRequest. Ok? E esse Request, né, já vai colocar aqui o nosso Create Video Output. Ok? Vamos aqui. Opa, na verdade é o nosso construtor já, passou o construtor aqui.

**[07:17]** E até aqueles campos que eu peguei ali, a gente já consegue até utilizar isso aqui agora. Vamos só ver o que ele está reclamando aqui. Unexpected Argument List. Ah, é um Record. Ah tá. Vou passar o Argument List aqui, acho que vou ter que fazer o seguinte. Passar o Argument List aqui, e depois falar que ele vai Herdar. É, tudo bem. Vou só quebrar aqui então. Vai ficar assim. Mas aí a gente vê se vai ficar legal. Ok, então aqui já está o Title, Description, Um Ano, Year Launched, Opened, Published, também a Duration, e também o Rate.

**[08:05]** Ok? Bom, então o nosso Input é esse aqui também, sem muitos, sem grandes diferenças do que a gente vem fazendo, mas é utilizando o Record. Ok? E agora a gente vai partir lá pra colocar o nosso User Cade. Primeiramente, a Interface do nosso User Cade. Então vem aqui, Class, mas na verdade eu quero gerar uma Interface, que vai ser o nosso E Create Video. E Create Video, beleza? Abrindo esse cara, vamos arrancar todos os carinhas aqui. Tirando esses carinhas aqui. Esse cara também vai ser Public, ou ele pode ser Interno também, mas a gente pode colocar Public. Ok? Create Video, e aí a gente vai implementar o E, Request Handle, e esse Request Handle, primeiro ele vai receber o Create Video Input.

**[09:01]** Create Video Input. Depois, Create Video Output. Ok? Belezinha? Perfeito. Então agora a gente vai ter o nosso Create Video, que recebe o Create Video Input, e salta o Create Video Output. E é isso. A nossa Interface vai ter o Handle, com os nossos objetos que a gente precisa. Tudo belezinha? Certinho? Então eu peguei aqui os Inputs, vou acabar quebrando essa aula em duas, porque eu acho que vai dar 10 minutos, para a gente ter uma aula fazendo o setup dos objetos e tudo que a gente vai precisar. E na próxima aula a gente foca principalmente ali no nosso Use Case. Beleza?

**[09:51]** Bom, muito obrigado por estar comigo em mais uma aula, e até a próxima. Abração. Fazer.

---

← [Iniciando os testes do Create Video](../m16-videos-use-cases/f336-m16-a03-iniciando-os-testes-do-create-video.md) · [Criando a interface do repositório do video](../m16-videos-use-cases/f336-m16-a05-criando-a-interface-do-repositorio-do-video.md) →
