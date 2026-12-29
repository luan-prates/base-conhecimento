---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker e NodeJS"
aula: 3
titulo: "Forma automática pelo VSCode"
duracao: "04:05"
status: transcrita
conteudo_id: 696
video_id: "163e3fdf-e20f-4e82-8437-97b566b06a59"
temas: []
---

# Forma automática pelo VSCode

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker e NodeJS](dp05-m32-docker-e-nodejs.md)

← [Um pouco sobre NodeJS](../m32-docker-e-nodejs/dp05-m32-a02-um-pouco-sobre-nodejs.md) · [Ambiente Dev customizado](../m32-docker-e-nodejs/dp05-m32-a04-ambiente-dev-customizado.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos começar aqui a montar o nosso ambiente. Eu tenho aqui um projeto chamado Node.js Boilerplate. É um projeto, cara, super simples. É um projeto em Node.js que simplesmente cria aqui uma API, uma web API, que retorna aqui o nome da aplicação, Node.js Boilerplate versão 1.0, rodando na porta 8080. 0 rodando na porta 8080. Aqui no caso eu utilizo o Express, mas você pode utilizar qualquer outro framework de desenvolvimento web. As bibliotecas que você utiliza aqui no projeto não vão fazer diferença. O que vai fazer diferença é o setup aqui do seu ambiente de desenvolvimento. Quer utilizar outro framework? Não tem problema nenhum, certo? Aqui no caso a gente vai rodar localmente, só para você ver como é que esse cara funciona.

**[00:50]** Ele tem a install, aí aqui, beleza? Eu baixei as dependências e vou executar aqui, node server js. Ele vai estar rodando na 8080, se eu vir aqui, local host 8080, tá lá, ó funcionando de boa o projeto mas a gente tá rodando ele aqui local, eu tô utilizando aqui o setup da minha máquina eu tenho aqui, ó, o node instalado na minha máquina, a versão 20.5.1 do Node.js certo? então agora a gente vai fazer rodando 100% em container primeira coisa que você vai ter que ter é a extensão na do deve container instalado no caso aqui eu já tenho você já deve ter feito aí antes e para começar para ter o ponto de partida, eu vou utilizar aqui o Ctrl Shift P.

**[01:49]** Ou você pode vir aqui também em View Command Palette. Para você executar diversos comandos. E a gente vai utilizar esse primeiro aqui. Eu vou até escrever aqui. Dev Containers Add Dev Containers Configuration Files. E aqui ele vai abrir um passo a passo. Onde eu vou escolher qual vai ser a configuração do projeto. Eu tenho aqui uma configuração inicial utilizando Node.js MongoDB, Node.js Postgre e por aí vai. Você pode utilizar aqui como ponto de partida. Posso botar aqui Node.js Postgre, posso escolher aqui a imagem base, posso escolher aqui pacotes, caso eu queira colocar aqui também, certo? No caso não vou colocar nada, dou um ok e ele vai fazer aqui o processo inicial para mim, certo? E aí ele vai criar aqui para mim, E ele vai criar aqui para mim, é todo o inicial para montar o ambiente de desenvolvimento com os containers. Eu poderia até já utilizar esse cara aqui.

**[02:52]** Ele cria um diretório .devcontainer, onde tem a configuração do ambiente de desenvolvimento. Ele cria aqui um compositor, inclusive ele coloca já o postgri. ele cria aqui um com pouso inclusive aí coloca já o post-gri a gente nem vai utilizar aqui banco de dados nada disso mas você pode adicionar e aí queria também aqui o dockerfile você vê que o dockerfile ele utiliza uma imagem otimizada da Microsoft utiliza o deve container JavaScript Node aqui conversão e aqui eu tenho o resto que é o código tem também aqui a configuração do GitHub certo para o dependa box e aqui no caso você pode utilizar já dessa forma aqui mas eu quero te mostrar como deixar customizado para as suas necessidades que por exemplo a imagem aqui que tá sendo utilizada é essa da Microsoft putz eu não quero utilizar essa imagem da Microsoft eu quero criar uma imagem minha com tudo que eu preciso com todos os elementos necessários então eu vou te mostrar como fazer isso mas a gente vai utilizar esse cara como ponto de partida então vamos começar a fazer no próximo

---

← [Um pouco sobre NodeJS](../m32-docker-e-nodejs/dp05-m32-a02-um-pouco-sobre-nodejs.md) · [Ambiente Dev customizado](../m32-docker-e-nodejs/dp05-m32-a04-ambiente-dev-customizado.md) →
