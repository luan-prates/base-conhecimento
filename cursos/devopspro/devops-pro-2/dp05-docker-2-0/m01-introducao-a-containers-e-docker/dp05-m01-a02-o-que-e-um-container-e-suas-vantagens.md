---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Introdução a Containers e Docker"
aula: 2
titulo: "O que é um container e suas vantagens"
duracao: "07:29"
status: transcrita
conteudo_id: 448
video_id: "c3e2103e-fa51-42a9-87e0-72efb87ba66f"
temas: []
---

# O que é um container e suas vantagens

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Introdução a Containers e Docker](dp05-m01-introducao-a-containers-e-docker.md)

← [Introdução](../m01-introducao-a-containers-e-docker/dp05-m01-a01-introducao.md) · [VM vs Containers](../m01-introducao-a-containers-e-docker/dp05-m01-a03-vm-vs-containers.md) →

## Transcrição

**[00:00]** Mas vamos lá, o que afinal de contas é um container? O container é uma tecnologia utilizada para executar aplicações de forma isolada. Então, quando eu falo em containers, eu falo em isolamento de processos. Eu gosto de comparar containers muito com containers mesmo que nós temos aí no nosso dia a dia. Essas grandes caixas de metal que nós utilizamos para transportar mercadoria. Por quê? Porque quando eu tenho um container de transporte, eu coloco lá diversas mercadorias vindo da China, vindo dos Estados Unidos, enfim, de qualquer lugar, e normalmente vem da China, mas eu consigo colocar diversas mercadorias dentro de um container e o transporte dele é muito facilitado, porque eu consigo colocar em caminhões, eu consigo colocar em navios, eu consigo estocar de uma forma muito simples, porque ele tem essa padronização, então eu consigo empilhar, consigo colocar lado a lado.

**[00:59]** E o legal é que quando eu vejo um container do lado de fora, eu não faço a menor ideia do que tem lá dentro. Eu não sei se é um carregador de celular, se é um celular, se é computador, não tenho a menor ideia. Eu tenho que abrir o container para poder saber o que está sendo transportado dentro dele. E quando a gente fala em tecnologia, é a mesma coisa. Eu não sei se é uma aplicação em Java, eu não sei se é uma aplicação em .NET, eu não sei se é uma aplicação em Java, eu não sei se é uma aplicação em .NET, eu não sei se é uma aplicação em Node, a não ser que eu entre dentro do container. E isso é totalmente possível, você vai aprender, inclusive, como fazer isso para resolver problemas caso esteja acontecendo algo na execução do seu processo. Mas só para entender melhor esse cenário, deixa eu abrir aqui a tela, deixa eu compartilhar aqui.

**[01:47]** O que acontece? Hoje, quando a gente fala em execução de processo, eu executo o meu processo aqui na minha máquina local. E quando eu boto aqui máquina local, eu boto aqui máquina para ficar melhor. Pode ser máquina local, pode ser data center, notebook, enfim. Quando eu estou executando aqui os meus processos, os meus diversos processos, pode ser data center, notebook, enfim. Quando eu estou executando aqui os meus processos, os meus diversos processos, pode ser aqui minha aplicação em Java, pode ser aqui a minha aplicação em .NET, pode ser aí o meu Python, o meu Java, todos esses processos, eles são executados de uma maneira em que tudo é executado na mesma máquina. Esses processos, eles se enxergam. E aí, quando eu aplico aqui tecnologia de containers, eu crio essa camada de isolamento.

**[02:39]** Nossa, ficou horroroso. Mas aqui, eu criei a minha camada de isolamento, onde os meus processos passam a ser executados dentro do container. E eles não fazem a menor ideia do que tem ali em volta, se tem outras aplicações. Porque, para eles, o container é o próprio sistema operacional. É a própria máquina que eu estou executando a aplicação. E a vantagem desse cenário, quando a gente trabalha com o uso de containers, é que eu posso executar o meu container na minha máquina local e eu tenho extrema portabilidade desses processos. Por quê? Porque esses containers aqui que estão sendo executados na minha máquina local, eles podem também ir para o meu serviço de nuvem.

