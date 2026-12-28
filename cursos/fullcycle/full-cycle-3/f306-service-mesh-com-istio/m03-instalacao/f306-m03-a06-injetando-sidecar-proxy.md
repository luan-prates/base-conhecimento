---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Instalação"
aula: 6
titulo: "Injetando sidecar proxy"
duracao: "07:54"
status: transcrita
conteudo_id: 7048
video_id: "fb4a4e94-9120-4b33-a98a-d99ea930aaa1"
temas: []
---

# Injetando sidecar proxy

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Instalação](f306-m03-instalacao.md)

← [Instalando istio no cluster](../m03-instalacao/f306-m03-a05-instalando-istio-no-cluster.md) · [Configurando addons](../m03-instalacao/f306-m03-a07-configurando-addons.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai fazer uma brincadeira aqui, para a gente começar a entender alguns pontos importantes quando a gente está trabalhando com o Istio. Legal? Então o que eu quero fazer aqui é o seguinte, criar um deployment muito simples e com esse deployment simplão aí funcionando, a gente vai fazer uma brincadeira para a gente entender como que o Istio consegue injetar aquele sidecar proxy quando a gente está trabalhando. Beleza? Então vamos lá aqui para o meu Visual Studio Code para a gente trabalhar aí num deployment. Seguinte, vou criar um arquivo aqui chamado de deployment.yaml, só para você saber eu estou criando um deployment qualquer, não me interessa nesse momento qual o software que vai rodar atrás desse deployment. Vou utilizar até o assistente aqui do Visual Studio Code para já me ajudar aqui com o auto preenchimento. Então vou mudar esse cara aqui para nginx, então a gente vai fazer um deploy de um nginx da vida, image aqui eu vou colocar nginx, resources aqui eu não vou nem, não preciso nem colocar, container port eu vou colocar aqui na porta 80 e está tudo bem, já tenho um deployment bonitão aqui para rodar. Legal? Agora o que eu vou fazer, eu tendo esse meu arquivo aqui, eu vou dar um kubectl apply-f, o meu deployment.yaml, vou fazer a minha instalação aqui do nginx, vou dar um kubectl get pods e ele está criando agora

**[01:46]** o meu deployment do meu kubernetes, do meu kubernetes não, do meu nginx. Então eu tenho um nginx funcionando aqui, todo bonitão para mim, tudo certinho aqui para a gente conseguir trabalhar. Wesley, mas qual que é a novidade disso? No final das contas eu estou cansado de fazer isso, na realidade não tem novidade mesmo, só queria mostrar que quando a gente criou um deploy, acontece isso, mas se você perceber aqui no ready, eu tenho um de um, o que significa? Eu tenho um container rodando de um container que tem configurado nesse deployment, porque é claro, eu só tenho um container mesmo, se eu chegar aqui no meu deployment e olhar em containers, eu tenho apenas um container mesmo funcionando, poderia colocar mais, mas lembre-se, não é necessário a gente fazer, mas o que acontece? Quando a gente está trabalhando com isso, a gente tem aquele conceito que eu falei para vocês de sidecar proxy, ou seja, a gente precisa de um outro container rodando nesse deployment, para que toda a comunicação que aconteça dentro desse nosso container, passe por esse proxy e as regras que a gente quer que trabalhe para a gente, elas vão ser aplicadas nesses proxies que ficam do lado no nosso container.

**[03:14]** Wesley, como é que eu faço a instalação desse cara? Como que eu instalo um sidecar proxy? Eu tenho que chegar aqui e aprender a adicionar um proxy do Istio aqui, eu tenho que chegar aqui e colocar um nome do proxy do Istio? Na realidade não, o Istio tem uma facilidade muito grande na maneira de ele fazer a instalação do sidecar, como assim? O Kubernetes essencialmente trabalha utilizando o que no final das contas? O Kubernetes trabalha muito utilizando labels, então se você olhar aqui a gente tem uma label chamada app igual indirex. O Istio também utiliza labels para muita coisa. Uma dessas labels que ele utiliza é para saber quais namespaces você quer que ele injete o sidecar proxy ali nos nossos pods. Então o que vai acontecer aqui no nosso caso? Nós vamos criar uma label que o Istio vai utilizar e para cada deployment, para cada pod que a gente subir, ele sabe que aquele pod, que aquele deployment tem aquela label, então ele vai fazer o que? Ele vai subir o sidecar proxy junto aqui pra gente. Vamos ver como é que ele faz aqui. Então se você olhar aqui, eu vou criar uma label chamada Kubernetes label namespace default, eu tô falando que é um namespace default, se você tá criando outros namespaces você não pode esquecer de fazer isso.

**[04:53]** E aqui, é aqui da label, que é Istio injection é igual a enable. O que isso significa no final das contas? Que ele tá aplicando essa label no nosso namespace default e todos os pods que a gente criar na namespace default, ele vai ver, opa, tá no default, deixa eu injetar então aqui o meu proxy. Então vou copiar essa paradinha aqui, vou colocar aqui no meu próprio Visual Studio Code, vou colar, vou dar um enter e ele criou a label. Vamos ver agora como é que tá o nosso deployment? Vamos lá, kubectl get pods, opa, não mudou nada. Sim, porque já foi criado, essa parada funciona só dos caras que a gente já criou. Então vou fazer o seguinte, kubectl delete deploy nginx.

**[05:49]** E agora eu vou dar um kubectl, opa, kubectl apply-f deployment e vou criar agora aqui. Vamos ver se teve alguma diferença? Vou dar um kubectl get pods aqui pra gente e olha só o que que está acontecendo agora aqui. Perceba que ele tá esperando aqui que eu tenha no final das contas dois containers rodando dentro desse meu pod. E isso aqui que realmente a gente estava esperando. Um container é o nosso nginx e o outro container é o nosso envoi, que é o envoi proxy que ele utiliza. Então vou dar um kubectl describe pod, vou colocar aqui esse nosso camarada e aqui tem todos os detalhes aqui. Se você olhar aqui, created container is to proxy, rodando aqui pra gente.

**[06:49]** Então quando a gente cria esse cara, ele faz essa criação e você vai perceber que é isso que a gente precisa no final das contas para trabalhar. Então ele mostra criando aqui o nosso nginx e mostra criando aqui o nosso envoi, que na realidade vai ser o nosso proxy que a gente vai trabalhar. Então com isso galera, a partir de agora, tudo que a gente for trabalhar utilizando isso, o que vai acontecer simplesmente, vai ser passado aí por esse proxy. E a partir de agora a gente já começa a ter e entrar num outro nível de monitoramento aí das nossas aplicações. Maravilha? Então espero que você tenha gostado desse vídeo. Eu sei que eu tô fazendo bem passo a passo porque eu não quero apenas ficar copiando e colando o comando para você. Se eu precisasse fazer isso, eu já tinha feito isso num vídeo só, mas eu quero pelo menos passar alguns conceitos, alguns fundamentos para que você entenda de verdade o que está acontecendo aí em cada ponto.

**[07:50]** Maravilha? Então até o nosso próximo vídeo.

---

← [Instalando istio no cluster](../m03-instalacao/f306-m03-a05-instalando-istio-no-cluster.md) · [Configurando addons](../m03-instalacao/f306-m03-a07-configurando-addons.md) →
