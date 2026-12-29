---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 16
titulo: "Linux Capabilities e Docker Privileged - Introdução"
duracao: "04:49"
status: transcrita
conteudo_id: 607
video_id: "b734bdbc-ef17-48df-a897-deefc11229ea"
temas: []
---

# Linux Capabilities e Docker Privileged - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Cosign - Assinatura de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a15-cosign-assinatura-de-imagem.md) · [Linux Capabilities e Docker Privileged - Prática](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a17-linux-capabilities-e-docker-privileged-pratica.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre um recurso aqui que está ligado a permissionamento, segurança no Docker, mas não necessariamente faz relação direta com o Docker. Está ligado muito mais ao sistema operacional Linux. Eu quero falar com você sobre capability. Porque o que acontece? Toda vez que eu executo um processo, eu tenho ali uma série de permissões para executar operações no meu sistema operacional. A gente sabe que o usuário root é o super usuário do sistema operacional. É o the chosen one, é o new do seu sistema operacional. Mas executar processos como usuário root não é uma boa prática de segurança porque você está executando ali é com o usuário que tem permissão de fazer qualquer estrago no sistema operacional mas pode ter ocasiões que eu quero dar permissões específicas para o meu processo para executar certas operações no meu sistema operacional como por, trabalhar com portas baixas no meu sistema operacional, com portas abaixo do MIMI 24, alterar o relógio do sistema operacional, alterar a propriedade de um arquivo, de um diretório, e por aí vai, tem diversas operações que você pode fazer.

**[01:20]** É aí que entra a Escapability. A Escapability são justamente agrupamentos dessas permissões do sistema operacional que você pode adicionar um processo. E aí, dessa forma, você consegue ter um controle muito mais granular, um controle muito mais refinado das permissões de um processo no sistema operacional. Eu tenho diversas Capa-billets disponíveis no Linux. Uma delas, por exemplo, é o NetBindService, que permite você trabalhar com portas abaixo de 1024. Eu tenho também o SysTime, que permite você mudar o relógio do sistema operacional. Eu tenho também o capchown, que permite você mudar a propriedade. Para você verificar essas capa-billets, você pode acessar aqui, ó, man7 capa-billets, ou set, né? E aí você consegue ver aqui, ó, a lista de capa-billets.

**[02:18]** Você tem o audit read, tem aqui o BPF, para você conseguir trabalhar com o BPF no teu sistema operacional, tem aqui o CH-OWN, putz, eu estou mostrando aqui com o dedo, mas é com o mouse, né? Mas aqui, tem o CH-OWN. Eu tenho aqui diversas capabilities. E aí, caso você queira dar uma permissão específica para o seu processo, você pode incluir essa capability no processo. E quando a gente fala no Docker, o Docker, quando é criado um container, ele tem restrições de capabilities. Ele não tem ali permissão de tudo para executar qualquer operação no sistema operacional, porque isso seria uma falha de segurança.

**[03:07]** Mas você pode adicionar essas capabilities conforme for necessário. E podem acontecer situações em que você vai ter que fazer isso. Se você quiser rodar um processo que vai ter um controle maior em relação ao seu sistema operacional, ou até manipular o Docker. A gente pode fazer isso. Utilizar o recurso Docker em Docker, que a gente vai ver um pouquinho mais para frente, onde você consegue utilizar um processo que está containerizado para orquestrar e trabalhar com a criação e execução dos seus containers no ambiente Docker. Você vai precisar de mais privilégios para isso e você trabalhar com capa bit vai ser necessário certo então vamos fazer o seguinte eu agora vou mostrar um exemplo simples para você de capa bit de operação que eu não posso fazer aqui no docker eu vou adicionar capa bit vou rodar o container em modo privilegiado, que vai dar a permissão de executar com todas as capa bits do seu sistema operacional e também vou colocar refinado, colocando a capa bit específica, para que você entenda bem o que é essa capa bit, quando você deve utilizar e quando não utilizar. Por padrão, não utilize.

**[04:26]** Trabalhe com a execução padrão, adicionando um usuário diferente do root para executar o seu processo num container. Mas, caso você tenha algum problema em relação a isso, você já sabe qual recurso utilizar, que é adicionar a capability ou rodar em modo privilegiado o container. Vamos ver como fazer isso.

---

← [Cosign - Assinatura de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a15-cosign-assinatura-de-imagem.md) · [Linux Capabilities e Docker Privileged - Prática](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a17-linux-capabilities-e-docker-privileged-pratica.md) →
