---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Introdução"
aula: 3
titulo: "Docker descontinuado, e agora?"
duracao: "05:07"
status: transcrita
conteudo_id: 66
video_id: "b9bd0fac-3928-4149-a668-9c6976e768f0"
temas: []
---

# Docker descontinuado, e agora?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Introdução](dp15-m01-introducao.md)

← [Arquitetura do Kubernetes](../m01-introducao/dp15-m01-a02-arquitetura-do-kubernetes.md) · [Introdução](../m02-instalacao-das-ferramentas-do-curso/dp15-m02-a01-introducao.md) →

## Transcrição

**[00:00]** Na versão 1.20 do Kubernetes, o Docker foi considerado deprecated ou descontinuado como um container runtime compatível com o Kubernetes. O que isso significa? Antes vamos entender o que aconteceu. O Kubernetes tem o container runtime interface, que é uma interface de comunicação entre o kubernetes e o container runtime que está sendo utilizado ali para executar os containers do kubernetes o docker ele nunca implementou o container runtime interface diferente do containerd do cryo esse sim sempre implementaram para utilizar o docker como container runtime no Kubernetes, existia um adaptador chamado do Docker Stream que fazia esse meio de campo entre o container runtime interface e a interface de comunicação do Docker. E esse projeto era mantido pela equipe do Kubernetes.

**[01:00]** Só que com a versão 1.20 eles falam cara não faz sentido mais manter esse projeto existem outras opções de mercado que eu posso utilizar e que inclusive tem mais performance do que o docker como container runtime no kubernetes e cara não faz sentido manter esse cara por isso que ele foi considerado deprecated não é o docker que foi considerado não é o que foi considerado foi o porque ele sim não vai ter mais manutenção ali da equipe do Kubernetes. Amirantes que é a empresa que cuida do que é a versão paga do já anunciou que vai fazer a manutenção desse projeto, vai pegar esse projeto Docker Team para ela.

**[01:48]** Mas ainda não tem aí nada muito claro em relação a isso. Mas o que muda para a gente que trabalha com Kubernetes? Praticamente nada. Porque o que acontece? O Docker tem um padrão para seguir, no caso, para a criação de imagens e execução de containers, que é o Open Container Initiative. É um padrão aberto em que vários containers runtime implementam esse OCI, inclusive o Docker. E junto com o Docker tem o ContainerD, tem o Cryo,, RKT, todos esses caras implementam o OCI. Então o que isso significa? Significa que uma imagem criada com o Docker e um container que eu executo com o Docker, eu também posso utilizar o container Gd ou o crial para isso.

**[02:50]** Eu posso pegar uma imagem Docker e criar um container baseado nessa imagem, utilizando o container.d, utilizando o crial, utilizando o Podman, que também implementa esse cara. Então, nada muda para nós que construímos aplicações e trabalhamos com docker no nosso dia a dia porque nós localmente vamos utilizar o docker para criar as imagens e os containers de teste parará tudo certo e quando fosse executado no cobernet eu vou utilizar um outro container runtime como container como mas utilizando a mesma imagem porque porque todos eles implementam o ou se aí então eu tenho aí compatibilidade entre os containers fantasia inclusive você vai criar aqui no nosso curso um como um curso cobert utilizando o kind é uma solução para rodar o Kubernetes utilizando containers, que utiliza o containerd como container runtime e não utiliza o Docker. Então, cara, você já usa isso no seu dia a dia. Tem outras soluções que utilizam o containerd, por exemplo, o K3S, ele utiliza o containerd por padrão e não utiliza o docker até por conta do container de ser mais leve, então pra gente que desenvolve não muda nada pra quem trabalha com infraestrutura e trabalha com cluster kubernetes on-premise, aí muda porque você vai ter que montar um outro cluster kubernetes atualizando pra versão 1.20 e vai ter que montar o outro que eu chego bar net atualizando para versão 1.20 e vai ter que trocar o container runtime utilizando o container de e não doc ou utilizando o cryo

**[04:33]** enfim você vai utilizar um outro container runtime não vai utilizar o doc nós que trabalhamos ali alto nível sem trabalhar diretamente com a máquina não tem problema nenhum quem trabalha com serviços de Cloud como AKS e EKS também cara não se preocupe vai ter um serviço de cada player de nuvem para fazer essa atualização e quem vai gerenciar o container runtime são eles não é gente e como tem essa compatibilidade nada muda pode ficar tranquilo segue o jogo

---

← [Arquitetura do Kubernetes](../m01-introducao/dp15-m01-a02-arquitetura-do-kubernetes.md) · [Introdução](../m02-instalacao-das-ferramentas-do-curso/dp15-m02-a01-introducao.md) →
