---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Jenkins"
modulo: "Módulo Jenkins"
aula: 2
titulo: "Instalação do Jenkins"
duracao: "08:12"
status: transcrita
conteudo_id: 208
video_id: "7e8ff761-ae29-43b3-a13b-0e6a680a1773"
temas: []
---

# Instalação do Jenkins

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Jenkins](../dp08-jenkins.md) › [Módulo Jenkins](dp08-m01-modulo-jenkins.md)

← [Introdução](../m01-modulo-jenkins/dp08-m01-a01-introducao.md) · [Instalando os plugins](../m01-modulo-jenkins/dp08-m01-a03-instalando-os-plugins.md) →

## Transcrição

**[00:00]** Bom, a primeira coisa então é instalar o Jenkins. Eu criei uma máquina virtual só para o Jenkins, porque como eu falei eu vou utilizar o Jenkins fora do Kubernetes, então eu vou poder utilizar ele em vários clusters Kubernetes, se eu tiver vários Java. Então eu vou executar aqui apt-get update. Primeiro para atualizar minha lista de repositórios. Beleza, então agora eu vou instalar o Java mesmo apt-get install openjdk No caso aqui eu estou utilizando o openjdk mesmo Então vou utilizar o da Oracle 8jdk Vou botar aqui também a flag s E ele vai fazer a instalação para mim certo agora já estou com o java instalado vou adicionar o repositório do Jenkins e incluir no resource list. Vou pegar esse cara, vou adicionar para mim para poder executar o apt-get install para instalar o Jenkins. Vou vir aqui, wget o https dos pontos barra barra e kg.james.io barra debian barra james.io.key Vou botar aqui o pipe

**[02:08]** apt-get-ed Deixa eu ver aqui se tem alguma coisa errada https, pkg jenkins.io debian jenkins.io.key pipe apt-key-add beleza adicionou aqui minha chave agora eu vou executar aqui a inclusão no meu source list http://pkg.jenkins.io debian stable nice etc at barra etc barra apt barra sources.list .d barra jenkins.list Adicionei.

**[03:44]** E agora eu vou instalar apt-get update. Vou colocar aqui já para ele fazer o update para adicionar o repositório do Jenkins e vai executar a instalação já está até executando a gente instalou o meu Jenkins então agora eu preciso instalar o docker, já que eu vou ter que criar as imag barra get ponto docker ponto com pipe dash Instalei o Docker, agora eu vou dar privilégio para o usuário Jenkins utilizar o Docker.

**[05:08]** Para isso eu dou um userMod, menos ag, docker, usuário, no caso aqui é o Jenkins. Certo? Agora eu vou restartar esse cara restartar aqui no caso o meu Jenkins Systemctl restart Jenkins Restartou, vamos ver o status dele Systemctl status Jenkins Beleza, olha lá, Jenkins está rodando Agora eu posso abrir aqui um browser e acessar o meu Jenkins. Entrar aqui, pegar o ip do meu Jenkins 168... Ah, tá aqui. 8080.

**[06:29]** Tá lá, ó. Meu Jenkins já tá instalado. Eu tenho que pegar agora a chave com a senha pra ele validar que realmente sou eu que instalei e tô acessando o Jenkins pra fazer as configurações iniciais. Vou pegar esse diretório aqui, vou lá no meu cursor, no console e vou imprimir aqui o conteúdo desse arquivo. Ela está aqui, vou copiar, colo, beleza. Continue. veja continue vou instalar aqui os plugins sugeridos Vou botar aqui agora o nome de usuário, kubedev, a senha 123456, 123456, usuário kubedev, e aqui eu vou botar fabricio, arroba, veronese.dev.

**[07:48]** Ok. Salvo aqui. Essa instância aqui que eu vou utilizar. E finalizo aqui a instalação. Beleza. Então agora eu tenho aqui o meu Jenkins instalado. Então agora eu tenho aqui o meu Jenkins instalado, posso partir para as configurações adicionando os plugins e adicionando o meu ambiente Kubernetes.

---

← [Introdução](../m01-modulo-jenkins/dp08-m01-a01-introducao.md) · [Instalando os plugins](../m01-modulo-jenkins/dp08-m01-a03-instalando-os-plugins.md) →
