---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Preparação do ambiente de desenvolvimento"
aula: 5
titulo: "Criando projeto Node.js mais TypeScript"
duracao: "08:33"
status: transcrita
conteudo_id: 11474
video_id: "71896291-5d17-4c30-a7bb-8c43f2f2c802"
temas: []
---

# Criando projeto Node.js mais TypeScript

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Preparação do ambiente de desenvolvimento](f344-m03-preparacao-do-ambiente-de.md)

← [Integrando com dev container](../m03-preparacao-do-ambiente-de/f344-m03-a04-integrando-com-dev-container.md) · [Sobre definição e modelagem de entidades do DDD](../m04-categoria-entidade/f344-m04-a01-sobre-definicao-e-modelagem-de-entidades-do-ddd.md) →

## Transcrição

**[00:00]** Salve, devs. Beleza? Continua a nossa saga aqui no CodeFlix, nossa gemida do catálogo. Agora, vamos gerar aqui a estrutura Node e TypeScript que a gente precisa para poder desenvolver o nosso projeto. Então, nós já estamos trabalhando com o DevContainer, totalmente desacoplado na nossa máquina com o Docker. Vai ficar tudo muito simples ali. Então, nessa aula aqui, a gente vai instalar o TypeScript, habilitar também o Jest para testes e já deixar o projeto em ponto de bala para no próximo capítulo a gente já começar a codificar as nossas regras de negócio. Então, bora lá! Vamos fazer aqui o seguinte, eu estou pegando, um detalhe também que eu não falei, eu estou pegando cada aula e adicionando ela num commit específico que vai ficar disponível no repositório que já está aí para vocês.

**[00:48]** Então, tem um gitignore aqui com uma extensão que eu utilizo para poder versionar localmente os meus arquivos. Então, não se importe com esse history que está aqui. E a NodeMod vai chegar daqui a pouco. Esse package.json foi o que a gente fez naquele npm install daqui. Ele acabou gerando esse lock. Então, quero excluir esse cara. Beleza! Então, vamos fazer aqui o npm init menos y para ele poder gerar o package.json. Vou chamar isso aqui de microvideos admin. Deixa ele a versão 1.0. Ele até pegou aqui uma descrição que não está ruim não. A gente não vai ter esse main aqui, mas isso aqui não é para me preocupar no momento. Está ótimo.

**[01:34]** Agora, vamos instalar aqui o TypeScript. A gente vai fazer uma separação de libs de desenvolvimento de produção. Então, vou colocar o "-d", para ele colocar na verdade, "-d", minúsculo. Posso fazer aqui o install. "-d", minúsculo, para ele colocar como dependência de desenvolvimento. Então, a gente está usando aqui a versão 5.22. Depois, o que a gente vai ter que normalizar vai ser com a versão do TypeScript do Nest, mas isso aí é um detalhe que a gente faz mais para frente. Eu vou utilizar a última versão disponível aqui.

**[02:20]** Beleza! Agora, eu posso utilizar aqui o npxtsc init aqui para poder iniciar o nosso projeto TypeScript. Então, vou ter esse config.json. Não precisamos configurar nada aqui. Eu vou utilizar ele dessa forma. À medida que a gente vai avançando no curso, conforme for necessário, a gente vai mudando algumas opções. Então, eu até deixo todas essas configurações aqui. Beleza! Outra coisa que a gente vai precisar também é de instalar o Jest. Eu tenho que instalar não somente ele como a tipagem do Jest também.

**[03:06]** Então, "-d", ou "-save", "-dev". Vai ser o Jest como um test runner, a base de testes que a gente vai utilizar. Eu já deixo aqui um alerta. O Node já tem o seu próprio test runner nativo. Dá para você poder usar em projetos, mas ainda ele não está totalmente estável. Tem alguns bugs acontecendo. Se ele estivesse totalmente estável, a gente até poderia utilizá-lo também. Então, já fique de olho nisso. Porque depois de um tempo, vai valer a pena muito mais você usar o test runner. Vai ficar muito mais leve o projeto e ele já está atendendo e está batendo de frente com esses testes runners. Então, a gente está usando aqui a versão 29 do Jest.

