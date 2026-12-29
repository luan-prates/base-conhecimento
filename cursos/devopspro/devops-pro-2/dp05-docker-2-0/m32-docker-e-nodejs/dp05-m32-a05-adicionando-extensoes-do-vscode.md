---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker e NodeJS"
aula: 5
titulo: "Adicionando extensões do VSCode"
duracao: "04:58"
status: transcrita
conteudo_id: 698
video_id: "2e5836cd-addb-4434-9c19-20c110fb9910"
temas: []
---

# Adicionando extensões do VSCode

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker e NodeJS](dp05-m32-docker-e-nodejs.md)

← [Ambiente Dev customizado](../m32-docker-e-nodejs/dp05-m32-a04-ambiente-dev-customizado.md) · [Comando de Inicialização do ambiente](../m32-docker-e-nodejs/dp05-m32-a06-comando-de-inicializacao-do-ambiente.md) →

## Transcrição

**[00:00]** Agora, olha só o que acontece quando a gente abre aqui o nosso ambiente de desenvolvimento no container. Se eu olhar aqui nas minhas extensões local, no WSL, se eu olhar aqui, eu tenho o DevContainer instalado, eu tenho aqui o Docker instalado, certo? Eu tenho aqui várias extensões instaladas. Aqui, no caso, não está instalado mas é que o doc no caso aqui tá certo agora eu vou abrir aqui o meu ambiente no deve container dentro do meu container o biquíni open container ele vai fazer o processo para construir um container está tá aqui o container e aí na beleza não tem aqui o meu ambiente aqui já rodando direto no container só que que acontece eu olhar aqui em extensões cara não tem nada aqui instalado a laura tá desabilitado desabilitado se eu olhar aqui o doc ele também aqui ó não tá instalado e aí eu tenho que instalar aqui manualmente eu venho aqui instalar beleza só que o que que vai acontecer toda vez que eu encerrar que o meu container foi abrir de novo eu vou ter que fazer toda a instalação aqui de novo na mão e aí cara não é eficiente putz eu quero ter todas as extensões necessárias para desenvolver aqui no meu ambiente de container e aí para fazer isso onde é que eu tenho que configurar eu tenho que vir aqui dentro deve container e no deve container json

**[01:41]** que é onde eu tenho todas as configurações do meu ambiente de container então eu venho aqui certo adiciona aqui mais um campo que vai ser o campo de customização aqui ó customizations certo e aí dentro dessas customizações o que que eu vou botar aqui ó eu vou botar o meu vs code vou customizar aqui tudo que é necessário do meu vs code e aqui eu vou botar as extensões e aí dentro desse Array eu vou colocar o nome de todas as extensões que eu quero ter instalado aqui no meu ambiente aí eu posso colocar aqui por exemplo deixa eu pegar lá o nome da extensão. Eu vou pegar aqui a de Docker.

**[02:28]** Eu venho aqui embaixo, o identificador, copio aqui e aí eu coloco aqui para mim. Deixa eu colocar um outro aqui só para você ver que eu posso ter aqui quantos eu quiser. Deixa eu ver aqui um... Ele não vai estar aqui, não instalei o Terraform. Deixa eu botar aqui o Kubernetes. Deixa eu botar aqui o Kubernetes, por exemplo, a extensão do Kubernetes. Vou pegar aqui, vou colocar a extensão do Kubernetes. A gente ainda não viu nada sobre o Kubernetes, é lá no curso de Kubernetes, mas eu vou pegar aqui como exemplo, certo? vem aqui, certo? agora se eu sair aqui, matar, vou para a minha pasta no wsl, beleza? se eu olhar aqui docker container ls eu tenho aqui o container execução eu vou fazer o seguinte docker container rm menos f deleto esse cara e agora eu vou abrir esse cara aqui de novo eu vou dev container opa fui errado reopen container cadê cadê aqui reopen container ele vai abrir aqui de novo vai demorar um pouquinho só que ele vai criar o container de novo porque eu matei o container anterior mas agora a gente vai ter a vantagem que vai ser o seguinte é se eu olhar aqui agora em extensões eu tenho deve contém beleza mas aqui ó o doc ele já está instalado o cobert e também já

**[04:13]** está instalado então se você quiser adicionar extensões no seu ambiente é só ver aqui colocar customizem em custom. Deixa eu tirar aqui o Kubernetes, não faz sentido ter ele aqui. Sempre que eu altero o dev container JSON, ele fala para reconstruir, porque eu alterei, reconstruí o container. Beleza, eu vou colocar. E aí eu vou ter aqui todas as extensões. Então, você quer adicionar aqui uma extensão? Você vem nela, procura aqui o nome, a extensão, pega aqui o nome e coloca lá em customizações. E aí, você vai ter todo o seu ambiente criado assim que você vai lá, clona o projeto e abre ali no VS Code.

---

← [Ambiente Dev customizado](../m32-docker-e-nodejs/dp05-m32-a04-ambiente-dev-customizado.md) · [Comando de Inicialização do ambiente](../m32-docker-e-nodejs/dp05-m32-a06-comando-de-inicializacao-do-ambiente.md) →
