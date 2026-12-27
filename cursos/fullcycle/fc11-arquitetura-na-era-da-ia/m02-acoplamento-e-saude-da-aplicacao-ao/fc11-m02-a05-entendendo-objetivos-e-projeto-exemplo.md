---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 5
titulo: "Entendendo Objetivos e Projeto Exemplo"
duracao: "05:24"
status: transcrita
conteudo_id: 18115
video_id: "547c253b-c6f5-49ed-9aba-5549c0c9b54a"
temas: []
---

# Entendendo Objetivos e Projeto Exemplo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Main Sequence e As Zonas de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a04-main-sequence-e-as-zonas-de-acoplamento.md) · [Script de Geração para Calcular Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a06-script-de-geracao-para-calcular-acoplamento.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora a gente vai aqui ficar um tempinho, um bom tempinho em código para que a gente consiga explorar bem a fundo pontos extremamente interessantes sobre acoplamento e como que a gente consegue colocar a IA para trabalhar para a gente para dar mais tranquilidade na hora de desenvolver o sistema. Para que eu tivesse um exemplo para trabalhar, o que eu fiz? Eu utilizei a IA, obviamente, para ela criar... Um sistema de e-commerce simplificado, com banco de dados em memória, com diversos componentes ali em TypeScript, apenas os principais endpoints ali. O objetivo aqui, na realidade, é até a gente ter uma massa de código para que a gente possa, em seguida, fazer o que no final das contas?

**[00:53]** Entendendo... para entender onde estão os principais problemas, zona de dor, acoplamentos e pontos que vão fazer com que ao longo do tempo e nessa situação atual, já faz com que a gente tenha problemas em evoluir a arquitetura. Então, se você olhar aqui, eu tenho um index.ts, onde você pode ver que eu tenho diversos dados aqui feitos, chamando uma função aqui main. Esses caras aqui, eles fazem uma seed. para jogar como se a gente tivesse um banco de dados. Mas aí a gente começa a entrar em diversos outros aspectos. Por exemplo, payment. Então, eu tenho um payment gateway, que nesse caso aqui é uma classe. Quer dizer, esse aqui é o PayPal. Payment service. Esse payment service vai estar instanciando direto o Stripe.

**[01:44]** Opa, o que aconteceu com o PayPal? Você vai perceber que tem coisas onde nós não temos interfaces e temos ali classes concretas sendo instanciadas. A gente tem um caso, por exemplo, que nós temos uma interface, mas ela está sendo subutilizada e ficando quase perto de uma zona de inutilidade, por exemplo. Então, o nosso objetivo daqui para frente é que você tenha uma experiência de a gente conseguir... Utilizar uma base de scripts que você vai ver no próximo vídeo. E já consigo te adiantar, tá? Não existe um script Deus, que vai conseguir resolver todos os problemas de todos os seus códigos. Isso vai ser provavelmente altamente customizado para a sua base de código, porque cada projeto é diferente, tem estrutura diferente, tem projetos com poucos arquivos, tem projetos com centenas de milhares de arquivos. Então, a gente não pode ser inocente o suficiente de dizer que o meu script vai resolver todos os seus problemas, principalmente porque a gente trabalha com linguagens de programação diferentes, etc.

**[02:49]** Esses scripts, uma vez... uma vez que você entendeu aqueles conceitos que eu passei de acoplamento, aferente, eferente, instabilidade, abstração, facilmente você consegue reproduzir esses tipos de scripts utilizando IA para criar para você. Então, eu acho que eu não quero que você foque necessariamente em como esse script foi feito, mas sim na utilidade de ter uma visualização clara. Para entender os grandes gargalos aí no seu sistema, em relação, obviamente, ao acoplamento. A gente não está falando muito de detalhe de implementação, tá? Então, está aqui o nosso, entre aspas, e-commerce. Inclusive, no próprio cloud dele, né? E etc. Eu tinha até colocado para ele não... Para ele saber, na realidade, que isso aí era um projeto...

**[03:38]** Ele era um projeto que, de propósito, ele tinha sido feito, construído dessa forma, com acoplamento, com alguns bugs e coisas desse tipo. E aí, no próximo vídeo, você vai ter a oportunidade de ver um script que a gente consegue analisar, por exemplo, os níveis de acoplamento, e a gente vai seguir uma linha... até onde a gente faça uma refatoração e a gente consiga tirar, vamos dizer assim, da zona de perigo, classes que poderiam dar muito problema para o nosso sistema, beleza? Então, vamos nessa jornada, tem bastante vídeo aí para ir, tá? Nosso objetivo não é um curso de refatoração, novamente, nosso objetivo aqui também, nesse momento, não é ensinar... Como você trabalhar com IA, criar seus workflows, SDD, Harness. Eu não estou pensando em nada disso.

**[04:31]** Todos os prompts e coisas eu vou digitar na mão de uma forma simples para que a gente consiga entender, na realidade, na raiz, esses conceitos de acoplamento. Então, abstraia essa parte de a forma de trabalhar com IA. Isso aqui não é um curso de refatoração. Assim, uma forma clara de mostrar para vocês. Como que você consegue analisar a saúde entre os sistemas do seu sistema ao longo do tempo com essas informações, tá? Então, não fique esperando muito em relação ao prompt maluco que eu vou utilizar ou uma skill. Eu nem estou utilizando skill, estou utilizando skills que já vêm aqui nesse caso com o Cloud Code. Mas fora isso, basicamente é mão na massa e a gente vai comparando esses gráficos conforme a gente vai alterando e sentindo o que está acontecendo.

**[05:19]** Beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Main Sequence e As Zonas de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a04-main-sequence-e-as-zonas-de-acoplamento.md) · [Script de Geração para Calcular Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a06-script-de-geracao-para-calcular-acoplamento.md) →
