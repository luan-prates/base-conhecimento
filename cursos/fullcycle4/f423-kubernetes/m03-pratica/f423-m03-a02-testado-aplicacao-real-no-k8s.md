---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Prática"
aula: 2
titulo: "Testado aplicação real no K8S"
duracao: "06:24"
status: transcrita
conteudo_id: 17813
video_id: "f7dfde03-7094-4fd9-b9ac-6b37c21571a9"
temas: []
---

# Testado aplicação real no K8S

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Prática](f423-m03-pratica.md)

← [Publicando aplicação no DockerHub](../m03-pratica/f423-m03-a01-publicando-aplicacao-no-dockerhub.md) · [Atualização versão da aplicação no K8S](../m03-pratica/f423-m03-a03-atualizacao-versao-da-aplicacao-no-k8s.md) →

## Transcrição

**[00:00]** E o que que a gente faz agora então para entender? De forma mais real, utilizando aplicação válida, aplicação mais Próxima do dia a dia para entender melhor os nossos conceitos Aquele que a gente aplicou até o momento, então vou Vir aqui no nosso deployment, eu vou mudar esse deployment aqui Se você quiser mudar, ele muda ou se você Quiser criar um novo, tanto faz, vou chamar ele de AppK8s Deployment, posso deixar o Nome aqui, não tem problema, nosso Seletor aqui, eu vou deixar. Vou mudar tudo aqui, ó. Para K8s. Ok? E a imagem, nesse cara aqui, Eu vou colocar aquela imagem que eu tenho lá no meu Docker Hub. Que é... Deixa eu pegar aqui o meu Hub.

**[00:54]** Eu mostrei como sobra esse teste aí. Pô, eu vou pegar esse daqui, Ó. Porque ele já tem duas versões. Justamente para a gente testar bem aqui. Então, eu vou pegar essa imagem aqui. Tá aqui. Vou pegar justamente esse cara. Aqui ele mostra todos os detalhes dela, enfim. Então deixa eu utilizar este carinha. Deixa eu pegar aqui. Carlos FGTI. K8s App. E no caso, a imagem latest. Beleza. A porta que ela roda é 3000. Então eu vou falar qual porta que esse nosso containerzinho aqui, Nosso pod vai rodar. E eu vou falar que eu quero 3 réplicas. Está ótimo. Ok. O que eu mudo aqui no meu service também?

**[01:41]** Posso expor a porta 80. Acho que não tem nada rodando na porta 80. Se tiver, você pode mudar. E o nosso target aqui, Ele vai lá para a porta 3000, que é a porta do nosso podzinho lá. Aqui o nosso seletor é epca8s, Que é justamente o nome que a gente deixou aqui no nosso seletor, ok? E ok, então vamos criar esse carinha, vamos ver se vai dar tudo certo. Então, kubectl, apply -f, Vou aplicar primeiramente o nosso deployment, k8s/deployment. Deployment criado, e agora... Vamos em kubectl, Get pods, está criando os dois aqui, olha Só, todos estão rodando, estão bonitinhos.

**[02:28]** Se eu quiser fazer um port forward para acessar diretamente um pod, Eu posso, mas por hora o que eu vou fazer? kubectl, apply, "-f", pegar o nosso arquivo que está dentro de k8s, E justamente o nosso service. Se eu tivesse colocado simplesmente assim, Ele ia aplicar tudo que está dentro deste diretório. Veja isso aqui, eu não tenho alteração, Porque a gente aplicou ele antes, e o nosso service foi criado. Kubectl, get service, ou, svc. Veja que o nosso service é do tipo LoadBalancer. Olha o nome dele aqui. Não ficou legal. Deixa eu mudar aqui, para um nome mais interessante. É. Qual é o seu service? Beleza. Ele foi criado. O que é interessante a gente ter feito aqui, Foi deletar ele antes, porque agora aqui, kubectl, get.

**[03:16]** SVC. Como eu mudei o nome. Ele criou um novo. Agora eu estou com dois. Estou aqui. Mostrando isso aqui. Posso deletar ele. Clube CTL. delete SVC nosso Ending service, beleza Deixa eu ver aqui de novo. Pronto, a gente não Fica com, tem que tomar muito cuidado para Manter o teu ambiente mais limpo possível, evitar aí Ter recursos que estão de forma não utilizados. Vamos Usar um port forward, port forward. Vamos lá, vou pegar O nosso service que justamente o nome é este daqui. Vou Escutar na porta 8080 e ele está expondo na porta 80.

**[04:03]** Se eu tivesse IP, ou se eu estivesse já num cloud provider, Ele me daria um IP aqui e bastaria simplesmente utilizar esse IP. Rodei. Vamos acessar aqui o nosso 8080. Colocar o host. Está Aqui. Deixa eu só exportar a porta, Porque eu tenho uma aplicação aqui que é uma PWA de Um outro projeto e ele fica dando muito cache. Deixa eu pôr 8081 aqui. Evita. 8081. Ainda pegou o cache da hora. Meu browser que tá fazendo cache. Mas enfim. Tá aqui. Veja que essa aplicação tá funcionando. Tá aqui bonitinho. Exatamente como tem que ser. Todos os endpoints aqui estão funcionando. Lembrando que, Como eu tô batendo no meu load balancer, Nesse caso aqui eu tô usando o load balancer.

**[04:55]** Então, hora cai num pod, hora cai no outro, Hora cai em outro. Então ele vai fazendo esse balanceamento de carga. Então ele vai direcionando. Hora eu mando pra um pod, Porque eu tenho três pods aqui. Então tá, a hora que eu mando pra um pod, tá, a hora que eu mando pra outro. Enfim. Então o ponto é esse. Beleza? Veja que essa aplicação tá funcionando aqui bonitinho. Então você vai aqui testar, ó. Os endpoints estão ok. São endpoints aqui só pra checar algumas coisas, Porque eu vou explorar mais esses endpoints aqui. Esse aqui só mostra as variáveis de ambiente, que eu tô injetando esse cara. Por enquanto, a gente não injetou nada ainda, Mas eu vou mostrar esse conceito também, que é algo muito legal, Muito importante. Então, por exemplo, Imagine essa aplicação conectando a um banco de dados. Como que eu vou passar uma senha de banco de dados pra ele? Então eu vou mostrar como a gente faz isso. Como que eu passo uma informação importante para lá, um environment, Um secret, enfim, então tudo isso a gente vai ver, beleza?

**[05:47]** O ponto é que a nossa aplicação está funcionando e veja que é uma aplicação real, Uma aplicação já que faz parte do dia a dia, Poderia ser uma aplicação conectada a um banco de dados, Enfim, então já está funcionando. Está aqui na versão 1, que é a versão latest, E na próxima aula, o que eu vou mostrar? Vou mostrar justamente como que a gente muda de versão e eu vou mostrar que essa aplicação continua, disponível, continua available, continua funcionando. Então a gente vai fazer o borrowing, ou seja, vamos atualizar a versão dessa aplicação simulando o processo de deploy e você vai ver que ela continua sempre disponível, que é o principal ponto.

---

← [Publicando aplicação no DockerHub](../m03-pratica/f423-m03-a01-publicando-aplicacao-no-dockerhub.md) · [Atualização versão da aplicação no K8S](../m03-pratica/f423-m03-a03-atualizacao-versao-da-aplicacao-no-k8s.md) →
