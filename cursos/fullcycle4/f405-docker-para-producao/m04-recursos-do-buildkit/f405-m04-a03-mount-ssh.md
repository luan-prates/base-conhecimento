---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Recursos do Buildkit"
aula: 3
titulo: "Mount SSH"
duracao: "10:42"
status: transcrita
conteudo_id: 16472
video_id: "919a2296-57d7-4ffb-a94e-2d4c434e95d7"
temas: []
---

# Mount SSH

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Recursos do Buildkit](f405-m04-recursos-do-buildkit.md)

← [Mount Secret](../m04-recursos-do-buildkit/f405-m04-a02-mount-secret.md) · [Problemas do cache tradicional do Docker](../m04-recursos-do-buildkit/f405-m04-a04-problemas-do-cache-tradicional-do-docker.md) →

## Transcrição

**[00:01]** Nesta aula nós vamos falar sobre o Mount SSH. Acho que agora, depois de ver o Mount Secret, vai ficando claro sobre essa ideia de montagem. É algo muito comum em Linux, montar arquivos, pastas, montar coisas em memória. O que o Docker está fazendo é montar coisas no processo do build. Pode ser necessário também, que não só os segredos, mas nós queremos acessar um servidor externo, qualquer coisa via SSH para poder fazer alguma coisa dentro da montagem da imagem. Então, também é possível fazer isso através do mount SSH. Antes, na verdade, não tinha isso e você tinha que... compartilhar as chaves dentro da imagem e isso é muito arriscado porque você está expondo totalmente as suas credenciais. Então, hoje nós conseguimos pegar as credenciais, as chaves que estão na máquina host, seja a sua máquina ou seja a máquina que você está fazendo a sua construção de imagem por produção e fazer a montagem temporária no processo do build.

**[01:09]** Então, terminou o processo, você não tem mais essas credenciais, elas são absolutamente descartadas. E você tem acesso total ao que você quiser, independente da sua configuração de SSH, você consegue fazer tudo com esse SSH dentro do processo da imagem. Eu vou usar como exemplo o próprio repositório que nós usamos na aula passada, que é um repositório privado, e com o Git nós conseguimos fazer o clone com o SSH, só que muda um pouco aqui. Eu não vou mostrar essa configuração de SSH, você pode pegar a documentação do próprio GitHub, gera um comando na sua máquina, coloca aqui no GitHub. Enfim, já tenho essas configurações prontas. Então, vindo aqui para o VSCode, tem a minha pasta de malte SSH com o Dockerfile. Nós vamos fazer a habilitação do SSH e o Docker Compose depois.

**[02:04]** Então aqui eu já tenho toda a estrutura. Qual que vai ser a diferença? Aqui nós vamos fazer aqui o run com o mount igual a type, igual a ssh. Não tem que colocar nada a princípio a não ser que você tenha uma configuração com vários sshs que você tem que colocar um id. A gente vai chamar isso aqui de default. Ele é identificado exatamente dessa forma. Então, ao fazer isso aqui, vou ter que só mudar o endereço do clone, que é exatamente este daqui. Aí no repo.py fica fácil, aí eu não tenho que mudar a não ser já colocar o próprio repo.py aqui.

**[02:58]** Então fica git clone mais o próprio endereço que já está aqui, clonaproperapp, o restante é absolutamente idêntico. Eu não posso sair fazendo um docker build ainda, porque eu tenho que ver se o meu agente de ssh está rodando. Então eu preciso rodar o ssh add-l. Eu não tenho nenhum agente rodando, mas ele já está pronto para que a gente adicione uma nova chave, se ele responder aqui algum problema de autenticação, aí você tem que fazer um eval ssh agent, aqui ele vai dar erro para mim porque eu estou no terminal do phish, mas funciona assim para o bash, para o o mais sh, para mim tem que adicionar o "-c", tá? Então, Eu vou fazer aqui um ssh add apontando por meu id rsa que é onde está a chave que eu vou conseguir fazer a...

