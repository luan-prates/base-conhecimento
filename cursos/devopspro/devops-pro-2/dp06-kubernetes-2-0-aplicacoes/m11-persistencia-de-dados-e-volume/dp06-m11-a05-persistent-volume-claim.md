---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 5
titulo: "Persistent Volume Claim"
duracao: "05:56"
status: transcrita
conteudo_id: 760
video_id: "23787e6a-0d64-415d-af3b-597133fa00cd"
temas: []
---

# Persistent Volume Claim

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Persistent Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a04-persistent-volume.md) · [Storage Class](../m11-persistencia-de-dados-e-volume/dp06-m11-a06-storage-class.md) →

## Transcrição

**[00:00]** Bom, agora vamos falar sobre o persistent volume claim. O que é esse cara? O persistent volume claim é a solicitação de uso de um persistent volume. Ou seja, toda vez que eu quero criar um pod e esse cara vai utilizar um volume, eu vou utilizar o persistent volume claim para fazer a solicitação de uso. Então funciona mais ou menos assim. Vamos lá. Vamos desenhar aqui todo o fluxo de novo eu tenho aqui o volume certo que vai ser o storage que eu vou utilizar e ele tá fora do cluster kubernetes e aí eu vou ter aqui o meu cluster kubernetes dessa forma aqui o meu meu K8S. Deixa eu voltar aqui.

**[00:50]** E dentro do meu Kubernetes, eu vou ter o persistent volume, que vai ser a representação desse volume dentro do cluster Kubernetes. E aí eu vou ter todas aquelas características que eu vou definir. Capacidade, modo de acesso, o reclaim policy, tudo isso. Então, eu vou ter aqui o meu persistent volume. Esse volume nada mais é do que o storage que o meu pod vai utilizar. O pod, ele quer acessar esse volume aqui, mas para ele chegar nesse volume, ele tem que passar a solicitar esse uso do persistent volume, que é o objeto aqui do cluster Kubernetes que representa esse volume. É aí que entra o persistent volume claim.

**[01:38]** Eu vou utilizar aqui o persistent volume claim para criar uma solicitação de uso para vincular, para fazer o bound para fazer o bound do meu volume do meu persistente volume aqui no meu pod então funciona exatamente dessa forma, eu tenho o persistente volume claim, eu tenho o persistente volume e eu vou linkar ele aqui ao volume para criar um persistente volume e eu vou linkar ele aqui ao volume. Para criar um persistente volume claim, deixa eu compartilhar aqui, eu vou fazer isso também utilizando manifesto. Então, deixa eu colocar aqui um exemplo. Eu tenho o persistente volume claim que a gente também chama de PVC. E a estrutura para solicitar, para criar esse persist persistent volume claim é nesse formato aqui de manifesto.

**[02:30]** Então, eu vou ter o API version, que no caso é o v1, o kind, o metadata com o nome, e eu posso ter labels nele também. E na especificação, eu vou colocar aqui, basicamente, algumas especificações que também fazem parte do persistent volume, o access mode, o volume mode, o resource, que vai ser aqui o request, quanto de storage eu preciso, quanto de capacidade eu preciso nesse storage. Eu vou definir também ou não o stories de class name e eu posso querer também aqui colocar selectors eu posso colocar seletores de objeto eu posso falar que eu quero que o precedente volume que eu vou utilizar tenha aí labels específicas então é muito importante você saber realmente qual o tipo de volume que você quer o tipo de persistente volume que você quer e se ele tem disponível no cluster Kubernetes porque tudo que eu coloco aqui todas as características que eu vou colocar no persistente volume claim eu tenho que ter no persistente volume. Lembrando, o persistente volume claim é uma solicitação de uso de um volume.

**[03:49]** Então, eu preciso definir todas as características de volume que eu preciso. Então, o que acontece? Se eu tiver aqui, cara, tem aqui vários PVCs, tem vários persistentes volumes, cada um com uma característica. Por exemplo, eu tenho aqui esse persistent volume, digamos que ele tem aqui 5 GB. E aí eu vou ter aqui um outro persistent volume de, sei lá, 10 GB. E eu tenho aqui um persistent volume de, sei lá, 20 GB. sei lá, 20 gigas certo? a partir do momento em que eu crio um PVC solicitando, sei lá, que eu quero 20 gigas eu só vou ter um persistent volume que atende essas necessidades, e eu não estou falando aqui só de capacidade, mas por exemplo esse cara aqui, esse persistent volume que eu criei aqui ele é um read write 11 ou seja ele só tem acesso ele tem acesso de leitura e escrita por apenas um nó esse cara aqui é read write many e esse cara aqui ele ele é ReadWrite11, certo?

**[05:07]** A partir do momento que eu crio um PVC que eu preciso de 20 GB e que ele seja ReadWriteMany, o que vai acontecer? Esse persistent volume, ele não atende às necessidades. E aí, o que vai acontecer? Esse cara vai ficar pendente, eu não vou ter nenhum persistent volume que atenda as necessidades dele e ele vai ficar ali pendente, vai ficar esperando ter o persistent volume que saber as suas necessidades e se tem esse volume disponível. Porque se não tiver, você não vai ter o volume, o pod não vai ser criado e a sua aplicação não vai ficar disponível.

**[05:54]** Então tenha isso em mente.

---

← [Persistent Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a04-persistent-volume.md) · [Storage Class](../m11-persistencia-de-dados-e-volume/dp06-m11-a06-storage-class.md) →
