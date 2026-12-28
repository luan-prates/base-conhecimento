---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Docker Desktop"
aula: 2
titulo: "Gerenciamento e analise de imagens"
duracao: "07:48"
status: transcrita
conteudo_id: 14656
video_id: "ef821141-bb90-459c-ba96-82d2de0301e5"
temas: []
---

# Gerenciamento e analise de imagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Docker Desktop](f402-m10-docker-desktop.md)

← [Introdução ao Docker Desktop e Containers](../m10-docker-desktop/f402-m10-a01-introducao-ao-docker-desktop-e-containers.md) · [Volumes](../m10-docker-desktop/f402-m10-a03-volumes.md) →

## Transcrição revisada pela plataforma

E agora voltando aqui, nós vimos um pouco sobre esse gerenciamento de containers e agora chegou a uma parte bem importante na minha opinião, que é a parte de imagens. Uma das coisas que mais faz perdermos oportunidades de ver como está a nossa performance – não a performance de velocidade, mas como estamos organizando as nossas aplicações, tanto em relação à utilização quanto à segurança – é a parte de imagens. E a visão que o Docker Desktop nos dá é absolutamente fantástica; somente por linha de comando não conseguiríamos ter esse tipo de visão.

Quando você clica em imagens, percebe algumas coisas interessantes. A primeira é: quais são as imagens que você tem no seu computador? As imagens que estão em verdinho indicam que estão em uso, o que é bem importante, pois às vezes queremos limpar imagens do computador e entender como as coisas estão acontecendo, sem saber se há algo que está sendo utilizado ou não.

Uma vez que você faz login no Docker – não estou fazendo aqui – você também consegue ter acesso às imagens do Docker Hub, seja as suas imagens ou outras imagens. Isso facilita muito a vida, evitando que você tenha que navegar em vários lugares.

Há também uma possibilidade de iniciar um novo container por aqui (confesso que não uso, mas é interessante que você saiba). Você clica no botão de play, que oferece a opção de rodar um novo container com essa imagem; nesse momento, se desejar, você pode, por exemplo, configurar um volume, definir variável de ambiente, escolher o nome do container, especificar quais portas ele pode expor ou qualquer outra configuração. Além disso, você pode deletar a imagem ou acessar outras ações relacionadas a ela. 

Uma das ações, obviamente, é baixar a imagem. Quando você clica no nome da imagem, por exemplo, Nginx, a experiência muda. Isso porque, nessa parte, você tem uma visão estrutural fantástica da imagem. Toda imagem utilizada possui um "from" no início, indicando que ela é baseada em uma imagem existente. Assim, o Docker Desktop mostra a hierarquia das imagens. Por exemplo, a imagem do Nginx que estamos utilizando vem a partir de uma imagem Debian 12 Slim ou 12.8 Slim, ou exibe o Digest dela. Isso já traz uma ideia de onde a imagem foi originada. Sempre que usamos um "from Nginx", sabemos que ela está vindo dessa base.

Além disso, é possível ver os layers que compõem as imagens. O mais interessante é que os layers superiores e inferiores aparecem organizados, incluindo Add Root, Semi Debashe, as Labels, as variáveis de ambiente, os Runs que definem o usuário, o Entry Point, entre outros. Assim, é possível visualizar a quantidade de layers que compõem, por exemplo, a imagem do Indie Next. Se você clicar na imagem superior, que é a imagem pai, consegue ver os layers dessa imagem pai.

Outra informação interessante é que as imagens com um escudinho vermelho indicam que aquele layer possui vulnerabilidade de segurança; os que aparecem em verdinho não têm vulnerabilidade, e os que aparecem em amarelo possuem vulnerabilidade de baixa intensidade, ou baixa severidade.

Então, isso aqui é muito interessante, porque, normalmente, a gente só descobre esses problemas quando a nossa aplicação já está no ar, passando por sonares e scanners, e asim ponto. Aqui, o loop de desenvolvimento é bem mais rápido, já que o próprio dev começa a notar essas questões antes mesmo de subir o código no repositório.

Nesse caso, a imagem em questão é a principal do Debian, a 12 Slim. Se você for na imagem do Nginx, ela mostra que, apesar de ser baseada na imagem do Debian, é essa imagem que estamos utilizando. O mais interessante é que ela exibe a quantidade de pacotes instalados. Além disso, é possível ver a quantidade de vulnerabilidades classificadas por severidade, como crítica, alto risco, médio risco, baixo risco e aquelas em que não é possível verificar o nível de risco.

