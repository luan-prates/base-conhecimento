---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Configurando Framework"
aula: 2
titulo: "Instalar o laravel 10"
duracao: "05:49"
status: transcrita
conteudo_id: 11070
video_id: "c84d706c-438f-480c-b882-b3c03fb1a630"
temas: []
---

# Instalar o laravel 10

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Configurando Framework](f339-m08-configurando-framework.md)

← [Boas-vindas a camada de infraestrutura](../m08-configurando-framework/f339-m08-a01-boas-vindas-a-camada-de-infraestrutura.md) · [Configurar o pestphp no laravel](../m08-configurando-framework/f339-m08-a03-configurar-o-pestphp-no-laravel.md) →

## Transcrição

**[00:00]** Então agora a gente vai efetivamente fazer a instalação do larvel e utilizar ele. Como eu disse, se você quiser utilizar um outro framework PHP, pode utilizar, se não quiser utilizar um framework, não precisa. Você pode simplesmente utilizando pacotes, porque isso aí vai também te dar uma agilidade. Enfim, você trabalha da forma que quiser, particularmente eu vou utilizar o larvel porque ele dá muitos recursos bem legais pra gente, inclusive pra manter o nosso esquema de testes, inclusive a gente trabalhando aí com os princípios do TDD e etc. Pra isso, deixei disponibilizado aqui no GitHub oficial desse projeto, uma branch chamada larvel-starter-kit, basicamente o que ele é? É o escopo do larvel, ou seja, aquele esqueleto do larvel, daquele GitHub oficial do larvel, que é o larvel-larvel, com um arquivo de docker, com as configurações de docker.

**[00:47]** Então aqui tem esse docker compose.yaml, basicamente é isso, ele tem, a única configuração extra-host, isso é simplesmente pra gente conseguir comunicar com aqueles outros containers, lembra que a gente subiu um módulo lá do YELK, onde tem ali os containers do Elasticsearch, tem uns containers do Apache Kafka, do próprio MySQL, então a gente conectar com o Elasticsearch a partir daqueles containers lá, então lá também tá com essa configuração de extra-host, então consigo fazer comunicação com os containers lá, utilizando simplesmente o nome deles, justamente por conta dessa configuração. Então basicamente o que a gente tem? A gente tem o app, temos o nginx e o red, só isso e nada mais, não precisa mais nada do que isso, porque o Elasticsearch eu vou pegar lá de outro container, que a gente já subiu antes.

**[01:32]** Beleza? O que mais a gente tem aqui? Temos o nosso dockerfile, pra construir o nosso app, utilizando aqui uma imagem do PHP 8.1, poderia ser o 8.2, até o 8.3, enfim, definimos o username, no final que eu exporto esse username, só pra gente trabalhar com o root, e as configurações tranquilas aqui, bem fácil, aqui eu habilito as extensões que a gente precisa, faço a instalação primeiramente dos pacotes que a gente precisa, habilito as extensões no nosso projeto, faço a instalação aqui do composer, ou seja, utilização do composer dele, dessa nossa imagem que ele vai criar, e simplesmente questões de permissões e etc. Aqui a instalação do red, já a gente trabalha com o red nesse projeto, ou seja, pra trabalhar com sessões, no jogo eu trabalho com sessões com a API, mas enfim, eu vou jogar as informações pro red, e esse aqui é bem importante, é um setup adicional que eu adicionei, que é simplesmente pra habilitar o Xdebug, isso que ajuda a gente a continuar trabalhando aquela cobertura de testes, então já tá tudo pronto aqui, e por último, o que a gente tem nesse setup, tirando a estrutura default do larvo, temos aqui, deixa eu ver aqui, dentro de docker, temos aqui o nginx, bem tranquilo, a configuração defaults do nginx, simplesmente fazendo o proxpad jogando pra dentro do app, que é o nome do nosso container lá, na porta 9000 que é a porta que o fpm roda, só isso, o que mais a gente tem aqui, temos esse arquivo do php, esse custom.ini, basicamente nele a gente customiza, por exemplo, customiza aqui o post.maxsize e o upload.maxfilesize, a gente pode customizar isso, qualquer configuração

**[03:13]** que eu preciso customizar do php eu customizo nesse arquivo aqui, e é isso, então o que que eu vou fazer, tem que ir em todo o setup, bom, a gente testa agora a documentação que eu deixei aqui, pra ver se vai funcionar certinho, então já vou clonar esse projeto já dessa branch, pegando o terminal aqui, vou me mover pra dentro de fullcycle, lembrando que eu tô utilizando o wsl2, então vou dentro de fullcycle e vou fazer esse clone pra cá, vou aumentar essa tela, vou entrar no diretório chamado fullcycle-app, claro viu, aqui eu entro no diretório, pode copiar aqui e colar, vai dar certinho, assim eu espero, eu crio o nosso arquivo .inf e agora a gente solve os nossos containers, docker-compose-app-d vai construir aqui o nosso containers com base no dockerfile, aqui foi bem rápido, porque eu já tinha feito isso antes, já tinha baixado as imagens, agora a gente vai acessar o nosso container app, eu já abri isso no vscode, fica mais fácil pra gente, um code ponto, abre esse projeto no vscode, abrindo aqui, posso até fechar esse terminal aqui agora, porque eu utilizo o próprio terminal do vscode, aumentar o zoom aqui pra gente, ctrl-j, no meu caso se você tiver no mac, ctrl-j, ou pode vir aqui em terminal, novo terminal, legal, vamos acessar aqui o nosso container, então docker-compose-exec, acessar o nosso container app-combash, veja que eu não estou com o usuário root, isso é importante, agora eu dou um compose-install, vou instalar todas as dependências, pronto, veja que foi perfeito, porque o nosso setup

**[05:03]** aqui atende os requisitos do Largo, e agora eu gero aqui o nosso projeto, então eu pego ap-artisan, key, dois pontos, no rate, criei gerada com sucesso, conferir se tem mais algum passo, vejo que não tem mais nenhum, ele está rodando a porta 8-1, aí eu já posso abrir ele aqui, e voilá, está funcionando o nosso projeto, então com isso a gente tem um projeto Largo 10 rodando aqui, lembrando que poderia ser Largo 11, e quando lançar pode ser Largo 9, 7, aqui é drive, aqui é a camada de infra, pra mim tanto faz aqui a versão ou a ferramenta que eu estou utilizando, isso aqui é detalhe, o coração da nossa aplicação a gente já desenvolveu ele, obviamente tem mais coisas pra adicionar, mas já está funcionando, a gente já tem ali o coração, tem a camada de entidades, os nossos use-case, e etc. Então é isso aí, e bora para a nossa próxima aula.

---

← [Boas-vindas a camada de infraestrutura](../m08-configurando-framework/f339-m08-a01-boas-vindas-a-camada-de-infraestrutura.md) · [Configurar o pestphp no laravel](../m08-configurando-framework/f339-m08-a03-configurar-o-pestphp-no-laravel.md) →
