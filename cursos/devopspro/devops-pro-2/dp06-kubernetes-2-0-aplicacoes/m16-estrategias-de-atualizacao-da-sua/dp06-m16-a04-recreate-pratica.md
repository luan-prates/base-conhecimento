---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 4
titulo: "Recreate - Prática"
duracao: "05:20"
status: transcrita
conteudo_id: 844
video_id: "fc29508e-eddf-42cd-8b8a-8e0585ff8848"
temas: []
---

# Recreate - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Recreate - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a03-recreate-introducao.md) · [Ramped - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a05-ramped-introducao.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos ver aqui como trabalhar com o recreate no cluster kubernetes. O recreate é fácil de configurar. Lembrando aqui, vamos revisar aqui alguns conceitos do kubernetes, do deployment, do replica 7 e do pod. Quando eu trabalho com o deployment, ele vai gerenciar para mim os replicas 7. E cada replica 7, ele vai ter ali o template, a especificação da versão ali do meu pod. Então, toda vez que eu atualizo a versão da minha aplicação, ele vai criar um replica set novo para mim. E esse replica set depois de criado, eu vou fazer ali a movimentação dos pods antigos, né? Criando ali pods novos e eliminando esses antigos e deixando ali o meu réplica set anterior inativo certo mas como aqui eu quero trabalhar com recreate eu quero matar todos os pods e depois criar de novo eu preciso fazer essa configuração aqui aonde no deployment então para fazer essa configuração eu vou vir aqui ó na configuração do meu deployment e vou configurar o strategy, a estratégia de atualização aqui do meu deployment.

**[01:11]** E aí eu tenho dois tipos que eu posso utilizar aqui. Um por default é o rolling update, que a gente vai ver daqui a pouquinho. Mas agora eu vou utilizar aqui o recreate. Recreate, certo? Ele vai estar aqui com esse warning, mas não tem problema. Fica tranquilo que vai funcionar de boa. Certo? Então vamos ver aqui como é que vai funcionar a estratégia de atualização dessa forma. Deixa eu pegar aqui. Aqui, ó. A minha aplicação está funcionando. E eu vou fazer aqui o seguinte. Eu vou executar kubectl Apply Menos f deployment E aí depois eu vou fazer aqui o seguinte Só para a gente revisar Deixa eu executar aqui primeiro a kubectl Get pod, tem aqui os meus pods Kubectl get all Eu vou ter aqui os meus pods Eu vou ter aqui o meu service O deployment e o replica set E aí o que eu vou ter aqui Os meus pods, eu vou ter aqui O meu service, o deployment E o replica set E aí, o que eu vou fazer Kubectl, apply Menos f Deployment Vou só aplicar aqui, pra quê?

**[02:17]** Pra ele entender que agora Eu vou trabalhar com o recreate Eu ainda não vou mudar a versão da minha aplicação Se eu vir aqui, GetPod ó get pod beleza tá tudo certo mas agora ele já tá configurado com o recreate se a gente vir aqui ó kubectl delete ou melhor describe aqui qual é o nome mesmo? deixa, ah é deployment, qual é o nome mesmo aqui do meu deployment? web, tá deixa eu botar aqui, web opa, faz certo que dá certo web aqui ó, se a gente olhar aqui o strategy type já está como recreate, então já configurei aqui como eu vou fazer a atualização, agora eu vou atualizar, vou vir aqui vou botar o rim certo e agora eu vou fazer o seguinte cubi ctr a pai menos f deployment e vou colocar aqui ó é o ótimo a gente vê né a mudança dos podes watch a cubi c get pod certo e aí eu vou executar e a lá vamos ver olha só que interessante ele terminou tudo ele terminou todos os meus podes e encerrou tudo e agora ele tá criando tudo de novo você vê que ele fez isso é simultaneamente matou tudo e foi lá e criou novo então com isso eu tive downtime aqui da minha aplicação mas se eu atualizar agora aqui ó a minha aplicação ela já está atualizada e aí se eu quiser mudar aqui pro blue de novo botar aqui ó blue e executar aqui ele vai fazer aqui a mesma coisa aqui ó a minha aplicação ela para de funcionar por um

**[04:15]** tempo até terminar que o processo agora foi agora voltou. Mas eu consegui fazer o deploy da minha aplicação não gastando nenhum recurso extra, porque, putz, eu matei tudo aqui antes para fazer o deploy da nova versão, mas ao mesmo tempo eu tive esse downtime. E se a gente olhar aqui, clube CTL, get all, opa, get all, eu ó os dois réptil a 7 no caso aqui na e voltou para o antigo que eu botei aqui o boom mas se eu botar aqui o green de novo e aplicar ele aqui ó ele vai fazer tudo o processo de novo de encerrar eu ver aqui get all aqui ó ele fez o dep o deploy aqui da nova versão então dessa forma eu trabalho com o recreate ele vai matar todos os meus pods antes de colocar os novos no ar, então eu vou ter downtime da minha aplicação use esse cara com sabedoria porque senão você pode ter alguns problemas beleza?

---

← [Recreate - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a03-recreate-introducao.md) · [Ramped - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a05-ramped-introducao.md) →
