---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 5
titulo: "Criando projeto backend com Nest.js"
duracao: "04:05"
status: transcrita
conteudo_id: 17646
video_id: "0f767c4e-3517-49bd-aea5-6b54a282545a"
temas: []
---

# Criando projeto backend com Nest.js

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Artefatos do Claude Code que vamos usar](../m07-projeto-pratico-workflow-base/fc08-m07-a04-artefatos-do-claude-code-que-vamos-usar.md) · [Configurando Docker no projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a06-configurando-docker-no-projeto.md) →

## Resumo da plataforma

<p>## Cria&ccedil;&atilde;o do projeto back-end e API REST Nesta aula, a proposta &eacute; criar o projeto back-end e a aplica&ccedil;&atilde;o em NestJS para estruturar a API REST. A pasta inicial chamada de Greenfield Project conta apenas com um `.gitignore`, o planejamento geral do projeto (com contexto e funcionalidades como listagem de v&iacute;deos) e o diagrama em Mermaid com a arquitetura, que tamb&eacute;m est&aacute; presente no c&oacute;digo-fonte. Tudo &eacute; constru&iacute;do do zero. ## Cuidados na gera&ccedil;&atilde;o de projetos com IA Ao criar projetos do zero, &eacute; preciso ter cautela se a IA for utilizada para gerar a aplica&ccedil;&atilde;o NestJS diretamente. A tend&ecirc;ncia &eacute; que a gera&ccedil;&atilde;o venha desatualizada e fora de sincronia com a documenta&ccedil;&atilde;o atual, a menos que seja explicitamente solicitado o uso do NestJS CLI (`@nestjs/cli`), que cria o projeto corretamente. ## Requisitos de ambiente e tecnologias * **Node.js:** Necess&aacute;rio na m&aacute;quina, com formas simples de instala&ccedil;&atilde;o via gerenciadores (como o FNM, que possui suporte para Linux, Mac e Windows). No Windows, recomenda-se o uso do WSL para uma melhor experi&ecirc;ncia. * **NestJS:** Um framework Node.js muito famoso, robusto e em crescimento na comunidade, que oferece suporte a microsservi&ccedil;os e a diversos bancos de dados. &Eacute; uma escolha excelente por disponibilizar artefatos nativos para filas, integra&ccedil;&atilde;o com banco e outras necessidades. ## Passo a passo da inicializa&ccedil;&atilde;o 1. **Instala&ccedil;&atilde;o do CLI:** Executar no terminal do projeto `npm install -g @nestjs/cli` para garantir a ferramenta que facilita a gera&ccedil;&atilde;o de novas aplica&ccedil;&otilde;es. 2. **Gera&ccedil;&atilde;o do Projeto:** Executar o comando para criar a aplica&ccedil;&atilde;o NestJS (escolhendo o `npm` como gerenciador principal de pacotes), gerando os arquivos e instalando as depend&ecirc;ncias necess&aacute;rias. 3. **Valida&ccedil;&atilde;o:** Rodar `npm run start:dev` dentro da pasta do projeto e testar via requisi&ccedil;&atilde;o HTTP (`curl` para `http://localhost:3000`) para verificar a exibi&ccedil;&atilde;o do &quot;Hello World&quot; e dos logs verdes, confirmando que tudo est&aacute; funcionando antes de iniciar o desenvolvimento do front-end.</p>

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o projeto back -end, nós vamos criar a aplicação Nest que será a API REST. Eu tenho essa pasta que já está pronta, chamada de Greenfield IA Project, ela não tem nada a não ser um Git Ignore, o planejamento geral do projeto, que tem o contexto dele, as funcionalidades, vai listar vídeos e fazer uma série de outras coisas, e aquele diagrama que está... criado com o Merman de diagrama, a arquitetura do projeto, que está presente também no código fonte. Então nós vamos criar tudo isso aqui do zero. Eu quero falar sobre essa criação de projetos do zero, o Wesley já mencionou isso nas aulas. Eu quero chamar a atenção para que você tome cuidado na hora de gerar esses projetos, porque agora como nós temos IA, você pode pedir para IA gerar, gere o projeto nest .js.

**[00:51]** Eu não gosto de fazer dessa forma, porque a tendência é fazer de forma desatualizada, não é pegar a última versão e fazer as coisas ficarem sincronizadas com a documentação atualizada do framework, a não ser que você peça para ele usar o arroba nest .js base CLI, que é o CLI dele que vai criar todo o projeto. Aí, ok, mas tome cuidado na hora de fazer isso, você já tem que ter noção que ele vai criar... de certa forma desautorizado, e se isso não te trazer nenhum prejuízo, não tiver nenhum problema, ok. Então, como é um framework Node .js, nós precisamos do Node .js instalado. Recomendo que você tenha na sua máquina, porque de qualquer forma isso vai te ajudar de várias maneiras. Tem formas hoje muito simples de instalar o Node .js no Windows, no Linux, no Mac, com gerenciadores... tem aqui o... na verdade não, com o Docker, com esse... FNM.

**[01:49]** Pode selecionar aqui, por exemplo, Linux, tem suporte para ele. No caso do Windows, recomendo que você esteja utilizando pelo menos o WSL, porque você vai ter uma outra experiência. Esse carinha aqui é feito pela tão famosa Vercel, e você pode instalar várias versões do Node .js. Aqui está a documentação do Nest, é um framework muito famoso, um dos mais hypados, e continua crescendo na comunidade, dá suporte a microservices. vários bancos de dados, enfim, você pode criar vários tipos de aplicações e aplicações robustas. Então, é uma escolha muito interessante para o nosso projeto por permitir que a gente já tenha muitos artefatos dentro do próprio framework para construir o que nós necessitamos, como a questão de fila, integração com banco e tudo mais.

**[02:36]** Vamos abrir o terminal do projeto e eu vou executar o npm install -g arroba nest .js barra cli. Na verdade eu já tenho isso na minha máquina, ele vai instalar o CLI do Nest para que você gere as novas aplicações, permitindo até que a sua IA gere isso de forma mais fácil. Então nós podemos gerar um novo projeto fazendo o NestJS new, eu vou chamá -lo de NestJS project, porque depois quando tiver o next, vamos chamá -lo de next project. Podemos colocar NestJS, os nomes são muito parecidos. Vou escolher como gerenciador principal de pacotes do projeto o próprio npm e assim ele vai criar alguns arquivos e vai instalar as dependências necessárias. Pronto, agora só para desencargo de consciência vamos rodar o npm run start 2 .dev dentro da pasta e não na raiz como eu executei para vermos se isso vai dar certo.

**[03:42]** Então vou fazer um curr para http://localhost uma porta 3000. Ele tem que mostrar esse hello world, significa que está tudo certo. Só para nos certificarmos, ele tem que mostrar esses logs verdes. Então, o nosso projeto está aqui, depois virá o front -end quando nós iniciarmos esse desenvolvimento.

---

← [Artefatos do Claude Code que vamos usar](../m07-projeto-pratico-workflow-base/fc08-m07-a04-artefatos-do-claude-code-que-vamos-usar.md) · [Configurando Docker no projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a06-configurando-docker-no-projeto.md) →
