---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Laravel e configurações"
aula: 2
titulo: "Instalando o laravel 9 com docker"
duracao: "10:27"
status: transcrita
conteudo_id: 7720
video_id: "f37172a2-8677-46c3-82d9-5aa0d32128a7"
temas: []
---

# Instalando o laravel 9 com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Laravel e configurações](f338-m05-laravel-e-configuracoes.md)

← [Camada de infra](../m05-laravel-e-configuracoes/f338-m05-a01-camada-de-infra.md) · [Extensões do vscode para trabalhar com o laravel](../m05-laravel-e-configuracoes/f338-m05-a03-extensoes-do-vscode-para-trabalhar-com-o-laravel.md) →

## Transcrição

**[00:00]** Finalmente, vamos trabalhar agora com o Larvel. Então, pra isso, a primeira coisa que a gente vai fazer é fazer a instalação do Larvel. Tem aqui esse GitHub, que eu vou mostrar pra vocês. Tem esse GitHub aqui ó. Code.edu microadminvideophp. E nele aqui tem essa branch, que é justamente essa branch que é o larvel-nov-kickstart. E ela basicamente o que tem? Ela tem um esqueleto do Larvel. Eu fiz simplesmente o clone lá dos arquivos do Larvel, do próprio repositório original do Larvel. E inclui nele aqui alguns arquivos a mais, como o setup-docker. Então, o que a gente vai fazer? Vou clonar esse projeto. Aqui tem todo o passo a passo, como você faz pra clonar o projeto, alterar de branch.

**[00:45]** Tem tudo aqui muito bem documentado. Enquanto isso, eu vou abrir meu terminal. Lembrando que eu estou trabalhando com o WSL2 porque eu estou no Windows. Pra quem está no Windows, eu super recomendo. Vou me mover lá pra diretória home do usuário. Aqui dentro tem um diretório chamado fullcycle. E agora eu vou clonar esse projeto pra cá. Então, git clone. Vou chamar ele de, por exemplo, microservice-admin-videos-larvel. Vou colocar o sufixo larvel.

**[01:37]** Coloca o nome que você quiser. Vou acessar ele então. microservice-admin-videos-larvel. Perfeito. Admin de vídeos com Larvel. Clone pronto, sabe o VSCode. Depois eu vou falar sobre as extensões aqui do VSCode, não se preocupe. Veja que eu estou na branch de full. Aqui eu tenho apenas os arquivos PHP que a gente fez no nosso curso até então. Aqui eu tenho apenas os arquivos PHP. Então o que a gente quer fazer? Eu vou mudar de branch, conforme mostra aqui. Veja que aqui tem tudo muito bem documentado. Então eu vou mudar pra essa branch, larvel-9-kickstart. Vou mudar de branch. Mudei de branch, vamos ver que branch é agora.

**[02:25]** Estou nela. O que eu vou fazer também? Eu vou remover todo o versionamento do git. Pra gente ter o projeto aqui do zero. git-rm-rf Pra deletar todos os arquivos e postar esse delete. Recursivamente, o diretório oculto-git. Se eu dar um git status, vai dar um erro porque não tem versionamento com git. Perfeito, é exatamente o que eu preciso. Legal? Então se eu olhar aqui no projeto também, veja que tem os arquivos aqui do Larvel. Veja que não mudou nada. Simplesmente os arquivos, o esqueleto do Larvel-9, com um Dockerfile, que vai instalar aqui o PHP 8, FPM 1.1.1, com as extensões que a gente precisa, trabalhando aqui com o usuário www.data, que é importante pra questões de permissões e tudo mais.

**[03:16]** E no final eu estou expondo a porta 9000. Algo bem simples, é um setup simples. E aqui também estou fazendo a instalação do Red. Tranquilo. Passar no workgear. Um setup bem simples mesmo. E aqui no nosso Docker Compose, basicamente eu estou subindo aqui e trabalhando com a versão 3. Estou subindo aqui com o serviço, temos o nosso app, que é basicamente o nosso app que mapeia os arquivos para o barravar www, que é onde vai rodar o nosso PHP 8 FPM. Toma pena aqui também esse arquivo chamado custom.ini. Nesse arquivo aqui, veja que ele está dentro de docker.docker.php. Temos aqui o nosso custom.ini. Basicamente nele eu estou definindo aqui as questões de post maxsize e upload maxfilesize.

**[04:05]** Isso que é bem importante pra quando a gente for trabalhar com upload de vídeo, pra gente não ter problema. Só pra customizar aqui as configurações do PHP. Aqui eu já chamei de appnetwork. Temos aqui o nginx. Os arquivos do nginx, ou seja, o build do nginx. Está tudo aqui, eu já deixei bem dividido. Então dentro de docker, nginx. Temos aqui o dockerfile do nginx. E utilizando aqui o nginx 1.15.0 alpine. Isso é bem importante pra ter uma imagem mais leve possível. E basicamente aqui eu estou copiando lá pra esse container do nginx. Ele vai criar esse arquivo nginx aqui. Que basicamente tem as configurações padrões aqui do nginx. Mas algo bem importante tem ele respondo aqui. Este testgci-pass.

