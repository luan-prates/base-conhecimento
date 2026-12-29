---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller (Nova versão"
aula: 10
titulo: "Alteração no manifesto do Ingress"
duracao: "04:16"
status: transcrita
conteudo_id: 170
video_id: "1c230eb7-60c0-401e-9183-81751e22427d"
temas: []
---

# Alteração no manifesto do Ingress

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller (Nova versão](dp15-m22-expondo-a-sua-aplicacao-com-ingress.md)

← [Definição do DNS](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a09-definicao-do-dns.md) · [Introdução](../m23-helm/dp15-m23-a01-introducao.md) →

## Transcrição

**[00:00]** Beleza, então aqui eu tenho o meu DNS configurado com o domínio iniciativa kubernetes.com.br Agora eu vou adicionar a aplicação e alterar o inglês que eu fiz lá no K3D utilizando o nip.io Você vai ver que é muito simples Eu vou então abrir o VS Code Eu já tenho aqui os dois arquivos Opa, não tenho não, peraí que eu vou pegar ele aqui, no caso, eu vou disponibilizar os dois arquivos na plataforma, mas deixa eu pegar ele aqui, o do ingress eu tenho, deixa eu pegar aqui o do deploy, deixa eu pegar ele aqui rapidinho, beleza, tem aqui o deploy e tem o do ingress. O ingress é exatamente o que eu fiz com o nip.io.

**[00:49]** Revisando aqui, eu tenho o ingress utilizando os paths, o blue e o green. Eu tenho aqui utilizando o subdomínio blue, 127.0.0.1.nip.io, por green também. E eu tenho lá o default que redireciona para o endnex. A gente só vai alterar esses carinhas aqui. Primeiro, eu vou pegar aqui o deployment e vou aplicar. Vou voltar aqui, tá aqui, kubectl, apply, menos f deployment, aplico aqui, ok. Vamos dar uma olhada, get pods, tá aqui criando, Vamos dar uma olhada. Get pods. Está aqui criando. Vamos dar uma olhada aqui. Já está rodando. Beleza. Se eu vir aqui, kubectl get svc.

**[01:37]** Está aqui, cluster IP. Tudo certo. Agora eu vou fazer o seguinte. Eu vou aplicar aqui o meu ingress controller também, pô Fabrício, mas eu não alterei ainda, não tem problema, vamos trabalhar como se eu estivesse aqui no meu modelo local apliquei, beleza e eu agora vou adaptar esse cara, certo? o que eu vou fazer aqui? tão simples quanto isso, eu vou vir aqui na parte onde eu determino o domínio no meu índice aqui e onde for 127.0.0.1. NIP. Eu vou colocar iniciativa cobernet.com.br tão simples quanto isso só tô alterando o domínio, eu só estou alterando aqui o host que eu vou utilizar.

**[02:27]** No caso aqui, deixa eu até fazer um teste. Ele copiou aqui o HTTP. No caso aqui, eu não quero isso. Eu quero só pegar esse cara. E eu vou tirar aqui, onde for 127.0.0.1.nip.io, eu vou trocar aqui pra iniciativa Kubernetes, beleza? Já alterei, tá aqui, beleza, ó, troquei, funcionam esses dois aqui, e agora eu vou aplicar novamente. novamente aqui aplico tá lá ó alterei aqui o meu inglês vem aqui com CTL get ingress tá lá o redirecionamento com subdomínio e aqui no caso o meu host e aqui também o default o simples e aqui no caso o default vamos testarar aqui ver o que aconteceu? Vou vir aqui, vou rodar, olha lá, eu default, vai lá pro meu Nginx, é isso aí que eu quero, deixa eu vir aqui, refresh, foi pro blue, vem aqui, roda pro green, beleza, simples assim, cara, só mudar ali o host no meu arquivo ingress agora eu venho aqui blue, tá lá no blue também vou duplicar boto no green tranquilo, simples assim, funcionando o ambiente que pode ser rodado em produção, porque eu estou utilizando um kubernetes as a service, estou utilizando aplicações com deployment e configurei

**[04:08]** o Nginx tranquilamente. Tão simples quanto isso. É só mudar lá o nome do host e está tudo certo.

---

← [Definição do DNS](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a09-definicao-do-dns.md) · [Introdução](../m23-helm/dp15-m23-a01-introducao.md) →
