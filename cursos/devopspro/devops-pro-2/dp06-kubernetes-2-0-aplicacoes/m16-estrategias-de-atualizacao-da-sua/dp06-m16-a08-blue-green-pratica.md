---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 8
titulo: "Blue / Green - Prática"
duracao: "05:25"
status: transcrita
conteudo_id: 848
video_id: "17770968-65e0-49a3-9765-51312d1e7c03"
temas: []
---

# Blue / Green - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Blue / Green - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a07-blue-green-introducao.md) · [Canary - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a09-canary-introducao.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos agora fazer aqui na prática a criação do meu deploy utilizando o Boolgreen, implementando aqui a estratégia Boolgreen. O primeiro passo aqui vai ser o quê? Eu tenho que ter as duas versões rodando simultaneamente aqui no meu ambiente. Então eu vou ter que fazer aqui algumas alterações no meu deployment. Eu vou fazer aqui o seguinte, como eu vou ter que alterar aqui as características do deployment, eu vou fazer o seguinte, eu vou executar aqui o kubectl delete-f deployment, para executar aqui tudo, certo? E quando eu vou trabalhar com o boolean deployment, que eu vou ter que trabalhar com instâncias, com duas instâncias diferentes, eu vou ter que ter dois deployments. Então, para trabalhar da forma correta, eu vou criar aqui o meu deployment junto com o nome aqui da aplicação, que no caso aqui é web, eu vou colocar a versão.

**[00:55]** Então, eu vou botar aqui, webbrew. Aqui no meu pod e no meu selector, eu vou, junto aqui com a label app, eu vou adicionar aqui também na a versão eu vou colocar aqui que eu tô utilizando a versão Blue eu poderia botar version aqui e tal mas vou botar versão Blue mesmo e aqui eu vou colocar a versão Blue, certo? E aqui eu vou fazer o seguinte. Eu vou pegar, vou copiar esse deployment e vou criar um novo deployment agora com a versão Green. Eu vou colocar aqui tudo no mesmo arquivo, tá? Vou colocar aqui tudo no mesmo arquivo que não vai ter problema. Até para ficar mais claro aqui.

**[01:42]** Então, vou colocar aqui Green Green no caso não tem o Blue tenho aqui o Green aqui no caso a versão vou botar Green e aqui eu vou botar o Green também dessa forma e aí que que eu vou fazer vou executar ctrl apply menos fment ele vai criar aqui ó o green e o blue né criar aqui o blue e o green e aqui vai ter o service se eu executar agora que que vai acontecer ele vai ficar intercalando né porque isso porque quem tá gerenciando o tráfego entre os meus pods é o service né o service ele está aqui, né? Aqui, né? Gerenciando o tráfego, né? Ele está fazendo aqui o balanceamento de carga.

**[02:30]** E, né? Qual é a regra que o service usa para saber quais são os pods que ele vai expor? Através do selector dele. Então, aqui, se a gente olhar, o selector dele, na verdade, está com o app web. O app web está pegando tanto o blue quanto o green. E eu não quero isso. Agora eu quero que ele pegue o blue. Então eu vou adicionar aqui no selector do service também aqui o versão blue. E aí eu vou colocar aqui. Vou atualizar. Beleza, configurei. E agora eu venho aqui ó beleza ele tá agora balanceando aqui ó só e aí já fica mais fácil entender como fazer que que eu faço vem aqui boto o no serviço para ele apontar para o green e atualizo. E aí eu venho aqui, dou um apply, ele vai lá, ó, troca aqui.

**[03:26]** E agora, instantaneamente, eu estou aqui, ó, no green. Então, é dessa forma que eu vou trabalhar. E aí, beleza, ó, vem aqui com o bctl get all. Eu vou ter aqui os dois rodando simultaneamente. Por isso que eu vou estar gastando aqui a mesma quantidade de recurso computacional na porque eu tenho dois aqui rodando e aí eu quero o cara matar aqui a versão anterior já testei já tudo validado já já já tá tudo no ar já fiz o chaveamento eu venho aqui pego aqui o nome deployment, no caso o BOO, vem aqui, cadê? Aqui, executa, ó, kubectl delete deployment, bota aqui, web BOO, ó lá, deletou, se eu der um get all agora, ele tá aqui, ó, só com a versão green. É claro, quero fazer um rollback, putz, lá atrás, fiz um rollback, eu consigo chavear caso as instânciascias ainda estejam aqui, se não eu posso vir aqui, executar aqui de novo, um apply e fazer o chaveamento aqui, ó, de novo pro Blue, aí já tá tudo rodando, vamos ver aqui, ó, tudo rodando, beleza, se eu quiser vem aqui e coloco aqui pra Blue é importante o seguinte, nessa forma que eu estou trabalhando aqui com o Blue Green Deployment, na verdade eu estou trabalhando com dois deployments diferentes.

**[04:53]** Cada um vai ter o seu RepCassette, vai ter ali os seus pods. Então, na verdade, eu só estou fazendo aqui o chaveamento do tráfego. Isso é importante né eu não vou ter aqui no meu web green um outro replica 7 você vê que cada um tem o seu replica 7 então é um pouquinho diferente o modo de gerenciar mas como você vê dá para fazer aqui o uso do blue green deployment só com os recursos do kubernetes

---

← [Blue / Green - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a07-blue-green-introducao.md) · [Canary - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a09-canary-introducao.md) →
