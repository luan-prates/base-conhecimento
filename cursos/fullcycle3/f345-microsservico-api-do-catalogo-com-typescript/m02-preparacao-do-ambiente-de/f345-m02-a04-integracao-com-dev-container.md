---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Preparação do ambiente de desenvolvimento"
aula: 4
titulo: "Integração com Dev Container"
duracao: "12:24"
status: transcrita
conteudo_id: 13754
video_id: "25d3e152-e6fb-4d90-b099-7ab01a5b4731"
temas: []
---

# Integração com Dev Container

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Preparação do ambiente de desenvolvimento](f345-m02-preparacao-do-ambiente-de.md)

← [Integração com Docker](../m02-preparacao-do-ambiente-de/f345-m02-a03-integracao-com-docker.md) · [Jest vs Node Test Runner](../m02-preparacao-do-ambiente-de/f345-m02-a05-jest-vs-node-test-runner.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuando a nossa saga, que é a nossa API do catálogo. Na última aula, nós fizemos ali a configuração do Docker, a configuração idêntica ao que a gente fez no microserviço número 1, exceto que ela vai ficar um pouquinho diferente por conta aqui do DevContainer, tornando mais simples a mudança de ambiente. Então, na última aula eu expliquei sobre a questão que eu posso ter uma configuração do Docker para Dev e prossepa a teste, como tem também para a produção. Nessa aula, nós vamos usar o DevContainer, ele vai nos ajudar a tornar essa configuração mais simples. Então, já vamos aqui para o VS Code. Eu quero relembrar o que a gente fez no último microserviço, que a gente acabou criando aqui um DevContainer, fazendo aqui a mescla do Dev e Emon, com o próprio Docker Compose dele, mas quando a gente olha pra cá, eu tenho um Docker Compose de Dev e tem um geral que eu posso rodar aqui por conveniência, para não ficar fazendo o "-f". Também dá para organizar isso numa pasta, enfim, isso aí seria uma questão de gosto ou de melhoria do projeto. Mas a questão que pode causar uma dificuldade é a gente manter esse Dev e esse Docker Compose aqui, que eles vão acabar sendo idênticos, né?

**[01:35]** A gente olhar a configuração aqui, aqui tem o RAPTMQ, aqui tem o banco de dados e o Node, aqui também. A diferença em relação... a gente tem alguma diferença em relação aos dois, que a gente está usando aqui um volume e aqui está usando o tempofs, e a gente pode ter essas configurações separadas, aí que entra essa dificuldade de a gente descrever as necessidades dos ambientes que a gente precisa. Eu tenho esse de Dev, que eu estou utilizando aqui uma SQL com um volume, mas eu poderia ter uma SQL com diretório temporário, mas aí fica abrigando meu ambiente de teste com o ambiente de Dev, mas claro que com essa configuração que nós fizemos aqui, você pode apenas fazer a mudança do seu DevContainer.json, que não está no controle de versão, e aqui você passa, eu expliquei isso lá no curso passado, você passa aqui apenas para DevComposer e Emmon, aí você pega esse outro cara ou pega qualquer outro aqui. Enfim, vamos começar aqui então nossa brincadeira. Eu poderia pedir para ele criar o DevContainer, ele vai lá, cria a pastinha, mas a gente vai fazer isso manualmente, copiando o que a gente já tem ali. Então, eu vou criar aqui meu DevContainer e copio, na verdade eu não copiei o arquivo, ah, eu copiei só o

**[03:16]** conteúdo dele. Então, vamos lá, DevContainer.json E aqui vamos colocar vídeo, micro-vídeo, catálogo português, é, vamos colocar em português, acho que o nosso projeto, ah não, está catalogue, vamos colocar catalogue, beleza. Então, aqui eu teria um Docker Compose dentro também, eu vou acabar copiando, porque nós fizemos mudança no curso anterior, é porque ele faz outra configuração aqui para o volume, a gente colocou um Cached apontando para o mesmo lugar, para dar mais performance. Então, eu estou com tantas coisas abertas aqui que eu estou tendo dificuldade na hora de clicá-lo. Então, eu vou criar aqui o Docker Compose YML, na verdade, sem o A.

**[04:23]** Então, aqui ele pega dessa pasta e pega o de dev, a princípio seria exatamente isso. Nós vamos apontar a pasta de trabalho para a mesma pasta, home barra node barra app, aqui os plugins ali para ter aquela experiência de um terminal melhor, com o ZShell, com o histórico e tudo mais. E aqui as extensões, o OctaJS, o JustRunner e o REST Client. Aí eu poderia colocar aqui também, a gente pode colocar as extensões padrões ali. Aqui, para copiar o ID da extensão, aí o SLint e o Priority também.

**[05:20]** Pronto, esse aqui é o básico que a gente precisa. Mas, eu não lembro de qual versão exatamente, o DevContainer permite que a gente tenha múltiplos ambientes. Olha só o que a gente vai acabar fazendo aqui. Esse camaradinho que está apontando para dev, então, eu vou criar aqui uma pastinha chamada de dev e passo esses dois carinhas para cá. Aí eu posso criar uma pastinha teste e passo esses dois camaradinhos para cá. Então, eu posso ter um primeiro nível de pasta dentro do .devcontainer e colocar as minhas configurações ali.

**[06:13]** E na hora que você vai rodar, a diferença é que o VS Code vai perguntar para você qual é o ambiente que você quer rodar. Então, olha que legal. Com essa configuração, eu posso chegar aqui e passar um teste. Então, eu não preciso mais de uma, ignorar o devcontainer. Dependendo do que você estiver fazendo, você pode usar aquela questão de ignorar o devcontainer no controle de versão, porque às vezes você tem alguma credencial sensível por conta de alguma extensão que você tem que colocar aqui, apesar que você pode ficar aí na ponta do VS Code. Mas agora, a gente vai ter esses múltiplos ambientes que vai tornar a coisa muito mais fácil. Então, aqui nesse teste, eu posso colocar o nomezinho teste e aqui eu posso colocar dev.

**[06:59]** Vou tentar colocar, na verdade, com traço. Fica melhor para mostrar os dois ambientes diferentes que a gente tem. Você pode ter os seus múltiplos Docker Compose apontando para as suas devidas pastas e aí vem as devidas diferenças. A princípio, eles estão iguais, mas você vai colocando configurações diferentes à medida que você vai evoluindo. Beleza, então agora, olha só. Quando eu fizer um Open Folding Container, ele vai pedir a pasta e logo em seguida ele vai perguntar, ele não vai abrir mais direto, ele vai perguntar qual o ambiente que você quer rodar. Vamos rodar o de teste? Beleza, então ele vai carregar as configurações, aquela mesma história, vai instalar um monte de coisas e vai tornar o nosso container para a dev.

**[07:50]** Inclusive, deve ter alguma coisa que eu fiz de errado aqui. Sempre olhe o terminal. Ele não conseguiu encontrar o meu... deixa eu voltar lá. Para a minha IDE. E aqui. Ah, na verdade é porque aqui agora são dois diretórios. Um em mais um nível, né? Então, show. Vamos lá. Open Folding Container, sempre ele vai te perguntar. Então, vamos para teste. Agora ele conseguiu identificar.

**[08:41]** Está instalando o servidor, acredito que vai dar certo. Quando ele chega nesse Installing Last Code Server aqui, vai dar certo. Então, olha só o que a gente tem. Lembrando que muitas extensões tem que ser reinstaladas, algumas extensões de produtividade, que não tem nada a ver com linguagem de programação. Eu já mostrei isso também no curso anterior. Eu tenho aqui uma listinha, vou deixar essa listinha, você pausa o vídeo aí e pode dar uma olhada. Tem Co-Pilot, vai acabar me ajudando aqui durante as aulas e outras coisas também. Todas as extensões estão aí. Eu tenho já o meu terminal bonitão aqui para poder trabalhar. Na verdade, não era esse terminal que eu queria.

**[09:41]** Deveria abrir o Zeshell por padrão. Está abrindo o Bash. Será que ele não instalou? Talvez eu tenha algum nome parecido. Faz o seguinte aqui. Toda vez que o seu container está um pouco estranho, faça o Fossil Rebuild. E aí ele destrói totalmente o container. Pode ter algum container que está sendo utilizado. Ele está fazendo tudo aqui do zero. Pronto. Depois que eu tive que reiniciar aqui o meu WCL, que estava dando problema para poder baixar alguns pacotes que ele precisa instalar e as coisas do DevContainer.

**[10:27]** Agora está certinho. Observe aqui que o nome está ali, DevContainer Microvideos Test. Então, exatamente seguindo esse nome que a gente está aqui. Então, ele usa essa configuração. Então, se eu preciso mudar para outra. Quando você já está com uma, você pode fazer um switch container. Então, eu posso mudar para Dev. Aí ele vai fazer o processo aqui para Dev. Está vendo? Tem o Dev aqui bonitinho. Vamos ver se ele abriu o terminal. Está aqui o terminal. Maravilha! Então, tem essas duas configurações. Isso vai fazer uma diferença enorme para o decorrer das aulas.

**[11:15]** E você vai ver, se você fizer essa configuração no seu projeto, como que vai ser o resultado. Inclusive, se a gente quiser aqui criar um Docker Compose que é reaproveitado. Enfim, dá para a gente poder pirar à vontade aqui. Então, já temos um ambiente idêntico ao que a gente tinha lá no Microvideos Test. Então, o que a gente pode fazer aqui? A gente pode criar um Docker Compose que é um pouco mais simples. Já tem o terminal, já posso rodar tudo. Inclusive, já tenho aqui o Nest para poder brincar. O Jest também para poder... Na verdade, o Jest não está como assim. Mas eu posso fazer o npm run test. Ele vai acabar executando os testes no final das contas.

**[12:02]** Deixa eu ver aqui. O Jest não está como assim. Mas eu posso fazer o npm run test. Ele vai acabar executando os testes no final das contas. Show de bola, pessoal. Então, já estamos preparados para começar de fato a codificar o nosso projeto. Vamos esquentar as mãozinhas que lá vem paulada de conteúdo. É isso aí. E até a próxima.

---

← [Integração com Docker](../m02-preparacao-do-ambiente-de/f345-m02-a03-integracao-com-docker.md) · [Jest vs Node Test Runner](../m02-preparacao-do-ambiente-de/f345-m02-a05-jest-vs-node-test-runner.md) →
