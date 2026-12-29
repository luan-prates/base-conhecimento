---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker e NodeJS"
aula: 7
titulo: "Habilitando o Debug"
duracao: "02:48"
status: transcrita
conteudo_id: 700
video_id: "f7a2ff8f-451d-4099-9b7d-26147bd7730b"
temas: []
---

# Habilitando o Debug

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker e NodeJS](dp05-m32-docker-e-nodejs.md)

← [Comando de Inicialização do ambiente](../m32-docker-e-nodejs/dp05-m32-a06-comando-de-inicializacao-do-ambiente.md) · [Preparando pra Produção](../m32-docker-e-nodejs/dp05-m32-a08-preparando-pra-producao.md) →

## Transcrição

**[00:00]** Bom, legal, a gente conseguiu aqui montar o ambiente de desenvolvimento em container, a gente consegue rodar tudo 100% em container, sem precisar ter Node.js aqui no caso instalado, mas, cara, um ponto muito importante, quando a gente quer desenvolver aplicações, é a parte de debug, botar meus breakpoints aqui, executar aqui com F10 para ir pulando f5 e tal para ver ali passo a passo o que que tá acontecendo no meu código e se eu pegar aqui agora e colocar um breakpoint no vs code e executar não vai acontecer nada porque eu não tenho aqui o debug configurado para configurar o debug né eu preciso adicionar um arquivo de configuração do debug aqui do meu ambiente para isso eu venho aqui com o ctrl shift p e eu tenho aqui ó a opção de opa debug certo é de configuration para adicionar a configuração de debug ele já identifica que o meu projeto em NodeJS eu seleciono e aí cria aqui automaticamente para mim pô Fabrício mas essa configuração é para rodar localmente eu tenho opção lá de execução remota eu não tenho colocar execução remota porque putz eu tô trabalhando remota no container aí é que tá a parada você tá assim trabalhando remotamente no container mas pro vs code você está trabalhando local porque porque o server está no container mas o cliente está aqui na tua máquina então você vai utilizar a configuração é no caso local no caso aqui, o nome, você pode mudar aqui, colocar, sei lá, debug dev container, certo?

**[01:47]** Mas a configuração é exatamente essa que o VS Code me dá. Agora, ele criou aqui a pasta .vscode, o launch.json. Se eu vir aqui, ó, F5, ele já abre ali o debug para mim, ó, servidor rodando na porta 8080. ele já abre o debug para mim, servidor rodando na porta 8080, é claro que você tem que ter já as dependências do projeto, o npm install tem que ser executado antes, por isso que eu gosto de colocar o npm install logo na inicialização do meu projeto, porque aí eu garanto que se eu quiser abrir o meu projeto, dar um F5, já vai estar tudo certo. E se eu vir aqui agora, eu já tenho o breakpoint que eu coloquei aqui no get. Se eu der um refresh aqui, olha o que vai acontecer.

**[02:37]** Aqui, ele já habilita o debug para mim. Então, eu consigo debugar, consigo visualizar os objetos, tudo isso rodando direto no container. Então, você pode habilitar o debug no seu ambiente com o container também.

---

← [Comando de Inicialização do ambiente](../m32-docker-e-nodejs/dp05-m32-a06-comando-de-inicializacao-do-ambiente.md) · [Preparando pra Produção](../m32-docker-e-nodejs/dp05-m32-a08-preparando-pra-producao.md) →