Ao clicar em "vulnerabilidades", você começa a entender de onde vêm esses problemas. Por exemplo, ao selecionar essa opção, o sistema informa que a imagem está registrada em um banco de vulnerabilidades. Não entrarei em detalhes, mas vale destacar que tudo isso vem do Docker Scout, recurso disponível no Docker Desktop.

O que considero mais interessante nessa área de imagens é que, além de executar, remover e gerenciar as imagens, você pode ver detalhes dos layers, como a segurança de cada camada e quais pacotes estão causando problemas. Quando chegarmos à parte do Docker Scout, vamos explorar mais a fundo os pacotes, pois ele fornece informações importantes que podem ser usadas para corrigir sua imagem, se necessário.

Essa é a ideia básica para trabalhar com imagens: é possível realizar diversas operações. O objetivo aqui é mostrar as possibilidades disponíveis no dia a dia e as grandes vantagens de usar o Docker Desktop.

## Transcrição

**[00:00]** Bom pessoal, e agora voltando aqui, a gente viu um pouco sobre esse gerenciamento de containers e agora chegou a uma parte bem importante na minha opinião, que é a parte de imagens. Uma das coisas que mais faz a gente perder oportunidades de ver como é que está a nossa performance, não performance de velocidade, mas como que a gente está organizando as nossas aplicações, mesmo em relação à utilização, mesmo em relação à segurança, é a parte de imagens, tá? E a visão que o Docker Desktop aqui nos dá é uma visão absolutamente fantástica e sem dúvidas, assim, somente por linha de comando a gente não conseguiria ter esse tipo de visão.

**[00:47]** Então quando você clica aqui em imagens, você vai perceber algumas coisas interessantes. Primeira coisa aqui é, quais são as imagens que você tem no seu computador, tá? As imagens que estão em verdinho aqui são imagens que estão em uso, ou seja, isso aqui é bem importante porque às vezes a gente quer limpar imagens do nosso computador, a gente quer entender como as coisas estão acontecendo e a gente nem sabe se a gente tem alguma coisa que está sendo utilizada ou não. Mas até então, maravilha. Uma coisa interessante é que uma vez que você faz o login, né, no Docker, não estou fazendo aqui, você também consegue ter acesso às imagens do Docker Hub, às suas imagens ou outras imagens também. Então, isso aqui facilita muito a vida para você não ter que ficar navegando em muitos lugares.

**[01:33]** Agora, tem algumas coisas bem interessantes que é o seguinte, você pode, tá? Eu assumo para vocês, eu não uso esse recurso, mas somente para você saber que tem essa possibilidade de iniciar um novo container por aqui. Você clica aqui nesse botão de play, ele vai falar o seguinte, rodar um novo container com essa imagem, e nesse momento, se você quiser, eu posso, por exemplo, fazer um volume, eu posso colocar variável de ambiente, eu coloco o nome do container, quais as portas que esse container pode expor ou qualquer coisa desse tipo. Beleza? Então isso aí também não tem muito segredo. Você também pode deletar essa imagem ou você pode ver algumas ações dessa imagem. E é isso que a gente vai falar um pouco aqui para você.

**[02:19]** Uma das ações, obviamente, é baixar a imagem. Mas olha só aqui que interessante. Quando eu clico no nome dela aqui, por exemplo, Nginx, quando eu entrar aqui, aí a gente começa a mudar o jogo. Por que eu estou dizendo isso? Deixa eu clicar aqui em Nginx. E por que eu estou dizendo aqui em relação a mudar o jogo? Porque aqui nessa parte, a gente consegue ter uma visão estrutural absolutamente fantástica da imagem. Por quê? Porque o negócio é o seguinte, toda imagem que a gente utiliza, ela tem o from lá no início. E esse from, a gente sempre parte do princípio que a gente vai usar a partir de uma nova imagem, de uma imagem que já existe. Então aqui ele está trazendo para a gente a hierarquia das nossas imagens.

