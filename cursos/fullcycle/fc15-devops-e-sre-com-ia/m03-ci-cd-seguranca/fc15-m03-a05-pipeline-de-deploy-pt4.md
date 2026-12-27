---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 5
titulo: "Pipeline de Deploy pt4"
duracao: "09:35"
status: transcrita
conteudo_id: 18505
video_id: "f7e65518-b33d-43b7-9d50-e1b47daee159"
temas: []
---

# Pipeline de Deploy pt4

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Deploy pt3](../m03-ci-cd-seguranca/fc15-m03-a04-pipeline-de-deploy-pt3.md) · [Pipeline de Deploy pt5](../m03-ci-cd-seguranca/fc15-m03-a06-pipeline-de-deploy-pt5.md) →

## Transcrição

**[00:00]** Então, a gente pode voltar aqui no Code, na primeira aba, onde a gente tem o nosso código. Lá no começo, eu mostrei para vocês que a gente só tinha uma branch, que era a main. E a branch que eu acabei de criar, ela está aqui. Subiu o workflow de deploy. Então, a gente vai clicar nela. Clicando nela, a gente consegue ver todos os arquivos que subiu. A gente consegue ver aqui que tem um GitHub Workflow, que é o que a gente subiu. E aqui, por request, a gente vai criar. Um novo pull request, ou simplesmente clicar no botãozinho aqui em cima. Mas a gente vai criar um pull request aqui para a gente ver como funciona. Criar um novo pull request. Esse pull request, ele vai mandar subir o workflow de deploy, que foi a branch que eu criei, para dentro da branch main, que a setinha está mostrando aqui. Dessa branch para essa branch main.

**[00:52]** O que a gente está fazendo? Estamos fazendo um merge. Criando a solicitação de merge para a branch principal, que é a nossa branch main aqui. Aqui temos tudo o que foi adicionado, que é todo o código do workflow que a gente passou por ele. Se tiver mais arquivos que você mexeu, vai estar tudo descrito aqui. O que foi adicionado, o que foi retirado, assim por diante. Então a gente vai criar um pull request. Beleza? Aqui... Foi a mensagem do commit que eu coloquei e aqui é um comentário. Se você quiser colocar um comentário, uma descrição, vamos colocar aqui. Subindo um workflow novo para fazer o deploy da aplicação para o ambiente Kubernetes usando o K3D no ambiente.

**[01:53]** Ok? Feito isso, a gente pode criar o nosso pull request. Ok? O request criado. Aqui, basicamente, está falando que não tem nenhum conflito com essa branch. Conflitos, normalmente, é igual eu falei, se você não der o pull lá na main, na sua máquina, no seu repositório local, você pode ter problemas de estar atrás de outras coisas que já foram feitas por outros desenvolvedores. Então, é bom você fazer esse pull para você conseguir fazer tudo certinho aqui e não ter nenhum problema do tipo, ok? Então, feito isso, o pull request já está aberto. Agora, a gente precisa fazer o merge para a branch main.

**[02:42]** Então, aqui a gente tem o ready to merge. A gente tem os commits, basicamente é um commit só, se você tivesse alterado e feito todos os commits, você teria aqui também. Aqui é o nosso commit, onde mostra tudo que foi adicionado, tudo que foi removido e assim por diante, você tem essa possibilidade, que no caso, quando eu cliquei aqui dentro do commit, ele me mandou para mim o file change, que é basicamente tudo que a gente fez ali de alteração dentro do código nesse request. Então vamos lá, vou dar um merge request aqui. A partir do momento que eu clicar nesse botão, ele já vai iniciar para mim uma action lá que vai fazer a inicialização do nosso processo aqui de deploy. Então, vamos clicar no nosso botãozinho aqui de merge request. Mas antes, eu mostrei lá como que a gente configurava o nosso run.

**[03:38]** O nosso run aqui, ele está parado. Está nessa telinha aqui, ele está parado. Se a gente vier aqui, vamos sair um pouco dessa tela, vamos aqui em Settings, nossas Actions, Runners. Nosso Run aqui está como idle, deixa eu ver se eu consigo atualizar aqui. Offline, está aqui. Então, nosso Run, Runner, que vai fazer a execução do nosso projeto, vai fazer a execução do deploy, está parado. Então eu não mostrei essa telinha, mas quando vocês baixarem o projeto para vocês, no caso aqui como é macOS, vai funcionar desse jeito, o Windows vai funcionar de outro e o Linux vai funcionar parecido com o macOS que estiver usando. Você vai dar um .run .sh dentro do pacote que ele entregar para você.

