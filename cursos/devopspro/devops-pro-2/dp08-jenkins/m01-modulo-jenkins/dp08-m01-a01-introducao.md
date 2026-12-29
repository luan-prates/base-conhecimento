---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Jenkins"
modulo: "Módulo Jenkins"
aula: 1
titulo: "Introdução"
duracao: "02:51"
status: transcrita
conteudo_id: 207
video_id: "149daaa1-c2bb-450a-a104-26169de2b4ba"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Jenkins](../dp08-jenkins.md) › [Módulo Jenkins](dp08-m01-modulo-jenkins.md)

[Instalação do Jenkins](../m01-modulo-jenkins/dp08-m01-a02-instalacao-do-jenkins.md) →

## Transcrição

**[00:00]** Agora que você tem a capacidade de executar aplicações no Kubernetes de forma escaláveis, resilientes e com segurança, chegou a hora de automatizar esse processo de entrega no Kubernetes. E para isso, eu vou utilizar ferramentas de CI-CD. Mas afinal de contas, o que é o CI-CD? CI-CD é o processo de automação, onde a integração contínua, que é o CI-CD? CI-CD é o processo de automação, onde a integração contínua, que é o CI, nada mais é do que incorporar o código que eu estou desenvolvendo junto com o que já foi desenvolvido, gerando um artefato de entrega. Isso é a integração contínua. Nessa pipeline de integração contínua, pipeline de integração contínua é comum você ter estágios onde você pega esse código está desenvolvimento faz testes unitários para ver se está tudo certo faz análise de código e passando por todos esses estágios você gera o seu artefato de entrega que no caso da gente aqui mas é uma imagem doc e caso ele não passe em um desses estágios a pipeline é reprovada e o código não é incorporado. Isso me dá automação na hora de gerar o meu artefato, ou seja, você não vai ter que mais gerar o seu build lá na sua máquina local e jogar com um FTP ou algo assim. Tudo isso é feito de forma automática a partir do momento que você comita o seu código no seu repositório Git.

**[01:30]** E logo em seguida, passando a integração contínua, eu tenho a entrega contínua, que é o processo de pegar esse artefato e incorporar ele em um ambiente. Pode ser uma logação, desenvolvimento, teste, enfim. Dep depende do estágio que você está de entrega daquele fonte. E claro, assim como na integração contínua, a entrega contínua também tem estágios de avaliação. Você pode fazer um teste funcional para ver se está tudo funcionando, teste de integração, pode ter uma aprovação manual e passando por esses estágios, esse artefato é inserido no ambiente de produção, homologação, depende das regras e o que você está fazendo. Aqui nós vamos utilizar o Jenkins como ferramenta de CI e CD.

**[02:21]** Nós vamos passar por todo o processo, desde a instalação do Jenkins até a criação da pipeline. Eu vou utilizar aqui o modelo em que o Jenkins é instalado num servidor à parte, porque com isso eu consigo utilizar o mesmo Jenkins para fazer deploy em vários ambientes Kubernetes diferentes. Então eu vou criar esse cara em um outro servidor, vou ter o meu cluster kubernetes onde eu vou fazer entrega e vou fazer toda a configuração para poder executar minha pipeline. Então bora lá!

---

[Instalação do Jenkins](../m01-modulo-jenkins/dp08-m01-a02-instalacao-do-jenkins.md) →