**[03:05]** Por exemplo, essa nossa imagem que a gente tem utilizado do Nginx, ela vem a partir de uma imagem Debian 12 Slim, ou 12.8 Slim, ou aqui o Digest dela. Então, isso aqui já traz para a gente uma ideia de de onde vem a imagem que a gente está puxando. Então, toda vez que a gente dá um from Nginx, a gente sabe que ela está vindo daqui. Mas não apenas isso, pessoal. A gente consegue ver os layers que essas imagens têm. E o mais interessante é que a gente tem os layers que estão nessa imagem de cima, nessa imagem aqui também de baixo. Então, ele gruda tudo.

**[03:50]** Então, aqui, Add Root, Semi Debashe, as Labels, as variáveis de ambiente, os Runs aqui que ele está colocando para colocar o usuário, o Entry Point. Então, olha só a quantidade de layers que tem para a gente montar essa imagem do Indie Next. Então isso, galera, é muito bacana porque você consegue ter uma visão muito legal mesmo, tá? Se eu clico aqui nessa imagem aqui de cima, que é a imagem pie, eu consigo ver os layers dessa imagem pie. Agora, uma coisa também que é interessante você olhar é o seguinte, todas essas imagens que têm esse escudinho aqui vermelho, significa que esse layer em si, ele tem vulnerabilidade de segurança.

**[04:39]** Toda vez que está verdinho, não tem vulnerabilidade. Quando tem amarelinho, tem vulnerabilidade, mas ela é de baixa intensidade, né? Baixa severidade, nem sei se essa palavra existe. Então, isso aqui para a gente é bem interessante. Por quê? Porque, o que acontece, pessoal? Normalmente, a gente só começa a pegar esses tipos de problema aonde? Quando a nossa aplicação vai para o ar, quando é rodado um sonar, quando é passado por diversos scanners, e daí ponto. Aqui o loop de desenvolvimento do desenvolvedor é muito mais rápido, porque o próprio Dev começa a pegar essas coisas antes mesmo de jogar para o repositório. Então nesse caso aqui, a imagem que a gente está falando é a imagem principal do Debian, a 12 Slim.

**[05:26]** Se eu for na imagem do Nginx, aqui ele fala, ó, essa imagem do Nginx, ela é baseada na imagem do Debian, mas é essa imagem aqui que a gente está utilizando. E o mais interessante é que ele traz aqui a quantidade de pacotes instalados nessa imagem. E a parada mais legal, galera, é isso aqui. Você consegue ver aqui notas da quantidade de vulnerabilidades que existem de acordo com esse ranking. Então aqui, severidade, a parte crítica, a parte de alto risco, né, médio risco, né, baixo risco, e daí, onde ele não consegue verificar o nível de risco desse cara.

**[06:16]** Então isso aqui é bem interessante. E daí se você vem aqui nesse cara, ah, onde que tá vindo esses problemas e tudo mais? Você pode clicar em vulnerabilidades e aí você começa a entender de onde vem essas vulnerabilidades. Se eu clico esse cara aqui, ele vai falar, olha, está nesse banco aqui de vulnerabilidades. Se eu clicar aqui, a gente vai conseguir ver. Eu não quero ir muito a fundo, porque se você perceber, tudo isso que eu estou colocando aqui, ele vem através desse cara aqui chamado de Docker Scout. E o Docker Scout, ele tem aqui, especificamente aqui no Docker Desktop. Então, o que eu gosto dessa área de imagens é que, além de eu rodar imagens, remover imagens, gerenciar minhas imagens, eu ainda consigo ter detalhes dos layers das minhas imagens, como que está a segurança em cada layer e quais são os pacotes que estão instalados que estão trazendo esse tipo de coisa.

**[07:11]** Quando a gente chegar na parte do Docker Scout, a gente vai um pouco mais a fundo nessa parte de pacotes, porque tem algumas informações importantes que você mesmo consegue corrigir a sua imagem, caso haja necessidade. Fechou? Então, essa ideia básica aqui pra você conseguir trabalhar com as imagens, você pode fazer bastante coisa mas novamente eu não quero ficar aqui totalmente ensinando você dar cliques, mas eu quero trazer pra vocês as possibilidades que a gente tem no dia a dia e quais são grandes vantagens que você pode ter de utilizar aí o docker desktop fechou? então é isso aí galera

---

← [Introdução ao Docker Desktop e Containers](../m10-docker-desktop/f402-m10-a01-introducao-ao-docker-desktop-e-containers.md) · [Volumes](../m10-docker-desktop/f402-m10-a03-volumes.md) →
