---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 9
titulo: "Deployment - Prática"
duracao: "05:36"
status: transcrita
conteudo_id: 646
video_id: "87b9926d-a645-472b-a740-2c7140577e56"
temas: []
---

# Deployment - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Deployment - Introdução](../m03-primeiros-passos/dp06-m03-a08-deployment-introducao.md) · [Rollout - Prática](../m03-primeiros-passos/dp06-m03-a10-rollout-pratica.md) →

## Transcrição

**[00:00]** Vamos lá então agora vamos criar aqui o nosso deployment para rodar a nossa aplicação primeira coisa que eu vou fazer deixa eu verificar aqui doc ii que doc é do que? cubectl get all aqui eu tenho aqui rodando os meus elementos com réplica 7 eu vou fazer o seguinte eu vou executar aqui um cubectl delete menos f réf replica 7 para deletar tudo aí eu venho aqui cubictl get pods ou melhor cubictl get all mas o pods também já viu que removeu tudo beleza eu vou agora fazer o seguinte eu vou criar o deployment para criar o deployment é muito complicado cara olha é difícil cara tem que alterar aqui um monte de coisa e tal olha só como é que é mole eu vou copiar aqui o arquivo do replica 7 e vou mudar aqui para deployment certo dessa forma aqui e aí o que que eu faço para mudar aqui para virar um deployment eu ven venho aqui simplesmente e coloco aqui, deployment.

**[01:08]** A estrutura do deployment é a mesma do replica set. Pô, Fabrício, mas eu não tenho que declarar o replica set? Não, fica intrínseco que ele vai criar o replica set. Já que o deployment gerencia o replica set, então ele já cria aqui intrínsecamente. já que o deployment gerencia o replica 7 então ele já cria aqui intrinsecamente eu vou só mudar aqui para blue e aqui eu vou botar meu deployment eu vou até deixar aqui com 10 replicas mesmo para a gente ver aqui a brincadeira vem aqui com CTL apply-f deploy roda ele vai criar aqui kubectl get pods tá lá rodando agora aqui a minha solução se eu vir aqui ó kubectl get all eu vou ver todos os meus objetos então aqui ó ele mostra para mim os pods ele mostra aqui o meu deployment ele mostra também o repcasset você vê que aqui o repcasset é muito parecido aqui com o deployment ou melhor o deployment é parecido com o repcasset e se você reparar olha só como é que é legal o deployment ele tem aqui o nome né meu deployment e aqui o repcasset ele é criado dinamicamente aqui ó ele gera aqui um nome aleatório, uns caracteres.

**[02:27]** E aqui o POD pega o nome do RAPCassette e junta também aqui com os caracteres. Então tudo é criado dinamicamente. Então, vamos dar uma verificada aqui. CubeCTL, GET, POD. A gente já sabe que a escalabilidade e a resiliência a gente tem por conta do replica 7 agora vamos fazer o seguinte eu vou mudar aqui do blue e vou botar o green certo vou botar aqui dessa forma a gente vai verificar aqui primeiro o kubectl describe deploy que é o short name e eu vou botar aqui meu deployment a gente vai ver aqui o describe a mesma coisa, consigo ver mais informações aqui tem até estratégia de deploy a gente vai ver isso mais pra frente mas o que eu vou fazer aqui agora eu vou aplicar a alteração e eu vou executar o watch para gente ver o que que vai acontecer kubectl apply-f deploy certo e aí agora aqui que eu vou botar o watch e eu vou botar só o get pods tá vou botar aqui kubectl get pod dessa forma aqui certo executo Olha lá que legal ele começa a criar aqui os meus pods certo e aí vai começar a encerrar os outros pods ele vai fazer uma troca lá e você vê que ele fez isso progressivamente eu vou colocar aqui o Blue de novo a gente vê esse cara de novo rodando

**[04:07]** vamos fazer o seguinte eu vou botar aqui é 20 para ficar assim mais mais fácil da gente ver não control c aplico aqui de novo ele vai começar a criar lá e vai escalar na aqui a aplicação tem agora 20 réplicas e eu vou agora mudar para Blue certo vem aqui cadê vou trouxer de novo a lá ele vai terminando e vai criando lá ele vai fazendo progressivamente E aí dessa forma eu não tenho downtime da aplicação, aí faz tudo isso dinamicamente e eu tenho sempre a minha aplicação disponível. Se eu testar aqui agora, vou dar um clear aqui e vou executar kubectl get pods, vou pegar aqui, certo?

**[05:16]** CTR deixa eu ver aqui port e ford ford pode tá beleza 8080 80 aqui se eu atualizar opa se eu atualizar aqui ó eu tenho a versão Blue porque a versão que tá agora aqui corrente. Se eu botar aqui agora o green, ele vai fazer aquela atualização e a gente vai ver ali a aplicação mudando de versão, certo? Então é assim que funciona o deployment.

---

← [Deployment - Introdução](../m03-primeiros-passos/dp06-m03-a08-deployment-introducao.md) · [Rollout - Prática](../m03-primeiros-passos/dp06-m03-a10-rollout-pratica.md) →
