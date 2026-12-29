---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller (Nova versão"
aula: 8
titulo: "Instalação do Ingress Controller na Digital Ocean"
duracao: "03:31"
status: transcrita
conteudo_id: 168
video_id: "c75e981b-040d-4121-8cf7-e024d38f3dc1"
temas: []
---

# Instalação do Ingress Controller na Digital Ocean

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller (Nova versão](dp15-m22-expondo-a-sua-aplicacao-com-ingress.md)

← [Criando uma rota padrão](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a07-criando-uma-rota-padrao.md) · [Definição do DNS](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a09-definicao-do-dns.md) →

## Transcrição

**[00:00]** Bom, então agora que nós vimos como trabalhar com o Ingress Controller em um ambiente local utilizando o K3D e combinado ali com o NIP.io, vamos montar um ambiente mais próximo de produção. Vamos rodar agora um Cluster Kubernetes com o Nginx Ingress Controller na DigitalOcean utilizando um Kubernetes as a service, um Kubernetes gerenciado pelo próprio Cloud provider então agora eu vou instalar o nginx ingress controller vou configurar um domínio apontando para o ingress controller e alterar ali os ingress para funcionar nesse ambiente certo então agora deixa eu mudar aqui a tela eu já tenho um cluster Kubernetes na Digital digital ocean, vou rodar aqui com o ctl get nodes, tá aqui ó meu cluster kubernetes rodando, bonito, vou agora vir aqui no google e vou lá buscar o nginx ingress controller vamos lá tá aqui ó o esse aqui no caso é o do nginx eu quero que tá mais aqui embaixo né aqui ó nginx ingress controller eu vou pegar o rl tá aqui o carinha eu agora vou vir aqui em deployment como eu fiz antes com o K3D aqui deployment e vou fazer a instalação aqui ó só que referente a DigitalOcean antes eu utilizei aqui o bare metal vou utilizar a DigitalOcean se você quiser rodar no Azure no na AWS, tem aqui as opções também no Oracle também, então é só escolher aqui caso você não esteja utilizando a DigitalOsh.

**[01:50]** No caso estou utilizando, não vou abrir aqui o manifesto, porque é bem parecido com o que nós vimos antes, vou simplesmente executar e esperar aqui a execução e já começou a criar ali beleza ok agora sim vou criar vou colocar aqui watch kubectl getall-n ingress-enginex beleza executo vamos dar uma olhada ele executou aqui os dois pods está aqui rodando o enginex ingress controller tem aqui o meu service no caso, cadê aqui o service está com o IP ainda para ser criado está em em aqui deixa eu tirar aqui o ótimo como você ter e get serve ou SVC né Ah faltou aqui faz certo e dá certo né Ingress traço enginex tá aqui ó estando aqui ele tá aqui impendem a criação do ip demora um pouquinho mas já tá rodando aqui o meu ambiente já tá rodando nginx no meu ambiente kubernetes vou esperar esse ip aqui ser gerado mas já vou cortar aqui o vídeo para próxima aula onde eu vou determinar ali o domínio da minha aplicação. Só nesse momento que eu vou precisar do IP.

**[03:26]** Então, vou deixar ele aqui gerando e pular para o próximo vídeo.

---

← [Criando uma rota padrão](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a07-criando-uma-rota-padrao.md) · [Definição do DNS](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a09-definicao-do-dns.md) →
