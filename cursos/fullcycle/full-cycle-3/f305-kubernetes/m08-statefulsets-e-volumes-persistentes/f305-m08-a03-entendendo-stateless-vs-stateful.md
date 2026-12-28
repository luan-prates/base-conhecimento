---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Statefulsets e volumes persistentes"
aula: 3
titulo: "Entendendo Stateless vs Stateful"
duracao: "11:04"
status: transcrita
conteudo_id: 6879
video_id: "2009f636-430d-4fb4-8f0d-3741da6570f3"
temas: []
---

# Entendendo Stateless vs Stateful

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Statefulsets e volumes persistentes](f305-m08-statefulsets-e-volumes-persistentes.md)

← [Criando volume persistente e montando](../m08-statefulsets-e-volumes-persistentes/f305-m08-a02-criando-volume-persistente-e-montando.md) · [Criando StatefulSet](../m08-statefulsets-e-volumes-persistentes/f305-m08-a04-criando-statefulset.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Eu prometo para você que eu vou fazer o meu melhor com os meus dons artísticos para tentar te explicar da melhor forma possível um assunto que é muito importante, pelo menos para você saber, em relação à parte do Kubernetes, que são os famosos Stateful Sets. O que é um Stateful Set? Como eu falei para você antes, nós temos dois tipos básicos de aplicação aplicações stateless e aplicações stateful. Esse aqui é um ponto importante, deixa eu colocar um format, aumentar minha fonte aqui. Esse é um grande ponto aqui que a gente precisa saber. O grande ponto é que as aplicações stateless, elas não precisam guardar estado, ela não precisa guardar informação, ela recebe uma chamada, ela processa, consulta até um banco de dados, consulta uma API, retorna a resposta e acabou. Já uma aplicação stateful, essa aplicação tem que manter estado, ela tem que manter o dado, se ela não fizer isso, não tem sentido, não tem como ela funcionar. A forma mais fácil de a gente entender uma aplicação stateful, é pensando em um banco de dados. Então a partir de agora a gente tem o nosso banco de dados. Vamos lá, então vamos lá. Eu tenho aqui a minha

**[01:44]** aplicação, deixa eu pintar de uma corzinha diferente aqui pra você. Aplicação aqui, essa minha aplicação é o meu MySQL, olha que maravilha, é o meu MySQL, essa minha aplicação, eu estou feliz e contente porque eu tenho o meu banco de dados. Legal? Então eu tenho o meu banco de dados, estou feliz e contente. Agora o que acontece, essa minha aplicação MySQL, ela tem o que junto com ela, não tem como escapar, ela tem um database, ela tem um disco aqui com ela.

**[02:38]** Você tem que concordar comigo, eu tenho um disco aqui nessa minha aplicação. Então tudo o que acontece aqui nessa minha aplicação MySQL, eu tenho um bendito de um disco. Informação vai do meu sistema e vai para o meu disco, para o meu banco de dados. Não tenho o que fazer, faz parte do jogo, é assim que funciona um banco de dados. Quer dizer que se essa aplicação morrer, esse meu disco de dados não pode morrer, senão os dados vão ser perdidos. Até então a gente pode fazer o que? No final das contas fazer exatamente como a gente fez no vídeo anterior, eu crio um disco persistente, atacho aqui no meu deployment do MySQL e eu estou feliz. Mas às vezes o meu MySQL não funciona mais sozinho Wesley. O meu MySQL tem aqui os meus slaves, os meus followers, então vamos lá, vou colocar que esse meu cara aqui é o slave 1 e esse meu cara aqui é o slave 2. E esse aqui é o meu MySQL master. O que acontece no final das contas?

**[04:06]** Vamos imaginar que nessa topologia aqui do meu MySQL, todo mundo vai gravar aqui no meu banco de dados master, e todo mundo vai começar a ler nos meus slaves. Até então ok. Agora vamos pensar que cada cara desse aqui, cada cara desse aqui que a gente acabou de falar, cada cara desse no kubernetes ele vai ser o que? Um pod. Aí a minha primeira pergunta que fica pra você, como que eu sei qual desses aqui vai ser o master, qual vai ser o slave ali no meu pod?

**[05:00]** Essa é a minha primeira pergunta. A segunda pergunta é o processo de carregamento. Por que? Primeiro o master carrega, depois que o master carregar, o slave vai carregar, e esse slave o que ele vai fazer? Ele vai pegar os dados do disco do meu master e vai jogar pra ele, pra ele sincronizar. Aí quando esse slave 1 estiver pronto, o que vai acontecer? O slave 2 vai subir e vai copiar agora os dados do slave 1. O slave 2 não vai mais pegar o dado do master, vai ler o slave 1 pra todos os dados agora estarem sincronizados.

**[05:52]** Ok? Acho que não tem nenhum segredo com o que eu acabei de mostrar até agora aqui. Agora lembra galera, tudo isso é pod. Mas lembra quando a gente trabalha com deployment? No deployment, quando a gente trabalha com deployment, a gente tem uma regrinha aqui né? A gente tem o nome do deployment, mais o nome do replica set, barra, o random que vai gerar aqui. Esse cara aqui é o cara que vai nos definir, no final das contas, o nome dos nossos pods. Correto? Primeira pergunta, se eu mandar subir três réplicas desse pod, os três vão subir ao mesmo tempo. De qual esses caras aqui vão ler? Quais desses aqui vão ser o master? Depois que o master subir, como que o cara, o outro cara que vai subir, vai saber que é o master? Como que eu subo um de cada vez? Como que eu subo um, sincronizo, subo outro, sincronizo? Você consegue perceber que a gente está num super problemão quando a gente está trabalhando com deployment e tem uma aplicação stateful? Quando a gente está falando de uma aplicação stateful, a gente precisa de uma aplicação que ela escale de

**[07:36]** forma ordenada, ok? Primeiro sobe o slave 1, slave 2, slave 3, slave 4, o slave 1 pega do master, o slave 2 pega do slave 1, o slave 3 pega do slave 2 e tem toda essa coordenação. E se você percebeu, não dá pra gente fazer isso com pods. Definitivamente não dá. E o processo então de downsize é pior ainda. Vamos imaginar que agora eu tenho três pods aqui, eu falo que eu quero ficar agora apenas com dois pods. Quero ficar aqui apenas com dois pods. Aí o kubernetes fala, ok, eu vou matar um deles e mata o master. E aí o que aconteceu? Ferrou duplamente. Então a gente precisa de ter um mecanismo que nos ajude nesse tipo de processo. A gente precisa de um mecanismo que faça com que a gente consiga escalar horizontalmente, mas que ele escale baseado em determinada ordem. A gente precisa também de um mecanismo que quando a gente desescale, ou seja, começa a remover nodes, a gente remova de trás pra frente e não de frente pra trás, que nem uma pilha. Você vai colocando as coisas e começa, o último que entrou é o último que sai. É o primeiro que sai, o último que entrou é o primeiro que sai, porque senão o master vai enrolar. Então se você perceber, é um outro mundo quando a gente está trabalhando com stateful, utilizando o

**[09:21]** kubernetes. Aquelas réplicas daqueles nomes malucos que o kubernetes acaba gerando pra gente, não funciona mais, infelizmente, ok? Existe como a gente resolver esse problema? Existe! E a forma que a gente fala pra existir é trabalhar com um cara que a gente chama de stateful set. O stateful set é um objeto do kubernetes, muito parecido com o deployment, mas que ele tem essas nuances aí pra gente. Ele tem essas nuances que vão nos ajudar a criar os pods em determinadas áreas, os pods eles não vão ter um nome mais randômico, eles vão seguir uma ordem pra gente conseguir trabalhar. Na hora que a gente cria um cara, um outro banco de dados é criado, então a gente consegue fazer um monte de coisa quando nós estamos trabalhando ali com stateful set. E é isso que eu quero passar pra vocês agora, como que você pode trabalhar com stateful set e eu acredito que a diferença, você já entendeu, entre a diferença entre o deployment e o stateful set. Agora a grande sacada é como que eu consigo trabalhar com esse cara? Você vai ver que as mudanças são mínimas pra você utilizar o stateful set, trabalhando com kubernetes, mas ainda são mudanças e no próximo vídeo eu quero mostrar pra você como que a gente consegue fazer isso e eu quero brincar pra que você consiga entender cada um desses pontos.

**[10:56]** Maravilha? Um grande abraço, te vejo no próximo vídeo.

---

← [Criando volume persistente e montando](../m08-statefulsets-e-volumes-persistentes/f305-m08-a02-criando-volume-persistente-e-montando.md) · [Criando StatefulSet](../m08-statefulsets-e-volumes-persistentes/f305-m08-a04-criando-statefulset.md) →
