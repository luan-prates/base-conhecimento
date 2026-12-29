---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 8
titulo: "Docker Network - Host Driver e Add Host"
duracao: "11:41"
status: transcrita
conteudo_id: 558
video_id: "9a678ff6-06ba-46c4-9ff3-18b0096ecc59"
temas: []
---

# Docker Network - Host Driver e Add Host

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Docker Network - Bridge](../m22-docker-compose/dp05-m22-a07-docker-network-bridge.md) · [Ordenando a execução dos containers](../m22-docker-compose/dp05-m22-a09-ordenando-a-execucao-dos-containers.md) →

## Transcrição

**[00:00]** Show de bola, a gente está conseguindo aqui evoluir muito no uso de Docker, Docker Compose, subindo aqui a nossa stack, nosso projeto, Cobnews, utilizando os services, declarando aqui os containers dentro dos services do Docker Compose, criando aqui, utilizando variável de ambiente, bind de porta, criando volume, network, e tudo isso com uma linha só de comando, utilizando o arquivo do Compose de forma documentada, porque você tem aqui toda a estrutura do projeto muito clara, porque você está utilizando aqui arquivo YAML, você tem aqui todas as especificações de como é para executar aqui o projeto, de forma versionada, subindo num GitHub.

**[00:47]** Cara, está irado aqui a evolução no uso de Docker. Mas eu tenho certeza do seguinte. Você deve ter visto aqui que eu criei uma rede utilizando o Driver Bridge, onde eu crio ali um adaptador de rede virtual, um ponto de rede virtual que funciona como um switch, onde eu consigo conectar diversos containers. A gente já falou sobre isso no capítulo de Docker Network. Mas eu posso trabalhar também com containers utilizando o driver host, onde eu conecto o meu container direto na rede da minha máquina local, tirando o isolamento de rede do container, ficando com os outros isolamentos de processo, de usuário e por aí vai.

**[01:35]** Mas como é que a gente faz isso no Compose? Via linha de comando, você já sabe. Como é que a gente faz para criar isso aqui? Eu vou fazer o seguinte, a gente vai dar uma parada aqui na evolução desse composto tem muito mais recursos que eu quero te mostrar aqui utilizando o projeto mas eu vou criar um outro com pouso para te mostrar exatamente como fazer isso e não só o uso de network do tipo rosto mas também adicionar resolução de domínios adicionar resolução de domínios, adicionar ali um domínio e um IP direto no meu arquivo host para não precisar utilizar servidor DNS, que igual a gente fez também no capítulo de redes. A gente vai fazer isso agora. Então, para isso, para não mexer aqui nesse Compose, eu vou fazer o seguinte. Primeiro, eu vou deletar aqui essa minha stack stack eu vou destruir essa minha stack aqui então docker compose down certo vou matar esse carinha aqui eu vou deixar ele morrer aqui deixa ele eliminar tá aqui parando o kubnews enfim ele já vai terminar já Já foi. Ele já terminou. Agora a gente vai fazer o seguinte.

**[02:45]** Eu vou criar um outro arquivo chamado, sei lá, host-compose.yml. Certo? E a gente vai criar aqui um outro compose com dois containers para executar ali com o driver host conectado na minha máquina a nível de rede. Então, mesma coisa aqui. Services. E aí eu vou colocar aqui o Nginx, eu vou criar aqui um container para o Nginx, para a gente acessar via CURL, e esse cara eu vou utilizar a imagem Nginx, certo? Aqui eu não vou me preocupar com o latency, não vou botar tag, eu vou deixar dessa forma aqui mesmo, porque é só um exemplo. Então, se eu vir aqui agora, né, e executar aqui docker compose up, ele opa, faz certo que dá certo, aqui ó, já fiz errado.

**[03:40]** Se eu executar aqui o docker compose up, você já viu que ele vai executar, na verdade, o compose.yml com o kubenews. E eu não quero isso. Eu quero executar o host-compose. Então, para fazer isso, para executar o host-compose, eu preciso, depois do docker-compose, antes do up, eu preciso passar aqui o "-f", para especificar qual arquivo que eu vou utilizar aqui. No caso, host-compose. E aí sim, boto o up, "-d", e aí ele vai funcionar corretamente. Faz certo que dá certo, não tem erro. Ele vai baixar aqui a imagem, beleza, está em execução. Se eu der um clear aqui e executar docker container ls tá lá o nginx rodando funcionando de boa inclusive ele tá usando aqui o mesmo padrão de nomenclatura do container aula traço nginx traço 1 coloc 1 na pasta que eu estou, aqui o nome do service e aqui o 1 para servir como um contador.

**[04:47]** Beleza, agora vamos fazer o seguinte, eu vou entrar aqui em docker container inspect, colocando aqui o container id, vou executar e se você reparar, esse cara está aqui na rede padrão, uma rede default que é utilizada aqui no meu projeto, que acontece quando eu não declaro uma rede específica. Mas eu não quero isso, eu quero conectar esse cara na rede da minha máquina, utilizando o driver host, a rede host do Docker. Então, para isso, eu vou vir aqui, network mode, certo? E coloco aqui como host.

