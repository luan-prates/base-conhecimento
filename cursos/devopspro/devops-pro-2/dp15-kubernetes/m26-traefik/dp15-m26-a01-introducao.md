---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Traefik"
aula: 1
titulo: "Introdução"
duracao: "09:22"
status: transcrita
conteudo_id: 196
video_id: "992f3a9f-e118-4ee9-941b-4599a6277438"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Traefik](dp15-m26-traefik.md)

← [Exemplo Canary](../m25-estrategias-de-deploy/dp15-m25-a09-exemplo-canary.md) · [Instalação](../m26-traefik/dp15-m26-a02-instalacao.md) →

## Transcrição

**[00:00]** Para trabalhar com o traffic no Kubernetes, eu vou utilizar ele como um Ingress Controller, porque ele vai ser o meio de acesso externo aos meus serviços dentro do Kubernetes. Mas um pouquinho diferente do Nginx Ingress Controller, o traffic adiciona alguns recursos a mais, como eu falei anteriormente, middleware, configuração de route. E para isso, o objeto ingress do Kubernetes não atende tudo que eu preciso. Até dá para trabalhar com ele, utilizando o ingress. Mas existe ali a necessidade de colocar muitas annotations. Fica um processo mais ruim de trabalhar. não é legal, fica muito complexo.

**[00:48]** Então, para isso, o Traffic tem alguns Custom Resource Definitions, alguns novos objetos criados especificamente para o Traffic, onde eu consigo configurar as rotas e os middles corretamente no meu Ingress com o Traffic. E a gente vai fazer a instalação de tudo isso nesse momento, a gente não vai pensar as rotas e os mirrors corretamente no meu Ingress com Traffic. E a gente vai fazer a instalação de tudo isso nesse momento. A gente não vai pensar agora na configuração, vamos fazer a instalação. E para instalar, nós vamos utilizar o Helm. Eu vou pegar aqui, eu vou deixar até eu abrir um site. Nós vamos entrar aqui no Artifact, para dar uma olhada no no tráfego o tráfego nós vamos utilizar esse aqui ó da tráfego que leves aqui eu tenho toda documentação de instalação explica direitinho inclusive como colocar um dashboard mas a gente não vai fazer isso agora vamos só focar na instalação e para instalar eu tenho que pegar aqui ó adicionar esse repositório no meu no meu real olhar aqui ó realmente é a puliche não tem nada não tem aqui nenhum repositório eu vou pegar o repositório deixa cop copiar aqui colo adicionei aqui beleza num realmente Apple update ele vai pegar para mim ó já pegou aqui tudo que eu preciso na atualização lá dos meus repositórios e agora eu preciso pegar o velho se eu pegar o velho desse chart eu vou utilizar para poder ver as customizações que eu posso fazer customizar alguma coisa então para isso

**[02:34]** eu vou executar aqui ó o realme o show values e vou pegar aqui o o nome do chart que no caso vai ser o traffic barra traffic executo aqui, já vai me mostrar mas agora eu quero salvar isso em um y e a beleza só vou aqui para mim vamos dar uma olhada deixar aqui por enquanto e aqui eu tenho as configurações que eu quero aqui o suda pode tá enable quantidade de réplicas quanto seu tem algum volume adicional no caso não vou ter Ingress Class, se vai ser o padrão ou se não vai, aqui, ó, se vai ser padrão ou se não vai, ele vai fazer, vai ver aqui, ó, se vai adicionar o Pilot, a gente não vai falar sobre o Pilot aqui, então vou deixar dessa forma, aqui, ó, Ingress Route, aqui, ó, é onde eu consigo configurar os providers que ele vai utilizar, aqui ó, no caso, Kubernetes CRD, quer dizer que eu vou utilizar o Custom Resource Definition, que o Traffic gera aqui para que eu faça a configuração, ou utilizar aqui o Kubernetes Ingress.

