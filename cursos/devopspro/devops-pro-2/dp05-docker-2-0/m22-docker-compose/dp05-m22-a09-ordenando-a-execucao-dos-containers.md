---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 9
titulo: "Ordenando a execução dos containers"
duracao: "06:49"
status: transcrita
conteudo_id: 559
video_id: "ada9dad5-d136-4b3c-b615-eade4e691534"
temas: []
---

# Ordenando a execução dos containers

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Docker Network - Host Driver e Add Host](../m22-docker-compose/dp05-m22-a08-docker-network-host-driver-e-add-host.md) · [Compose com build de imagem](../m22-docker-compose/dp05-m22-a10-compose-com-build-de-imagem.md) →

## Transcrição

**[00:00]** Show de bola! Então agora voltando aqui no projeto Kubinil, eu vou até fazer o seguinte, eu vou matar aqui com o docker-compose-f host-compose-down, para matar aqui os containers do host-compose. Vou remover aqui também ele, certo? E vamos fazer agora o seguinte, eu quero falar com você sobre um ponto muito importante, que é a ordem de execução dos containers aqui com o Compose. O que acontece? Se eu executar aqui docker compose up-d, ele vai criar aqui, ó, numa ordem aleatória os meus containers. Ele criou aqui o aula com o Kubernetes News primeiro, o Kubernetes News primeiro na minha aplicação web e depois o Postgre. Só que muitas vezes eu tenho dependência entre os containers. Fabrício, como assim? Você concorda comigo que o Kubnews ele precisa do postgri para ser inicializado?

**[01:07]** Eu preciso ter o banco de dados criado, eu preciso ter o banco de dados para conectar a minha aplicação, para minha aplicação conectar o banco e armazenar, consultar as informações. Então faz sentido eu colocar o postgri para ser criado primeiro para ser criado antes do kubnews então eu preciso especificar as dependências entre containers aqui no docker compose que aí dessa forma eu consigo ter um controle maior na ordem de execução dos containers. Se eu deixar desse jeito, eu estou trabalhando de uma forma declarativa, o docker é que vai cuidar ali da criação dos elementos aqui do meu compose. Se eu colocar essa dependência, eu deixo claro para o docker qual a ordem que eu quero que seja criada alguns elementos eu não controlo todos certo mas o mais importante é que eu consigo gerenciar essas dependências entre containers então para fazer isso eu venho no container que depende do outro, que tem a dependência, no caso aqui o kubnews que depende do postgree e eu vou utilizar aqui a instrução depends on, certo? Então dessa forma eu vou especificar que esse container kubnews ele depende do container aqui do serviço postgree e aí ele vai fazer aqui a

**[02:50]** execução na ordem necessária para que para eu ter o postgree criado no momento em que eu crio o cubenews e aí a ordem de execução aqui vai mudar. Se eu vir aqui, docker compose down, certo? Ele vai matar aqui, os meus dois containers. Cadê? Vai lá. Vou terminar de matar aqui. Beleza, terminou. E agora, se eu executar o up novamente, mudou a ordem. O aula post-gri foi criado primeiro, antes do kubenews. Então, eu posso ter várias dependências. Aqui, se você olhar, eu tenho o depend-zone como uma lista. Então, eu posso colocar que um container depende de vários outros containers. E também posso colocar dependências aqui entre outros containers, caso eu tenha.

**[03:45]** Por exemplo, deixa eu colocar aqui, por exemplo, um Nginx da vida. Vou botar aqui para rodar. E eu posso falar que esse Nginx depende do kubenews. Ele vai depender aqui do kubnews para ser criado e aí se eu executar aqui no caso eu já tenho aqui todos eles criados só não tinha o nginx mas ele remove aqui deixa eu remover deixa ele terminar aqui tá parando ali para gente poder continuar beleza e agora se eu subir a ele vai criar o posto de limpa depois criar o cubinil e depois criar o endnex eu posso colocar também aqui que sei lá o posto de mim aqui não faz muito sentido isso mas eu posso colocar que o postgree ele depende do nginx sei lá por qualquer motivo deixa eu colocar aqui eu tenho que tirar aqui e aqui eu vou colocar dessa forma opa vou matar aqui vou dar um down beleza ele vai remover.

**[05:07]** E terminar. Ok. E aí eu rodo, ele vai criar primeiro o Nginx. O que eu não posso fazer é, por exemplo, criar uma dependência circular. Como assim, Fabrício? Como estava antes. circular né como assim Fabrício como tava antes eu não posso colocar aqui ó que o o nginx ele depende do kubnews e o kubnews depende do postgree e o postgree depende do nginx cara eu tô fazendo aqui né um círculo né uma dependência circular então não faça isso né senão vai dar problema você tem que tomar cuidado com isso também se eu executar aqui agora vai dar erro eu fiz uma dependência circular não rola não posso fazer isso senão ele não consegue resolver por afinal de contas quemas quem o primeiro não posso então aqui no caso eu tenho que tirar esse cara aqui do posto livre e aí eu consigo rodar novamente vai lá e cria tudo corretamente certo então esse recurso aqui ajuda muito na hora de você refinar a criação dos seus contêineres fazendo com que aquele serviço que a sua aplicação depende para ser executada, ela já esteja criada na hora que foi iniciada a criação do container da sua aplicação.

**[06:33]** Isso aqui ajuda muito. Então, refina o seu processo de criação de containers com Docker Compose utilizando o DependZone. Isso ajuda bastante a garantir que não tenha erro na hora da inicialização do seu serviço.

---

← [Docker Network - Host Driver e Add Host](../m22-docker-compose/dp05-m22-a08-docker-network-host-driver-e-add-host.md) · [Compose com build de imagem](../m22-docker-compose/dp05-m22-a10-compose-com-build-de-imagem.md) →
