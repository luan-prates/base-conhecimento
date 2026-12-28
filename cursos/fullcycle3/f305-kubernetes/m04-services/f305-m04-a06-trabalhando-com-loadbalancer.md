---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Services"
aula: 6
titulo: "Trabalhando com LoadBalancer"
duracao: "05:28"
status: transcrita
conteudo_id: 6859
video_id: "2e6eb31b-c2d3-449b-8543-be347d3ec8b3"
temas: []
---

# Trabalhando com LoadBalancer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Services](f305-m04-services.md)

← [Utilizando NodePort](../m04-services/f305-m04-a05-utilizando-nodeport.md) · [Entendendo objetos de configuração](../m05-objetos-de-configuracao/f305-m05-a01-entendendo-objetos-de-configuracao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora nós vamos falar sobre o nosso último tipo de serviço. Existe mais um, mas nesse contexto que a gente está falando, a gente vai falar sobre o último tipo de serviço. E esse tipo de serviço ele é chamado de load balancer. Então vamos lá, a primeira coisa que eu vou ter que fazer é deletar esse serviço anterior, porque não dá pra renomear um node port, se não me engano. kubectl delete service, passei o nome do meu serviço, deletei esse camarada, agora eu vou falar que o tipo aqui é load balancer, e vou tirar esse cara aqui. Nossa Wesley, mas só isso de diferença, pra que serve isso aqui? Vamos lá pessoal, lembra que eu falei pra vocês que nós temos o cluster IP, IP interno do servidor. Node port, você consegue expor pra fora através de uma porta em qualquer um dos nodes. E o load balancer, na realidade, ele gera um IP pra você acessar a sua aplicação de fora. E esse tipo de serviço, ele é normalmente muito utilizado quando você utiliza um cluster gerenciado, ou até mesmo um cluster kubernetes, que está conectado diretamente a um provedor de nuvem. Como assim Wesley? O que significa é, vamos imaginar que eu estou na AWS, ou na Azure, ou no Google Cloud Platform, na DigitalOcean, não interessa. Quando eu crio um serviço do tipo load balancer, ele vai gerar pra mim automaticamente um

**[01:43]** IP externo. E todo mundo que acessar esse IP externo, vai conseguir, no final das contas, acessar determinado servidor. Então isso aí é uma grande sacada em relação a isso. Como assim Wesley? Vamos olhar? Vamos, mas eu vou te deixar um pouco desapontado, de leve. Vamos lá, vou fazer o seguinte, eu vou dar um kubectl apply-f k8s service. Prontinho, criou o nosso serviço do tipo load balancer. Agora que ele está criado, eu vou dar um kubectl get service e eu vou ver aqui o meu serviço. E você vai perceber aqui, que da mesma forma como o cluster IP tem um IP interno, ele vai ter também um IP interno, o load balancer.

**[02:34]** Porém, se você olhar aqui, ele vai gerar um IP externo também. Ou seja, um IP que eu vou poder passar pra qualquer outro sistema, pra eu colocar lá no meu DNS, para utilizar o meu cluster. Obviamente que como a minha máquina não tem os drivers de nuvem, eu não sou um provedor de nuvem, ele não vai gerar o IP externo. Mas se você tiver, por exemplo, numa Amazon da vida e rodar esse serviço, você vai ver que vai aparecer um novo IP aqui pra você e qualquer pessoa vai ter acesso a esse IP. Uma outra coisa interessante é que quando você usa o load balancer também, ele vai gerar também um node port. Então o load balancer é o supra sumo, ele tem um cluster IP, ele consegue liberar a porta e ao mesmo tempo ele tem um IP exclusivo aí pra você. Deixa eu ver se eu consigo fazer uma parada aqui pra mostrar algo aqui. Kubernetes, eu tenho esse meu cluster na DigitalOcean, estou trocando de cluster aqui. Então se eu der um kubectl get service, eu tenho diversos serviços aqui, já deu pra você perceber, mas olha só, esse serviço aqui tem um external IP, legal? E esse IP aqui, se você olhar aqui, é porque esse serviço é do formato load balancer, legal? Então tá aqui mais um tipo de serviço que você conheceu e normalmente que quando você quer expor

**[04:19]** qualquer aplicação pra internet de forma geral, você vai utilizar o famoso load balancer, legal? Então deixa eu voltar aqui para o meu kind aqui, normal, e agora você já sabe, precisou de um IP externo, usa load balancer e seja feliz, você vai conseguir trabalhar aí com o seu Kubernetes e dar acesso para qualquer pessoa entrar na sua aplicação, maravilha? Pessoal, eu realmente espero que você tenha entendido, ter pegado o jeito em toda essa história em relação aos serviços do Kubernetes, eu acredito que o grande ponto é muito mais conceitual, se você olhar aqui, a gente tem três linhas no final das contas do arquivo de manifesto e sempre quando a gente muda é uma linha ou outra, então o importante é entender a ideia, o resto você vai aprendendo no dia a dia, essa que é a grande pegada. Um grande abraço e vamos que vamos!

---

← [Utilizando NodePort](../m04-services/f305-m04-a05-utilizando-nodeport.md) · [Entendendo objetos de configuração](../m05-objetos-de-configuracao/f305-m05-a01-entendendo-objetos-de-configuracao.md) →
