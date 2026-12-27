---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Fluxos de Chamada"
aula: 7
titulo: "Trabalhando de forma assíncrona"
duracao: "06:18"
status: transcrita
conteudo_id: 18316
video_id: "a31dd3ba-e499-49d9-86ae-5d3403b8360d"
temas: []
---

# Trabalhando de forma assíncrona

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Fluxos de Chamada](fc11-m04-fluxos-de-chamada.md)

← [Exemplificando com streaming](../m04-fluxos-de-chamada/fc11-m04-a06-exemplificando-com-streaming.md) · [Código-fonte](../m05-cache/fc11-m05-a01-codigo-fonte.md) →

## Transcrição

**[00:01]** Bom pessoal, e agora a gente está aqui no nosso último exemplo. Então o primeiro exemplo que a gente teve é fluxo síncrono, onde a mensagem é bloqueante. Segundo exemplo é streaming, que é o que a gente viu agora há pouco. E agora a parte assíncrona. Então a parte assíncrona, nesse caso, como é que ela vai funcionar de forma geral? Eu vou ter um endpoint que eu chamei de Full Analysis. O que esse endpoint faz? Ele manda o request inicial, tá? Quando ele mandar o request inicial, o que vai acontecer? A gente vai ter aqui um jobs.createJob, aqui para que você, olha aqui, jobs.createJob. Se eu for no meu jobs.py, você vai ver que o createJob, basicamente, ele vai gerar um ID ali para mim, tá? E ele vai retornar isso aqui para mim, um cara aqui com status pending, aqui.

**[00:58]** Beleza? Basicamente é isso. Eu tenho um getJob, que vai retornar basicamente o job, ou não vai retornar nada caso não exista. Eu tenho markProcessing, ou seja, se tiver em processamento. Eu tenho markComplete, para dizer se ele foi completado. E eu tenho um markFailed, caso tenha dado algum erro. Então, esse jobs.py, basicamente, ele fica mudando o status e tem o createJob inicial, que é somente para criar e a gente... ter o ID do nosso job aí de forma geral. Então, quando eu estou aqui no meu Full Analysis, o que vai acontecer é que ele vai dar um createJob e aqui eu vou utilizar um background.addTask aqui no meu Python, certo?

**[01:47]** Onde eu vou dar aqui para ele processar o job aqui para mim, que é exatamente essa função que vai fazer o quê? Vai marcar o cara como processando, vai chamar o meu client da IA, e assim que esse client terminar, ele vai marcar como completo, caso o contrário, ele vai marcar como falhou. Então, na prática, o que vai acontecer? Quando eu executar o meu Full Analysis, ele vai criar o job, e por padrão, nesse caso, o job já inicia ali como pending. Quando... começa a processar, a gente marca ele como processing, e depois, quando ele termina aqui, a gente marca ele como completo. Então, eu tenho esses status onde eu consigo acompanhar. O ponto principal aqui é que, quando eu rodo um Full Analysis, no final das contas, eu só tenho um createJob e ele só vai me retornar um jobID como pending.

**[02:43]** Fora isso, tudo vai acontecer via background. E quando eu falo background aqui, galera, eu dei um exemplo muito simples que vai rodar em background aqui no Python, né? Mas o rodar em background ou de forma síncrona, pode ser colocar isso dentro de um Redis, pode ser colocar no RabbitMQ, pode ser jogar isso para um Kafka, não interessa. O ponto é que esse negócio, ele vai rodar... fora da minha thread principal para não ficar segurando o meu servidor HTTP. E quando tudo fica pronto, aí sim a gente vai poder pegar o resultado. Deixa eu subir aqui o servidor. Então, vou colocar aqui python main.py. Está rodando, certo? E agora eu tenho aquele meu HTTP.

**[03:33]** Cadê meu arquivo? Requests .http. E aqui no final, o que eu fiz? Eu fiz para ele trabalhar com uma variável, tá? Então, o que acontece aqui no meio da história? Eu dou um request onde ele vai criar um job, tá? E o resultado desse job, né? Aqui ele vai gerar uma variável. E aqui eu tenho outro request com um get, que é o get jobs, onde eu vou passar o ID do job criado para eu ver... a resposta dele. Então, se você olhar aqui, eu tenho o getJobs, onde eu passo o ID, onde eu consulto aqui, na realidade, o status do job que eu tenho agora, nesse momento. Então, basicamente, é isso que acaba acontecendo. Então, deixa eu voltar aqui para o meu request .http.

**[04:20]** Vou mandar meu request aqui para esse meu cara. E ele está acontecendo o mesmo esquema que estava acontecendo naquela hora. Deixa eu dar um request. Eu acho que é Ctrl+Tab que eu aperto pra ele aparecer pra mim aquela bendita janelinha aqui pra gente conseguir olhar o resultado. Pera aí. Bom, pessoal, coloquei do jeito que eu não queria muito, mas foi aqui, tá vendo? Então eu vou clicar aqui Send. E aqui ele trouxe a request como pending. Se eu clicar aqui no Send Request agora, você vai ver que eu já tenho esse cara como Completed. E é o mesmo cara, tá vendo? Então eu vou dar um Send. Depois, em seguida, um send request e aqui eu tenho esse cara aqui como completed.

**[05:05]** Então, essa que é, vamos dizer assim, a ideia principal de como que a gente consegue trabalhar com ele. Porque uma vez que eu mando a request, ele vai criar o meu job ID. E ele ficou como um pending. Quando eu dou um send request aqui nesse momento... Ele já está dando como completed, mas ele poderia estar dando como processing, por exemplo. É que como é muito rápido, né? Então, nesse caso, eu não consigo nem ver o intermediário. Mas, de forma geral, é isso que acontece. Então, essa minha chamada inicial, ela não ficou bloqueando absolutamente nada. Ela só gerou e retornou um ID para mim. E a partir desse ID, agora eu faço meio que... as consultas que eu quero, e daí conforme de tempo em tempo, quando está completo, aí eu posso escolher para o usuário final o que eu vou fazer. Se eu vou mandar um e-mail, que eu vou abrir um alerta na janela dele, enquanto fica rodando em background, se eu vou mandar uma push notification, aí a história é outra.

**[05:59]** O grande ponto é que a gente trabalhou com o IA e ela não impediu que o cliente final continuasse utilizando. Basicamente o que a gente já está acostumado a fazer quando a gente tem operações pesadas, mas a diferença agora é que a IA está aí no meio, mas... É basicamente a mesma coisa. Fechou? Então, é isso aí.

---

← [Exemplificando com streaming](../m04-fluxos-de-chamada/fc11-m04-a06-exemplificando-com-streaming.md) · [Código-fonte](../m05-cache/fc11-m05-a01-codigo-fonte.md) →
