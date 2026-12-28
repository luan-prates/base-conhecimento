---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Iniciando com Kubernetes"
aula: 4
titulo: "Criando primeiro cluster com Kind"
duracao: "06:29"
status: transcrita
conteudo_id: 6844
video_id: "ce90a464-5852-406c-8bb6-1ba56366c1cc"
temas: []
---

# Criando primeiro cluster com Kind

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Iniciando com Kubernetes](f305-m02-iniciando-com-kubernetes.md)

← [Dica start Kind](../m02-iniciando-com-kubernetes/f305-m02-a03-dica-start-kind.md) · [Criando cluster multi node](../m02-iniciando-com-kubernetes/f305-m02-a05-criando-cluster-multi-node.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a colocar a mão na massa e nós vamos criar o nosso primeiro container aí. Kubernetes, container, kubernetes? Não, também né, o kubernetes vai estar rodando no container porque a gente está utilizando o kind, mas nós vamos criar o nosso cluster kubernetes utilizando o kind. Como que a gente vai fazer isso? Faremos o seguinte, se você olhar aqui, eu vou digitar o comando kind e você vai perceber que eu tenho diversas opções aqui. O comando super importante que você vai ter que ficar ligado, principalmente, é esse cara aqui, é o create e o delete. Ah, e o get também, você vai precisar desses três comandos que são os principais aqui. Eu vou, nessa aula aqui especificamente, mostrar algumas variações que você pode fazer na hora que você for instalar o kind. Então vamos lá, porque isso é importante e vai mudar completamente a forma de como você trabalha, principalmente porque por padrão o kind só vai criar um node para você e a gente pode querer um cluster com mais opções. Então vamos lá, como é que nós vamos fazer aqui. Primeira coisa, você vai digitar aqui, kind create cluster, e quando você dá um kind create cluster e dá um enter, ele vai iniciar o processo aqui de instalação de um novo cluster. Uma coisa importante aqui pra você é, ele vai ficar mostrando o status desse processo de instalação aqui durante todo o processo, demora um pouquinho, mas uma coisa você vai perceber é que

**[01:44]** aqui tem um quadradinho, um pacotinho só, um controlinho remoto. Por que isso está acontecendo? Porque você vai ter apenas uma máquina, basicamente, é isso que está acontecendo aqui. Então olha só que interessante aqui, você vai perceber que aqui no meu kind, eu já estou com o kind aqui rodando e ele vai falar o seguinte, Wesley, se você agora quiser se conectar com esse cluster, você vai ter que usar esse comando aqui, kubectl cluster info menos menos context kind kind. Wesley, o que é isso? Para que serve essa parada? Vamos lá, somente pra você entender galera, quando você está trabalhando com kubernetes, esse kubectl ele basicamente é um client que vai se conectar no seu cluster. Porém, para que ele consiga se comunicar com o seu cluster, existe um arquivo, deixa eu te mostrar aqui, você vai ter uma pasta chamada .kub e dentro dessa pasta .kub você vai ter o config. Esse config aqui, basicamente, ele vai ter todas as credenciais certificado e etc, para você poder acessar um cluster. O mais interessante de tudo é que você pode ter o kubernetes, esse config aí, com diversos clusters, então vamos imaginar Wesley, eu tenho, por exemplo, no meu kub config, um cluster na digital ocean, um

**[03:26]** cluster ali no Azure, um cluster na AWS, então eu posso ter todos esses clusters configurados, mas obviamente eu consigo mexer apenas um de cada vez. E para eu mexer um de cada vez, apenas, o que que eu preciso? Eu preciso mudar o contexto, eu falo em qual cluster eu quero mexer agora, e aqui nesse kubectl se você perceber, ele está fazendo exatamente isso, ele está falando, se você quiser mexer com esse cluster do kind, você vai digitar kubectl clusterinfo, menos menos context, kind, vai ser o nome do nosso cluster aqui. Então isso aqui, galera, é muito, muito importante, se você não fizer isso, você não vai conseguir falar com o seu cara. Então, o que eu vou fazer? Eu vou colar esse camarada aqui, e prontinho, olha só o que ele falou, agora eu tenho um kubernetes rodando nesse local aqui, o kubedns está nesse endereço, e etc, e etc.

**[04:34]** Então, o que que acontece? Agora eu tenho um cluster kubernetes rodando, que nesse caso vai ser só um nó, e também eu tenho o meu kubectl apontando para esse cara, esse é o comando que você precisa dar, legal? Como que eu sei que está tudo funcionando? Primeiramente, se você está trabalhando com o kind, você vai perceber que para tudo isso funcionar, você tem que ver que o docker tem que estar rodando um container. Vamos dar aqui um docker ps, você vai ver aqui que eu tenho um container rodando, que é o kind control plane, está vendo? Esse cara aqui é o nosso kind rodando, então a gente sabe que está tudo bonitinho aqui, está funcionando. Mas a melhor forma de você ver aqui, nesse momento, é você vai dar um kubectl get nodes, olha só que interessante, ele vai trazer pra você todos os nodes do seu cluster kubernetes. Nesse meu caso, eu tenho apenas um node, que é o kind control plane, e está aqui ready, ou seja, está falando que está pronto, que a gente pode sair utilizando esse camarada, legal?

**[05:50]** Então, isso aí é um ponto extremamente importante pra você entender. Então, se você chegou até aqui, está ótimo, a gente conseguiu criar, a gente conseguiu trabalhar, tudo certinho. No próximo vídeo, nós vamos apagar esse cara, nós vamos criar um novo camarada, e esse outro cara, no final das contas, o que a gente vai fazer com ele? Nós vamos criar mais nodes utilizando o kind. Maravilha? Então, vamos lá e a gente se vê daqui a pouco.

---

← [Dica start Kind](../m02-iniciando-com-kubernetes/f305-m02-a03-dica-start-kind.md) · [Criando cluster multi node](../m02-iniciando-com-kubernetes/f305-m02-a05-criando-cluster-multi-node.md) →