**[04:50]** Ele basicamente proxa e reversa. Onde ele vai redirecionar as execuções do nginx.cssb pro nosso container app. Então bem importante isso. Estou mandando as execuções pra esse cara aqui. E como ele utiliza este arquivo aqui. Nosso dockerfile. Que isso põe a porta 9000. Então eu estou escutando nesse cara. Ou seja, se você muda o nome desse container aqui. Pra por exemplo. Abacaxi123. Então aqui no seu nginx. Você tem que mudar aqui pra abacaxi123 também. E a porta 9000. Porque é a porta que o fm usa pra expor. Então é uma configuração padrão do nginx. Bem tranquilo aqui também. E também já estou falando aqui. O documentroot aqui. Onde estão os projetos aqui. Ou seja, os arquivos do nosso projeto.

**[05:36]** E o public que é justamente o documentroot do larga. Que é este diretório aqui. Que é o kickstart do larga. Documentroot dele. Beleza? Então temos o app. O nginx. Estou subindo aqui o MySQL também. O banco de dados MySQL. Os dados também do MySQL. Estão tudo subdivididos aqui. Desde o dockerfile. O 5.7. O MySQL 5.7. E tem aqui o initdb. Que é simplesmente pra criar este banco de dados aqui. Então, ou seja, quando eu criar o nosso projeto. De um docker-compose app-d. Automaticamente ele vai criar. Este database aqui pra gente. Obviamente aqui eu poderia automatizar todo o processo. Ou seja, quando eu criar o nosso projeto. Eu podia fazer ele criar o arquivo .env. E criar, por exemplo. Não só o arquivo .env.

**[06:22]** Eu podia fazer ele criar. Fazer a instalação do composer. Criar a nossa key. Tudo isso eu podia fazer ele fazer automaticamente aqui pra mim. Mas eu quero deixar algo mais simples pra gente. Quando eu criar, ele faz isso. Enfim. Temos aqui o nosso db. Um container do Redis também. Este Redis aqui é bem importante pra gente, por exemplo. Depois trabalhar com filas. Trabalhar com armazenamento de exceções no Redis. E não em arquivos. Então ele vai ser bem útil. E por último a configuração do nosso app-network. Com um driver do tipo Bridge. Só isso e nada mais. Bem simples. Próxima coisa que eu vou fazer então. Posso acessar o terminal. Com o ctrl-j. Já está lá no personagem do nosso projeto. Vou criar o nosso arquivo .env.

**[07:08]** Posso escrever ele depois também, não tem problema. A partir do nosso .env. Por exemplo, eu fiz o nosso .env. Aqui o nosso .env. Aqui eu vou colocar as informações sensíveis do nosso projeto. Como, por exemplo, a porta vai ser a 8000. Que é a porta que o ngex vai expor lá. Você conferir aqui. O nosso ngex. Ele vai expor na porta 8000. Vamos utilizar ela aqui. Onde a gente irá depois. O host aqui. Aqui a gente vai colocar o nome do container que está rodando o banco de dados. No caso. DB. O container que está rodando o banco de dados é DB. Já que está na mesma network, a gente consegue colocar o próprio nome do serviço, que é o nome do container. Ele vai subir lá. A porta é 3306.

**[07:54]** Que é a porta de default. O database. É justamente isso daqui. Eu vou colocar aqui. O usuário vai deixar root. É assim, root mesmo, já que está local. O cache. Eu vou armazenar com o reds. E o connect eu vou deixar sempre em ponto. E seções eu vou armazenar com o reds também. O reds aqui eu não posso simplesmente colocar 127.0.1. Eu tenho que colocar o nome do serviço que está rodando o reds. Que é justamente esse daqui. O main.reds também. Ok. Nosso combo em reds está pronto. E agora o que é que a gente faz? Vem aqui no terminal. Ctrl-L.

**[08:44]** E eu vou subir os nossos containers. Docker compose. A-D. Agora basta simplesmente aguardar criar aqui os nossos containers. Ele está baixando as imagens, o que é preciso. Vou demorar um pouquinho. Vou pausar e daqui a pouco eu volto. Pronto. Criou aqui para mim. Você já subiu os nossos containers. Vou dar um docker ps agora. Temos todos os nossos containers rodando certinho. E agora o que é que a gente pode fazer? Eu vou acessar este container aqui. Que é o nosso container com nome de app. E a partir dele eu vou fazer a instalação das dependências do label aqui e tudo mais. Então, ctrl-J de novo. Vamos acessar o nosso container. Docker compose. Exec, acessar o container apps com o bash. Vou lá dentro dele.

**[09:36]** Vamos ver o que está dentro dele com o usuário www.data que é o usuário que eu expus lá. E aqui eu vou rodar o comando composer install para instalar as dependências do label. Agora basta simplesmente aguardar. Foi bem rápido aqui. O composer v2 é bem rápido. Virou com sucesso. A gente fez a instalação das dependências e para finalizar a gente usou o comando php artisan e dois pontos generate. Feito. Ctrl-J. Veja que está o nosso projeto certinho. E agora para testar basta simplesmente abrir localhost 8000. E voilá. Está aqui o nosso projeto largo rodando certinho e a partir de agora é simplesmente utilizar ele e tocar o terror.

**[10:26]** Então bora.

---

← [Camada de infra](../m05-laravel-e-configuracoes/f338-m05-a01-camada-de-infra.md) · [Extensões do vscode para trabalhar com o laravel](../m05-laravel-e-configuracoes/f338-m05-a03-extensoes-do-vscode-para-trabalhar-com-o-laravel.md) →
