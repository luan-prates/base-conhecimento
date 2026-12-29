---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Executando a sua primeira aplicação em containers"
aula: 1
titulo: "Introdução"
duracao: "09:01"
status: transcrita
conteudo_id: 471
video_id: "e57f6406-965c-414c-8d0d-e4b8fa824a51"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Executando a sua primeira aplicação em containers](dp05-m06-executando-a-sua-primeira-aplicacao-em.md)

← [Quiz 02](../m05-quiz-02/dp05-m05-a01-quiz-02.md) · [Preparando o container pra aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a02-preparando-o-container-pra-aplicacao.md) →

## Conteúdo

Link do repositório do projeto:

[https://github.com/KubeDev/conversao-temperatura](https://github.com/KubeDev/conversao-temperatura)

## Transcrição

**[00:00]** Sou de bola, então você já aprendeu aí como executar os seus containers, né? Os seus primeiros comandos com o Docker. E agora nós vamos subir uma aplicação. Mas eu já vou fazer aqui um disclaimer para a galera que já tem aí um certo conhecimento em Docker. Essa maneira aqui que eu vou te mostrar é o primeiro passo eu quero te mostrar todos os fundamentos que a gente vai pensar ali na hora de subir uma aplicação com containers antes de ir para a solução final então pode ser que você veja que eu fazendo e tal você já conhece fala assim pô Fabrício mas peraí tem um jeito mais fácil tem um jeito mais fácil mas acompanha aqui comigo pra pegar o raciocínio e você evoluir o seu entendimento em relação a containers e ao docker, ok?

**[00:49]** Bom, a gente vai utilizar aqui, como exemplo, a aplicação conversão temperatura. O link dela vai estar aí embaixo, certo? É uma aplicação em Node.js, uma aplicação web que converte Celsius para Fahrenheit e Fahrenheit para Celsius. Quem já acompanha aí meu canal, já faz curso aqui comigo, já conhece essa essa esse projeto aqui que eu utilizo ele bastante, mas para dar os meus passos é assim excelente. Como eu disse é uma aplicação web e ele utiliza aqui a porta 8080 para expor ali a aplicação rodando em Node.js. Então, eu recomendo que você faça um fork dele aqui, tem aqui o fork para você fazer um fork do projeto para a sua conta ou pode baixar aqui direto, mas se você quiser ali junto comigo aqui no andar aqui do curso as alterações adicionar o docker file que a gente vai fazer depois e tal é você não vai conseguir subir então eu recomendo que você faça aqui o fork pra sua conta do github certo bom eu já tenho ele aqui não deixou abrir aqui meu terminal eu já tenho ele é aqui comigo, certo? Deixa eu pegar aqui o diretório, tá aqui, aula, certo? E aqui no caso, conversão, e vou abrir aqui o VS Code para mostrar para você. Como eu disse, é uma aplicação escrita em Node.js, ó, tá aqui, fazendo a conversão. Tem aqui uma página que é uma página feita por um desenvolvedor back-end, não tem ali um forte em design, interface, mas está bem bacana. Bom, o primeiro objetivo aqui é mostrar

**[02:36]** para você como ele roda no ambiente local, sem utilizar containers para depois a gente fazer todo o setup do nosso ambiente em containers utilizando o dock certo esse passo ele precisa com que você tem ali o node.js instalado na sua máquina a Fabrício mas eu não desenvolvo não utilizo o node.js eu desenvolvi em java em .net em PHP em Python não tem problema se você quiser pular essa etapa, não quiser seguir aqui comigo, você pode, sem problema nenhum. Só acompanha aqui o que eu estou fazendo e o raciocínio. Mas se você quiser, vai ser legal para melhorar ainda mais o seu entendimento. Mas se você não quiser, beleza, não tem problema nenhum. Para você instalar o Node.js, você pode vir aqui no Google, seguir aqui tudo referente à instalação, dependendo da plataforma que você está utilizando, tem uma etapa diferente, tem para Windows, Mac e Linux, que está aqui embaixo, tem todo o passo a passo aqui na documentação.

**[03:40]** Eu, no caso aqui, já tenho o Node.js instalado, versão 20.5.1 então eu já posso utilizar aqui de boa. O primeiro passo aqui é primeiro entender como é que funciona uma aplicação em Node.js. Aplicações de uma forma geral. Toda aplicação ela tem ali as suas bibliotecas de dependência são pacotes bibliotecas que são disponibilizados ali pela comunidade ou até pela equipe de arquitetura que desenvolveu ali para facilitar o desenvolvimento de aplicações certo essas bibliotecas, essas dependências, elas são sempre referenciadas ali na configuração do projeto.

**[04:28]** No caso do Node.js, toda configuração de projeto é no package.json. Toda definição do projeto. Name, eu tenho aqui o nome, versão, descrição, arquivo, tem tudo aqui. Inclusive, aqui embaixo eu tenho as dependências, são as bibliotecas, os pacotes que o meu projeto aqui utiliza. Eu tenho, por exemplo, aqui oar essa aplicação baixar esses pacotes que estão especificados aqui na configuração do projeto e para isso eu vou utilizar a ferramenta de gerenciamento de pacotes do Node.js que no caso aqui é o npm esse conceito de dependência biblioteca gerenciador de pacote tem aí na maior parte das linguagens de programação.

**[05:28]** O Python tem o PIP, .NET tem o Nuget, o Java tem o Maven, o PHP, eu não sei qual é o PHP, mas o PHP tem também. Todas as linguagens hoje tem esse gerenciador e tem também as dependências definidas na configuração do projeto. Então, esse conceito é igual para todos, só a ferramenta que vai se diferenciar. Então, por isso é importante, mesmo que você não programe, que você seja profissional de infraestrutura, profissional de DevOps, você entenda essas características da linguagem que você vai trabalhar para poder fazer o deploy no ambiente de containers. Isso é importantíssimo, você precisa entender quais são os requisitos daquela tecnologia que você vai rodar em container.

**[06:20]** Então por isso que é importante você muitas vezes montar num ambiente local Sem containers, entender como é que funciona Para você depois replicar no container Que é justamente o que eu vou fazer aqui junto com você Beleza? Então entra aqui Meu diretório está aqui, o README e o SRC Eu vou entrar aqui no SRC, que é onde eu tenho aqui o projeto todo E primeiro passo, baixar as dependências baixar aqui os pacotes do projeto e aí eu vou utilizar o npm então npm install momento que eu instalei ali o node ele já instalou o gerenciador de pacotes também beleza baixou aqui inclusive falou que tem aqui uma vulnerabilidade, mas ok, depois eu acerto.

**[07:06]** E aqui ele já baixou as dependências. Tudo referente a bibliotecas e dependências da plataforma, da linguagem aqui, tudo que é necessário para executar a aplicação, vai estar aqui no NodeModules. Novamente, isso aqui é uma característica do Node.js. Cada linguagem vai ter ali o seu modo de baixar os pacotes e onde ele salva, certo? Mas, de uma forma geral fica ali junto com o projeto. Beleza, então aqui, né, eu executei a... o npm install, baixou aqui as dependências e agora eu posso sim executar a aplicação aqui então vou utilizar o npm ou melhor vou utilizar aqui o node server.js que é o arquivo do servidor aqui o arquivo principal de inicialização executa e mostra o servidor rodando na porta 8080 então aplicação tá funcionando vamos verificar deixa eu vir aqui e eu vou colocar localhost 8080 beleza aplicação tá funcionando então vamos pegar aqui ó 50 Celsius para Fahrenheit da 122 se eu pegar aqui Fahrenheit 122 para Celsius, está lá 50.

**[08:25]** Beleza. Aplicação simples, funcionando. Aqui ele me mostra qual host que processou essa requisição, qual foi a máquina, a instância que processou. No caso, foi a minha máquina, FSV Desktop. Está aqui, FSV Desktop. Então, está tudo certo. Se eu vir aqui, Ctrl control c ele vai parar se eu atualizar aqui ele vai parar também não vai tá mais funcionando então consegui rodar aqui a aplicação no meu ambiente local vamos agora rodar esse cara no container

---

← [Quiz 02](../m05-quiz-02/dp05-m05-a01-quiz-02.md) · [Preparando o container pra aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a02-preparando-o-container-pra-aplicacao.md) →