**[03:33]** Eu posso pegar esse carinha aqui e executar ele lá no Azure. Certo? Posso pegar esse cara e executar no Azure. E não só no Azure. Eu posso pegar esse mesmo processo e rodar também na AWS. Deixa eu até mudar aqui a cor. Mas eu posso rodar aqui na AWS também. Eu posso executar em diversos ambientes diferentes, desde que eles executem containers. Então, eu consigo ter portabilidade, eu consigo primeiro, antes da portabilidade, eu consigo ter isolamento, eu consigo executar a minha aplicação sem que uma conflite com a outra, eu consigo ter também um melhor gerenciamento, porque eu paro de me preocupar com configuração do Tomcat, configuração do Apache, do Nginx, nada disso. Eu vou me preocupar com auração do Tomcat, configuração do Apache, do Nginx, nada disso.

**[04:26]** Eu vou me preocupar com a execução do container, eu vou gerenciar a execução do container. Então, facilita o ambiente de desenvolvimento, de operação. Eu consigo ter essa portabilidade entre ambientes, rodando em ambientes de nuvem, rodando em ambientes de cloud, rodando no meu ambiente local, como eu disse antes, o meu ambiente de desenvolvimento, ele fica muito mais semelhante com o meu ambiente de homologação, de produção. Então, eu tenho essa vantagem. Eu tenho também uma vantagem que eu gosto até de falar e me sinto até mais inteligente quando eu falo, que é a idempotência. Eu consigo garantir aqui que o processo que está sendo executado gosto até de falar e me sinto até mais inteligente quando eu falo, que é a idempotência. Eu consigo garantir aqui que o processo que está sendo executado no container, na minha máquina local, vai ter o mesmo comportamento sendo executado em outros ambientes.

**[05:16]** E toda vez que eu executar aquele processo, a minha aplicação, o meu banco de dados, a minha ferramenta dentro do container, ela vai ter sempre o mesmo comportamento. Então, eu tenho a execução isolada, eu tenho a portabilidade de execução, podendo rodar em vários ambientes. Eu tenho o fim do conflito de ambientes, porque eu estou rodando de uma forma isolada. Então, não importa o setup da minha máquina, o que importa é que ele execute containers, utilizando o container runtime, que a gente vai ver isso depois. Eu tenho muito mais independência da minha equipe de desenvolvimento, porque quando eu preciso montar esse ambiente, fica muito mais fácil de interagir também com a minha equipe de ops, porque quando eu quiser pegar ali o container que eu desenvolvi, a aplicação que eu desenvolvi e coloquei em container, e rodar aqui no ambiente de nuvem, fica muito mais fácil.

**[06:14]** Porque eu estou aqui, ó, utilizando uma tecnologia que isola a execução de processo. Eu consigo garantir a indempotência, que toda vez que eu executar esse container, vai ter o mesmo comportamento. Eu consigo ter aqui a indempotência que toda vez que eu executar esse container vai ter o mesmo comportamento. Eu consigo ter aqui a portabilidade de ambiente e eu tenho também uma maior velocidade de experimentação. Porque criar aqui um container é muito rápido. Você consegue montar a stack muito rápido. Então, basicamente, container é uma tecnologia para executar processos de forma isolada e você tem esses diversos benefícios. Mas um ponto muito comum que acontece quando a gente está aqui aprendendo sobre containers é fazer uma confusão em relação a máquinas virtuais.

**[07:01]** Porque olhando dessa forma aqui, executar processos de maneira isolada, executar aplicação em diversos ambientes, putz, isso aqui me cheira a máquina virtual, eu consigo fazer isso, eu consigo criar ali uma imagem da minha máquina virtual e rodar aqui minha VM lá no Azure, na AWS, também na minha máquina local, mas existe uma diferença em relação a containers e máquinas virtuais e a gente vai ver isso agora.

---

← [Introdução](../m01-introducao-a-containers-e-docker/dp05-m01-a01-introducao.md) · [VM vs Containers](../m01-introducao-a-containers-e-docker/dp05-m01-a03-vm-vs-containers.md) →
