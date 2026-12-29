---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 2
titulo: "Como funciona volume no Kubernetes"
duracao: "08:17"
status: transcrita
conteudo_id: 757
video_id: "78d2dc81-17cc-472a-a996-a74df90fb091"
temas: []
---

# Como funciona volume no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a01-introducao.md) · [Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a03-volume.md) →

## Transcrição

**[00:00]** Bom, então agora, antes da gente começar a falar sobre persistência com volumes no Kubernetes e essas paradas, eu quero bater um papo com você sobre o comportamento das nossas aplicações em relação a persistência de dados. Eu quero falar sobre aplicações stateful e aplicações stateless. Deixa eu botar aqui o board para mostrar para você melhor, mas o que é uma aplicação stateless e o que é uma aplicação Stateful? Eu vou usar como exemplo aqui uma aplicação web, certo? Uma web application. Vamos falar aqui sobre um portal de notícias, certo? Quando eu estou desenvolvendo aqui a minha aplicação web, o meu portal de notícias, essas informações das notícias, do site, a notícia, quem fez, o cadastro dos usuários, classificação das notícias, comentários, normalmente isso não é persistido no processo da aplicação web.

**[00:56]** Não é a aplicação web que vai armazenar essas informações. Normalmente, eu vou persistir essas informações em um database, em um banco de dados. Aí pode ser um PostgreSQL, um MySQL, SQL Server, Oracle e por aí vai. Mas essas informações, elas são persistidas no banco de dados. E quando eu não persisto nenhuma informação na minha aplicação web ou no meu processo, essa aplicação tem um comportamento stateless, certo? Ou seja, ela não armazena estado. Se eu detonar esse processo, detonar todo o file system do meu ambiente e subir a aplicação novamente, a minha aplicação não tem tem impacto porque ela não persiste nenhuma informação no seu file system já o banco de dados tem um comportamento diferente porque em algum lugar aqui do banco de dados no ambiente do banco de dados eu vou ter opa eu vou ter aqui o file system ou seja eu voltei aqui um sistema de arquivos onde eu vou persistir essas informações, certo? Os meus dados vão estar aqui. E aí, toda vez que eu penso em mudar esse meu ambiente de lugar ou toda vez que eu preciso fazer uma manutenção ali no meu ambiente, eu preciso me preocupar com essas informações.

**[02:25]** E aí, normalmente, a gente faz aqui um backup dessas informações enfim quem nunca perdeu um backup aí teve problemas em relação a restaurar os dados em um banco de dados caro já tive por isso várias histórias em relação a isso eu tenho certeza que você também conhece. E esse tipo de aplicação é o que a gente chama de stateful, certo? Stateful. Então, toda vez que eu trabalho com aplicações, com processos stateful, eu preciso me preocupar com a persistência de dados, eu preciso me preocupar com o file system, eu preciso me preocupar com o diretório do meu processo.

**[03:11]** Agora, vamos dizer que a minha aplicação web aqui, além de armazenar dados no banco de dados, ela também persiste dados dentro da aplicação, como, por exemplo, imagens. Aí, essa aplicação também vai ser stateful. Ou seja, ela vai persistir dados também. É claro, tem como a gente trabalhar aqui de uma forma onde eu não centralizo essas informações na minha aplicação web. Eu poderia, por exemplo, criar aqui desacoplado um servidor S3, um servidor de arquivos para a minha aplicação web persistir aqui as informações no S3. E aí a minha aplicação continuaria sendo stateless. Mas aqui eu estou botando um cenário que isso não aconteceria.

**[04:00]** Pois é, por que eu estou dando essa volta aqui falando sobre as características de aplicações Stateful e Status? Porque toda vez que eu estou trabalhando com aplicações Stateful e estou colocando essa aplicação para rodar em ambiente de containers, eu tenho que tomar um certo cuidado. Por quê? Porque quando eu trabalho com containers, o container, ele por si só é efêmero. Ou seja, ele morre e nasce a qualquer momento. Quando eu tenho aqui o meu app rodando em container, e ele tem aqui um file system, eu tenho aqui todo o file system sendo executado dentro dele, no momento em que esse container morre, que ele é eliminado, por padrão, o que acontece? Tudo vai embora.

**[04:46]** Inclusive o file system que tinha lá todas as minhas informações, porque por si só o container não faz o armazenamento do meu file system em outro lugar. Quando eu quero manter um diretório do meu container que está rodando aqui a minha aplicação e eu preciso salvar as informações desse file system o que eu faço? Eu mapeio aqui um volume a gente já falou sobre isso inclusive no curso de Docker, eu falo sobre isso lá, mas só revisando aqui o conteúdo eu preciso pegar essa informação que está no meu file system e colocar num meio externo utilizando o volume, certo?

**[05:31]** Então é por isso que é importante você entender que quando a sua aplicação é stateful, ela armazena estado, você precisa ter aqui esse cuidado, senão você vai perder aqui as informações referentes à sua aplicação certo e quando a gente fala de doc é muito mais simples trabalhar com esse tipo de persistência de dados quando a gente armazena ali utilizando o volume no doc porque eu tenho ali basicamente dois tipos não tenho o bind mount que mapeia lá o meu volume o meu diretório do container no sistema de arquivo da minha máquina host da máquina que está executando ali é o container e eu tenho também o volume gerenciado pelo doc certo é uma forma simples de você gerenciar volume em containers quando Quando a gente vai para o Kubernetes, existe uma complexidade muito maior, porque o Kubernetes em si, ele é complexo, né? Você vai trabalhar com o Kubernetes, você vai ver que ele é muito diferente do Docker em relação a recursos e também a complexidade. ele tem muito mais recursos, mas ele também é muito mais complexo.

**[06:53]** Mas tem três elementos chaves aqui em relação ao Kubernetes para gerenciar o estado das nossas aplicações que são muito importantes você entender. O volume, que vai ser a representação de volume, a representação de storage que você vai utilizar, vai ser o storage que você vai utilizar para persistir as suas informações, o persistent volume, que vai ser a representação do volume no cluster Kubernetes, e o persistent volume clã, que vai ser a solicitação de uso. Calma, a gente vai ver cada um deles aqui passo a passo, mas eu quero que você entenda que existem esses três pontos você sempre tem que estar em mente toda vez que você está trabalhando com aplicações stateful você tem que se preocupar com o volume e toda vez que você vai trabalhar com o volume no kubernetes você tem que pensar nesses três elementos no volume que você vai utilizar no persistent volume e no persistent volume clã certo então aqui eu queria que você entendesse exatamente isso aplicações stateful aplicações stateless e esses três elementos quando o assistente volume clã, certo? Então, aqui eu queria que você entendesse exatamente isso.

**[07:45]** Aplicações stateful, aplicações stateless e esses três elementos. Quando você está trabalhando com stateless, que não persiste nada, não persiste volume, que é normalmente a sua API ou a sua aplicação web, caso não tenha dados adicionais persistidos nela, você não vai se preocupar com isso. Mas, não é sempre que a gente trabalha com aplicações stateless, então agora vamos falar sobre esses três elementos do Kubernetes que ajudam a gente a persistir as informações.

---

← [Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a01-introducao.md) · [Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a03-volume.md) →
