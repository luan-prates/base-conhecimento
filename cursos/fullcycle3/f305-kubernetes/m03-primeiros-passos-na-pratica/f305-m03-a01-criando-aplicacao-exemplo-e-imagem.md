---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Primeiros passos na prática"
aula: 1
titulo: "Criando aplicação exemplo e imagem"
duracao: "06:33"
status: transcrita
conteudo_id: 6847
video_id: "7b8dcfe2-1e10-4e0b-b678-28e03f76cf97"
temas: []
---

# Criando aplicação exemplo e imagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Primeiros passos na prática](f305-m03-primeiros-passos-na-pratica.md)

← [Mudança de contexto e extensão do VSCod](../m02-iniciando-com-kubernetes/f305-m02-a06-mudanca-de-contexto-e-extensao-do-vscod.md) · [Trabalhando com Pods](../m03-primeiros-passos-na-pratica/f305-m03-a02-trabalhando-com-pods.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente começa um momento muito importante aqui nesse nosso módulo de Kubernetes. No final das contas, o que acontece? Simplesmente nós vamos iniciar o nosso processo de desenvolvimento, fazer algumas brincadeiras aqui para você conseguir entender um pouco melhor tudo isso. Então, o que eu vou fazer aqui galera? Somente para deixar tudo muito claro, sem nenhum problema, e que a gente consiga ter alguns exemplos, eu vou criar um arquivo aqui chamado de server.go e eu vou criar uma aplicação muito básica, um Golang, para a gente ter um servidor web para que nós utilizemos isso para o Kubernetes. Legal? Para o Kubernetes conseguir servir essa aplicação aqui para a gente.

**[00:53]** Então, o que faremos aqui nesse momento? Eu vou criar aqui um pacote main. Galera, você não precisa saber Gol, eu só estou dando um exemplo para a gente ter aqui uma brincadeira. E agora, o que eu vou fazer? Eu vou criar uma função main e eu vou colocar assim http.randomfunc e aqui eu vou falar o seguinte, quando o cara acessar a barra, acessar a raiz da nossa aplicação, ele vai executar uma função chamada hello. A gente já cria essa função logo embaixo. Depois eu vou colocar http.listenandserve, ele vai rodar essa parada aqui na porta 80 mesmo, aqui pra gente. E agora eu vou criar essa nossa função aqui, hello. Legal? Como que funciona essa função? Vai ser um hello aqui, onde eu tenho um writer, http.responseWriter, esse cara aqui é o que retorna a resposta da requisição, e esse cara aqui é o que recebe o request da nossa requisição, ou seja, a gente vai receber nesse cara aqui, a URL que o cara acessou, os headers, toda aquela história da requisição. Então, tem o request e o response basicamente aqui nesse cara. E aqui, o que eu vou fazer? Eu vou dar um w.write pra retornar uma resposta aqui pra esse cara, e a resposta desse cara aqui vai ser helloFullCycle, legal? Vou colocar aqui até um h1 pra ficar

**[02:36]** grandão, aqui pra gente. HelloFullCycle, tudo bonitinho, vamos ver se essa parada funciona agora aqui. Uma coisa é rodar, né? Então, eu vou dar um go runServer.go, meu firewall aqui perguntou se eu permito, eu permito, vou chegar aqui na minha aplicação e vou dar um localhost apenas, e apareceu aqui, helloFullCycle. Então, isso significa que essa minha aplicação Go está funcionando, legal? Agora que essa minha função Go está funcionando, o que eu vou fazer? Eu vou criar aqui um docker file pra eu gerar uma imagem desse cara aqui pra mim. Então, eu vou colocar aqui, from golang 2.1.15, vou dar um copy, ponto, ponto, e vou dar um run, go build-o server, ponto, e aqui eu vou dar um cmd.server. Eu não vou fazer multistage build em nada disso, galera. Só quero utilizar isso aqui como um exemplo pra gente trabalhar. Se você não sabe o que eu acabei de fazer, foi o seguinte, eu estou usando a imagem Go, mandei copiar, ponto, ponto, ou seja, eu estou copiando tudo que está aqui na minha aplicação pra dentro da pasta do container. Agora, eu vou gerar o build aqui, disso aqui, e quando eu for dar um go build-o server, ele vai gerar o executável pra mim. E na hora que ele gerar esse executável, eu vou poder executar, obviamente, o executável e a gente vai ter a nossa aplicação, legal?

**[04:18]** Então, eu tenho isso aqui, vamos gerar aqui um docker build aqui pra gente. docker build-t WesleyWilliams-hello-go, ponto, vou dar um enter. Prontinho, ele gerou essa minha imagem. Agora, eu quero ver se essa parada funciona. Então, eu vou dar um docker run --rm-p 80 2.80, eu estou apontando a porta, e eu vou colocar WesleyWilliams-hello-go. Vou dar um enter aqui, aparentemente, o meu container está rodando, se eu der um atualizar aqui, tem que funcionar. Maravilha! Então, agora a gente tem uma imagem docker decente, funcionando aqui pra gente brincar. O que eu vou fazer agora? Eu vou dar um docker push WesleyWilliams-hello-go. Vou subir essa imagem aqui.

**[05:30]** Vamos lá, prontinho. Agora, eu tenho uma imagem docker pronta, e vai ser essa imagem que a gente vai querer fazer funcionar no kubernetes. Lembrando que essa imagem, galera, poderia ser a sua aplicação. Pode ser uma aplicação em python, pode ser uma aplicação em go, pode ser uma aplicação em php, em java, não interessa a linguagem. O ponto é que a gente está com uma imagem funcionando, é isso que a gente precisava. Eu poderia estar rodando qualquer sistema. Obviamente que eu peguei um sisteminha bobo pra gente utilizar como exemplo, mas conforme a gente for avançando, a gente vai precisar mudar um pouco algumas coisas pra gente ter mais funcionalidades aí desse nosso sistema. Maravilha? Então, no nosso próximo vídeo, a gente vai continuar nessa nossa saga com o kubernetes e a gente vai utilizar essa imagem aí na prática. Vamos lá!

**[06:32]** E aí

---

← [Mudança de contexto e extensão do VSCod](../m02-iniciando-com-kubernetes/f305-m02-a06-mudanca-de-contexto-e-extensao-do-vscod.md) · [Trabalhando com Pods](../m03-primeiros-passos-na-pratica/f305-m03-a02-trabalhando-com-pods.md) →
