---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 8
titulo: "Deployment - Introdução"
duracao: "03:11"
status: transcrita
conteudo_id: 645
video_id: "aa650a92-092e-4284-b384-8d25a73834a4"
temas: []
---

# Deployment - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [ReplicaSet - Prática](../m03-primeiros-passos/dp06-m03-a07-replicaset-pratica.md) · [Deployment - Prática](../m03-primeiros-passos/dp06-m03-a09-deployment-pratica.md) →

## Transcrição

**[00:00]** Bom, a gente viu que o Repica 7 garante a escalabilidade e a resiliência da aplicação. Mas na hora da gente trocar a versão da aplicação, aí a gente tem um problema, né? Porque ele não consegue gerenciar essa troca de versão, fazer a troca dos pods e colocar a nova versão no ar. E muito menos garantindo downtime zero ali da nossa aplicação. É aí que entra o deployment. O deployment vai atuar acima do replica set, gerenciando os replica sets. Fica dessa forma aqui. Eu vou utilizar aqui esse desenho. Vou só diminuir aqui um pouquinho o replica set. Certo? E o replica set vai ficar aqui gerenciando os pods, deixa eu colocar até aqui o pod, e o deployment, ele vai ficar aqui logo acima, beleza? Gerenciando aqui o réplica 7, dessa forma aqui e aí você pode estar pensando assim pô Fabrício, mas como assim gerenciando os RepCassette como assim gerencia os RepCassette quando eu faço aqui o deploy, quando eu crio o deploy da aplicação, ele vai criar por debaixo dos panos o RepCassette com a versão lá da minha aplicação, com o template ali do meu pod.

**[01:25]** E aí, vamos botar aqui no que a gente está trabalhando, o exemplo que a gente está usando. Eu tenho aqui a versão com a minha aplicação rodando, a versão Blue da minha aplicação web. Agora, quando eu faço a troca de versão, quando eu atualizo lá para o green o que que acontece ao invés de utilizar o mesmo replica set ele vai criar aqui um outro replica set e aí eu vou copiar para cá certo ele vai criar um outro replica set com a versão green com a nova versão da aplicação e aos poucos ele vai pegando um pod que tá lá no Blue e vai colocando aqui no replica set com o Green, faltou um N aqui então o que que vai acontecer ele vai matar os pods aos poucos que estão ali no Blue e vai trocar pelo novo lá com o win e esse réplica 7 do Blue ele fica lá como inativo porque que ele fica inativo porque que ele não é utilizado e fica lá porque caso aconteça algum problema com essa nova versão e eu tenho que fazer um rollback na caso de ruim aqui fica muito mais fácil fazer o rollback Porque eu consigo, utilizando uma linha de comando Voltar atrás Opa, fiz aqui errado Eu consigo voltar atrás E aí os pods vão ser trocados E voltar ali para a versão anterior Então eu consigo ter o histórico Do que foi atualizado E eu consigo voltar a versão Caso eu queira.

**[03:06]** Então agora vamos fazer o seguinte, vamos ver na prática como funciona o deployment.

---

← [ReplicaSet - Prática](../m03-primeiros-passos/dp06-m03-a07-replicaset-pratica.md) · [Deployment - Prática](../m03-primeiros-passos/dp06-m03-a09-deployment-pratica.md) →
