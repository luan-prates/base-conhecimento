---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 2
titulo: "Rodando a aplicação localmente"
duracao: "10:35"
status: transcrita
conteudo_id: 676
video_id: "6d39df43-a093-4a6b-a83e-5644ad0dae9d"
temas: []
---

# Rodando a aplicação localmente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a01-introducao.md) · [Variáveis de ambiente no Manifesto](../m06-gerenciamento-de-configuracao/dp06-m06-a03-variaveis-de-ambiente-no-manifesto.md) →

## Conteúdo

Link do repositório:
 https://github.com/KubeDev/app-variaveis-ambiente

## Transcrição

**[00:00]** Show de bola! Então vamos falar aqui de configuração de aplicação. Normalmente, quando a gente coloca uma aplicação para ser executada no ambiente, eu preciso de alguns parâmetros para fazer essa aplicação funcionar. É uma connection string, uma string de conexão com banco de dados, o endereço de um serviço que eu vou acessar externamente, o token muitas vezes para autenticar com esse serviço externo, com esse outro micro serviço e uma boa prática é você utilizar variáveis de ambiente para fazer essa configuração. São variáveis que você vai definir na sua aplicação e que você vai especificar isso no momento de configurar, no momento de setup da aplicação.

**[00:48]** Eu espero que você não faça isso direto no código. Coloque lá os parâmetros no código. Por quê? Primeiro que você pode estar colocando ali dados sensíveis de acesso a um banco de dados, a um serviço externo no código, onde qualquer pessoa pode ver. Fora o trabalho de você ter que sempre recompilar, reconstruir aquela aplicação para colocar para rodar no ambiente. Então, normalmente a gente cria variáveis de ambiente e essas variáveis de ambiente também normalmente são definidas em arquivos texto quando a gente vai configurar o nosso ambiente mas a gente vai ver aqui é outras abordagens que a gente pode fazer e como fazer isso no kubernetes como exemplo eu tenho aqui uma aplicação que eu desenvolvi especialmente para esse capítulo aqui para te ajudar a entender melhor sobre isso. O nome da aplicação é App Variáveis de Ambiente.

**[01:45]** A minha imaginação não é muito boa para colocar nome de aplicações. O link dele aqui no GitHub vai estar aqui embaixo, na plataforma. E você pode fazer aqui um clone ou então fazer um fork, caso você queira mexer direto na aplicação, mas você não vai precisar. A gente só vai mexer realmente no arquivo de configuração. Já tem a imagem de container pronta que você vai utilizar aqui. Esse processo de construção a gente não vai falar aqui, certo? Essa aplicação já está aqui na minha máquina local. Já fiz um clone. Eu vou abrir aqui o VS Code. Essa aplicação é escrita em NodeJS e aí eu tô utilizando aqui a forma do NodeJS de lidar com variáveis de ambiente com essa parte de parametrização mas toda linguagem de programação né toda plataforma de desenvolvimento ela tem ali é um tópico na tem um recurso para isso para você criar essas variáveis e configurar esses parâmetros aí você vai verificar ali no .net tem uma forma no Java tem uma forma no Python no Go no PHP e por aí vai certo aqui essa aplicação é uma aplicação muito simples é uma aplicação web certo que pega aqui três parâmetros de configuração que eu exibo aqui na tela.

**[03:10]** O nome da aplicação, a versão da aplicação e o autor da aplicação. E aí, eu capturo isso aqui com o app name, app version e o app autor. Que vai ser aqui, no caso, o autor, certo? o app autor que vai ser aqui no caso o autor certo a primeira forma que eu tenho de definir esses parâmetros aqui de configuração fora aqui no código que você não vai fazer é utilizar aqui o nosso arquivo.env é um arquivo onde eu coloco aqui o nome das variáveis e defino aqui o valor. Então, se eu quiser rodar aqui localmente na minha máquina, eu posso pegar aqui e colocar, por exemplo, aplicação aula, versão, vou botar aqui 1.5, só para ficar um pouco diferente, e o autor eu vou botar Fabrício, certo?

**[04:03]** Salvo aqui o arquivo e vou executar no ambiente da forma que eu executaria aqui normalmente, certo? Venho aqui, coloco aqui um CRE e executo aqui, ó. Ah não, deixa eu entrar aqui no diretório, né? CRC, beleza, tá aqui na minha aplicação. Se eu der um ls-a, está aqui o meu arquivo .env. E aí eu executo aqui como eu executo uma aplicação em Node. Baixo aqui as dependências. npm install. Para baixar aqui as dependências. E depois eu executo aqui o Node server.js. A aplicação vai estar rodando aqui na 3000. Eu vou abrir aqui o browser. server.js, a aplicação vai estar rodando aqui na 3000, certo? Eu vou abrir aqui o browser, certo?

