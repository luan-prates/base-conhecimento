---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 5
titulo: "Criando PODs e escalando"
duracao: "03:59"
status: transcrita
conteudo_id: 17807
video_id: "bd1bbeda-82da-43ba-992a-cb5a081586c8"
temas: []
---

# Criando PODs e escalando

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [Control Plane e Workers](../m02-passos-praticos/f423-m02-a04-control-plane-e-workers.md) · [Criando o primeiro deployment](../m02-passos-praticos/f423-m02-a06-criando-o-primeiro-deployment.md) →

## Transcrição

**[00:00]** Para começar o nosso teste aqui, o que eu vou mostrar? Algo bem legal e por enquanto não vou fazer de forma declarativa, que é a forma correta, que é só para a gente entender um pouco da dinâmica. Então se eu rodo aqui o nosso comando kubectl get nodes, ele me mostra todos os nossos nodes, ou seja, todas as máquinas que estão gerenciando aqui o nosso cluster. Então o nosso cluster é composto por esses nodes aqui, certo? Beleza. Então agora eu vou simplesmente criar... um deployment, não se preocupe com esse conceito ainda, para rodar, por exemplo, a imagem do Nginx, e vou falar que ele vai ter que ter, por exemplo, três réplicas, só para a gente entender aqui. Vamos usar aqui um comando kubectl, create, aí o que é que eu vou criar? Um deployment, nesse deployment eu vou chamar ele de Nginx, por exemplo, e eu vou passar aqui, ó, image, lembrando que essa função não é tão comum, e aqui eu passo a imagem que eu quero utilizar.

**[00:58]** Lembrando que essa imagem aqui é uma imagem que está lá no Docker Hub. Vou falar aqui em Latest. Podia pegar aqui a versão. Beleza. Latest. Se eu não coloco nada, ele já vai pegar nosso Latest. Criou. Então, se eu rodo agora um comando até ele. get pods. Você vai ver que ele está criando aqui. Ele está fazendo... Ele criou o nosso container. Chamada Nginx. Ele coloca um nome aleatório aqui. Cada um vai ter um nome específico. Então, prefixo Nginx. Está falando que ele não está ready ainda. Ele já criou o nosso container, mas ainda não está ready. E ele está criando o nosso container. Aqui ele mostra a quantidade de vezes que ele reiniciou. E o tempo de criação dele. Foi criado há 5 segundos. Agora sim.

**[01:45]** Está aqui o nosso container. Nosso pod. Lembrando que é o pod. Então eu tenho o nosso pod. Um engine rodando dentro deste pod. Veja aqui o status dele. Não reiniciou na vez, não teve nenhum problema. E ele está ready. Quando está 1/1, é porque ele já está ok. Tá tudo pronto aqui para eu utilizar ele. Então se eu tento acessar ele, já vai funcionar. E a gente vai entender esses conceitos ainda. Ela acha que tem muita coisa legal para a gente aprofundar aqui. O que que eu quero mostrar aqui também, ó. O que que eu posso fazer? Vou escalar ele agora. Já para simular como que seria. Então eu estou usando a escalação manual. Então vou fazer um scale. kubectl scale, O que que eu vou escalar? Nosso deployment. Qual que é o nome do nosso deployment? Nginx. Então a gente escreve aqui, ó. Ele com o nome de Nginx. Então... engines, já sei qualquer nome, se eu tivesse colocado ali abacaxi, aqui eu vou colocar abacaxi também.

**[02:34]** E eu vou mudar aqui, ó, a configuração de réplicas, então réplicas, e eu vou passar para, por exemplo, 4. Ó, veja que ele escalou, deu tudo certo aqui, ó. E se eu quiser ver, `kubectl get pods`. Você vai ver que ele está criando mais pods aqui, ó. Já tem dois prontos, e está criando outros dois. Vou salvar aqui de novo. Veja que agora eu tenho 4 pods rodando aqui perfeitamente. Então, a gente já tem que ir no nosso primeiro exemplo prático, como que funciona. Beleza? Se você quiser ver mais informações, ele mostra, inclusive, qual nó está rodando. Você pode vir aqui, fazer o "-o", que é o output format. Veja aqui, ele está falando qual nó está rodando. Então, esse pod aqui está rodando neste daqui, neste nó.

**[03:20]** Este outro está rodando neste daqui. E esse está rodando neste nó 2. Então, a gente tem dois nós hoje. Esse aqui. E este. Beleza? Então, ele mostra inclusive essas informações. Isso que é bem legal. E a gente já tem aqui um pequeno cenário. Se eu quiser deletar esse cara, eu posso. Vamos usar o kubectl. delete deployment chamado engines. Veja que deletou. Você dá um kubectl get pods. Você vai ver que não tem nenhum pod rodando. Veja que foi bem rápido inclusive para deletar ele aqui.

---

← [Control Plane e Workers](../m02-passos-praticos/f423-m02-a04-control-plane-e-workers.md) · [Criando o primeiro deployment](../m02-passos-praticos/f423-m02-a06-criando-o-primeiro-deployment.md) →
