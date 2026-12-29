---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeira aplicação"
aula: 2
titulo: "Imagem Docker"
duracao: "04:19"
status: transcrita
conteudo_id: 657
video_id: "b6d9bce2-b211-4575-b08a-2b039dfbec2e"
temas: []
---

# Imagem Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeira aplicação](dp06-m04-primeira-aplicacao.md)

← [Introdução](../m04-primeira-aplicacao/dp06-m04-a01-introducao.md) · [Kubernetes](../m04-primeira-aplicacao/dp06-m04-a03-kubernetes.md) →

## Transcrição

**[00:00]** Beleza, terminou de criar aqui o meu cluster Kubernetes, então se eu vir aqui, kubectl get nodes, está tudo certo, mas a gente não vai mexer agora no Kubernetes, porque o primeiro passo vai ser criar aqui a imagem da minha aplicação, e para isso eu preciso criar o meu Dockerfile. No caso aqui eu não vou entrar em detalhes em relação ao Dockerfile, porque faz parte do conteúdo de Docker, mas eu quero colocar aqui o fluxo completo. Eu quero fazer realmente do absoluto zero a criação dessa aplicação. Então, aqui a gente só vai revisar. Eu vou criar aqui o meu Dockerfile. Se você, inclusive, já assistiu as aulas de docker provavelmente você tem já essa aplicação aqui é rodando é mais para gente revisar e eu vou criar aqui no caso a imagem posso colocar aqui na o que indianex vou criar aqui a minha imagem base que no caso vai ser a node eu vou utilizar aqui a versão 18.16.0 mas você pode utilizar aqui a imagem que for compatível com a aplicação que você já tem usado não tem problema nenhum aqui eu vou definir essa aqui. E a gente vai fazer aqui todo o processo. Primeira coisa, eu vou definir aqui o meu workdir, que vai ser o barra app.

**[01:29]** Eu vou fazer aqui a cópia do meu arquivo package.json. Vou colocar aqui para o meu diretório corrente, os arquivos. Vou copiar o package e o package lock, beleza? Depois eu vou executar aqui o comando npm install, certo? Para baixar aqui as dependências do meu projeto e agora eu vou copiar o resto aqui do meu projeto, certo? Os arquivos aqui que estão faltando. Eu não vou levar aqui em consideração criação do Docker Ignore, nada disso, tá? Aqui é realmente o básico para criar essa imagem, mas é importante você ter todas as práticas de criação de imagem, colocar o Docker Ignore e tudo para colocar aqui a aplicação. Eu vou fazer o seguinte vamos criar aqui o docker ignore não custa nada nós vamos botar aqui ignore né E aí a gente coloca aqui Node underscore modules para garantir que ele não vai copiar esse diretório caso tenha então beleza já criei até aqui o meu docker ignore e agora eu vou definir aqui o expose a porta que eu vou expor que no caso vai ser a 8080 e aqui eu vou ter o cmd que vai ser o comando de inicialização no caso vai ser node, server.js esqueci de botar aqui entre aspas beleza, agora sim, criei, então aqui eu já tenho o meu dockerfile, como eu falei, é só uma revisão, acredito que você já tem até esse projeto, e agora a gente vai fazer o seguinte, a gente vai fazer a construção do projeto e colocar lá no nosso docker hub então eu vou entrar aqui no

**[03:27]** diretório src e eu vou utilizar aqui o comando docker build no caso aqui eu vou passar o menos e colocar aqui o nome cubedev.io como namespace eu vou botar o nome aqui de uma organização que eu tenho, vou botar conversão temperatura, certo? Vou botar aqui a tag v1 e vou, antes de passar aqui o contexto, eu vou passar aqui um parâmetro push para ele não só construir, mas também fazer o push da imagem. Então eu coloco aqui agora o contexto, para ele utilizar esse diretório para construir a minha imagem e ele vai fazer aqui todo o processo de construção e também o push, o envio dessa imagem lá para o meu docker hub. Então aqui vai demorar um pouquinho, deixa ele terminar e a gente volta.

---

← [Introdução](../m04-primeira-aplicacao/dp06-m04-a01-introducao.md) · [Kubernetes](../m04-primeira-aplicacao/dp06-m04-a03-kubernetes.md) →
