---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Helm"
aula: 3
titulo: "Manipulando repositórios"
duracao: "02:23"
status: transcrita
conteudo_id: 173
video_id: "651b1b71-d4a4-497a-bb0f-1679f3f39622"
temas: []
---

# Manipulando repositórios

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Helm](dp15-m23-helm.md)

← [Instalação](../m23-helm/dp15-m23-a02-instalacao.md) · [Instalando aplicações](../m23-helm/dp15-m23-a04-instalando-aplicacoes.md) →

## Transcrição

**[00:00]** Com o Helm instalado, deixa eu verificar aqui, instalado de boa, eu vou adicionar o repositório. O repositório é onde eu tenho os charts que eu vou executar a instalação, vou criar minhas releases aqui no meu cluster Kubernetes. E para adicionar o meu repositório, eu preciso executar o comando helm, repo, add. vou executar o comando realm-repo-ed, aí eu vou colocar o nome desse repositório, vou nomear ele aqui no meu realm, que no caso aqui vai ser o stable, e vou colocar a url. No caso aqui eu vou utilizar o repositório oficial do realm, que é o https://charts-realhelm.sh barra stable charts.helm adicionou de boa, beleza agora eu vou pegar aqui realm repo update, para poder atualizar a lista desse repositório beleza, atualizei aqui tinha até um repositório já aqui adicionado, que é o do Jenkins para verificar os repositórios eu vou botar aqui, Helm, Repo, List.

**[01:37]** Olha lá, eu tenho dois repositórios, o repositório para o Jenkins e o repositório stable, que é o do Helm. Caso eu queira remover algum deles, eu tenho também um comando para isso, é o realme Apple e move remover aqui no caso o Jenkins e tá lá removi o Jenkins do meu da minha lista aqui de repositório fazer aqui um update e ele vai atualizar a atualizou executo um list, agora eu só tenho o meu stable. E são esses comandos que eu utilizo para adicionar, remover e atualizar os repositórios do Helm. Agora nós vamos instalar propriamente uma aplicação, gerar uma release utilizando o Helm.

---

← [Instalação](../m23-helm/dp15-m23-a02-instalacao.md) · [Instalando aplicações](../m23-helm/dp15-m23-a04-instalando-aplicacoes.md) →
