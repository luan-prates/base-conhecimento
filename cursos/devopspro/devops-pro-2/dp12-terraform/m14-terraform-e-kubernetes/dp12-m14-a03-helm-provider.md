---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform e Kubernetes"
aula: 3
titulo: "Helm Provider"
duracao: "10:30"
status: transcrita
conteudo_id: 306
video_id: "382611e1-2b49-4833-b90f-94700b7078b8"
temas: []
---

# Helm Provider

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform e Kubernetes](dp12-m14-terraform-e-kubernetes.md)

← [Kubernetes Provider](../m14-terraform-e-kubernetes/dp12-m14-a02-kubernetes-provider.md) · [Adicionando Ingress ao projeto Terraform e Kubernetes](../m14-terraform-e-kubernetes/dp12-m14-a04-adicionando-ingress-ao-projeto-terraform-e.md) →

## Transcrição

**[00:00]** Agora, eu vou mostrar para você como trabalhar com o Terraform e o Helm. Esse cara, eu gosto de utilizar. Por quê? Quando a gente está trabalhando com o Helm, muitas vezes, além de estar criando um chart para facilitar o deploy da nossa aplicação, eu estou também fazendo setup de elementos que eu vou utilizar no Kubernetes. Como, por exemplo, Ingress Controller, Prometheus, Grafana Lock, Grafana, Jager, Tempo, por aí vai. E utilizar o Helm aqui em conjunto com o Terraform me ajuda a criar toda a minha solução de infraestrutura, o cluster Kubernetes, todo o setup de instalação das minhas soluções, do Prometheus, do Grafana, do Nginx, tudo com o comando do Terraform.

**[00:54]** Então, o Helm, diferente do Kubernetes Provider, eu recomendo bastante o uso. Quer você dar um Terraform Apply, cara, cria tudo de uma vez. Aí isso é maneiro, sacou? Esse no caso eu recomendo bastante, então aqui eu vou criar um diretório mkdir helm, cerdon ls aqui vou entrar no helm e agora eu vou montar aqui o meu o meu hcr que o meu projeto terraform está aqui dentro do realme vou criar aqui o main.tf e novamente vou entrar na documentação para criar aqui o meu projeto né para me ajudar aqui no caso eu vou trabalhar instalando o Nginx ingress controller então vamos fazer esse cara agora certo vou ver aqui na documentação aqui eu tenho o guia de como conectar ele me mostra aqui ó como fazer inclusive mostra como criar um recurso aqui cadê a parte de... Ah, está aqui. Realm Provider. Aqui, como fazer a conexão.

**[02:08]** Aqui, eu tenho várias formas também. Inclusive, ele me permite adicionar registros, repositórios que são privados. Então, deixa eu vir aqui. Pegar aqui a estrutura inicial no caso aqui vou pegar tudo um projeto novo beleza e aqui ó eu vou fazer essa configuração eu vou configurar o config path que vai ser esse carinhaeria colocar aqui repositórios privados, colocando aqui o URL, o username e a senha. Não vou fazer isso aqui. Certo? E a estrutura, aqui no caso, só tem um recurso, porque quando eu trabalho com o Helm, eu estou basicamente criando o re-ease. E, cara, ele é muito simples de trabalhar eu posso, na hora de criar o resource, definir o nome do resource, o repositório o chart que eu vou usar a versão do chart que eu vou utilizar e na hora de setar os valores do meu chart, eu posso utilizar um arquivo values ou utilizar aqui o set então, aqui no caso ele está utilizar um arquivo values ou utilizar aqui o set então aqui no caso ele tá fazendo um prometeus eu aqui no caso vou utilizar o nginx ingress controller então eu vou pegar aqui o nginx ingress controller certo vou pegar aqui no caso aqui eu vou utilizar esse

