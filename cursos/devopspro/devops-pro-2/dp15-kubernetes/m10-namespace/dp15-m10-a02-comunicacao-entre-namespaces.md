---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Namespace"
aula: 2
titulo: "Comunicação entre Namespaces"
duracao: "12:16"
status: transcrita
conteudo_id: 110
video_id: "587787b1-792c-4085-bfe8-6ff4b943cc83"
temas: []
---

# Comunicação entre Namespaces

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Namespace](dp15-m10-namespace.md)

← [Utilizando Namespace](../m10-namespace/dp15-m10-a01-utilizando-namespace.md) · [O que é separado por namespaces e o que não é ?](../m10-namespace/dp15-m10-a03-o-que-e-separado-por-namespaces-e-o-que-nao-e.md) →

## Transcrição

**[00:00]** No vídeo anterior, nós criamos aqui dois deployments com o Nginx fundo azul e o Nginx fundo verde. E os dois em ambientes separados, utilizando namespace. Agora eu vou criar um service para cada um deles. Lembrando que eu vou utilizar o mesmo service, porque a estrutura deles é a mesma. O que eu mudei foi só a imagem que eu estou utilizando em cada um, mas o nome do é o mesmo, o é o mesmo, eu só mudei o e cada um está utilizando uma imagem diferente. Então, aqui eu vou criar um arquivo de service opa, service.yaml e vou criar aqui um service api version apps barra v1 kind service metadata name service nginx caller selector vou colocar o mesmo valor que tá lá na label no caso aqui é o app enginex-cola no outro também aqui o mesmo valor então essa especificação aqui vai servir para os dois. Ports.

**[01:48]** Eu vou colocar aqui. A porta 80. Port. Vou colocar aqui a porta 80, que o serviço vai expor. E ele vai apontar o target port 80 lá do meu pod. E aqui o type vai ser node port, porque eu estou utilizando multipass com microk8s. Beleza. Está aqui criado. Agora eu vou aplicar esse manifesto nos dois namespaces. Ah, no caso aqui não tem o EPS, vamos ver um, beleza.

**[02:52]** E aqui, green. Então beleza, agora eu criei nos dois, clubectl get-services all namespaces. Eu tenho aqui esse que é do Kubernetes e eu tenho os dois services que eu criei aqui em namespaces diferentes e os dois estão usando aqui portas diferentes para expor externamente do cluster. E agora eu vou acessar aqui, vou ter o IP do meu nó, pegar aqui a porta, aqui eu tenho azul, vou duplicar essa aba e só mudar a porta Para poder acessar o verde Está aí, acessei o verde Então, externamente, não tem problema Eu vou estar em ambientes separados Mas o princípio para expor com NodePort, com NodeBalancer é o mesmo Mas como é que eu faço para comunicar dois pods que estão em namespaces separados?

**[04:10]** Para fazer esse exemplo, eu vou abrir aqui um outro console, vou entrar em modo interativo com outro pod, utilizando aquela imagem do curl. Então nós vamos fazer uma comunicação do pod que está no namespace default com outros pods que estão no namespace blue e green. Deixa eu criar aqui um outro console, um outro terminal. Vou criar aqui da mesma forma tty image-kubedev.io barra ubuntu-go test restart never rm barra bin barra bash. O primeiro teste que eu quero aqui a saída mais detalhada.

**[05:34]** Eu tenho aqui o IP do blue, vou copiar aqui, vou fazer aqui um curl, curl, http://, colar aqui o ip, olha lá funcionou mesmo estando no namespace default eu chamei aqui um pod que tá no namespace no caso o blue e funcionou de boa como é que eu sei disso? o background-color tá aqui blue então eu tô disparando lá o blue então com ip eu já vi que funciona, deixa eu testar aqui com ip do green, copiar aqui também, mesma coisa, só mudou o último valor, foi de 5 por 6 e também comunicou de boa, background-color green, com o IP funciona, não tem problema nenhum.

**[06:27]** Só que a gente já sabe que não é uma boa abordagem utilizar o IP. Então, vamos testar aqui com o service. Deixa eu ver aqui o nome do service. Beleza. O nome do service é o mesmo, né? Então, putz Vamos testar, vamos ver o que vai acontecer Então HTTP Dois pontos, barra, barra Ele não consegue resolver Por quê? Porque esse service está criado em outro namespace Então, se eu tentar utilizar a resolução de nomes Ele não consegue resolver Porque está em outro namespace. Então, se eu tentar utilizar resolução de nomes, ele não consegue resolver, porque está em outro namespace, ele não consegue resolver o nome do service. Isso porque eu tenho que colocar o nome completo desse service quando ele não está no mesmo namespace e o Kubernetes tem um padrão para isso que é o nome do serviço no caso service engine next color ponto o namespace que eu quero utilizar no caso aqui ó é o blue ponto svc de service ponto cluster ponto local então agora com esse nome completo eu vou conseguir utilizar aquele serviço que eu criei aqui ó que tá listado no namespace blue testar aqui agora funcionou de boa porque eu coloquei o nome completo dele então o DNS do Kubernetes consegue resolver.

**[08:09]** Eu vou lá, vejo aqui, background-color blue. E para acessar o green, mesma coisa, só que eu vou mudar aqui o nome do namespace. Opa, no caso green. Certo? Está aqui, então, funcionando de boa Então, quando eu preciso trabalhar com objetos que estão em outros namespaces Eu tenho que trabalhar sempre com o DNS completo Com o nome completo Que é o nome do service, o nome do namespace, svc, cluster, local Então, tenha isso em mente quando vocês forem se comunicar com outros namespaces. O que eu posso fazer para simplificar esse meu processo de comunicação, para não tornar isso difícil na hora de criar minha aplicação, na hora de gerar essa comunicação, é utilizar o service do tipo external name. Então, no namespace default, eu crio doisço do tipo external name então no namespace default eu crio dois serviços do tipo external names eu utilizo o sei lá service blue e service green vamos fazer esse teste agora eu vou criar aqui esses dois services e nós vamos fazer o co-op novamente só que aí utilizando um service que tá no namespace default. E ele vai fazer esse direcionamento para a gente.

**[09:26]** Vou fazer aqui. Deixa eu criar aqui. Opa! Vou colocar aqui. Service. Boo. Compre emul. E agora eu vou colocar aqui. API. Version. V1. Kind. e agora vou colocar aqui api version v1 kind service metadata colocar aqui name service enginex speck type e o external name vai ser service enginex color blue svc cluster local clúster local beleza, deixa eu copiar esse cara aqui e criar o service green service green .yaml beleza, vou só mudar aqui o que é blue vai para green, e eu vou ter aqui os meus dois services no namespace default.

**[11:08]** Se comunicando lá no namespace blue e no namespace green. Executo aqui. Kubectl. Apply. Service blue. E o service-gwin. Aqui eu tive colocar nomes diferentes porque estão no mesmo namespace não tem muito o que fazer. Aqui no caso tive colocar service-indnex-bool e service-indnex-gwin. fazer o teste aqui primeiro com o win ctrl htp:// funcionou color win e aqui mesma coisa utilizar o blue.

**[12:07]** Mesma coisa aqui, background-color blue. Então é assim que se trabalha a comunicação entre pods em diferentes namespaces.

---

← [Utilizando Namespace](../m10-namespace/dp15-m10-a01-utilizando-namespace.md) · [O que é separado por namespaces e o que não é ?](../m10-namespace/dp15-m10-a03-o-que-e-separado-por-namespaces-e-o-que-nao-e.md) →
