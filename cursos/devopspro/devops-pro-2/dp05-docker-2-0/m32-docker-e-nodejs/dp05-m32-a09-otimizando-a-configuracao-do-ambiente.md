---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker e NodeJS"
aula: 9
titulo: "Otimizando a configuração do ambiente"
duracao: "09:51"
status: transcrita
conteudo_id: 702
video_id: "84eb27a3-7613-4262-9c2e-1fc634524208"
temas: []
---

# Otimizando a configuração do ambiente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker e NodeJS](dp05-m32-docker-e-nodejs.md)

← [Preparando pra Produção](../m32-docker-e-nodejs/dp05-m32-a08-preparando-pra-producao.md) · [Boilerplate disponível](../m32-docker-e-nodejs/dp05-m32-a10-boilerplate-disponivel.md) →

## Transcrição

**[00:00]** Pô, muito legal, né? A gente tem aqui agora os dois ambientes prontos para rodar, né? Desenvolvimento e produção aqui com composes diferentes. Mas, cara, olha só, concorda comigo que esses dois ambientes aqui são muito parecidos? O Dockerfile, né? Claro que não, são diferentes e tal. Mas os dois composes aí são muito parecidos. Eu tenho aqui a construção do Dockerfile, que vai ser diferente em cada um. Eu tenho aqui o uso da porta, que eu vou ter em comum com os dois. E aqui o volume, que só vai estar no ambiente de desenvolvimento. Então, o de produção acaba tendo menos parâmetros, porque eu não vou ter mapeamento de volume, e aqui no caso vai ser diferente, mas basicamente eu tenho aqui composes muito iguais.

**[00:52]** E você sabe, você assistiu aqui nas aulas de doc, que eu tenho como combinar dois composes para formar uma execução de um compose. dois compouses para formar uma execução de um compose. Então, por que não eu não pego esses dois compouses e coloco tudo que é necessário em produção aqui, no de produção, tudo que é necessário a mais no desenvolvimento, eu coloco aqui nesse compose. E quando eu for executar o meu ambiente de desenvolvimento, eu faço a combinação desses dois composes. Eu posso fazer isso? Claro que eu posso. Então, o que eu vou fazer aqui? Eu vou mudar aqui um pouquinho o nosso compose de desenvolvimento. De produção, eu vou deixar aqui igualzinho.

**[01:39]** Mas eu vou mudar aqui o nosso compose de desenvolvimento para fazer a combinação desses dois composes. Então, aqui a porta eu vou matar aqui o nosso Compose de desenvolvimento para fazer a combinação desses dois Composes. Então aqui a porta eu vou matar, certo? Vou matar aqui essa porta. O volume eu vou manter. E agora eu vou fazer aqui o seguinte. Eu vou colocar aqui o contexto agora. Ele vai manter dessa forma. Só que o Dockerfile eu vou mudar aqui um pouquinho. Eu vou primeiro fazer o seguinte. Eu vou colocar aqui dockerfile eu vou mudar aqui um pouquinho eu vou primeiro fazer o seguinte eu vou colocar aqui dockerfile.dev para ficar bem claro que esse dockerfile é de desenvolvimento e esse aqui é de produção a Fabrício mas putz está em diretório diferente tá dentro do dev container beleza tá dentro de diretórios diferentes mas cara eu quero deixar bem evidente que eu estou utilizando esse aqui para desenvolvimento poderia deixar ele é sem o ponto deve poderia mas eu quero deixar bem claro que é de desenvolvimento e agora aqui o dockerfile eu vou mudar ele aqui porque eu vou mapear ele do dev container barra dockerfile.

**[02:49]** Pô Fabrício, mas por que você está colocando aí agora? O que vai acontecer? Como eu vou estar executando o meu compose agora, combinando os dois, o diretório de execução vai ser esse aqui. Então, só para você ter uma ideia, você já viu isso aqui no curso, mas só para você ter uma ideia, se eu pegar aqui agora, docker-compose e colocar aqui o "-f", deixa eu só pegar aqui, o docker-compose, com o meu ponto dev-container, ou melhor, com o meu ponto dev container, ou melhor, com o meu ponto compose, opa, cadê? Compose aqui, né? Menos f, ponto dev container, aqui no caso docker compose, e eu vou utilizar aqui o config.