**[03:55]** deixa eu dar um zoom aqui para ficar melhor e aqui eu vou pegar o que eu faria com linha de comando só que eu vou utilizar aqui a release aqui do Helm a release aqui do Helm representada pelo resource vou pegar aqui esse resource vou colocar aqui provider Helm beleza ok e vou agora botar aqui na verdade os dados do nginx ingress control vou botar aqui então nginx vou deixar aqui só como nginx tá o nome da minha release vai ser nginx aqui no caso, eu vou utilizar esse repositório.

**[04:46]** Vou mudar aqui o repositório. Vou mudar aqui o nome do chart. O chart vai ser o Ingress Engine X. E aqui a versão vai ser 4.5.22 eu poderia não colocar essa versão aqui tá poderia fazer isso sem problema mas aqui no caso eu vou manter tá e agora tem um detalhe se eu aplicar esse cara dessa forma aqui ele vai criar no namespace default. Ele vai colocar a minha release vinculada ao namespace default do Kubernetes. Se você já estudou o Kubernetes, já assistiu os módulos de Kubernetes e já viu também sobre o Helm, cara, você vai ver que não é uma boa prática trabalhar com os seus elementos de infraestrutura no namespace default.

**[05:48]** Na verdade, não é legal você trabalhar com o namespace default de uma forma geral. É bom você criar namespace para você isolar suas aplicações, suas soluções em clusters kubernetes lógico, você isolar isso no seu cluster. Então eu vou dar uma enriquecida aqui adicionando alguns parâmetros opcionais vou ver aqui embaixo na verdade na documentação do Helm Provider e aqui embaixo, opa, aqui no resource eu tenho aqui no resource release eu tenho aqui como definir cadê o namespace, cadê? Deixa eu copiar aqui. O namespace. Eu vou colocar aqui como nginx ingress.

**[06:34]** Certo? E aqui tem um outro ponto muito importante. Aqui embaixo eu tenho create namespace. eu tenho create namespace, porque dessa forma eu não preciso me preocupar em criar anteriormente o meu cluster, o meu namespace no cluster. Eu posso colocar aqui, ele vai criar o namespace e vai definir aqui o nome do namespace que eu botei aqui certo então esse setup aqui é o setup para colocar o nginx ingress controller no meu cluster show terraform fmt aqui terraform apply vamos ver esse carinha rodando opa ah, faz certo, dá certo terraform init baixar aqui os plugins, beleza terraform apply beleza yes ele vai criar aqui, vamos ver você vê que aí também está demorando por quê? porque ele além de estar criando as minhas releases criando ali na verdade criando a minha release dos elementos ele está criando um service do tipo load balance porque é o que eu utilizo no nginx ingress control eu tenho ali um service load balance então ele está demorando assim por quê? porque ele está esperando o service geral IP para mim, então se eu vir aqui deixa eu abrir aqui o terminal e executar aqui o

**[08:15]** realm list vamos ver ele ainda não criou vamos ver aqui então o ctr get pods ctrl get all ah rapaz não pera aí realme list ele criou sim, porque está aqui, enginex ingress, bota o namespace caso ele tá esperando aqui o external IP então tem que esperar aqui esse cara gerar para mim achou de boa foi até mais rápido eu vou aqui três minutos e se eu vir aqui agora kubectl getall-n nginx ingress deixa eu botar aqui rodando aqui o load balancer, external IP, se eu vir aqui, cadê, botar aqui o IP, ah lá, está rodando aqui o Nginx Ingress Controller, eu tenho aqui o Nginx Ingress Controller rodando vamos ver aqui se aparece o real me enche a luz n de net ingress a minha crise criada só que eu não criei na executando ali o real me insta install como eu faço normalmente com o Helm. Eu fiz isso direto utilizando aqui o provider do Terraform.

---

← [Kubernetes Provider](../m14-terraform-e-kubernetes/dp12-m14-a02-kubernetes-provider.md) · [Adicionando Ingress ao projeto Terraform e Kubernetes](../m14-terraform-e-kubernetes/dp12-m14-a04-adicionando-ingress-ao-projeto-terraform-e.md) →