**[03:54]** E para a gente poder rodar esses testes com o Jest, eu estou utilizando TypeScript, a gente teria que compilar para JavaScript. Então, eu vou utilizar um pacote da Vercel, que faz o NetJS, que é o SWC, que é uma lib construída em Rust, que faz esse compiling. Então, ela é 20 vezes mais rápido que o próprio TypeScript, para poder fazer essa compilação. Então, vai agregar muito valor aqui para a gente. Então, a gente vai instalar o SWC barra core e o arroba SWC. Eu vou colocar o CLI também e o SWC Jest. Os dois aqui são básicos para a gente poder trabalhar com ele e o barra Jest para poder fazer a integração com o Jest. Então, deixa ele fazendo a instalação aí.

**[04:54]** Aí, enquanto ele está fazendo a instalação, o que a gente vai fazer de diferente aqui na configuração do Jest. Ah, o Jest a gente não gerou ainda, deixa ele terminar aqui. Então, vamos fazer npx Jest init menos, menos init. Aí, ele quer mudar aqui o teste no package lock sim. Eu quero o arquivo de configuração em TypeScript e a nossa base de teste é Node. Não quero trabalhar com o coverage por enquanto e a versão aqui do coverage vai ser o v8 do Node e quero que ele reset mocks.

**[05:44]** Então, ele vai criar aqui a nossa configuração. Aqui embaixo em transform, eu vou até pegar essa configuração aqui porque tem uma expressão regular. Ele vai transformar qualquer arquivo TS ou JS que a gente tenha, tem até o X aqui, isso aqui eu uso também para react, ele vai usar o JWC. A gente teria aqui que usar o testJest que utiliza o Babel por trás, mas é muito lento. Então, isso aqui vai dar uma experiência bem melhor pra gente poder trabalhar. Beleza. Está com isso aqui pronto. O SWC a gente faz uma configuração na hora de fazer os testes Isso aqui já está de bom tamanho. A gente pode rodar aqui inclusive um npm run teste que vai rodar ali o Jest.

**[06:48]** Ele vai pedir o testNode. O testNode também é importante. testNode, menos, menos, save, menos, dev. Eu já vou criar aqui a minha pastinha source. E lá dentro da configuração do Jest também, aqui no rootdir, cadê o rootdir? A gente vai colocar que a pasta que ele vai começar a procurar os testes vai ser ./.source Então, a gente vai colocar todos os testes aqui dentro. Beleza, vamos rodar aqui o npm test novamente. Ele não encontrou nenhum teste, ok. Depois a gente vai começar a brincar com esse cara.

**[07:36]** Então, basicamente aqui são dependências de desenvolvimento. Então, aqui o SWC inclusive você consegue integrar ele com qualquer tipo de aplicação Node, né? Não precisa ser necessariamente só porque a gente está fazendo do zero. Tipo a agenda do Jest, testNode e o TypeScript versão 5.2. Aí depois vai ter um arquivinho aqui do SWC que a gente vai criar para poder fazer uma configuração do que ele precisa entender ali, que precisa ser habilitado para ele entender do TypeScript para fazer a compilação correta. Porque quando o Jest for executar ele está ali por trás, ele compila e já executa os testes, né? E tem aquele pacote, esse pacote aqui que faz a integração do SWC com o Jest.

**[08:24]** Show de bola, pessoal. Então, feito isso aqui, vamos continuando aqui para a gente poder dar um gado no nosso desenvolvimento. É isso aí e até a próxima.

---

← [Integrando com dev container](../m03-preparacao-do-ambiente-de/f344-m03-a04-integrando-com-dev-container.md) · [Sobre definição e modelagem de entidades do DDD](../m04-categoria-entidade/f344-m04-a01-sobre-definicao-e-modelagem-de-entidades-do-ddd.md) →
