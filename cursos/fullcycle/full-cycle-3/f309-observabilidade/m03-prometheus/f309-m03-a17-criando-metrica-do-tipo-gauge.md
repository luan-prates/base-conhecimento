---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 17
titulo: "Criando métrica do tipo Gauge"
duracao: "09:55"
status: transcrita
conteudo_id: 7171
video_id: "e92092a9-bbaf-4881-a170-a8f5b52c07fb"
temas: []
---

# Criando métrica do tipo Gauge

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Preparando ambiente Golang](../m03-prometheus/f309-m03-a16-preparando-ambiente-golang.md) · [Trabalhando com Counter](../m03-prometheus/f309-m03-a18-trabalhando-com-counter.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai começar a colocar a mão na massa e vamos criar o nosso primeiro tipo de métrica utilizando o Golang para a gente poder mandar isso para o Prometheus. Maravilha? Então vamos nessa! Bom, a primeira coisa que a gente vai fazer aqui é criar um arquivo chamado de main.gol. Eu não sei o quanto você manja de Gol, mas de uma forma ou de outra... Deixa eu até aumentar a fonte aqui para ficar um pouco melhor aqui para você. Vou colocar 24, tentar deixar maior ainda. Mas o grande ponto aqui é que eu vou criar uma função chamada main. Estou viajando na PunkMain. E nessa nossa função, ela é a função de entrada do nosso Gol.

**[00:48]** Então eu vou colocar aqui fullcycle, por exemplo, vou aqui no terminal e eu vou dar um gol run main.gol e está aparecendo aqui FC fullcycle. Então isso aqui basicamente é um programa com Golang. O que a gente vai fazer aqui no final das contas? A gente vai declarar algumas variáveis para que a gente possa utilizar. O nosso objetivo agora aqui é criar uma métrica do tipo Gaule, ou seja, o Gaule é aquele tipo de métrica que fica mudando o tempo inteiro o valor. Ele não é um contador, ele não é nada tão diferente, mas é uma métrica que muda o tempo inteiro. Então o que eu vou fazer aqui? Eu vou declarar uma variável e essa nossa variável aqui, a gente vai chamar ela de online users, legal?

**[01:40]** Online users aqui para a gente. E nesse online users que a gente vai trabalhar, a gente vai botar esse cara para utilizar um pacote chamado de Prometheus.newGaule. Eu já tenho o pacote instalado do Prometheus, provavelmente você vai ter que botar e dar um import aqui para que isso aqui funcione, legal? Como a gente está trabalhando com o GolMod, automaticamente quando você executar o programa ele já vai baixar esse pacote. Agora que eu tenho um newGaule que eu quero colocar aqui, eu tenho que passar as opções desse newGaule. Então eu vou passar aqui newGaule options e aqui agora eu vou falar o que eu quero. Então a primeira coisa que a gente tem que se ligar aqui é o nome da métrica.

**[02:27]** Então eu vou passar aqui o nome da nossa métrica que a gente quer colocar. Eu vou chamar essa métrica de online users. E eu vou chamar aqui também de app na frente, tudo que for em relação a nossa aplicação, eu vou chamar de GoApp, só para a gente não confundir com nenhuma métrica que está atual lá do KeyAdvisor ou qualquer coisa desse tipo. Então GoApp, online users, legal? Outro ponto aqui é o help. O help basicamente é uma descrição dessa métrica, então eu posso colocar da seguinte forma, online users aqui para a gente, legal?

**[03:16]** E aqui agora a gente pode passar labels caso a gente queira. Então eu posso criar, por exemplo, eu vou dar um exemplo aqui para vocês, eu vou criar uma label aqui, ela é do tipo map string, ou seja, chave valor, basicamente, e eu vou colocar o seguinte, eu posso colocar assim, logged users, aqui para a gente, entendeu? E eu posso colocar esse logged users, por exemplo, true, posso colocar o nome que eu quiser, o grande ponto é que a gente consegue adicionar uma label, criar alguma propriedade que a gente quer mostrar, legal? Ou eu posso colocar o seguinte, posso colocar website do tipo e-commerce, vamos imaginar que essa aplicação serve de diversos tipos de website, ok?

**[04:11]** Então o website que a gente vai utilizar é o e-commerce, legal? Ou eu posso colocar post e eu vou colocar aqui full site, legal? Então isso aqui são propriedades que a gente vai conseguir trabalhar, legal? Agora que a gente tem claramente aqui a nossa variável bonitinha, referente ao nosso online users, o que a gente vai começar a fazer no final das contas? A gente vai começar a registrar, a gente vai registrar isso na nossa lib do Prometheus. Então a gente vai ter que criar um new registry, então eu vou colocar r dois pontos é igual a prometheus.newregistry, aqui para a gente, e eu vou dar uma r must register e adivinha o que eu vou registrar o nosso online users.

**[05:06]** Então com isso o Prometheus já sabe que a gente vai utilizar aquela métrica ali que a gente vai trabalhar, legal? Um outro ponto agora que a gente vai fazer, obviamente, é configurar aquela url barra metrics. Então eu vou colocar aqui, http.handle, legal? E eu vou falar o seguinte, quando a gente acessar barra metrics, legal? Eu quero utilizar um outro pacote que chama fromhttp, legal? Isso é importante você saber, são dois pacotes principais que a gente utiliza do Prometheus, é o fromhttp e aquele prometheus normal, e aqui eu vou colocar handler for e agora eu tenho que passar qual é o registry que eu estou usando, que é o r, legal?

**[05:57]** Eu tenho que passar e ele vai pedir aqui para mim, o fromhttp, que é algumas handler options que a gente não vai usar nenhuma, então vou deixar ele aqui em branco. E agora, finalmente, a gente vai subir o nosso servidor web, fatalo, eu vou dar http, listen and serve, bem parecido para quem trabalha com Node, eu vou colocar 2.80, opa, eu vou colocar aqui 2.81, 81, legal? E aqui 1000, que ele não precisa nada. Com isso, galera, a gente já tem um servidor web rodando, disponibilizando o endpoint para o Prometheus. Vamos abrir essa parada para ver se funciona? Vamos! Então a primeira coisa que eu vou fazer aqui, eu vou dar um go mod tide, somente para garantir que não tem nenhum pacote sobrando, ou se ele baixou todos os pacotes, vai dar tudo certo aqui, tá?

**[06:49]** E agora, o que eu vou fazer, eu vou dar um go run main.go, e prontinho, o nosso servidor web está rodando. Agora, o que eu vou fazer, eu vou aqui, eu vou dar um curl localhost 2.81, 81, barra metrics, legal? E vamos ver o que vai acontecer. Olha só que maneiro, galera! Está aparecendo help, go app online users, a descrição aqui é online users, que é o nome da métrica, o type online users está falando que é gauge, para o Prometheus, e aqui é o nome da métrica em si, que é go app online users, onde o curso é go off site, legal? Olha só que maneiro, e olha só que bacana, aqui está mostrando zero, o que é esse zero, pessoal?

**[07:40]** O valor dessa métrica, atualmente, está como zero, lembrando que o gauge, no final das contas, ele pode variar, tanto para cima, quanto para baixo, ele vai poder ficar mudando esse valor o tempo inteiro, tá? Então o que acontece, vamos deixar esse valor mudando o tempo inteiro, aqui para nos ajudar. Eu vou fazer o seguinte, olha que coisa marota que o Go deixa a gente fazer, eu vou criar uma Go function aqui, ou seja, ela é uma função que vai gerar, vai rodar dentro de uma thread do Golang, e eu vou deixar isso aqui rodando num loop infinito, e eu vou fazer o seguinte, olha só que legal, eu vou falar aqui online users.set, ou seja, eu consigo passar um valor agora para esse cara aqui, e esse set, e esse valor que ele está pedindo que é um float64, eu vou até converter aqui, float64, eu vou falar que é um número randômico, vou colocar range.int n, eu vou passar um valor de 1 a 2000, até 2000 aqui para a gente.

**[08:53]** Legal? E agora o que vai acontecer, a thread vai ficar rodando o tempo inteiro, e cada vez que a gente acessar, esse valor tem que ser diferente. Vamos ver o que vai acontecer, vou rodar aqui, vou dar o nosso curl novamente aqui, e olha só, o valor agora tem 21 pessoas online, agora tem 1.084, né, esse site está tendo aí uns picos de acesso muito loucos. Então a gente tem o tipo de métricas, que é o Gauge, exatamente um endpoint no formato que o Prometheus quer ver, legal? No nosso próximo vídeo, o que nós vamos fazer, a gente vai botar métricas de outros formatos aqui, para a gente conseguir dar uma brincada, legal?

**[09:47]** Então é super importante para a gente trabalhar com isso, vai ser bem bacana. Então vamos lá, até o nosso próximo vídeo.

---

← [Preparando ambiente Golang](../m03-prometheus/f309-m03-a16-preparando-ambiente-golang.md) · [Trabalhando com Counter](../m03-prometheus/f309-m03-a18-trabalhando-com-counter.md) →
