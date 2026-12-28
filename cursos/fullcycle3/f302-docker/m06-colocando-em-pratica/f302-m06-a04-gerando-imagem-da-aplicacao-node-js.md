---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Colocando em prática"
aula: 4
titulo: "Gerando imagem da aplicação Node.js"
duracao: "07:47"
status: transcrita
conteudo_id: 6726
video_id: "cc0b5d28-dd01-4956-b54c-8aa267e01d30"
temas: []
---

# Gerando imagem da aplicação Node.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Colocando em prática](f302-m06-colocando-em-pratica.md)

← [Criando aplicação Node.js sem o Node](../m06-colocando-em-pratica/f302-m06-a03-criando-aplicacao-node-js-sem-o-node.md) · [Otimização utilizando Multistage Building](../m07-otimizando-imagens/f302-m07-a01-otimizacao-utilizando-multistage-building.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, no nosso vídeo anterior a gente botou essa nossa aplicação aí pra rodar e funcionou que nem uma maravilha, eu tô feliz e contente, mas agora tá na hora de eu distribuir, poder passar pro meu amigo, pra minha amiga, pra todo mundo ver que eu sou mega animal em Docker. Como que eu consigo fazer isso? Na realidade é mais fácil do que você imagina nesse caso. Basta a gente criar um Dockerfile pra resolver esse tipo de problema. Então nesse caso aqui, o que que eu vou fazer, eu vou criar um Dockerfile, e daí dentro do Dockerfile eu vou colocar aqui, eu vou colocar aqui from node 2.15, depois a gente vai falar sobre otimização de imagens e tudo isso, fique tranquilo, tá?

**[00:48]** E agora o que que eu vou fazer, primeiramente eu vou setar aquele meu workgear, que eu coloquei barra user, barra source, barra app, legal? Esse foi o meu primeiro ponto aqui pra mim. Qual é o meu segundo ponto? Qual outro ponto aqui que eu posso trabalhar aqui nesse meu caso? Bom, uma coisa é o seguinte, se eu quiser gerar o pacote final da minha aplicação fechada, eu preciso copiar os arquivos que estão aqui nessa minha pasta, pra dentro do meu container, senão não vai funcionar, porque não existe mais compartilhamento de arquivos quando a gente vai distribuir a nossa imagem, né? Quando eu vou gerar minha imagem eu tenho que colocar tudo dentro dela, legal?

**[01:36]** E até agora o que a gente fez foi compartilhar volume, agora a minha ideia é, eu quero pegar esses arquivos aqui e jogar dentro da imagem que eu tô gerando, legal? Então pra isso o que que eu vou fazer? Eu vou dar um copy ponto ponto, ou seja, eu vou copiar tudo que tem na pasta que eu estou atual dando meu build, jogando dentro da pasta app pra mim, legal? E depois disso, o que que eu posso fazer? Eu posso trabalhar com o comando mesmo, com o command, porque o command ele vai me ajudar, eu posso alterar esse command na hora que eu quiser, e aqui eu vou colocar aqui por exemplo node index.js, legal? E daí baseado nisso, em tese, essa parada vai funcionar, tá?

**[02:24]** Vamos ver, ah, tem uma outra coisa que a gente pode pôr aqui também, tá? A gente pode dar um expose na porta, por exemplo, assim quando a gente estiver rodando com mais containers, outros containers podem ter acesso a esse container através dessa porta, tá? Então isso também é possível a gente fazer. Como que a gente vai testar essa parada agora? Eu vou sair do meu container aqui, não tenho mais nenhum container rodando, e eu vou dar o build aqui nesse camarada, tá? Então eu vou colocar o seguinte, eu vou dar um docker build-t Wesley Williams barra hello express, tá?

**[03:10]** E ponto, vamos ver o que que vai acontecer, ele vai começar a gerar o build aqui pra mim, e pronto. Mas olha só que maneiro, ele copiou tudo que estava dentro do meu arquivo, tá? Ele copiou tudo que estava pra dentro do meu template. Agora, o que que eu quero fazer, eu quero fazer um teste pra ver se essa parada vai rodar. Então eu vou fazer o seguinte, eu vou dar um docker run, tá? Só vou liberar a porta aqui pra eu poder acessar, e vou colocar o nome do meu container. Vou dar um enter, já apareceu aqui pra mim rodando na porta 3000, se eu chegar agora aqui, dar um atualizar, funcionou todo bonitão aqui no meu computador.

**[03:56]** Então agora, o que sinceramente que eu posso fazer é, eu posso pegar e dar um docker push, ok? Wesley Williams barra hello express. Ele vai subir essa minha imagem, e prontinho, tá? Se no momento que você estiver vendo esse vídeo, você pode dar um docker run nela, fazer exatamente o que eu acabei de fazer, pra botar a paradinha aí pra rodar. Agora tem uma coisa importante, pode ser que essa imagem não esteja online na hora que você tá vendo esse vídeo, porque o docker run pode ter tirado, ou ter apagado por algum motivo, ou algum acidente. Legal, o importante é que você tenha entendido essa lógica.

**[04:41]** Então perceba nesse momento, galera, é muito importante, sempre quando você vai gerar um build da sua aplicação, você vai copiar tudo que tá na sua aplicação pra dentro da imagem, legal? Agora você deve estar se perguntando, Wesley, quando eu não copio? Vamos imaginar o seguinte, o que é muito comum acontecer, muito comum mesmo, é você trabalhar com dois docker files, tá? Então eu vou duplicar, e eu vou fazer o seguinte, eu vou criar um docker file .prod, por exemplo, e eu sei que esse docker file .prod, por exemplo, ele tem o copy, que é pra ele copiar tudo que tá na imagem, e guardar lá pra empacotar.

**[05:29]** E o docker file normal, eu tiro o copy, e aqui eu instalo o que eu quiser, eu dou run, eu peguei, faço o que eu quiser aqui dentro, e etc. Aí o que acontece, quando eu for desenvolver, eu desenvolvo baseado nesse docker file. Quando eu for publicar, eu dou um build com o docker file .prod. Wesley, como que eu dou um build com o docker file .prod? Muito simples, meu querido amigo, você simplesmente vai fazer o seguinte, você vai dar um docker file .prod, menos T, Wesley Williams, a barra Hello Express, que eu acho, que a gente tinha chamado, e depois disso, você vai ter que colocar um ponto, aí menos F, docker file .prod, e eu tenho que tá dentro da pasta Node aqui, que eu criei um novo terminal, então tem que tá aqui, Node barra, vou dar um enter, e prontinho, rolou, beleza?

**[06:44]** Então isso aqui é um ponto importante pra você levar em consideração também, beleza? Então esse aqui galera, é um exemplo assim, muito tranquilo, muito simples pra você trabalhar com Node.js, e garantir, simplesmente, que você pode trabalhar com a sua aplicação tranquilamente, de uma forma simples, gerando uma versão pra trabalhar local, e uma versão pra trabalhar de forma remota, remota não, uma versão de publicação. E agora, talvez, deva estar passando na sua cabeça, como assim, como que eu trabalho com uma imagem normal aqui? Se essa imagem não existe, como que eu trabalho no dia a dia com ela?

**[07:30]** A gente vai falar mais sobre isso, inclusive, quando a gente for falar também sobre Docker Compose. A gente logo logo chega lá.

---

← [Criando aplicação Node.js sem o Node](../m06-colocando-em-pratica/f302-m06-a03-criando-aplicacao-node-js-sem-o-node.md) · [Otimização utilizando Multistage Building](../m07-otimizando-imagens/f302-m07-a01-otimizacao-utilizando-multistage-building.md) →