**[04:01]** Como eu falei, também dá para você trabalhar com o objeto em inglês e adicionar as features via a notícia não recomendo tá recomendo que vocês utilizem o curso de definição que inclusive vai ser abordagem que eu vou utilizar aqui no curso e é o que eu recomendo no caso do tráfego se não fica muito complexo trabalhar com ingress beleza aqui tudo certinho a princípio eu não vou alterar aqui não vou adicionar nada vou utilizar o velho is the full então vou fazer a instalação agora mas antes de fazer a instalação do traffic utilizando o Helm, eu vou criar um namespace para ele, porque a gente já sabe que é uma boa prática criar um namespace para os seus componentes, para as suas aplicações individualmente e como o traffic é um elemento individual, ele é o meu ingress controller, faz sentido eu ter um namespace para ele.

**[05:06]** Então vamos criar aqui, utilizando kubectl, create namespace traffic system. Tá lá, beleza, criado, vem aqui kubectl get namespace aqui ó funcionando aqui ó o traffic system tranquilo agora eu vou fazer a instalação eu vou utilizar aqui o Helm upgrade já vou explicar porque que eu vou utilizar o upgrade vou utilizar o upgrade install vou botar aqui menos menos install botar trafficego botar aqui o nem espécie no caso é seu tráfego tem como não mudei nada ali no meu velhos eu vou colocar aqui sem velhos eu só peguei ali para a gente dar uma olhada vou deixar dessa forma aqui não tem problema tá tranquilo porque que eu utilizei aqui o upgrade e coloquei essa freg aqui em Stall porque dessa forma ele ou vai fazer o upgrade vai executar o upgrade caso já exista uma release aqui chamada traffic e caso não tenha eu passei essa flag ele vai fazer a

**[06:48]** instalação então ele ou atualiza ou instala tá ah Fabrício pô mas esse é melhor do que o install depende do que você vai fazer eu só coloquei aqui para você ver que tem essa opção também tá então executa aqui ele já diz ali ó ele diz não existe então ele vai fazer instalação e agora ele vai instalar para mim o traffic tá lá ó beleza instalou vamos dar uma olhada aqui nos elementos kubectl getall namespace traffic system e eu escrevi errado aqui, peraí. Traffic Tá lá, ó. Tudo rodando aqui, certinho.

**[07:37]** Inclusive eu já tenho aqui o external IP. No caso aqui, se eu pegar essa URL e tentar acessar eu tenho um retorno aqui de página 404 que a página não foi encontrada é claro que ela não foi encontrada porque eu ainda não configurei nada não tem nem aplicação no ar, só tem o meu traffic mas eu vou utilizar um domínio aqui porque eu estou trabalhando agora com resolução de nomes Vou resolver lá meu host para poder fazer o redirecionamento Então para fazer isso Eu vou ter que registrar o meu domínio Apontando para esse IP lá na configuração de DNS Eu vou fazer isso agora Deixa eu só acessar aqui a minha conta E fazer essa alteração já alterei ali o redirecionamento psip no caso eu tenho um domínio que pertence a mim no caso veronete.net caso você não tenha você pode criar um domínio da sua cabeça e registrar lá no seu arquivo host local da sua máquina só que só vai funcionar na sua máquina o acesso você não vai conseguir acessar de outros lugares é sempre legal ter um domínio aí com seu nome ponto com.br. Net vale a pena para fazer esses testes Ok eu vou abrir aqui ó na aba anônima, veronese.net, olha lá, ele está com o mesmo resultado, por quê? Porque ele está direcionando para esse IP, eu estou redirecionando lá o ingress controller do traffic no meu cluster Kubernetes, então a instalação está certa, já está funcionando e agora eu preciso partir para a configuração.

---

← [Exemplo Canary](../m25-estrategias-de-deploy/dp15-m25-a09-exemplo-canary.md) · [Instalação](../m26-traefik/dp15-m26-a02-instalacao.md) →
