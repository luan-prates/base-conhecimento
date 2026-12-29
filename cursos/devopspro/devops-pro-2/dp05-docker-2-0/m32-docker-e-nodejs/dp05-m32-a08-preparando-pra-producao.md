---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker e NodeJS"
aula: 8
titulo: "Preparando pra Produção"
duracao: "06:46"
status: transcrita
conteudo_id: 701
video_id: "4b14ea8d-084f-4337-95dd-e3b4b00b88e2"
temas: []
---

# Preparando pra Produção

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker e NodeJS](dp05-m32-docker-e-nodejs.md)

← [Habilitando o Debug](../m32-docker-e-nodejs/dp05-m32-a07-habilitando-o-debug.md) · [Otimizando a configuração do ambiente](../m32-docker-e-nodejs/dp05-m32-a09-otimizando-a-configuracao-do-ambiente.md) →

## Transcrição

**[00:00]** Bom, legal. Então a gente tem aqui agora o ambiente de desenvolvimento, utilizando o Containers Docker. Mas, cara, esse ambiente aqui é de desenvolvimento. Eu tenho aqui um Dockerfile e um Docker Compose pronto para ser executado no ambiente de desenvolvimento. Mas, cara, e produção? Como é que eu vou fazer aqui para montar esse ambiente de produção? mas cara, e produção? Como é que eu vou fazer aqui para montar esse ambiente de produção? Eu posso fazer as duas configurações, produção e desenvolvimento, e especificar qual que eu vou utilizar e em qual momento eu vou utilizar para rodar a minha aplicação. Lembrando que é importante eu deixar sempre o ambiente de desenvolvimento e de produção o mais parecido possível.

**[00:47]** Então, com o setup de containers muito parecido, com o Dockerfile o mais parecido possível também. Então, a gente agora vai montar aqui um ambiente pronto para produção, junto com esse ambiente de desenvolvimento, e aí a gente vai executar aqui os dois, poder executar aqui os dois individualmente quando eu quiser rodar desenvolvimento roda quando quiser rodar a produção eu rodo também então o primeiro passo é criar aqui o meu dockerfile vai criar aqui o dockerfile para o ambiente de prod no caso aqui eu vou utilizar a mesma imagem que eu coloquei aqui no ambiente de desenvolvimento esse cara aqui vai ser a mesma coisa porque o objetivo é fazer seu mais semelhante possível então aqui eu boto meu front com essa imagem eu já posso especificar aqui o usuário node já utilizei aqui também então vou, eu sei que vai funcionar, porque no ambiente de desenvolvimento eu usei ele também, então eu sei que vai funcionar, e aqui eu vou especificar o mesmo diretório de trabalho, que vai ser o barra app, poderia ser diferente? Poderia, não tem problema nenhum, mas eu gosto de trabalhar com diretório barra app, então é assim que eu trabalho, você pode mudar, não tem problema nenhum mas eu gosto de trabalhar com diretório barra app então é assim que eu trabalho você pode mudar não tem problema nenhum então vou botar aqui o barra app vou fazer aqui agora o processo de construção vai ser mais parecido com o que a gente fez ali antes copiando os arquivos, executando o npm install porque agora eu vou ter que realmente rodar esse cara no meu ambiente de prod então eu vou colocar aqui o a cópia do package mas aí é importante eu já colocar aqui o owner o

**[02:34]** proprietário desse desses dois arquivos o meu usuário Node também do grupo Node, certo? Vou especificar aqui o package asterisco.json, como a gente já fez em outros cenários, para poder baixar aqui as dependências do projeto. Vou copiar aqui o meu diretório atual. Executo aqui com o run o comando npm install, certo? Para baixar todas as dependências do meu projeto certo e aqui depois que eu faço essa instalação eu vou vir aqui e vou colocar né junto com o também o ch-own o Node como usuário, o Node aqui como grupo.

**[03:28]** E aqui, no caso, eu vou copiar todo o resto. Lembrando que aqui eu faço primeiro essa cópia para baixar os pacotes e utilizar a camada de construção do Docker. Para conseguir aproveitar o cache, ter um reaproveitamento melhor. E depois eu coloco aqui o expose port 8080 e o comando cmd node colocando aqui o server.js a gente já fez algumas vezes aqui no curso a criação da imagem nessa estrutura. Aqui a gente só está reforçando aqui, porque o objetivo é montar o ambiente de desenvolvimento e de produção. Legal, então aqui eu criei o Dockerfile e agora eu vou fazer aqui a criação do Compose.

**[04:17]** Um Compose aqui que eu poderia rodar para simular um ambiente de produção. No caso aqui eu vou colocar no diretório raiz, vou botar aqui o compose.yml, certo? E aqui a gente vai criar a estrutura de produção. Vou botar aqui os meus services, que no caso vai ser um service só, que vai ser o barret. Inclusive eu poderia pegar isso aqui, tá? vai ser um serviço só que vai ser o barra inclusive eu poderia pegar isso aqui tá poderia pegar esse carinha aqui ó exatamente e copiar para cá eu vou até fazer isso tá vou pegar aqui vou copiar porque ele vai ser muito parecido a diferença que vai ser aqui em relação ao contexto do doc file mas aí quando eu for executar aqui eu vou estar nesse diretório não vou estar dentro do deve container, então faz sentido.

**[05:06]** E aqui no caso, eu só vou tirar aqui o volume. Não vou utilizar mapeamento, porque eu já coloquei todos os arquivos lá dentro da minha imagem. Certo? Então, beleza. Agora, o que acontece? Quando eu for rodar aqui o meu ambiente desenvolvimento eu venho aqui bota para reconstruir aqui no caso já tava aberto mas eu reconstruo aqui ele vai sempre pegar o com pose que tá lá na no ponto deve container certo aqui e utilizando esse dockerfile que é o que está especificado aqui no meu docker-compose mas se eu quiser rodar o ambiente de produção eu posso também eu venho aqui, eu abro no WSL e agora eu posso vir aqui no meu terminal e executar aqui docker opa aqui ó docker compose up menos de roda aqui o build não porque eu quero construir a imagem roda aqui e aí ele vai rodar o processo de construção só que o ambiente de produção porque se eu vir aqui ó lá eu tô utilizando o compose. Eaml. E aí, se eu vir aqui, docker container ls, está lá, eu tenho o ambiente de produção.

**[06:31]** Se eu vir aqui, atualizar, está lá, rodando aqui o meu ambiente de prod. Então, dessa forma, eu tenho desenvolvimento e produção já pronto para rodar aqui no mesmo projeto. É só eu vir aqui e selecionar.

---

← [Habilitando o Debug](../m32-docker-e-nodejs/dp05-m32-a07-habilitando-o-debug.md) · [Otimizando a configuração do ambiente](../m32-docker-e-nodejs/dp05-m32-a09-otimizando-a-configuracao-do-ambiente.md) →