**[04:58]** E coloco aqui, localhost, boto aqui a porta 3000, e aí, beleza, está aqui a minha aplicação rodando. Aplicação aula 1.5, Fabrício, da mesma forma que eu especifiquei, certo? Só que o que acontece? Quando eu faço dessa forma aqui, utilizando o arquivo .env, eu, beleza, consigo parametrizar da forma que eu quiser, mas quando a gente trabalha em containers, quando a gente trabalha com ambiente de containers, o que acaba acontecendo aqui? Eu tenho que me preocupar com um arquivo aqui de configuração e ou eu vou ter que toda vez reconstruir essa imagem para cada ambiente na pegar e alterar o arquivo e reconstruir a imagem para utilizar em um ambiente específico ou eu tenho que me preocupar em especificar um volume, se você já conhece docker, já veio do curso de docker, eu tenho que pegar um arquivo e fazer um bind mount, tenho que enfim vou ter que me preocupar com esse arquivo mapeado no meu container, isso acaba sendo um esforço maior para mim, uma complexidade, uma falha de segurança, porque eu estou trabalhando com arquivo e esses dados sensíveis vão estar aqui também.

**[06:12]** Então, trabalhar com arquivo de configuração para os ambientes não é uma boa prática. Inclusive, isso é falado no 12 Factor Apps. Para quem não conhece, o 12 Factor Apps são as 12 principais práticas para se construir aplicações baseadas em microserviços. E um dos fatores lá é justamente você fazer a configuração do seu ambiente da maneira correta, sem utilizar arquivos aqui para isso, certo? Eu vou colocar o link também do Trial Factor Apps. Vale a pena você dar uma estudada nos 12 fatores. Ajuda bastante. Você abre muita cabeça na hora de você pensar em desenvolver o seu software e gerenciar o seu software.

**[06:58]** E no Trial Factor Apps, ele define lá que a melhor prática para você trabalhar com variáveis de ambiente, para você trabalhar aqui com a configuração da sua aplicação, é utilizar o recurso de variáveis de ambiente do sistema operacional. Aqui no Linux, eu vou limpar aqui e vou definir a minha variável de ambiente aqui no meu terminal, para poder utilizar aqui e executar a aplicação. No Linux, para você visualizar as variáveis de ambiente, você pode colocar aqui o env, certo? Você vai ver todas as variáveis definidas aqui no seu terminal, certo? E para você especificar uma variável de ambiente, é só você utilizar aqui o export.

**[07:46]** E aí, eu vou definir aqui todas essas variáveis aqui que eu preciso. Vou botar aqui o app name, certo? Vou botar aqui aplicação aula. E aí, eu vou botar aula, sei lá, env. Vou botar aqui para ficar diferente, executo, beleza. Vou pegar aqui o version, o app version, vou fazer aqui a mesma coisa, vou usar aqui o export, mesma coisa. Defini aqui como 2.0, beleza. como 2.0 beleza botar aqui também o export o app auto e aí eu vou mudar aqui pra veronês pra ficar diferentão certo e aí eu verifico com o env vamos ver se tá aqui a app name aplicação app version 2.0 então tá aqui tá tudo aqui o que eu preciso então é agora se eu executar de novo aplicação ela não vai pegar aqui do arquivo. Enviar pegada variável de ambiente e aí eu não preciso me preocupar com arquivo bem ou mal essa variável ataque no ambiente então é mais difícil de pegar né então a gente consegue trabalhar de uma forma melhor se eu ver aqui node server.js beleza lá porta 3000 se eu executar aqui de novo a aplicação aqui 2.0 e aqui veronese Aqui eu acabei fazendo besteirinha.

**[09:27]** Eu vou fazer aqui corretamente. Deixa eu pegar aqui. Aplicação aula env. Eu tenho que botar aqui aspas. Faz certo que dá certo. Fala sério. Vamos executar aqui de novo. Agora ele vai pegar. Beleza. Pegou. Aplicação aula env 2.0 e o Verones. vamos executar aqui de novo aí agora ele vai pegar lá beleza pegou a aplicação aulaenv 2.0 e o veronês legal então a gente tá agora trabalhando da maneira correta né no nosso ambiente aqui mas pô tô rodando aqui no meu ambiente não tô rodando no ambiente local eu quero agora entender como fazer isso no ambiente kubernetes com o docker sozinho você já provavelmente sabe porque você assistiu a aula de docker onde eu passo o "-e", na hora de executar o docker container run mas no kubernetes não é da mesma forma porque a gente está falando do ambiente muito mais complexo eu preciso definir isso no meu manifesto, na hora de solicitar a execução da minha aplicação no ambiente Kubernetes.

**[10:31]** E tem algumas formas de fazer isso. E eu vou te mostrar isso agora.

---

← [Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a01-introducao.md) · [Variáveis de ambiente no Manifesto](../m06-gerenciamento-de-configuracao/dp06-m06-a03-variaveis-de-ambiente-no-manifesto.md) →
