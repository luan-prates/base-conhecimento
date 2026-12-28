---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Preparação do ambiente de desenvolvimento"
aula: 3
titulo: "Configuração do Docker"
duracao: "06:27"
status: transcrita
conteudo_id: 11472
video_id: "195dd456-7ff9-43ff-a5c2-fb110be9b891"
temas: []
---

# Configuração do Docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Preparação do ambiente de desenvolvimento](f344-m03-preparacao-do-ambiente-de.md)

← [Sobre IDE](../m03-preparacao-do-ambiente-de/f344-m03-a02-sobre-ide.md) · [Integrando com dev container](../m03-preparacao-do-ambiente-de/f344-m03-a04-integrando-com-dev-container.md) →

## Transcrição

**[00:00]** Salve, nerds! Beleza? Continuando a nossa saga aqui no CodeFlix, vamos para a primeira aula prática aqui do nosso módulo. Primeiro, nós temos que configurar o Docker para poder montar o nosso projeto Node com o TypeScript. Lembrando que eu já disse que nós não vamos começar com Nest. A gente vai se preocupar em desenhar ali o núcleo, as regras de negócio, que é mais importante para o nosso software. Depois, o Nest vai ser agregado. Então, vamos começar. Aqui eu já estou com essa pasta aberta aqui no meu WSL. Vou criar um Dockerfile. Nós vamos especificar aqui uma imagem do Node, que vai ser... Vou usar uma imagem 20.5.1, que é a última versão do Node que está aqui no momento.

**[00:50]** A versão 20 já está bem legal para a gente poder usar. Inclusive, tem novas features aí que a gente vai conversando durante o curso também. E eu quero colocar aqui o usuário Node como usuário padrão do container exatamente para não trabalhar com root, porque isso é bom em termos de segurança e também para a gente evitar problemas de permissão. Temos que determinar o diretório de trabalho lá dentro do nosso container. Então, já que eu tenho o usuário Node, vou usar a pastinha do usuário home barra Node e a nossa aplicação vai ficar dentro de app. E o intuito aqui não é com que a gente tenha um comando para sempre startar a nossa aplicação. Em desenvolvimento, é importante que a gente tenha a flexibilidade de rodar esse comando ou qualquer outro comando conforme a gente quiser.

**[01:43]** Eu quero rodar testes, eu quero rodar a aplicação web, enfim. Então, a gente vai usar o command, porque se eu quiser depois fazer um comando ali no terminal com o Docker, ele substitui, o entry point ele só agrega, então, não é muito legal. A gente vai usar o tail menos f barra dev barra nu, que aí ele vai ficar lendo aqui de forma indefinida o dispositivo nulo do Linux, mantendo o container de pé. E eu quero criar também um Docker Compose, que vai ser a versão 3 que nós vamos utilizar. Inclusive, tem até... Posso colocar 3 ou alguma coisa ali, mas... A versão 3 aqui já é mais que o suficiente. Então, de services, nós vamos ter o app, nós vamos fazer o build aqui do próprio Dockerfile.

**[02:33]** Eu coloco o ponto. Já vou habilitar aqui a porta 3000. Apesar da gente não utilizar agora, eu já deixo aqui, então, a 3000 do container vai ser a 3000 que vai estar habilitada na minha máquina. Inclusive, deixa eu fazer uma coisa aqui para que vocês vejam o meu mouse. E tudo o que eu vou fazendo na minha máquina, eu quero copiar, sincronizar ali com barra rom, barra node, barra app. A gente habilita o volume. Só isso que eu preciso no momento. Então, a nossa imagem aqui faz com que a gente já pare. Mas eu quero fazer uma outra coisa aqui, que é um ponto docker.

**[03:20]** Vamos pensar que esse propósito nosso aqui é desenvolvimento. Quando alguém iniciar esse nosso projeto, pode ser que a gente vá executar ali o npm install e outros comandos. É bom que a gente coloque um startsh para rodar o que é necessário ali de básico para poder executar a aplicação. Então, eu poderia colocar, por exemplo, o npm install e o tail-f-dev-null. Aqui no dockerfile, eu poderia até chamar esse arquivinho aqui, mas eu vou deixar o command chamando ele. Aí eu coloco aqui o ponto docker startsh.

**[04:06]** Eu tenho que dar permissão de execução nele com chmod mais x. Então, agora ele tem permissão de execução, senão quando o docker for iniciar vai dar zika. Então, esse command vai sobrescrever o da imagem. Estou deixando aqui apenas por conveniência. O que importa vai ser o que a gente vai fazer aqui. Vamos, então, rodar um docker compose up. Não quero fazer sem o "-b", para ver o resultado. Então, ele deu um erro ali do npm, porque a gente não tem package.json e ele acabou criando um lock. Não é só entrar no container. Na verdade, acho que é bom eu abrir uma nova aqui, em vez de...

**[04:59]** Que é bom para vocês poderem ver. Os arquivos estão todos aqui. Depois a gente vai excluir esse lock aí, mas a nossa configuração já está feita. Aqui são os seus comandos básicos que a gente tem que fazer para poder desenvolver. Então, lembrando, tudo o que a gente vai fazer é dentro do container. Cuidado, porque o Node, normalmente, você tem instalado aí na sua máquina, você abre o terminal do seu computador, fica fazendo o npm install, fica fazendo outros comandos, principalmente o npm install, ou o npm install mais uma lib qualquer. Pode ser que ela instale fazendo uma compilação com a versão da sua máquina. E a gente está rodando aqui um slim, que é esse aqui, que é um derivado do Debian.

**[05:49]** Então, cuidado. Se você fizer um npm install na sua máquina e tiver uma lib que compila alguma coisa na sua máquina, quando for lá para o Debian, pode não ser compatível e você roda o teste, roda um monte de coisas e não funciona. Inclusive, até não mencionei, essa imagem em slim aqui é uma imagem igual ao Alpine da vida. Essas imagens bem pequenas, elas servem tanto para o desenvolvimento quanto para a produção. Não vem nada ali, então é bem bacana aqui, porque não ocupa muito espaço também. Então, nós já temos aqui a nossa configuração do Docker, pessoal. Então, vamos continuando aqui na nossa saga. É isso aí e até a próxima.

---

← [Sobre IDE](../m03-preparacao-do-ambiente-de/f344-m03-a02-sobre-ide.md) · [Integrando com dev container](../m03-preparacao-do-ambiente-de/f344-m03-a04-integrando-com-dev-container.md) →
