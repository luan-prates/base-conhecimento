---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 6
titulo: "Autenticação, Autorização e Admissão"
duracao: "05:36"
status: transcrita
conteudo_id: 857
video_id: "57470011-3e30-4fb9-93e6-c75e5aa69b60"
temas: []
---

# Autenticação, Autorização e Admissão

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Security Context - Linux Capabilities](../m17-seguranca/dp06-m17-a05-security-context-linux-capabilities.md) · [User Account](../m17-seguranca/dp06-m17-a07-user-account.md) →

## Transcrição

**[00:00]** Bom, então agora que você entendeu sobre Security Context, vamos falar um pouquinho mais sobre o CFC Account e também como funciona a criação de usuário no Cubernet e o permissionamento. Mas antes da gente ir para esses tópicos, eu quero te explicar melhor como é que funciona o processo de autenticação, autorização e admissão dos objetos no Cubernet. O que acontece? a configuração e admissão dos objetos no kubernetes. O que acontece? Toda vez que eu vou aplicar algo no kubernetes, quando eu vou criar um objeto, criar um pod, um deployment, um repasset dentro do cluster kubernetes, eu tenho algumas etapas que acontecem lá dentro do nosso cluster kubernetes. A primeira coisa é que eu vou, claro, interagir com o API Server, mas quando bate uma requisição lá no API Server, seja com o KubCTL ou via API do Kubernetes, eu passo por três etapas. O processo de autenticação, onde o Cluster Kubernetes vai verificar se o usuário que está solicitando essa criação de objeto, alteração ou listagem, a operação que vai ser feita ali no Cluster Kubernetes, se esse usuário existe.

**[01:15]** Vai autenticar esse usuário. E o usuário aqui, eu estou dizendo usuário, mas ele pode ser usuário, eu mesmo, um usuário, uma pessoa executando um comando, ou pode ser também um processo que a gente vai ver mais na frente. Mas, de qualquer forma, eu vou autenticar no Cluster Kubernetes, verificar se esse usuário existe. E logo em seguida, eu vou passar pelo processo de autorização, ou seja, esse usuário que está tentando executar esse processo, ele tem permissão, ele é autorizado a executar essa operação no Cluster Kubernetes, a criar um pod, criar um deployment, criar um replica set ou listar os elementos ali do meu cluster kubernetes tem acesso a esses elementos isso é verificado na autorização e logo em seguida eu tenho o processo de admissão o processo de admissão ele vai verificar se esse objeto né que tá sendo cri, que vai ser executado no Cacheco.Barnet, ele tem ali um formato válido.

**[02:28]** Ou seja, quando eu vou criar um pod, essa estrutura de pod é válida? Precisa ter alguma automatização? Ou melhor, precisa ter alguma alteração nessa estrutura? Então, aqui na admissão, eu tenho a verificação se o objeto é válido ou se eu preciso fazer uma mutação nesse objeto. E aqui entram diversos controladores de admissão, como por exemplo, que a gente já viu, que é o Limit Range. O Limit Range é uma ferramenta de admissão, onde eu consigo limitar quanto que os meus pods podem ter de resource limit, de resource request, e aí caso esses parâmetros não estejam obedecendo o que o Limit Range especifica, ele vai retornar um erro, porque no processo de admissão eu vi que esse objeto não está válido.

**[03:24]** porque no processo de admissão eu vi que esse objeto não está válido. Mas eu tenho também outras formas de trabalhar com o controlador de admissão, onde eu consigo fazer mutações no objeto. E aí entra aqui algumas ferramentas, como por exemplo, o Kiverno, que faz com que eu consiga verificar, por exemplo, se os meus pods estão com, por exemplo, imagens válidas, se eu estou utilizando um repositório específico, se a minha imagem que eu estou utilizando é assinada. Eu posso verificar se o pod tem uma estrutura e injetar configuração nele também, caso eu queira, utilizando ferramentas como o queverno ou até implementando controle de admissão através de web hook, certo? Eu consigo fazer isso também, criar web hooks que vão fazer essa manipulação e autenticação do meu objeto. Então, eu tenho aqui três etapas, eu tenho autenticação, autorização ea admissão certo e por que eu estou falando isso aqui com você porque a partir de agora a gente vai falar bastante sobre essas etapas de autenticação autorização e mais de autenticação e autorização do que admissão e é importante você saber que esse processo aqui, ele acontece tanto para usuários, como eu disse, usuários, que sou eu ali executando o comando, ou também processos em execução no cluster Kubernetes.

**[04:57]** Certo? Aqui, processos. E aí, quando eu estou utilizando usuário, eu vou utilizar um user account, e quando eu estou utilizando processos, eu vou utilizar um user account e quando eu estou utilizando processos eu vou utilizar um service account então essa é a diferença entre os dois mas o processo vai acontecer da mesma forma então vamos entender agora o que é o user account e o que é o service account como eu faço pra controlar essas autorizações aqui utilizando o que? O RBAC, que é o Hold Based Access Control. Então, eu queria mostrar esse processo para você, para você entender os conceitos que a gente vai aprender a partir de agora. Então, vamos lá.

---

← [Security Context - Linux Capabilities](../m17-seguranca/dp06-m17-a05-security-context-linux-capabilities.md) · [User Account](../m17-seguranca/dp06-m17-a07-user-account.md) →
