---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Começando com o Laravel"
aula: 2
titulo: "Rodar o laravel 11 com docker"
duracao: "04:36"
status: transcrita
conteudo_id: 12873
video_id: "53e3e37a-91d7-41fa-aa25-54ddca523cc7"
temas: []
---

# Rodar o laravel 11 com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Começando com o Laravel](f340-m08-comecando-com-o-laravel.md)

← [Boas vindas ao laravel](../m08-comecando-com-o-laravel/f340-m08-a01-boas-vindas-ao-laravel.md) · [Extensões do VSCode que uso e recomendo](../m08-comecando-com-o-laravel/f340-m08-a03-extensoes-do-vscode-que-uso-e-recomendo.md) →

## Transcrição

**[00:00]** Então, o que a gente vai fazer agora? Justamente, colocar o larval pra funcionar. E o que que tem aqui nessa branch? Essa aqui ó, dentro do GitHub, do repositório do curso. Temos essa branch aqui ó, starter-kits-larval11. Basicamente, é o esqueleto do larval, ou seja, eu peguei o conteúdo lá do repositório do larval, que é larval-larval, incluí aqui alguns arquivos docker, especialmente esse dockerfile, com todas as extensões que o PHP precisa pra funcionar com o larval, pra fazer o larval funcionar certinho. E tem esse cara aqui também ó, o docker-compose.yml. E mais alguns arquivos de configuração do docker também, que a gente pode personalizar, por exemplo, posso personalizar esse nosso ini, nosso PHP ini, pra ter algum recurso de upload, customizado, enfim.

**[00:47]** Então, basicamente é isso. Aqui tem tudo como que você faz, desde pra clonar a parte dessa branch, como que faz pra acessar aquelas arquivando aí, tem todo o passo a passo aqui. Então, vamos começar por aqui, clonando essa branch, dentro do diretor onde eu quero clonar isso, clone-branch, vou acessar ela aqui. Perfeito, vou remover todo o versionamento, rm-rf, ou posso deixar o versionamento também, aí fica do seu gosto. rm-rf.git, vou remover o versionamento, porque aí a gente pode começar um versionamento novo. Certo? Agora a gente criou o nosso .env, .env.

**[01:38]** Uma vez que eu criei o nosso .env, a gente já pode subir os nossos containers, no docker-compose, .app-d, já vai subir todos os nossos containers aqui. Vou builder aqui meus containers. Agora basta a gente simplesmente aguardar. Eu vou pausar aqui, e assim que finalizar eu volto e a gente continua de onde parou. Pronto, subiu todos os nossos containers aqui agora, e o que a gente faz? Aqui tem todo o procedimento, vou acessar aqui o nosso container app, docker-compose, .exec, .app, aliás, vou abrir aqui já no VS Code, então eu vou dar um .code, abre aqui o nosso projeto no VS Code, ok, está fechando o terminal aqui, vou utilizar o próprio terminal aqui do VS Code, um zoomzinho aqui para melhorar, aqui sim eu dou um docker-compose, .exec, .app, .bash.

**[02:32]** Beleza? Aqui então eu faço um composer install, para instalar todas as dependências do projeto. Enquanto isso aqui vai fazendo a instalação, eu vou mostrar a estrutura, veja que é basicamente a estrutura básica do Larvo, ou seja, a estrutura do Larvo padrão, e esse arquivo de docker-compose, ou seja, os arquivos do docker. Então temos o container app, temos o nginx para expor, lembrando que está expondo aqui a porta 8890, eventualmente se você quiser exportar a porta ou tiver utilizando essa porta para um outro projeto, basta simplesmente mudar aqui. O nosso banco de dados, é um banco de dados Postgres, tem o banco de dados aqui gerenciado certinho, tem aqui também esse pgadmin para a gente conseguir acessá-lo, obviamente a gente poderia utilizar outra ferramenta para acessar o nosso pgadmin, ou seja, o nosso Postgres, mas aqui facilita bastante, e temos o Redis, que é simplesmente a questão dos netbooks da rede.

**[03:28]** Beleza, bem padrãozinho, estou terminando de instalar aqui, como eu tinha dito também aqui tem os arquivos de configuração do docker, tudo certinho, aqui é o nosso banco de dados, deixa eu ver aqui se o nosso git está ignorando o ponto docker, então esse ponto docker não precisa mandar para lá, para o nosso repositório, e é isso. Isso aqui finalizou. Finalizou, beleza, próximo passo, pgpartisan e 2.generate, gerou nosso aqui, e agora, você conferir lá no nosso readme, a documentação, como que roda esse projeto aqui, basicamente agora a gente acessa a partir da porta que a gente expôs do ngex, que é esse cara daqui, 8890, se eventualmente você estiver exposto da porta, no local roxo, 2.8890, está aqui bonitão o nosso larvo rodando, então a partir de agora a gente já consegue utilizar o larvo.

**[04:24]** Certo? Então basicamente é isso que a gente precisa, coloco o larvo para funcionar, e com o larvo agora a gente já consegue fazer coisas realmente mais interessantes. Então é isso aí, e bora continuar.

---

← [Boas vindas ao laravel](../m08-comecando-com-o-laravel/f340-m08-a01-boas-vindas-ao-laravel.md) · [Extensões do VSCode que uso e recomendo](../m08-comecando-com-o-laravel/f340-m08-a03-extensoes-do-vscode-que-uso-e-recomendo.md) →
