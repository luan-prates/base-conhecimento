---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 6
titulo: "Storage Class"
duracao: "05:02"
status: transcrita
conteudo_id: 761
video_id: "0c67769e-e74b-46d3-8984-2dbba41a49c5"
temas: []
---

# Storage Class

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Persistent Volume Claim](../m11-persistencia-de-dados-e-volume/dp06-m11-a05-persistent-volume-claim.md) · [Definição do Volume no Pod](../m11-persistencia-de-dados-e-volume/dp06-m11-a07-definicao-do-volume-no-pod.md) →

## Transcrição

**[00:00]** Chegou a hora, então, agora de falar sobre o último elemento, que é o Storage Class. O Storage Class serve para classificar os meus persistent volumes. Eu também utilizo o Storage Class para aprovisionar dinamicamente os meus persistent volumes. Então, toda vez que eu tiver diversos persistent volumes e eles tiverem ali a mesma classe, serem utilizados ali pelo mesmo provedor, pelo mesmo provisioner, o provisioner é quem provisiona os meus volumes. Eu vou ter ali um storage class vinculado a ele. Eu posso ter diversos storage class criados ali no meu cluster Kubernetes.

**[00:46]** Eu posso também ter persistent volume, que eu criei manualmente, eu não quero ter storage classes, é possível também. Então, é uma boa prática você utilizar o storage class para classificar e categorizar os seus persistent volumes. seus persistent volumes. E você pode ter também o storage class que vai ser utilizado para criar dinamicamente os seus persistent volumes. O persistent volume claim, ele vai utilizar o storage class solicitando ali um perfil de persistent volume e ele vai criar aqui dinamicamente certo também pode acontecer pra você declarar um histórico de classe você vai utilizar a também arquivo de manifesto você já vê que é um pouco diferente a declaração você vai utilizar que o api version caem de meta data da mesma forma onde você pode ter a notícia os e labels também mas você não tem aqui o spec aqui você vai declarar todos os elementos que fazem parte do história de classe você percebe também que o api version ele é diferente ele faz parte do do serviço de história de do kubernetes certo então aqui ó eu tenho o provisional que é justamente o plugin que vai ser utilizado para provisionar o meu persistent volume.

**[02:10]** Eu posso ter lá diversos provisioners que estão na documentação, naquela parte de volume. Eu vou colocar aí embaixo para você. Eu tenho o reclaim policy, ou seja, qual é o tipo de persistent volume. Qual é o tipo de reclaim policy que esse persistent volume vai criar, certo? Eu vou dizer aqui se ele permite que eu expand é o mount options eu vou utilizar também aqui o volume bind mode ou seja o que que é o valor o valor o volume bind mode né é como ele vai se comportar em relação a criação do volume ou seja eu posso dizer aqui se o volume ele vai ser criado no momento em que eu declaro aqui o storage class imediatamente ou se eu vou utilizar o wait for first consumer ou seja se eu vou criar dinamicamente mas somente quando esse volume é solicitado pra você economizar com cloud provider eu recomendo que você utilize aqui o WaitForFastConsumer.

**[03:27]** Para você não criar o storage sem estar sendo consumido. Então, eu recomendo que você faça essa configuração aqui. Eu tenho também os parâmetros de uso do meu Storage classe e também a topologia é restringe ali é qual vai ser a topologia de criação do volume aqui no caso eu estou restringindo a criação a zonas de disponibilidade eu tô falando caso só vai utilizar aqui o s-central uma e o s-Central um B. Então, você vai fazer a configuração aqui do seu Storage Class. Aqui é um exemplo, tá? Cada Storage Class tem o seu modo de ser configurado, então é importante você ver na documentação que vai estar aí embaixo para você configurar da maneira correta.

**[04:19]** Normalmente, quando você utiliza um Kubernetes com Cloud Provider, você utiliza um Kubernetes com um Cloud Provider, vinculado ao Azure, AWS ou GCP, por aí vai, você já vai ter o Storage Class configurado para aquele Cloud Provider utilizando os volumes daquele Cloud Provider, os storages daquele Cloud Provider. Então, você não precisa se preocupar muito com isso. Só quando você vai criar o seu serviço de Storage, é que você vai criar o Storage Class. Mas tudo isso vem documentado na ferramenta que você vai utilizar, certo? Então é importante você seguir. Isso aqui é um exemplo. E é importante você entender a função do Storage Class.

---

← [Persistent Volume Claim](../m11-persistencia-de-dados-e-volume/dp06-m11-a05-persistent-volume-claim.md) · [Definição do Volume no Pod](../m11-persistencia-de-dados-e-volume/dp06-m11-a07-definicao-do-volume-no-pod.md) →
