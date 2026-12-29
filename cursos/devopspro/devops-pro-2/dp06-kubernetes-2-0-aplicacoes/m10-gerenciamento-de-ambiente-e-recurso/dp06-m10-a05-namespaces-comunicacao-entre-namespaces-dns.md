---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 5
titulo: "Namespaces - Comunicação entre namespaces (DNS)"
duracao: "10:30"
status: transcrita
conteudo_id: 730
video_id: "31b1c385-0e41-4895-9774-029cc5dfdac8"
temas: []
---

# Namespaces - Comunicação entre namespaces (DNS)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Namespace - Criando objetos no namespace](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a04-namespace-criando-objetos-no-namespace.md) · [Namespace - Objetos Namespaceds](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a06-namespace-objetos-namespaceds.md) →

## Transcrição

**[00:00]** Bom, agora um ponto muito importante que você deve estar pensando aí é, cara, Fabrício, como é que eu faço um cenário como esse aqui? Onde eu tenho vários pods, vários objetos, cada um em um namespace. E como é que eu faço para me comunicar entre esses objetos? Por exemplo, fazer aqui com que o listagem de produtos, o pod do meu listagem de produtos, se comunique aqui com, sei lá, o meu ambiente aqui de produção, com o meu carrinho lá de produção. Como é que eu faço isso? Bom, primeiro você vai ter que ter aqui, né? Aí você vai ter aqui o nosso objeto service, né? Você vai ter aqui o service para fazer essa comunicação aqui, o conceito aqui é o mesmo, só que como é que você vai fazer para esse pod se comunicar com esse service? É isso que eu vou mostrar para você agora.

**[01:09]** aqui deixa eu abrir o meu terminal a gente tem aqui o ambiente rodando o nosso pod aqui no namespace de produção na tem aqui ele rodando agora a gente vai fazer o seguinte eu vou criar aqui é um pod sendo executado no nosso namespace default. É, eu sei. Eu acabei de falar para não criar aqui no namespace default. Mas eu vou criar aqui só por exemplo. Então eu vou executar aqui kubectl run. E aí eu vou botar o nome aqui dele de curl. E vou especificar aqui o "-it", para ele entrar em modo interativo. E aí eu vou rodar aqui a imagem do ubuntu certo e aí eu vou passar aqui o barra bim barra best na pra gente entrar em modo interativo e tentar fazer a comunicação ali com o pódio lembrando que eu tenho aqui em produção o meu pode e tenho também o service. Então, aqui, eu já tenho o cull.

**[02:07]** Se eu pegar aqui e executar, o cull aqui não está instalado. Mas, se eu executar aqui primeiro a instalação, vou botar aqui um update e executar aqui o apt install cull, passando aqui o ias se eu passar esse cara aqui fazendo a instalação aqui do clube chamando lá o serviço ele não vai funcionar na por padrão ele não vai funcionar porque eu tô tentando acessar um serviço que tá em outro nem me espécie se tivesse no mesmo namespace, funcionaria de boa, aqui ó, se eu vir aqui cull http barra barra web, olha lá ele não consegue resolver esse nome porque eu não tenho o service criado aqui no meu namespace se eu pegar aqui, vou abrir aqui um outro terminal, se eu pegar aqui e executar o kubectl get service olha lá, eu não tenho o service,ectl get service a eu não tenho certo só tem um certo se do kubernetes se eu executar aqui kubectl service-n é produção aí eu tenho web cadê a get service né faz certo que dá certo, eu consigo acessar aqui esse namespace de produção.

**[03:28]** Então, eu tenho que acessar o service desse namespace. E aí, para isso, eu tenho um domínio dentro do Kubernetes para poder acessar esse cara. Sim, o Kubernetes tem um DNS, a gente via lá, inclusive quando executa aqui ó, kubectl get service menos n kub traço system o Kubernetes, ele ah não, service não, desculpa, aqui pode, né, se eu pegar aqui, pode, o Kubernetes ele tem aqui um DNS, ó, o core DNS pra resolver os nomes dentro do Kubernetes. Inclusive, uma dica maneira. Se você pegar aqui, kubectl get pod, botar um menos A maiúsculo, você consegue visualizar aqui todos os namespaces.