**[04:05]** O GitHub vai conseguir identificar a chave corretamente e eu vou conseguir dar acesso. Então, de novo, com o ssh de "-l", ele vai mostrar pra mim a minha chave aqui. Agora nós podemos fazer o build, então eu vou fazer o comando docker build x build --sh É como se a gente estivesse passando o secret. Então, aqui eu vou passar o default, que é essa configuração padrão. Mas aqui eu poderia passar um outro id, mas aí eu tenho que apontar qual é o caminho do meu ssh. Se você quiser ver mais detalhes, eu não vou mostrar isso aqui na aula, você pode dar uma olhada na documentação para questões mais específicas. Então, eu vou passar o "-ttest."

**[04:58]** Aí eu esqueci de fazer aqui com a barra. Ele vai baixar o git. E aqui ele não conseguiu fazer o clone exatamente porque tá faltando uma outra configuração para que o ssh funcione aqui eu vou precisar criar uma pastinha como eu estou aqui no usuário root vou criar essa pasta aqui no root.ssh e depois vai ser exatamente este comando aqui do ssh keyscan github.com adicionando no arquivo de non-hosts porque na hora que o ssh for executar ele precisa de ter nesse arquivo aqui que esse host é confiável a gente tá fazendo aqui o ssh foraging para ele poder fazer o redirecionamento autorizado isso aqui é uma questão de segurança então vamos fazer aqui o comando e aí ele vai precisar aqui em cima além do git o openssh-client aí cada versão da imagem vai ter o seu executável Aí ele conseguiu fazer o clone, então aqui vamos fazer o .qrun no teste e temos o mesmo resultado. Então aqui nessa configuração você pode colocar

**[06:52]** Um outro id, se você quiser, seria id mais sh, aí você colocaria um source com uma outra configuração que você quer fazer o carregamento também. Tem algumas variações como eu tinha falado anteriormente, mas vamos ver aqui como funciona no Docker Compose. A opção de SSH fica aqui no build, que a princípio dá só ponto. Muitas vezes a gente acaba usando assim porque simplifica a identificação do Dockerfile, mas agora, então vou ter que colocar de forma especializada context. mais o SSH dois pontos default. E também nós podemos passar configurações personalizadas como MySSH, aí você coloca qual é o caminho até a sua chave. Aí nesse caso como eu havia falado do id, que aqui ele está pegando exatamente o default que está sendo passado posso colocar aqui id mais ssh eu vou até deixar essa opção aqui também como referência id mais ssh e aqui também eu vou deixar Essa opção como referência. Então, vamos fazer aqui o comando do docker-compose build. Pronto. Agora docker-compose run. Acaso tem que colocar o app, né? Pronto. Conseguimos ver mais uma vez. Então, é uma opção também que pode ser utilizada. O que eu vejo muitas vezes

**[09:02]** É que se evita usar tanto Secret quanto SSH, às vezes por medo ou desconhecimento É muito comum nós termos algo privado do negócio, da empresa, de aplicações. Às vezes você tem uma biblioteca privada E aí fica fazendo um monte de arranjos. Você tem lá sua biblioteca privada e fica copiando ela pra cá de forma manual. Já vi isso acontecer. Então se faz esses arranjos. Porque não, não coloca esses credenciais, não faz tal tipo de coisa. Isso que é feito justamente para poder ajudar nesses processos. Se você não utiliza, você está fazendo alguma gambiarra que, na verdade, está dificultando o seu processo de montagem. Pegando o caso do Secret, por exemplo, se você tem Tokens com repositório privado de bibliotecas, você pode usar qualquer biblioteca, instalar diretamente com Composer, com NPM, qualquer gerenciador de pacotes vai conseguir fazer isso. Se você as vezes precisa acessar o ssh, tem uma questão ali numa imagem para uma aplicação legada, precisa acessar, deixa lá onde está e faz o acesso E aí você está centralizando as informações, você está, na verdade, usando a tecnologia como tem que ser. Então isso aqui serve como uma recomendação forte para que você use segredos ou acessos a informações sensíveis dentro da imagem de forma correta.

---

← [Mount Secret](../m04-recursos-do-buildkit/f405-m04-a02-mount-secret.md) · [Problemas do cache tradicional do Docker](../m04-recursos-do-buildkit/f405-m04-a04-problemas-do-cache-tradicional-do-docker.md) →
