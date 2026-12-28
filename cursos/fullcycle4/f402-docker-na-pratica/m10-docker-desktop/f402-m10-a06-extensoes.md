---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Docker Desktop"
aula: 6
titulo: "Extensões"
duracao: "03:38"
status: transcrita
conteudo_id: 14660
video_id: "ae37e484-eeb9-460b-8436-8761d073e674"
temas: []
---

# Extensões

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Docker Desktop](f402-m10-docker-desktop.md)

← [Docker Scout](../m10-docker-desktop/f402-m10-a05-docker-scout.md) · [Configurações avançadas](../m10-docker-desktop/f402-m10-a07-configuracoes-avancadas.md) →

## Transcrição revisada pela plataforma

Por último, mas não menos importante vamos ver extensões que constituem um recurso que aprecio bastante no Docker Desktop, embora eu não as utilize para todos os tipos de funcionalidades. Essas extensões têm como objetivo facilitar o gerenciamento das ferramentas que você utiliza, evitando a necessidade de gerenciar cada recurso individualmente. Por exemplo, imagine a administração do banco de dados Postgres. Em vez de, em cada Docker Compose, ter que iniciar o pgAdmin, você pode ter um pgAdmin genérico funcionando na sua máquina. Assim, ao acessar a seção de Postgres e selecionar "Open Source Management Tool for Postgres", a extensão é instalada, o que resulta na criação de um container que traz a administração desse recurso diretamente para as extensões.

Observa-se que, após a instalação, o pgAdmin aparece entre as extensões. Ao selecioná-lo, o sistema inicia a aplicação, possivelmente realizando o processo de inicialização do pgAdmin. Com essa abordagem, não é necessário instalar o pgAdmin em cada configuração do Docker Compose, uma vez que a extensão já oferece esse suporte, simplificando o gerenciamento dos recursos e poupando tempo.

Outro exemplo é a extensão para o RabbitMQ. Ao buscar por extensões na seção "Manage", o RabbitMQ é exibido e, ao instalá-lo, o container correspondente é iniciado, permitindo o uso do RabbitMQ em todos os seus containers e projetos. A interface pode apresentar discrepâncias de tema (por exemplo, o tema dark do Docker Desktop versus o tema white do RabbitMQ), mas isso pode ser ajustado conforme as preferências do usuário. Basta acessar o Docker Desktop para navegar pelas extensões instaladas.

Além disso, é possível criar suas próprias extensões e publicá-las. A Docker fornece um tutorial por meio do Docker Extension Initial, que gera os arquivos necessários. Embora seja necessário algum conhecimento de front-end, os vídeos tutoriais disponíveis podem auxiliar no desenvolvimento das suas extensões.

Em suma, há uma variedade de recursos interessantes no Docker Desktop. Vale a pena explorá-los. Para finalizar, no próximo vídeo, abordaremos a parte de configurações, uma das seções mais importantes para um uso eficiente do Docker Desktop.

## Transcrição

**[00:00]** e galera, por último aqui não menos importante, extensões tá, esse é um recurso que eu gosto bastante do docker desktop apesar de eu não usar pra todos os tipos de recurso aqui, tá, pra que que servem extensões pessoal, as extensões elas tentam facilitar a sua vida no dia a dia, com coisas que você utiliza mas você não quer ficar gerenciando. Como assim? Vamos imaginar que eu quero administrar o meu banco de dados Postgres. Cara, imagina em cada Docker Compose eu ter que ficar subindo o pgAdmin. Por que eu não posso ter um pgAdmin genérico na minha máquina funcionando? Então eu posso chegar aqui, Postgres. Aqui, Open Source Management Tool for Postgres.

**[00:45]** Vou instalar nessa extensão aqui e o que que acontece aqui pra mim? Vamos lá. Ele tá instalando. Basicamente o que ele vai fazer é subir um container e trazer a administração desse cara aqui pra mim dentro das minhas extensões. Então, acho que esse aqui é o grande ponto. Perceba agora aqui que dentro das minhas extensões apareceu o pgAdmin. Se eu clicar nesse cara, olha só, ele tá iniciando a minha aplicação, provavelmente o pgAdmin tá fazendo a inicialização. E olha só que interessante estou aqui com o PGAdmin instalado no meu computador está rodando via containers mas agora ao invés de se eu tiver que rodar uma aplicação com Postgres, eu não preciso ficar instalando esse cara em todas as minhas, meus Docker Composes porque esse cara aqui já está me ajudando então as extensões elas servem para isso, elas facilitam a sua vida para que você não precise ficar lidando com esses detalhes meio bobos que você acaba ficando sempre gastando um tempo.

**[01:57]** Então, quando você vai em Manage, você pode buscar extensões, sei lá, lembra que eu estava com a do RabbitMQ? RabbitMQ aqui para mim? Então, o que acontece? Essas extensões, ele mostra aqui o RabbitMQ. Se eu quiser, eu instalo. E agora ele vai instalar o RabbitMQ para mim. E daí, nessa instalação do RabbitMQ, eu já tenho ele aqui funcionando e eu posso utilizar ele com todos os meus containers, com todos os meus projetos. Posso acessar a administração do RabbitMQ por aqui. O RabbitMQ, se eu não me engano, ele tem uma coisa chata, que aqui o meu tema está dark, mas o RabbitMQ, o tema dele é white. Então, daí ele fica meio esquisitão aqui. Ele fica meio feião. Eu acho que a própria interface do RabbitMQ, mas daí você se organiza com os temas. O fato é que eu dei um clique, eu tenho o RabbitMQ que eu posso sair utilizando ele agora e bastou eu entrar no Docker Desktop, eu já consigo navegar com esses caras aqui. Outra coisa interessante é que você pode criar a sua própria extensão e subir, né?

**[03:00]** Ele tem um tutorial de como você faz isso, tá? A Docker Extension Initial, ele vai gerar os arquivos, você tem que manjar um pouco de front-end, ele tem alguns vídeos de tutoriais, mas se você quiser em algum momento ter a curiosidade, você mesmo pode chegar e criar as suas próprias extensões. Fechou? Então, galera, assim, tem muita coisa bacana aqui no Docker Desktop. Vale a pena você olhar. Para a gente finalizar com chave de ouro, no próximo vídeo nós vamos falar sobre a parte de configurações. E essa é uma das partes mais importantes para você conseguir trabalhar com o Docker Desktop também. Um abraço.

---

← [Docker Scout](../m10-docker-desktop/f402-m10-a05-docker-scout.md) · [Configurações avançadas](../m10-docker-desktop/f402-m10-a07-configuracoes-avancadas.md) →
