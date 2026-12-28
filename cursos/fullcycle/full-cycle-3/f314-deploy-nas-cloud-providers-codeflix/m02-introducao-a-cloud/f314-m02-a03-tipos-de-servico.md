---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Introdução a Cloud"
aula: 3
titulo: "Tipos de serviço"
duracao: "06:11"
status: transcrita
conteudo_id: 11584
video_id: "93f28edf-64ee-4a00-9923-3fbc3be79425"
temas: []
---

# Tipos de serviço

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Introdução a Cloud](f314-m02-introducao-a-cloud.md)

← [O que é cloud](../m02-introducao-a-cloud/f314-m02-a02-o-que-e-cloud.md) · [Introdução](../m03-aws/f314-m03-a01-introducao.md) →

## Transcrição

**[00:00]** Sou de bola, então você já sabe o que é computação em nuvem, sabe as principais vantagens, como ajuda no processo de desenvolvimento e de entrega de software, mas quando nós falamos em computação em nuvem, eu tenho alguns tipos diferentes de serviço de nuvem, eu tenho categorias de serviços de nuvem. Então agora eu quero te mostrar exatamente cada um deles, certo? Eu tenho aqui uma ilustração, primeiro começando pelo modelo on-premise, pelo modelo de datacenter, e eu separei aqui o seguinte, o que é gerenciado por você aqui de rosa e aqui o que é gerenciado pelo cloud provider, aqui com verde, azul, enfim, não sei, mas no modelo on-premise, tudo é gerenciado por você, você vai gerenciar aqui a rede, armazenamento, servidores, virtualização, sistema operacional, middleware, tudo, tudo, tudo é feito por você, da rede até a aplicação, e aí quando a gente vai para o modelo de nuvem e entende quais são os tipos de serviço e o nível de responsabilidade que você vai ter em cada um deles, fica muito claro que você vai ver que a quantidade de operação que você vai ter que fazer em relação ao on-premise, muda drasticamente. Vamos começar pelo primeiro modelo, primeiro tipo de serviço de nuvem, que é o infraestrutura como serviço, ou infrastructure as code, meu inglês é meio João Santana, mas tudo bem.

**[01:33]** O que acontece nesse modelo? Esse modelo é o mais próximo do servidor, do on-premise, porque nesse modelo de serviço, você vai ter a infraestrutura, você vai ter aí uma máquina virtual, onde você vai ter um sistema operacional que você vai ter que gerenciar. Então, a diferença, a separação de responsabilidade aqui, é que a rede, o armazenamento, servidores, virtualização, basicamente todo o hardware que é utilizado nessa infraestrutura, nesse serviço, vai ser responsabilidade do cloud provider, o servidor, o serviço de nuvem, é que vai cuidar dessa parte do servidor. E aí, quando a gente fala na sua responsabilidade, qual vai ser? Sistema operacional, middleware, runtime, dados, aplicação, o que significa isso? Você vai ter que gerenciar o sistema operacional, atualizar ele, aplicar patch de segurança, rodar antivírus, tudo que é necessário para gerenciar o sistema operacional.

**[02:42]** Você também vai ter que instalar runtime, como Java, .NET, Python, PHP, o que a sua tecnologia utiliza como dependência para rodar a aplicação, você que vai ter que instalar nesse servidor também. E, além disso, você vai ter que gerenciar a aplicação, que você vai rodar a aplicação nesse ambiente, e também os dados gerados por essa aplicação. Vai ter que fazer backup, vai ter que salvar em outro lugar, cuidado da rotina de restore dos dados, tudo isso você vai ter que fazer. Já quando a gente vai para o outro modelo, para o próximo modelo de serviço, que é o plataforma como serviço, a gente já tem menos responsabilidade. Por quê? Porque rede, armazenamento, servidores, virtualização, sistema operacional, middleware, runtime, tudo isso, quem cuida é o cloud provider. E aí, qual vai ser a sua preocupação? Rodar a aplicação e gerenciar os dados gerados por essa aplicação. Nesse modelo aqui, o servidor, a máquina virtual que você trabalha, os recursos computacionais, eles ficam abstraídos. Eu tenho uma camada de plataforma que abstrai isso para mim. Um exemplo clássico aqui desse modelo de plataforma como serviço, que a gente vai utilizar aqui, é os modelos de Kubernetes como um serviço, como o AKS, EKS, o GKE, todos esses caras, você vai solicitar a criação de um cluster Kubernetes, mas você não vai fazer a menor ideia de quais são os servidores, de quais máquinas virtuais estão rodando, você não vai conseguir

**[04:26]** acessar as máquinas virtuais, você vai interagir diretamente com o cluster Kubernetes. Então, todo esse setup aqui, quem vai fazer e gerenciar é o cloud provider, você não vai se preocupar com o Linux que está rodando o cluster Kubernetes, você não vai se preocupar com isso, você não vai se preocupar em gerenciar o container runtime, o container G ou o cryo, que vai estar rodando para executar os containers no cluster Kubernetes. Nada disso vai ser responsabilidade sua. O que você vai ter que se preocupar? Em executar a aplicação corretamente no cluster, em gerenciar os dados que vão estar lá e todo o resto, quem cuida é o cloud provider. E o último modelo, que é o que você vai ter o menor trabalho, é o de software como serviço, onde você tem tudo sendo gerenciado pelo seu serviço de nuvem, onde você só vai se preocupar em utilizar aquele software. Um exemplo legal disso é o Office 365, Google Docs, Google Drive. Tudo isso, você não faz a menor ideia de onde roda, qual a plataforma que roda, em que é escrito esse projeto, esse software. Você não faz a menor ideia, você simplesmente vai lá, autentica e usa. Então, o software como serviço é o que dá menos trabalho na hora de gerenciar, beleza?

**[05:56]** Então, esses são os três tipos de serviços que você tem em um cloud provider. É importante você saber cada um deles e qual é o nível de responsabilidade que você vai ter também utilizando cada um deles.

---

← [O que é cloud](../m02-introducao-a-cloud/f314-m02-a02-o-que-e-cloud.md) · [Introdução](../m03-aws/f314-m03-a01-introducao.md) →