**[04:26]** Antes do run .sh, lá no passo a passo vocês vão ver que tem uma parte aqui de... de config .sh. É aqui que você vai fazer as configurações do seu runner. Você vai dar o nome para ele, você vai colocar a chave de API dele e assim por diante. Mas eu já fiz essa configuração, eu vou simplesmente rodar ele aqui. Então, .run .sh. Ele vai fazer a conexão com o GitHub, conexão feita. Current running, que vai falar a sua versão, e vai ficar esperando aqui, listening for job. Então, ele está aqui esperando para fazer a execução de algum job lá do que o nosso action mandar, ok? Então, vamos deixar essa telinha para a gente ver depois ele rodando aqui. Aqui, se eu atualizar, ele vai estar online, idle. Então, ele aqui está online de novo, ok? Vamos voltar lá para o nosso pull request.

**[05:19]** Vamos entrar nele. A listinha aqui, a gente tem um pull request só ativo. Vamos entrar nele. E vamos fazer aqui um merge pull request. Você pode subir aqui o que você quiser. Vamos colocar um commit message aqui. Então vamos colocar merge pull request para workflow de deploy. Feito isso. Workflow de deploy, aqui a gente pode deixar uma descrição aqui e confirmar o nosso merge. Ok? Merge feito, se a gente vier aqui na nossa branch main, a gente vai ter aqui na main agora o nosso GitHub workflows. Legal? Temos aqui a nossa action, vocês podem notar que iniciou uma action automaticamente, assim que eu fiz o merge, não fiz mais nada, fiz o merge, ele já...

**[06:12]** sensibilizou uma action para iniciar. Aqui temos todas as nossas etapas da action. Então temos o teste, que a gente viu lá. A gente tem um build da imagem, que a gente viu lá também. E temos aqui o deploy da aplicação de fato. Legal? Então se a gente entrar dentro de cada job, a gente tem cada stepzinho lá dentro. Então a gente tem o workflow. Temos jobs, e dentro dos jobs nós temos os steps. Então a gente tem o setup aqui do job, o run action, que é esse action aqui que ele vai fazer uma verificação, vai instalar o Python Dependencies, então aqui a gente tem uma lista de tudo que foi instalado lá dentro. A gente tem um run link aqui que ele vai validar o nosso código. Temos o run test, que ele vai rodar nossos testes, fazer um push aqui, e vai completar o job, que é a última etapa.

**[07:00]** Na segunda etapa, a gente tem um build da imagem, que ele vai fazer de novo o checksum, vai startar o job, vai fazer o setup dele, vai fazer um checksum aqui, v4, vai fazer o docker build da imagem. Então aqui a gente tem todo o build da imagem. Se eu pegar aqui o meu Docker, deixa eu abrir o meu Docker Dashboard aqui, estou em outra tela, deixa eu mostrar para vocês. Se a gente abrir aqui, se a gente vier em images, a gente vai gerar aqui um appapi build 11. Tá bom? Que foi o número do workflow que eu rodei. E o App API Lasted, que é justamente o que ele gerou lá como saída da última versão do meu código. Então ele versiona a cada pipeline que roda e cria um Lasted aqui também, para a gente usar dentro do nosso deploy.

**[07:48]** Tem uma tag, ele vai colocar uma tag na imagem aqui. E aqui justamente que ele vai colocar o build11, que é aqui que eu falei. E vamos colocar aqui, por último, um action de checksum aqui também. Isso é obrigatório aqui dentro do workflow. Por último, ele está fazendo o deploy dos nossos serviços. Na verdade, já até terminou, né? Deixa eu dar um atualizado aqui. Aqui está rodando ainda, mas não tinha atualizado a tela. Já até terminou o deploy. Então, ele começou aqui fazendo o load da imagem para dentro do K3D. Deixa eu dar um zoom aqui para ficar mais fácil. Então ele fez o load da imagem para dentro do K3D. Deploys fez o deploy dentro do K3D. Então ele pegou cada um dos arquivos, um config map, o deploy, e fez a criação deles lá dentro do nosso cluster Kubernetes.

**[08:42]** Esperou o rollout da API. Então ele aguardou até que a API estivesse como health lá dentro do Kubernetes. Usando o comando aqui do kubectl rollout status, Ele apontou lá para o nosso app e aguardou aqui um timeout de 120 segundos para validar se essa API subiu, se o app API subiu. Fez o rollout também para o Postgres para ver se ele estava íntegro e de pé. Também, mesma coisa para o Redis. E fez um smoke test. O que é esse smoke test? Eu tinha falado lá. Ele fez simplesmente um curl para saber o status, se o serviço estava online, e fez um curl aqui em outras coisas para saber qual é o ambiente, esses negócios. Então, fez toda essa parte. Então, a gente acabou de fazer um deploy automatizado lá dentro do nosso cluster Kubernetes, fazendo cada uma dessas etapas aqui dentro.

---

← [Pipeline de Deploy pt3](../m03-ci-cd-seguranca/fc15-m03-a04-pipeline-de-deploy-pt3.md) · [Pipeline de Deploy pt5](../m03-ci-cd-seguranca/fc15-m03-a06-pipeline-de-deploy-pt5.md) →
