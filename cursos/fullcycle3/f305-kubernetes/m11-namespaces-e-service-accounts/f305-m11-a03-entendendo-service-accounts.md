---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Namespaces e Service Accounts"
aula: 3
titulo: "Entendendo Service Accounts"
duracao: "06:10"
status: transcrita
conteudo_id: 6991
video_id: "dd4cae2a-d8b8-4251-877a-7db1725ed498"
temas: []
---

# Entendendo Service Accounts

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Namespaces e Service Accounts](f305-m11-namespaces-e-service-accounts.md)

← [Contextos por namespace](../m11-namespaces-e-service-accounts/f305-m11-a02-contextos-por-namespace.md) · [Criando Service Account e Roles](../m11-namespaces-e-service-accounts/f305-m11-a04-criando-service-account-e-roles.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Agora nesse vídeo a gente tem uma consideração extremamente importante que você tem que pensar sempre e tem que lembrar sempre antes de subir uma aplicação no ar com o Kubernetes. O que acontece? Quando nós subimos uma aplicação no Kubernetes, essa aplicação de alguma forma ou de outra ela tem que ter uma permissão para rodar dentro do Kubernetes. Então vamos imaginar, toda vez que eu subo um deployment, toda vez que eu subo um pod ou qualquer coisa desse tipo, esse cara está sendo executado no Kubernetes e o que acontece? Toda vez que eu entro nesse pod, esse pod de alguma forma ele tem que ter credenciais para estar rodando ali. Então tudo isso é feito através de algo que a gente chama de service account. O que é uma service account? É uma conta de serviço. Qualquer coisa que você subir no Kubernetes, você pode por exemplo pegar um deployment e falar que a conta de serviço dele é a XPTO e o que acontece? A partir das permissões que existem ali naquela conta de serviço, aquele pod vai poder se comunicar de alguma forma com a API do Kubernetes. Então o que significa? Olha só que interessante.

**[01:12]** Vamos imaginar que eu suba minha aplicação marota, tudo funcionando bonitinho, mas alguém consegue invadir essa minha aplicação. E uma vez que ela invada essa aplicação, o que acontece? Ela pode tentar falar com a API do Kubernetes e se ela falar com a API do Kubernetes, ela pode por exemplo pegar os pods, deletar pods, criar deployments, rodar comandos nos nossos pods e o pior de tudo isso é que ela consegue ir escalando tudo isso para acessar os services, acessar o kube system, acessar outros namespaces e daí já dá pra perceber que basta uma aplicação ter algum problema de segurança, que a pessoa, o hacker vamos dizer assim, ele vai conseguir escalar o acesso para o seu cluster inteiro. Já dá pra perceber o quão grave é isso. Por padrão o Kubernetes ele tem uma service account que ele utiliza para todos os deployments que a gente faz. Então olha só que interessante. Se eu chegar aqui no kubectl get service account, olha só o que vem aqui pra mim. Default, legal? Então tudo que eu tô criando aqui no Kubernetes, todos os deployments que a gente fez até agora, tudo isso está indo pra service account default. Agora qual que é o pequenino problema que a gente tem quando a gente está rodando com a service account default no Kubernetes? A service account default, ela permite a gente fazer tudo. Então isso significa que se alguém entrar na sua aplicação que esteja utilizando uma service account padrão, simplesmente essa pessoa vai conseguir fazer tudo. Então já dá pra perceber que

**[02:53]** vale a pena você criar uma service account por projeto, eu recomendo fazer por projeto, e aí você cria uma permissão específica para que aquele serviço ele possa apenas, por exemplo, ler os pods, listar os pods, para que ele possa ter um acesso bem limitado e ele não consiga ir mais pra frente. Ele não consiga executar operações ali no nosso cluster, legal? Então deixa eu mostrar algo aqui pra vocês, que eu acho que é bem curioso, poucas pessoas sabem isso. Então eu vou fazer o seguinte, vou dar um kubectl get pods, eu vou pegar esse meu pod aqui, eu vou dar um kubectl describe pod, e eu vou descrever aqui o meu pod. E se você perceber aqui, olha só que muito louco, se você perceber ele está montando um volume aqui dentro do meu pod, sabia que além daqueles volumes que a gente monta, ele monta automaticamente um outro volume, e esse volume está nessa pasta aqui, var run secret kubernetes io service account, e ele está pegando os valores, de provavelmente de um segredo que está dentro desse segredo aqui, desse default, porque é o nosso service account default.

**[04:15]** Então se você olhar aqui o volume, o nome do volume é esse, o type é secret, e o secret name é esse cara aqui. Vamos dar uma explorada nesse camarada, então olha só, kubectl exec-it, vou entrar lá no nosso pod, vou dar um var run secret kubernetes io service account, e olha só que maneiro, eu estou dentro do nosso pod, dentro do pod eu tenho acesso ao certificado que a gente usa aqui no kubernetes, eu tenho acesso a saber em qual namespace que pode estar rodando, que nesse caso aqui é o namespace de prod, ele colocou aqui, e eu também tenho acesso ao token jwt, que o kubernetes vai utilizar para a gente conseguir fazer as chamadas na API. O problema é que esses caras aqui, eles fazem parte do nosso service account default, que permite simplesmente o camarada fazer o que ele quiser, ou seja, com essas informações ele consegue simplesmente executar comandos na API do kubernetes sem nenhum problema, sem dificuldade no final das contas. Então a gente precisa começar a ter um fator ali de limite para que todo mundo que de uma forma ou de outra consiga invadir a nossa aplicação ali, não possa escalar, ou seja, a gente quer reduzir o nosso risco aí. Então essa que é a nossa pegada, no nosso próximo vídeo a gente vai aprender o que? A fazer uma nova service account, atribuir essa nova

**[05:56]** service account para o nosso deployment e criar todas as permissões que a gente precisa. Maravilha? Então vamos lá até o nosso próximo vídeo.

---

← [Contextos por namespace](../m11-namespaces-e-service-accounts/f305-m11-a02-contextos-por-namespace.md) · [Criando Service Account e Roles](../m11-namespaces-e-service-accounts/f305-m11-a04-criando-service-account-e-roles.md) →
