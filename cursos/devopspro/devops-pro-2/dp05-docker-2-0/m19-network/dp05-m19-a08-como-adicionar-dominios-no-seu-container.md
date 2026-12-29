---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 8
titulo: "Como adicionar domínios no seu container"
duracao: "05:47"
status: transcrita
conteudo_id: 544
video_id: "775fdb1c-f2ab-486f-9223-1496c89dd3c4"
temas: []
---

# Como adicionar domínios no seu container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Rede none na prática](../m19-network/dp05-m19-a07-rede-none-na-pratica.md) · [Quiz 09](../m20-quiz-09/dp05-m20-a01-quiz-09.md) →

## Transcrição

**[00:00]** Um outro recurso bem legal aqui, quando a gente trabalha com network no Docker, e a gente precisa customizar um pouco a parte de rede nos containers, é o seguinte. Sempre que eu vou trabalhar com domínio, quando eu vou digitar ali, sei lá, www.minhaloja.com.br O que acontece nesse processo aqui, eu direto da minha máquina local, direto da minha máquina? Eu vou pegar aqui esse endereço digitado no browser ou no terminal, enfim, e eu vou buscar o endereço IP desse domínio aqui num servidor de DNS, que faz essa resolução de nomes, que pega ali um nome, pega um domínio e transforma em um IP para eu poder acessar lá o endereço do servidor.

**[00:57]** Certo? Mas, muitas vezes, eu quero customizar um domínio, colocar um domínio ali para o meu ambiente de desenvolvimento, para o meu ambiente de homologação. E eu pego esse registro aqui, essa resolução de nome, e coloco aqui no arquivo host da minha máquina. No arquivo host da minha máquina. E eu coloco lá o nome, ou melhor, o domínio e o IP e ele nem vai aqui, minha máquina nem vai no DNS para resolver isso, ele faz tudo localmente. No Linux, esse arquivo fica aqui em barra tc, ou melhor, tc barra host.

**[01:42]** ou melhor, é tc barra host aqui eu tenho o meu arquivo host onde ele faz essa resolução aqui inclusive tem localhost 127.0.0.1 fsv desktop 127.1.1 e no windows ele fica ali em windows deixa eu abrir aqui. Deixa eu abrir até aqui no Notepad. Já que eu estou com Windows, por que não? No Windows, ele fica aqui dentro de C2. Windows, System32. Aqui, System32, Drivers, etc.

**[02:36]** Aqui eu tenho o arquivo host, onde ele tem também aqui essa resolução. E eu posso fazer isso também no container. Eu posso adicionar isso no container também. E para a gente testar isso, vamos fazer o seguinte. Eu já tenho aqui na minha máquina o Nginx rodando. O container aqui do Nginx rodando que eu fiz lá na aula de host. Eu tenho aqui docker container ls-a. Aqui eu tenho o Nginx rodando vinculado na minha rede local e eu vou pegar agora aqui o ip da minha máquina local aqui ó 172 19 171 91 né se eu ver aqui colocar o lá, eu consigo acessar o Nginx agora eu vou fazer o seguinte, eu vou criar um domínio aqui, fabricioveronese.com e eu quero adicionar isso no docker, no meu container docker, pra poder acessar ali com o call o meu Nginx aqui, certo?

**[03:39]** então, vamos fazer isso eu vou fazer aqui mesmo processo, vou criar aqui, veja um processo. Vou criar aqui docker container run, menos it, para ter aqui o meu terminal. Não vou adicionar aqui nenhuma network, vou deixar default. E eu vou utilizar aqui a opção add host. Certo? Que aí eu vou adicionar um domínio vinculado ao ip vou adicionar aqui um host no arquivo de resolução do container se eu vir aqui addhost falei Fabrício veronese.com e aí eu vou colocar aqui o meu ip vou colar aqui o meu ip e aí eu faço a mesma coisa bota o ubuntu barra bin barra bash executo aqui e tá lá né e criou aqui o container se eu olhar ali o meu arquivo etc hosts opa vamos ver aqui ó hosts tá lá ó fabrioverones.com apontado para o IP.

**[04:47]** Então, se eu vir aqui, apt update, cadê aqui? apt install curl, vou passar aqui, yes, ele vai fazer aqui a atualização do repositório, vai fazer aqui a atualização do repositório vai fazer aqui a instalação também aqui do meu do meu clube do pacote do clube e se eu vir aqui agora com http 2 pontos barra barra fabrício veronese ponto com a eu consigo acessar o enginex então o edge host ajuda bastante na hora de você adicionar os domínios que você não tem ali sendo resolvido por um dns local ou da internet você pode utilizar esse recurso que vai te ajudar bastante principalmente ambiente de desenvolvimento quando você precisa de trabalhar com domínio localmente está desenvolvendo isso ajuda muito você

---

← [Rede none na prática](../m19-network/dp05-m19-a07-rede-none-na-pratica.md) · [Quiz 09](../m20-quiz-09/dp05-m20-a01-quiz-09.md) →
