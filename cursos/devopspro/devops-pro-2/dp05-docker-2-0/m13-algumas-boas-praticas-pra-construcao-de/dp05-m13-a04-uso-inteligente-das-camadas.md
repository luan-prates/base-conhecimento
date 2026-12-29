---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Algumas boas práticas pra construção de imagem"
aula: 4
titulo: "Uso inteligente das camadas"
duracao: "06:03"
status: transcrita
conteudo_id: 509
video_id: "e9668351-0e84-4320-9cec-0e65e4909535"
temas: []
---

# Uso inteligente das camadas

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Algumas boas práticas pra construção de imagem](dp05-m13-algumas-boas-praticas-pra-construcao-de.md)

← [Otimizar sempre a sua imagem](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a03-otimizar-sempre-a-sua-imagem.md) · [Dockerignore](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a05-dockerignore.md) →

## Transcrição

**[00:00]** Legal, então a gente conseguiu aqui já evoluir bastante na construção aqui da nossa imagem, utilizando boas práticas, mas falta um detalhe aqui muito importante que vai fazer toda a diferença. Eu já falei aqui com você sobre o uso das camadas de construção e do cache que é utilizado aqui no ambiente Docker, certo? Mas vamos dar uma analisada aqui eu tô utilizando como base a imagem do node tô criando um diretório de trabalho e tô copiando todo o arquivo de todos os arquivos para começar a fazer o processo de instalação dos pacotes e dependências para executar a aplicação certo o que acontece com esse cenário?

**[00:46]** O npm install, que é o comando que baixa as dependências, esse comando é um processo que demora um tempo, né? São todos os pacotes, todas as dependências do projeto aqui da aplicação, certo? E aí, o que rola nessa estrutura que eu estou utilizando? Toda vez que eu faço uma alteração aqui em qualquer arquivo desse projeto, ele vai executar aqui o copy e vai executar o npm install toda vez que tiver essa alteração. Então, por exemplo, se eu vir aqui e só alterar na base de código aqui um comentáriozinho. Comentário qualquer, certo? Dessa forma aqui.

**[01:32]** Se eu executar aqui o processo de build, eu vou colocar aqui o v3 mesmo, mas... Ah, não, aqui... Ih, botei o comando de container. Mas se eu colocar aqui para construir que que vai acontecer ele vai pegar aqui o cop vai executar o npm install aqui no caso foi rápido porque é uma aplicação simples mas imagina uma aplicação mais complexa ele vai fazer todo o processo e vai levar um tempo. Se eu adicionar aqui mais uma linha aqui de código, né? E botar aqui pra atualizar, ele também vai executar aqui o npm install da mesma forma, certo? E isso pode ser otimizado, porque o objetivo aqui, né? Aqui, ó, no run npm install, é fazer o download das dependências.

**[02:26]** E onde é que eu tenho a definição de todas as dependências do projeto? Eu tenho aqui no package.json. Então, concorda comigo que para fazer o processo de npm install, de baixar essas dependências, eu só preciso desse cara aqui, do package.json, eu não preciso do resto aqui do código do projeto, então eu posso fazer o seguinte eu posso fazer uma cópia inteligente, uma instalação inteligente eu posso vir aqui, pegar aqui o copy utilizar aqui o package.json e aqui eu já posso fazer até uma outra otimização. Posso botar aqui um asterisco e pegar tanto o package quanto o package lock.

**[03:12]** E aí eu copio aqui para o diretório. E aí eu faço o npm install, baixo todas as dependências e depois eu baixo aqui o resto do código e aí o que que vai acontecer toda vez que eu alterar o código que é o que eu vou fazer com muito mais frequência não desenvolvedor desenvolvedora vai mudar o código com muito mais frequência do que muda que as dependências do projeto eu vou conseguir ter uma otimização aqui na construção da imagem então agora se eu executar o que que vai acontecer eu vou dar um build ele vai fazer o o npm install copiou aqui o package vai fazer o install fez aqui o copy e aí o que que vai acontecer se eu mudar aqui e botar novamente o comentário deixa eu colocar aqui ó coment qualquer, e eu executar esse cara, aqui ó, build, ele, olha só que interessante, ele vai utilizar o cache no momento da instalação dos pacotes e vai simplesmente copiar os arquivos que eu alterei, que no caso aqui, né, foi meu arquivo fonte. Ele só vai executar o npm install se eu mudar algo aqui em relação ao pacote e aí faz todo sentido mudei aqui as dependências eu tenho que executar o npm install novamente aqui ó vou mudar aqui né um desses caras vou botar aqui dessa forma vou executar aqui aí ó ele vai fazer o copy do package.json e vai fazer o processo do npm install.

**[04:45]** Então, aqui eu estou utilizando o uso de camadas, eu estou otimizando as camadas de construção de uma forma eficiente. E essa estratégia aqui que eu utilizei no projeto com o Node, funciona em diversas outras tecnologias, como por exemplo, .NET. No .NET, você vai pegar o seu arquivo de projeto, o CS-PROJ, onde tem todas as dependências do projeto e vai fazer a mesma coisa. Vai chamar aqui o Nuget para baixar as dependências. No Java, mesma coisa. No PHP, no Python, tudo você consegue fazer dessa forma. no php no python tudo você consegue fazer dessa forma e aí você consegue ter otimização no processo aqui de construção das dependências do seu projeto certo então cara utilize as técnicas de uso e reuso de camada com sabedoria porque essa escrita que essa forma de construção parece que eu tô fazendo aqui algo que está errado porque eu tô copiando um arquivo depois que eu copiando resto mas na verdade eu estou fazendo aqui o uso das camadas eu estou usando a minha inteligência aqui e a tecnologia do docker a meu favor

---

← [Otimizar sempre a sua imagem](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a03-otimizar-sempre-a-sua-imagem.md) · [Dockerignore](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a05-dockerignore.md) →
