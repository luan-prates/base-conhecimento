---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 16
titulo: "Preparando ambiente Golang"
duracao: "05:09"
status: transcrita
conteudo_id: 7170
video_id: "f91bfbe5-655b-492c-94be-5ebd30079d65"
temas: []
---

# Preparando ambiente Golang

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Apresentando o Grafana](../m03-prometheus/f309-m03-a15-apresentando-o-grafana.md) · [Criando métrica do tipo Gauge](../m03-prometheus/f309-m03-a17-criando-metrica-do-tipo-gauge.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a colocar a mão na massa e desenvolver um programinha aqui utilizando o Golang para que a gente consiga mandar algumas métricas para o Prometheus. Vai ser bem bacana isso. Eu peguei alguns exemplos de um repositório também aqui para nos ajudar. Depois eu compartilho a fonte somente para vocês saberem de onde que eu peguei, aonde que eu vou utilizar grande parte dos exemplos. É algo bem tranquilo que a gente vai fazer agora, mas eu acho que vai dar para ter uma ideia do que a gente está falando. Para nos ajudar durante todo esse processo e para que você não tenha que instalar o Gol, inclusive localmente na sua máquina, eu adicionei um Dockerfile que vai ficar responsável para buildar a nossa imagem do Gol e adicionei aqui também um app aonde que a gente vai subir a nossa imagem do Gol. Eu já vou dar uma passada sobre tudo isso.

**[01:06]** Você deve estar reparando que a minha ideia está um pouco diferente. Eu não estou com o Visual Studio Code aqui, mas é o seguinte, você pode usar normalmente o Visual Studio Code. Eu só estou utilizando aqui o Golang porque eu me sinto mais confortável em programar em Gol utilizando o Golang, porque eu já estou acostumado no meu dia a dia. Mas você pode fazer tudo isso, basta instalar a extensão do Gol para o Visual Studio Code e que está tudo ok. Ou você pode utilizar até a versão Trial da Golang e da JetBrains. Bom pessoal, deixa eu mostrar o que eu fiz aqui. Eu tenho um Dockerfile onde eu estou utilizando uma imagem da Golang da 1.16. Estou falando que o WorkDir é .go.src, estou setando a variável de ambiente, estou desabilitando aqui para o Golang utilizar pacotes do GCC e eu só estou dando um comand tail-f barra dev barra nu aqui, para que nós não precisemos manter o processo rodando.

**[02:13]** Então esse aqui é um ponto. E aí o que eu estou fazendo aqui? Eu adicionei uma ATP aqui no nosso Docker Compose, onde o build ele dá ponto porque o Dockerfile está nessa pasta. O container é em ATP, o volumes que eu estou compartilhando é a pasta atual e para a pasta .go.src e o port aqui 81.81. Wesley, por que 81.81? Eu ia usar 80.80, mas o CADvisor está usando 80.80, então eu vou usar 81.81. Então essa que é a grande sacada. A gente vai desenvolver a aplicação aqui basicamente rodando dentro desse container para a gente fazer os nossos testes de ver o que a gente está trabalhando. Então vamos fazer um teste apenas aqui para ver se está tudo ok.

**[03:02]** Somente para você saber, eu já dei um Docker Compose app-d aqui pra gente. E se você dá um Docker Compose ps, você vai ver aqui que está de pé o nosso container. Então agora eu vou entrar no nosso container. docker exec-it app-bash e prontinho, estou aqui. E se eu der um ls, você vai ver que eu estou com os arquivos aqui que eu precisava. Então a partir de agora a gente vai começar a brincar e trabalhar ali com a nossa aplicação utilizando o Go aqui bonitinho. Legal? Para que esse vídeo não fique muito longo, eu só vou fazer mais um detalhe aqui pra gente, para que o Go consiga trabalhar com o gerenciamento de pacotes.

**[03:52]** Faça o download dos pacotes automáticos que a gente vai utilizar. Eu vou fazer o seguinte, eu vou ter que executar um comandinho aqui chamado de go mod init, onde eu vou ativar esse gerenciamento do Go. Então eu vou colocar github.com barra code edu barra fullcycle2 barra prometheus. Basicamente é aqui que a gente vai deixar esse fonte, mas ao mesmo tempo o que é o mais bacana em relação a tudo isso, é o nome do pacote nosso que a gente está trabalhando e daí o Go vai instalar as dependências nesse pacote pra gente. Então eu vou dar um enter aqui, ele vai falar que criou o Go.mod se você olhar aqui, apareceu o Go.mod e a minha IDE já está falando que ele encontrou um Go.mod, eu vou dar um enable integration assim a minha IDE já baixa automaticamente as importações quando eu for trabalhar.

**[04:50]** Maravilha? Então a partir de agora a gente está pronto para começar a desenvolver uma aplicação simples com Golang para que nós possamos fazer alguns testes com algumas métricas aí com o produto. Maravilha? Então um grande abraço pra você e a gente se vê no nosso próximo vídeo.

---

← [Apresentando o Grafana](../m03-prometheus/f309-m03-a15-apresentando-o-grafana.md) · [Criando métrica do tipo Gauge](../m03-prometheus/f309-m03-a17-criando-metrica-do-tipo-gauge.md) →
