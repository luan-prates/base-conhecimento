---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Cert-Manager e Let’s Encrypt"
aula: 2
titulo: "Instalação"
duracao: "02:05"
status: transcrita
conteudo_id: 203
video_id: "3fc7a485-a0e0-46c4-95d2-7dc46ca889af"
temas: []
---

# Instalação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Cert-Manager e Let’s Encrypt](dp15-m27-cert-manager-e-lets-encrypt.md)

← [Introdução](../m27-cert-manager-e-lets-encrypt/dp15-m27-a01-introducao.md) · [Iniciando a Aplicação de Exemplo](../m27-cert-manager-e-lets-encrypt/dp15-m27-a03-iniciando-a-aplicacao-de-exemplo.md) →

## Transcrição

**[00:00]** O processo de instalação do SetManager é muito simples. Eu entro aqui em Installation, aqui Kubernetes, e ele me mostra como eu posso instalar o SetManager, que eu tenho as URLs de instalação. Nesse caso aqui, embaixo, eu utilizo quando o Kubernetes é inferior à versão 1.16, e aqui, no caso, quando é superior. No meu caso aqui, ele é é superior eu abro aqui copio vou aqui no meu vs code no meu terminal executo e ele vai instalar para mim vai criar um namespace certmanager também para eu separar o certmanager do meu cluster kubernetes e faz a instalação ali ó beleza vai aplicar lá os custom resource definitions são os objetos lá o meu certificate aqui ó certificate request meu cluster issue meu issue tudo isso aí vai gerando para mim junto com os outros elementos também e vamos deixar só ele terminar para a gente verificar a instalação já está tudo criado vamos verificar kubectl get namespaces aqui ó, ele criou um namespace pra mim, setmanager, vamos dar uma olhada, kubectl, getall, terminar aqui a execução

**[01:55]** aqui ó tudo rodando deixa eu até limpar aqui o terminal aí tudo rodando agora podemos partir para o uso e colocar os nossos certificados com o setmanager

---

← [Introdução](../m27-cert-manager-e-lets-encrypt/dp15-m27-a01-introducao.md) · [Iniciando a Aplicação de Exemplo](../m27-cert-manager-e-lets-encrypt/dp15-m27-a03-iniciando-a-aplicacao-de-exemplo.md) →
