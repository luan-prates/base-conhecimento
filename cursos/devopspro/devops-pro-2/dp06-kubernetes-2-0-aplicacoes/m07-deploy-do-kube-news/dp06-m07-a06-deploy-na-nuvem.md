---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Deploy do Kube-News"
aula: 6
titulo: "Deploy na nuvem"
duracao: "02:56"
status: transcrita
conteudo_id: 692
video_id: "6583438b-90e3-4416-8d78-85cae48ddf8a"
temas: []
---

# Deploy na nuvem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Deploy do Kube-News](dp06-m07-deploy-do-kube-news.md)

← [Deploy do Kube-News](../m07-deploy-do-kube-news/dp06-m07-a05-deploy-do-kube-news.md) · [Desafio](../m07-deploy-do-kube-news/dp06-m07-a07-desafio.md) →

## Transcrição

**[00:00]** Pô, legal, você conseguiu subir a aplicação, né? Eu aqui, no caso, eu utilizei o ambiente local. Vamos ver agora como rodar essa mesma solução, como é que fica o comportamento dessa mesma solução rodando no ambiente de nuvem. Eu tenho aqui o meu Cluster Kubernetes agora, com o CTL, Get Nodes, eu tenho o Cluster Kubernetes agora rodando na Digital Ocean, eu já mostrei como criar esse Cluster Kubernetes lá na configuração de Cluster Kubernetes é só você configurar lá na aula foi da mesma forma e a gente vai fazer aqui o mesmo deploy na nuvem, e quais são as alterações que eu vou ter que fazer aqui como eu estou trabalhando agora com um cenário de nuvem, eu não vou conseguir trabalhar com o node port então esses dois caras aqui eles precisam sair porque eu não vou utilizar aqui o node port eu preciso especificar o meu serviço como ou de balança porque aí ele vai criar lá o IP público para mim e eu vou utilizar inclusive a porta 80 que a porta padrão na http e só isso altera aqui vem aqui agora ctrl apply menos fk8s deployment aplico e ele vai fazer tudo para mim agora ele vai fazer tudo vai fazer banco de dados vai fazer cubinils o service e tudo mais e aí você pode até perguntar, por favor, é mesmo, cara? A gente consegue rodar o mesmo comando?

**[01:27]** Ah, não, aqui foi Node. A gente consegue rodar o mesmo comando num Kubernetes local, um Kubernetes de nuvem, Kubernetes de diferentes clouds provados? É a mesma coisa. É o mesmo comportamento. Por quê? Porque a gente tem lá atrás, que eu expliquei o certificado da CNCF de conformidade de cluster Kubernetes, onde o cluster Kubernetes tem que seguir um padrão determinado pela CNCF, que tanto o cluster aqui com o KIND quanto o K3D se utilizar também tem ali esse certificado e o da DigitalOcean, do Azure, da AWS também tem, então eu consigo ter esse mesmo comportamento estou rodando aqui a aplicação se eu vir aqui agora CTL Get Service ele está gerando aqui o IP público, esse passo demora um pouquinho, então vamos dar um tempo demora aqui uns 3 minutos show de bola, ele criou o IP externo então agora se eu vir aqui e colocar aqui é o endereço vou fechar aqui a peça aqui já ela já tá funcionando aqui ó posso criar aqui o post para na certo salvo aqui e ele tá trabalhando aqui já da mesma forma que tava rodando local com Kind então só esses ajustes aqui do certo e mesmo e ele vai funcionar da mesma forma

---

← [Deploy do Kube-News](../m07-deploy-do-kube-news/dp06-m07-a05-deploy-do-kube-news.md) · [Desafio](../m07-deploy-do-kube-news/dp06-m07-a07-desafio.md) →