**[03:44]** Vamos ver o que vai acontecer ele vai mostrar aqui da forma correta, apontando para o meu docker-file no caso aqui eu até coloquei errado, tem que botar aqui o .dev agora, se eu quiser montar o ambiente de desenvolvimento eu vou fazer dessa forma. E aí vai mapear para o local correto. Se eu quiser rodar o meu ambiente de produção, eu só venho aqui, só boto aqui os dois, ou melhor, um arquivo só. E ele vai rodar dessa forma Então aqui, ele combina os dois Os dois Composes para desenvolvimento E aqui para produção eu só uso o Compose mesmo Que está no diretório raiz E assim que eu mudo o Compose Aqui de desenvolvimento Eu tenho que mudar aqui também no DevContainer.json Porque eu tenho que especificar que agora Eu vou utilizar mais de um arquivo aqui no meu compose file.

**[04:49]** Pô Fabrício, dá para especificar isso? Dá, é só vir aqui, colocar que eu vou utilizar mais de um arquivo, certo? E aí eu coloco dessa forma aqui, ó. Coloco assim, certo? dessa forma aqui ó, coloco assim, certo? Coloco aqui o meu Compose, que é o barra Compose.yaml, certo? Dessa forma, e aí eu agora tenho especificado que o meu ambiente de desenvolvimento é a combinação desses dois Composes. Aí, putz, fica show de bola. Não tem aqui repetição de código, de configuração, e eu consigo selecionar aqui da mesma forma. Se eu vir aqui, botar aqui, reopen em container, ele vai fazer a construção aqui para mim da mesma forma. Olha lá tô container tá lá rodando beleza tá lá ó ok eu tenho aqui meu ambiente elaando provavelmente no ambiente de desenvolvimento está rodando aqui ainda ó doc container rm-f no caso o meu ambiente de produção na que eu abri aqui no vídeo anterior beleza, matei aqui deixa eu ver aqui, vou botar um reload dei recarregar aqui ele vai fazer a construção

**[06:30]** vamos ver olha lá, beleza opa deixa eu ver o que aconteceu aqui deve ter dado ruim ali no meu arquivo deixa eu ver aqui. Uai, o que aconteceu? Ah, olha só um detalhe muito importante. Olha aqui. Eu coloquei aqui, ó. Pra ele, aqui no meu... No meu compose. Eu fiz besteira. Olha só. Eu coloquei aqui, ó. Pra ele subir, né? Um nível aqui no meu volume. Como ele está fazendo agora aqui a combinação, eu tenho que colocar para ele, na verdade, mapear o diretório atual, porque eu estou executando daqui, no meu diretório raiz.

**[07:18]** Ou seja, eu não estou mais executando aqui do dev containers, eu estou executando desse meu diretório aqui. Então, aqui, eu salvo e aí sim, agora eu vou reconstruir, rebuild containers, está vendo como é que um detalhezinho faz diferença? um ponto aqui que eu fiz aqui, que eu mantive deu ruim, agora sim, por quê? porque agora, como eu estou executando aqui desse diretório a já o raiz eu não preciso subir um nível aqui de diretório a beleza agora funcionou de boa beleza é esse então agora eu virei aqui no de server.js rodando, testa aqui, olha lá, funcionou, certo?

**[08:08]** E aí, beleza, eu venho aqui, dou um exit, eu consigo rodar, consigo também aqui debugar, também tá rodando sobre aqui de novo e local roxo 8080 com debug habilitado certo e se eu quiser de produção eu posso vir aqui docker container ls inclusive eu posso manipular aqui também esse compose eu posso vir aqui também docker compose passando aqui os dois arquivos compose.yaml passando aqui o "-f .dev container arquivos com pouso ponto e amou passando aqui menos f também ponto deve contêiner passando aqui o docker com pose aqui o up o melhor botar aqui um down aí matar lá ele remove pra mim então consigo manipular daqui também. Então, se eu quiser agora docker-compose-up-d utilizando aqui o build, ele vai construir aqui para mim um ambiente de produção. Então, fica muito mais fácil, muito mais otimizado aqui a configuração e a execução dos meus dois ambientes, de produção e também o de homologação, ou melhor, de desenvolvimento e o de produção.

---

← [Preparando pra Produção](../m32-docker-e-nodejs/dp05-m32-a08-preparando-pra-producao.md) · [Boilerplate disponível](../m32-docker-e-nodejs/dp05-m32-a10-boilerplate-disponivel.md) →