**[05:36]** E aí, eu executando esse carinha novamente, o que vai acontecer? Ele vai recriar, beleza? Se eu vir aqui, Docker container ls. Criou um novo aqui agora. E agora, se eu vir aqui, docker container inspect. Passando aqui. Vou passar aqui o nome, né? Aula-enginext-1. Está lá. Agora sim, ele está conectado a rede host trabalhando aqui é direto com a rede da minha máquina então agora se eu vir aqui o meu tem que pegar o ip né ele aqui utilizar o if config para pegar o ip vai do e th0za, se eu vir aqui agora, colocar o IP, está lá o Nginx funcionando.

**[06:28]** Então, eu consigo vincular dessa forma o container aqui na minha rede host, utilizando o Compose. Agora, vamos adicionar aqui mais um container, que eu vou utilizar aqui com o nome de curl. Vou utilizar aqui a imagem do nginx só pra ele ter um processo aqui em execução de forma contínua, que aí eu vou utilizar o docker container exec pra entrar em modo interativo nesse container. E eu vou executar esse cara aqui agora. Vem aqui, vou dar um clear e vou executar aqui com o up-d. Beleza, e criou aqui o container docker container ls aqui ó e criou o aula nginx 1 então se eu vir aqui agora docker exec-it passando aqui o container e colocando barra bin, barra bash ele vai, ó, entrar em modo interativo aqui no meu container certo? se eu vir aqui dar um ls, tá lá ó, beleza, ah não aqui eu entrei no enginex tanto que ele usou aqui, ó o fsv desktop, eu não quero isso, fiz errado, faz certo dar certo, né? docker container ls está aqui ó aula curl 1 docker container exec Aí aqui o nome do container, col, que é o correto, não é o nginx.

**[08:09]** E aqui eu venho, ó, barra bin, barra bash. Executa agora sim. Tá vendo? Olha a diferença. Você nota que quando eu executei aqui, entrando em modo interativo com o all nginx, ele estava ali com o mesmo nome da minha máquina. Por quê? Porque ele está compartilhando a mesma rede, o mesmo host. E aqui está diferente. Eu estou aqui utilizando o Nginx, que não está utilizando essa rede. Então, aqui o nome da máquina já vem diferente. Foi um erro que foi sem querer, mas já ajuda a mostrar pra você alguns conceitos legais. Então eu venho aqui, dou um CRE, e agora eu posso executar aqui um curl http:// coloco aqui, no caso não vai ser aula curl, eu tenho que colocar na verdade o IP da minha máquina. Eu vou abrir aqui um terminal e colocar aqui ifconfig.

**[09:07]** Pegar aqui o IP 172.19.171.91. Coloco aqui. Executo. Beleza. Consigo acessar. Mas eu não quero fazer dessa forma. Eu quero colocar um domínio. Vamos botar aqui que eu quero aula docker.fabricio.com Vamos trabalhar com esse host. Eu quero adicionar esse cara no arquivo host do meu container para ele ter essa resolução de nome por IP sem precisar de um arquivo, ou melhor sem precisar de um servidor DNS. Então, vamos fazer isso. Vamos voltar lá no compose e para fazer isso, pra adicionar um host no meu container, eu tenho aqui o extra host.

**[09:54]** E aí eu posso passar aqui quantos hosts eu quiser. No caso aqui, eu só vou botar um. Vou botar aula underscore docker.fabricio.com, certo? Dois pontos e aí eu coloco aqui o IP. No caso é 172.19.171.91, certo? E aí eu venho aqui, executo o up novamente. Ele vai criar novamente o meu container. E eu posso vir aqui e executar agora o mesmo comando exec-it aula cão porque porque o nome vai ser o mesmo já que eu tô utilizando aqui o composer está seguindo esse padrão inclusive me mostra que o nome seu executar beleza vamos Vamos dar uma olhada aqui no arquivo host, certo?

**[10:47]** Vamos botar aqui e ver o que acontece. Aqui, 172.191.171.91. Então, aqui, se eu pegar esse domínio e executar o curl http://, colocando aqui o domínio, ele vai acessar aquele meu serviço do Nginx que está rodando no container vinculado à minha rede host do Docker que está linkando o container na mesma rede da minha máquina, por isso que ele está rodando com o mesmo IP. Então, essa forma aqui, você vai utilizar a rede host no container e para adicionar um domínio direto no arquivo host do container, você vai utilizar aqui o extra host, certo? Então agora, vamos voltar aqui para o nosso projeto Kubenews e evoluir aqui, não só no projeto, mas também nos recursos do Docker Compose.

---

← [Docker Network - Bridge](../m22-docker-compose/dp05-m22-a07-docker-network-bridge.md) · [Ordenando a execução dos containers](../m22-docker-compose/dp05-m22-a09-ordenando-a-execucao-dos-containers.md) →
