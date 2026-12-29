---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker e NodeJS"
aula: 6
titulo: "Comando de Inicialização do ambiente"
duracao: "04:25"
status: transcrita
conteudo_id: 699
video_id: "c58762dc-9aad-48da-9bbe-6b70bade7918"
temas: []
---

# Comando de Inicialização do ambiente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker e NodeJS](dp05-m32-docker-e-nodejs.md)

← [Adicionando extensões do VSCode](../m32-docker-e-nodejs/dp05-m32-a05-adicionando-extensoes-do-vscode.md) · [Habilitando o Debug](../m32-docker-e-nodejs/dp05-m32-a07-habilitando-o-debug.md) →

## Transcrição

**[00:00]** Olha, um outro recurso aqui bem legal que eu consigo otimizar no meu ambiente de desenvolvimento com container é o seguinte. Quando eu criei aqui o meu container, ele já abriu aqui direto, abriu aqui o meu ambiente. Eu posso abrir aqui o terminal e executar aqui o comando npm install para baixar todas as minhas dependências. Ele faz isso aqui para mim né o melhor consigo fazer isso aqui mas se eu quiser toda vez que iniciar o meu ambiente eu já executar ali o npm install eu posso fazer isso novamente modificando aqui o dev container e adicionando aqui mais um campo que é o post create command ou seja esse comando aqui se eu definir aqui na configuração do dev container.json ele vai ser executado toda vez que eu criar o meu container aqui de desenvolvimento então eu posso vir aqui npm install certo e toda vez que eu criar aqui o meu container para montar o meu ambiente ele vai executar esse comando eu vou fazer o seguinte eu vou ignorar aqui por enquanto e eu vou matar de novo aqui o meu container docker container ls tá aqui, deixa eu primeiro sair aqui, né, do meu deixa eu fechar aqui tudo tá, e aí eu vou matar esse cara, docker container ls ah não, tá aqui

**[01:40]** ls não, rm menos f, matei aqui, e eu vou fazer o seguinte eu vou vir aqui, ó rm menos f matei aqui e eu vou fazer o seguinte eu vou vir aqui e vou matar o meu arquivo node modules matei aqui, ls já não está lá vou abrir aqui o meu vs code de novo ok aí agora o que eu vou fazer já me fala aqui já encontra a pasta e pergunta se eu que que eu vou fazer aí já me fala aqui ó tu vê que ele já encontra a pasta ele pergunta se eu quero abrir eu quero ele vai fazer aqui o processo de execução ali para iniciar o container e você vai ver aqui vou botar aqui no log você vai ver que ele já executa o npm install se você olhar aqui, já tem o node modules antes ele não fazia isso vou até voltar aqui e mostrar que antes ele não fazia isso eu vou comentar vou fazer aqui a mesma coisa vou matar o container cadê?

**[02:43]** docker container ls vou matar aqui o container docker container rm-f matei vou fechar aqui o vs code deu erro porque eu matei aqui o container deixa eu ver aqui agora rm-rf node modules, beleza code, abre aqui você vai ver que está lá, não tem o node modules e agora se eu reabrir, já botei aqui para abrir você vai ver que ele não vai ter aqui o node modules, por quê? porque eu tirei lá a execução inicial, eu teria que fazer na mão, então é legal você colocar ali o comando para baixar as dependências assim que abre para ganhar agilidade no momento que você começa a desenvolver você vê que não tem nada se eu colocar aqui eu gosto de colocar esse comando para já tá aí com as dependências tudo certinho salvei aqui deixa eu botar ele para reabrir aqui o rebuild container aí vai reconstruir ali o meu container e aí você vai ver que agora sim ele vai estar lá com o node modules então cara eu gosto de utilizar esse recurso lá ajuda bastante quando eu quero ter um setup inicial, eu gosto de colocar para baixar as dependências do projeto para ganhar aqui uma produtividade.

**[04:14]** Então, recomendo que você coloque aqui. É claro, você não vai colocar NPM Install em todos, vai depender da plataforma que você vai estar utilizando, mas aqui no caso vai ser o NPM Install.

---

← [Adicionando extensões do VSCode](../m32-docker-e-nodejs/dp05-m32-a05-adicionando-extensoes-do-vscode.md) · [Habilitando o Debug](../m32-docker-e-nodejs/dp05-m32-a07-habilitando-o-debug.md) →