**[04:20]** Então, isso aqui também ajuda bastante. namespaces, certo? Então isso aqui também ajuda bastante. Então aqui ó, eu posso vir aqui e colocar o domínio completo para poder acessar esse meu service. Então para isso eu venho aqui ó, curl http:// e coloco aqui o full name, o domínio completo. Web.produção, que vai ser aqui o nome do meu namespace. Eu coloco o nome do service, o nome do namespace.svc, porque é o service. E aí eu coloco aqui o domínio do cluster que por padrão é cluster.local você só tem que verificar se o cluster que você está utilizando tem esse está utilizando aqui esse nome cluster.local executa lá, aí ele vai lá e acessa aqui para mim o meu pod através lá do service então quando eu passo o full name, o domínio completo, eu consigo acessar.

**[05:29]** Cadê aqui? Deixa eu dar um clear aqui para ficar melhor de ver. Quando eu passo assim completo, ele vai conseguir acessar. Ele entende que é para procurar o service no namespace de produção. E aí, ele vai lá e acha de boa eu posso ver aqui por exemplo escalar aqui meu pode ele vai fazer o balanceamento da mesma forma eu soube aqui ó aqui né botar aqui a quantidade de réplicas igual a 2, vou botar aqui 5, né? E vou aplicar aqui, pubctl, apply, menos f, deployment, ponto emu, menos n, produção, executo aqui, olha lá, e vai mudar.

**[06:21]** E aí se eu vir aqui, vir aqui e executar várias vezes, aqui, o nome do meu pod vai mudar. Já mudou. Já está mudando aqui. Está vendo? Então, eu consigo acessar diretamente. Inclusive, aqui que entra o uso do service do tipo external name. Porque eu posso criar um service dentro do meu name space default apontando para o meu serviço lá do name space de produção e aí ele vai conseguir fazer essa resolução de nomes vai conseguir pegar o nome do serviço e apontar para um domínio, para um outro endereço. Assim, eu posso pegar aqui, deixa eu criar aqui, external service .eml e colocar aqui, vou criar aqui o meu service do tipo external names.

**[07:19]** Coloco aqui, API version, coloco aqui, v1, opa, coloco aqui, version. Coloco aqui V1. Opa. Coloco aqui V1. Aí eu coloco aqui o kind como service. Coloco aqui metadata como name. Passando aqui web service. Pode até colocar web, vai. Vou colocar sim, web mesmo. Colocar o mesmo nome. E aí eu coloco aqui o spec, definindo aqui o tipo como external name. E aí, ao invés de eu ter que passar aqui seleção de pod e tudo mais, não, eu vou botar aqui o external name. E aí eu coloco aqui exatamente o nome completo do domínio do serviço.

**[08:10]** Boto aqui produção.svc.cluster.local, certo? E aí eu coloco aqui dessa forma certo e aplico lá no meu name space default kubectl apply-f cadê cadê aqui ó external name ou melhor external service beleza se eu vir aqui agora, ó, kubectl get service ah lá, eu tenho o service web, no caso ele é um external name, apontando pra esse endereço, e aí eu agora consigo vir aqui ó, e executar um call http dois pontos, barra, barra, web ah lá, ele vai funcionar.

**[09:06]** Por quê? Porque eu tenho aqui o service. Deixa eu mudar aqui. Eu tenho um service criado aqui no meu namespace, que vai ser o service external name, que vai apontar para o meu service lá no outro namespace. O pod vai apontar o meu serviço lá no outro nem me fez aí o pode ele vai apontar para esse serve mudar aqui a cor e aí ele vai redirecionar aqui para o serviço no outro nem me fez você pode utilizar aqui o external name não só para endereço local no cluster Kubernetes. Não, se você tiver um banco de dados que está fora do cluster, você pode colocar aqui o endereço e ao invés de você mudar lá na configuração do seu pod, aqui do seu ambiente, para colocar o endereço do banco, você aponta para o service internamente e aí ele vai fazer o redirecionamento.

**[10:03]** Isso aqui ajuda bastante na hora de você gerenciar a configuração. Porque aí, digamos que você queira mudar o endereço do banco. Você não precisa mudar na configuração da aplicação. Você muda o endereço aqui no external name e ele vai funcionar direto. Então, é assim que você vai trabalhar para comunicar os seus pods entre os names namespaces e assim que funciona o external name

---

← [Namespace - Criando objetos no namespace](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a04-namespace-criando-objetos-no-namespace.md) · [Namespace - Objetos Namespaceds](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a06-namespace-objetos-namespaceds.md) →
