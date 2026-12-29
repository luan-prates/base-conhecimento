---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Deploy do Kube-News"
aula: 2
titulo: "Criar a imagem da aplicação"
duracao: "05:37"
status: transcrita
conteudo_id: 688
video_id: "7961f6a8-fab7-41f4-8cec-bfc37bd10ca5"
temas: []
---

# Criar a imagem da aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Deploy do Kube-News](dp06-m07-deploy-do-kube-news.md)

← [Introdução](../m07-deploy-do-kube-news/dp06-m07-a01-introducao.md) · [Criação do Cluster Kubernetes](../m07-deploy-do-kube-news/dp06-m07-a03-criacao-do-cluster-kubernetes.md) →

## Transcrição

**[00:00]** Vamos lá, então o primeiro passo que eu vou fazer aqui é criar a imagem da aplicação e depois subir para o Docker Hub, que vai ser o Docker REST que eu vou utilizar aqui. Tudo começa a partir da imagem Docker para poder executar lá no Kubernetes, certo? Então vamos começar aqui, eu vou pegar aqui no meu projeto, vou criar o meu arquivo dockerfile, certo? E você já criou várias vezes essa estrutura de dockerfile, né? Para projetos em Node.js, onde eu preciso definir a imagem base, que vai ser aqui o Node, certo? Vou copiar aqui o package e o package.j Lock JSON para pegar as dependências do projeto.

**[00:49]** Executar o NPM Install e depois copiar o resto do projeto, colocando aqui também o CMD para iniciar o projeto. Tudo vai começar aqui pelo server.js. E essa aplicação, se não me engano ela usa aqui ó a porta 8080 então beleza a gente vai trabalhar dessa forma então primeira coisa que eu vou fazer é utilizar aqui o from para definir a imagem base que vai ser a imagem do Node eu vou utilizar aqui a versão 20.11.0 certo mas basicamente qualquer versão aqui vai funcionar você pode testar o Alpine tal não tem problema nenhum como aqui eu não tô preocupado com vulnerabilidade nada disso aqui esse cara vai me atender é tranquilo então depois eu vou definir aqui o orkid que vai ser o meu diretório de trabalho no caso aqui eu vou botar o barra é como eu tenho que costumo fazer e agora eu vou copiar aqui na o package e o package.json certo ou melhor o package.json e o package lock.json sempre me dá confundo aqui, mas beleza. Então, fui lá, coloquei aqui para ele copiar o package.json e o package.lock.json, dessa vez eu acertei, e agora eu vou executar aqui o comando npm install, para ele fazer aqui o download e baixar as dependências do meu projeto, certo?

**[02:29]** download né baixar as dependências do meu projeto certo beleza coloquei aqui o npm install e agora eu vou copiar aqui os outros arquivos também copiei aqui ok poderia colocar aqui um doc ignore vamos colocar aqui né depois mas vamos finalizar aqui o dockerfile. Colocar um dockerignore depois aqui para ele ignorar o NodeModule, caso tenha. Vou colocar aqui o expose para a porta 8080. É a porta 8080 mesmo? É, 8080. Beleza. E agora eu vou botar aqui o cmd, que vai executar o comando node. Opa, node, certo? usando o Node, opa Node certo e aqui o server, botar aqui server.js certo dessa forma aqui e depois eu vou claro criar aqui o docker ignore colocando aqui o Node underscore modules para ele ignorar no caso aqui não tem não porque eu ainda eu não executei aqui nada mas é bom sempre colocar para ele não puxar aí o node modules caso ele já tenha aqui certo bom então criei aqui o meu dockerfile vamos agora para o terminal e vamos executar aqui o comando docker build vamos entrar aqui no diretório, no src certo?

**[03:51]** e vamos executar aqui, docker build eu vou colocar aqui Fabrício Verones você vai colocar, é claro o seu repositório, o repositório que você quer criar e eu vou botar aqui aula kube news, certo? colocar aqui versão 1, já vou botar aqui para ele fazer o push junto né com a construção, definir aqui o contexto e aí beleza. Bom, a gente já fez isso algumas vezes. Ah, puxa, faz certo, dá certo, né? Pô, cadê o "-t", aqui, né? Para definir, aqui, o nome da imagem. Beleza, faz certo, dá certo, funcionou agora. Ele vai fazer que o processo de construção vai enviar lá para o meu docker hub com o nome aula kubinil v1 e assim que terminar a gente continua ok ele subiu aqui vamos fazer o seguinte vamos subir aqui também a latest certo eu vou executar aqui e subir a latest poderia utilizar o docker tag mas ele vai fazer aqui rapidinho que vai utilizar aqui um cache então não tem problema aqui já foi então agora o que eu vou fazer vou conferir aqui no meu docker hub aqui ó a no caso está o apps variáveis de ambiente vamos atualizar aqui tela e aqui, aula Kubinios, então, beleza consegui aqui subir a imagem da minha aplicação, V1 e aqui a latest, com a imagem

**[05:33]** criada, agora a gente vai subir para o cluster kubernetes

---

← [Introdução](../m07-deploy-do-kube-news/dp06-m07-a01-introducao.md) · [Criação do Cluster Kubernetes](../m07-deploy-do-kube-news/dp06-m07-a03-criacao-do-cluster-kubernetes.md) →
