---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Iniciando com Testes de Carga"
aula: 1
titulo: "K6 testkube"
duracao: "12:52"
status: transcrita
conteudo_id: 8936
video_id: "5b8cf547-308e-4288-98fd-04155f80d724"
temas: []
---

# K6 testkube

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Iniciando com Testes de Carga](f308-m05-iniciando-com-testes-de-carga.md)

← [Rodando pipeline](../m04-apiops/f308-m04-a07-rodando-pipeline.md) · [Preparando cluster](../m05-iniciando-com-testes-de-carga/f308-m05-a02-preparando-cluster.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente fez o deploy do API Gateway, a gente já fez algumas automações. Agora, o nosso objetivo aqui, nesse capítulo, é iniciar com o load test, com foco na ferramenta do API Gateway, do cloning. É importante salientar que um API Gateway depende de alguns componentes, algumas aplicações, no nosso caso, que é o nosso ecossistema de backline. Então, a gente precisa entender qual é a relação de performance entre o API Gateway e essas chamadas. A gente precisa entender se, por exemplo, é a aplicação que está tendo problema ou se é o API Gateway.

**[00:46]** Então, a gente vai aplicar uma carga e vai ver como vai ser o comportamento da aplicação e o API Gateway e tudo mais. É importante salientar também que a gente vai aplicar load test. A gente não vai aplicar cargas, não vai fazer stress test, com o objetivo de derrubar a aplicação. O nosso objetivo é ver como o nosso ecossistema consegue ficar estável ou não, variando a nossa carga. Então, a gente não quer derrubar a nossa aplicação, a gente quer ver como a nossa aplicação se comporta com uma carga um pouco mais alta do que a convencional. Para isso, a gente vai usar duas ferramentas que vão nos auxiliar no processo de escrita de teste, que é o caso do Keyfix, e depois na execução do teste.

**[01:40]** Então, para criar o teste, a gente vai usar uma ferramenta chamada Keyfix. Ela é uma ferramenta open source, você pode usar ela. Hoje ela faz parte do ecossistema do Grafana. Então, ela permite que você escreva testes em JavaScript e rode usando a linha de comando, o que é bem interessante quando você pensa que pode colocar isso dentro de um pipeline e tudo mais. Então, ela é escrita em Go, isso faz com que ela consiga gerar uma carga bastante razoável com pouca utilização de recurso computacional. Em geral, você consegue utilizar pouco recurso computacional e o paralelismo de Go ajuda a gente a conseguir rodar bastante carga na nossa aplicação.

**[02:30]** Então, ela é escrita em Go, mas a gente vai escrever o nosso teste em JavaScript que a DSL de JavaScript, eu acredito que é mais fluida para a gente escrever os nossos testes. Então, basicamente, ela é bem simples de utilizar, você pode colocar dentro do seu pipeline, ela é open source, você vai escrever em JavaScript e você pode armazenar em qualquer lugar, usando até dados, por exemplo, em CSV e tudo mais, caso você precisa repetir, fazer interações. Você pode interar um CSV enviando carga. No nosso caso, vai ser mais simples que isso. Então, a gente tem o Keyfix, que é a engine que vai rodar os nossos testes. E vamos falar rapidamente um pouco sobre Keyfix. Então, um teste, como a gente pode ver aqui, é escrito em JavaScript, então eu tenho algumas partes importantes aqui.

**[03:24]** Primeiro aqui, o Options. Eu posso definir os estágios que eu quero a carga. Eu quero, por exemplo, 0 virtual users por 10 segundos. Depois eu quero que suba para 50 virtual users e dure 60 segundos a carga. Depois eu quero que suba para 100 e dure 60 segundos. E depois eu quero que suba para 200 e dure 180 segundos. Então, perceba que aqui eu defini o meu target como teste de carga. Eu quero 50, 100 e 200 usuários em espaços e tempos específicos. E isso vai rodar. É isso que o Keyfix vai aplicar. Então, você consegue configurar os estágios dentro da constante Options e definir aqui um array de estágios.

**[04:16]** Fique à vontade para você alterar esse número. E também lembre que a gente vai rodar o teste local, então cuidado com o exagero que pode derrubar a sua máquina. E realmente é importante que você pudesse rodar isso em uma infraestrutura cloud para que garante que a carga chegue no seu serviço. A gente vai rodar local para sentir o comportamento das ferramentas. Uma parte importante é que a nossa aplicação precisa de autenticação. Ela precisa porque a gente usa OpenID. A gente quer testar a API usando o fluxo de OpenID e tudo mais. Então, não faria sentido eu desligar a OpenID para fazer o teste de carga porque não é esse comportamento em ambiente produtivo.

**[05:05]** Então, para isso, eu criei uma função aqui para fazer a autenticação. No meu caso, eu estou fazendo a autenticação somente da Maria. Se você achar que faz sentido, você poderia fazer a autenticação para vários usuários e ficar, na hora de rodar o teste, alternando os tokens. É bem tranquilo de você fazer isso. Como o objetivo não é explorar demasiadamente o K6 e entender como a ferramenta funciona, eu simplifiquei utilizando o usuário só. Então, na real, a gente vai pedir um token para o QCloak. Lembra do nosso QCloak? IAM, Helms, Batch Protocol. Eu estou pedindo um token, na real. Eu tenho aqui o ClientID, o Secret, o User e o Pass.

**[05:52]** Essa função JavaScript retorna o token para mim. O K6 tem um Lifecycle de testes. Assim como a gente fazia na nossa linguagem de programação, por exemplo, se você usa Java Before Classes, que prepara o ambiente para o teste, o K6 também tem isso. Então, se você olhar aqui, ele tem a função Setup. Essa função roda uma vez antes do teste. Por isso, a gente vai usar ela e, nesse momento, ele vai buscar o token. Então, no Setup, no Lifecycle da nossa aplicação, ele vai buscar o token.

**[06:37]** Ok, tudo certo. E depois tem a função Default Function, que é o nosso teste de carga. Então, perceba que ela recebe um data que é proveniente da função Setup. Então, o que isso significa? Significa que, para a gente, o que vem aqui do data, como eu fiz o return aqui do JSON do Setup, que é o token, eu posso buscar aqui data.accessToken. Eu consigo buscar o token daquela autenticação e eu mando como header da minha requisição. E depois daqui, a gente vai fazer o envio para o Kong, colocando o endereço do Kong aqui. Lembra que a gente vai rodar esse teste dentro do nosso Kubernetes.

**[07:26]** Então, por isso, eu usei a notação Kubernetes aqui, mas depois, na hora da gente aplicar a carga, a gente volta para entender melhor. Na prática, eu escrevi aqui uma função que vai fazer o request para o Batch e eu quero checar se o status for 201, porque se for 201, deu certo para mim, então K6 vai mostrar uma planilha para aquele teste. A outra ferramenta, como eu falei, o objetivo nosso aqui é rodar esse teste em um ambiente escalável. Então, a gente vai usar o Kubernetes. Só que para isso, eu vou instalar uma outra ferramenta, a gente vai instalar uma outra ferramenta que automatiza o processo de execução desse teste.

**[08:12]** Na prática, o que vai acontecer aqui é uma vez que eu criei um script do K6 e que eu tenho essa ferramenta instalada, a gente vai poder aplicar a carga. Então, na prática, o TestKube vai ajudar, eu usando artefatos do Kubernetes, rodar a carga dentro do meu cluster. Então, a gente vai fazer a instalação dessa ferramenta e ele vai automatizar o nosso processo de execução do teste na real. Então, para isso, a gente vai instalar o TestKube, que entendam como o orquestrador do nosso script K6 que vai rodar. É simplesmente isso. Então, agora, a gente vai rodar a instalação. Vamos ver aqui, o meu client está certinho, o meu client está em pé, se vocês olharem aqui, está tudo certinho, tudo ok.

**[09:04]** Se eu vim aqui buscar um kubectl getboards-a, estão todos os meus names feitos aqui, meus boards aqui, a gente vai instalar o TestKube. Para isso, se vocês olharem aqui, dentro da pastinha load, infra, a gente tem um install aqui. O que esse install vai fazer? Ele vai instalar o TestKube dentro do nosso cluster. Beleza? Basicamente, é isso que ele vai fazer. Lembrando que, antes disso, você tem que instalar o TestKube. É bem simples você fazer a instalação do TestKube. Tem aqui como fazer a instalação, se você tem ambiente Mac ou Linux.

**[09:53]** Então, é simples o processo de fazer a instalação. Você vem aqui, instala o TestKube, vai ficar tudo certinho dentro da sua máquina, ok. Uma vez que você fez a instalação do TestKube, o seu kubectl lá, ele vai instalar um plugin do kubectl, e você vai poder rodar, fazer uma instalação do TestKube, que basicamente é a infraestrutura para rodar os nossos testes. Então, a gente vem aqui, o script está prontinho aqui. Se a gente olhar, a gente vai ver que ele está instalando todo o ambiente para o kubetest, o TestKube. Então, veja que agora ele está instalando o site manager, provavelmente é como ele se comunica com as aplicações. Se a gente olhar aqui, a gente vê os namespaces, muito provavelmente, nesse momento, tem um novo namespace.

**[10:47]** Se a gente olhar aqui, o TestKube tem um novo namespace, que é o que está acontecendo no processo de instalação. Ele instalou o site manager no cluster, ele deve usar para algum mecanismo interno, e agora ele está começando a instalar o TestKube. Realmente está instalando o TestKube, instalou o TestKube. Então, se a gente olhar aqui, o ctr getpods-n testkube, se a gente olhar aqui, ele já tem, se a gente dar um watch aqui, esperar um pouquinho, só para ver a instalação acontecendo, ele está fazendo a instalação dos dashboards, do que ele precisa para rodar.

**[11:35]** Ele tem uma interface gráfica, depois, se vocês quiserem explorar, o objetivo aqui não é entrar em profundidade no TestKube, então, basicamente, ele está criando o dashboard, ele está criando a page server, ele está criando o operator também, para rodar os nossos testes, ele usa o padrão operator para fazer a instalação dos nossos testes, e provisionar a infraestrutura para os nossos testes. Então, vamos esperar aqui a instalação, está faltando só o mínimo aqui dele para ficar ready, eu acho que daqui a pouco deve ficar pronto. Então, para a nossa instalação, o que a gente precisa é isso. Beleza? A gente tem o nosso script lá, que a gente vai explorar mais para frente, mas o importante aqui é que a nossa ferramenta, ela já está provisionada para receber alguma carga.

**[12:26]** Na próxima aula, a gente vai ver um pouquinho de como a gente vai ter que fazer algumas alterações no nosso cluster, por exemplo, instalar HPA para aumentar o provisionamento do nosso expósito, a gente vai fazer algumas modificações no nosso cluster, para que a gente consiga rodar esse teste de carga e a gente tenha uma curva de carga bem legal para rodar. Então, até lá, pessoal.

---

← [Rodando pipeline](../m04-apiops/f308-m04-a07-rodando-pipeline.md) · [Preparando cluster](../m05-iniciando-com-testes-de-carga/f308-m05-a02-preparando-cluster.md) →
