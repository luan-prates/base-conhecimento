---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Executando a sua primeira aplicação em containers"
aula: 2
titulo: "Preparando o container pra aplicação"
duracao: "07:04"
status: transcrita
conteudo_id: 472
video_id: "b4e2fd4a-c6b8-498d-9b06-9d774dfa9e28"
temas: []
---

# Preparando o container pra aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Executando a sua primeira aplicação em containers](dp05-m06-executando-a-sua-primeira-aplicacao-em.md)

← [Introdução](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a01-introducao.md) · [Executando a aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a03-executando-a-aplicacao.md) →

## Conteúdo

Link do repositório do projeto:
[https://github.com/KubeDev/conversao-temperatura](http://​https://github.com/KubeDev/conversao-temperatura)

Instruções de instalação do NodeJS:
[https://github.com/nodesource/distributions#installation-instructions](https://github.com/nodesource/distributions#installation-instructions)

## Transcrição

**[00:00]** Bom, legal. Então, a gente conseguiu rodar a aplicação em um ambiente sem container. Para rodar a aplicação em container, eu tenho que replicar o que eu fiz aqui no meu ambiente, só que dentro do container, para ser executado de forma isolada, em diversos ambientes diferentes que executam container, para pegar todo aquele benefício do uso de containers. Então, vamos voltar um pouquinho e entender aqui quais os requisitos que eu tive que ter aqui para rodar essa aplicação. Primeira coisa, qual foi o sistema operacional? Utilizei aqui o Linux. Então, beleza, container executa em Linux, ok, show de bola. Primeiro requisito eu já tenho. O segundo é que eu tive que instalar o Node.js dentro aqui do meu ambiente para rodar a aplicação e aí depois eu tenho a aplicação e executo ali dentro do meu ambiente, aqui no caso a minha máquina local rodando com o WSL.

**[00:58]** Mas como é que eu faço para ter isso num container com o que você aprendeu aqui até agora, com o que você sabe até agora. O que a gente pode fazer aqui é criar um container utilizando a distribuição Ubuntu, igual a gente fez antes executando lá o docker container run-it, entrando em modo iterativo e tal, para ter aí o nosso container executando o Ubuntu. E dentro dele a gente pode instalar o Node.js. Vai funcionar! Então vamos fazer isso? Vamos montar esse ambiente? Então vamos lá, deixa eu vir aqui e eu vou executar o docker container run menos it, certo?

**[01:46]** E um ponto aqui muito importante é que a minha aplicação, ela rodou na porta 8080. Eu rodei aqui, tá até aqui no código, com a porta 8080. Então, eu vou ter que utilizar a porta 8080 também no meu container. E eu quero ter a comunicação com a aplicação. Então, eu vou ter que botar também aqui, além do container run IP, para entrar em modo iterativo, ter controle do terminal para instalar o node, eu preciso também botar o "-p", que é o port bind. E aí, eu vou utilizar a porta 8080, a porta 8080 do container. 8080 da minha máquina local e 8080 do container, certo? E aí eu vou utilizar aqui o Ubuntu, ok?

**[02:35]** E vou trabalhar aqui com o Bash, certo? Executo. Ele vai agora executar aqui o container com o terminal ativo aqui no caso está baixando a imagem porque a gravação aqui está sendo em outro dia e tal não tá aqui na minha máquina mas ele está baixando se você já tiver aí com a imagem o processo vai ser mais rápido mas ok beleza habilitou aqui o terminal para mim root aqui o id do meu container ok eu tenho agora aqui o meu o meu Ubuntu rodando aqui com container certo bom beleza então com isso eu já tenho o meu ambiente com sistema operacional que eu quero, certo?

**[03:30]** E agora eu tenho que instalar o Node para poder rodar a aplicação, né? Não tem aqui o Node, se eu vir aqui agora, ó, Node, não tem o Node instalado. Então, vou fazer agora a instalação do Node. Para fazer a instalação do Node, eu tenho aqui o guia, o manual, né? Eu vou colocar aí junto com esse vídeo, e aqui embaixo tem todo o passo a passo para fazer a instalação, aqui a instrução para instalar aqui no caso, utilizando uma distribuição Linux baseada no Debian, que é o caso aqui do Ubuntu. No caso aqui, eu vou executar cada um desses comandos tirando aqui o sudo na porque porque como eu já tô aqui como root eu não preciso do sudo e tem mais o sudo ele não tá instalado aqui na porra mas Fabrício normalmente tem né na distribuição e tal. Então, o container, para ele ser executado de uma forma mais otimizada, com o mínimo necessário para executar a minha aplicação, eu só vou ter realmente o mínimo necessário. Eu não preciso do sudo aqui, até porque eu já estou como root. Então, o sudo, ele não vem, eu não tenho ele lá no barra bin, que é o meu diretório onde eu tenho lá os principais programas e comandos do Linux.

**[04:49]** Então, não vai ter aqui, eu tenho que tirar o sudo. Então, vamos lá, eu vou pegar aqui, vou executar apt-get update, vou pegar aqui o próximo comando Já copiei aqui Ele vai fazer toda a instalação do meu pacote Dos meus pacotes Aqui no caso ele está atualizando a lista de repositórios, na verdade Agora que eu vou fazer a instalação dos pacotes de dependência Estava fazendo ali o update Agora ele vai instalar as dependências O CURL, o GNU PG fazendo o update agora ele vai instalar e as dependências o clube o clube no guinu pg aqui o cac que já tem falou então ok estarei as dependências agora eu vou criar um diretório para a das minhas chaves certo a a copiei o sul do ó lá, ele falou, o comando não existe, agora aqui, beleza vou copiar aqui o comando, também aqui no caso, eu vou tirar o sudo certo? beleza, baixei aqui a chave agora, eu vou especificar qual é a versão que eu quero utilizar do Node, no caso eu vou utilizar a 20, beleza?

**[06:08]** E agora eu pego aqui, vou adicionar o repositório, tem um sudo aqui também que eu vou ter que tirar. Opa! Beleza! Executo. executo e agora eu vou fazer aqui o apt-get update para atualizar aqui a lista de pacotes do repositório, já que eu adicionei aqui esse repositório e agora eu faço aqui ó a instalação do Node.js ele já tem aqui ó o yes especificado eu vou lá do enter ele vai fazer toda a instalação aqui pra mim show de bola terminou vou dar um clear aqui e agora eu tenho o node instalado aqui no meu ambiente vamos embora pra executar a aplicação realmente

---

← [Introdução](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a01-introducao.md) · [Executando a aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a03-executando-a-aplicacao.md) →
