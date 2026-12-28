---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 9
titulo: "Networks e host.docker.internal - parte 2"
duracao: "12:09"
status: transcrita
conteudo_id: 14693
video_id: "a0218215-61ca-4ce0-95d7-7a1fb4b0c420"
temas: []
---

# Networks e host.docker.internal - parte 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Networks e host.docker.internal - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a08-networks-e-host-docker-internal-parte-1.md) · [Includes](../m04-compose-para-desenvolvimento/f403-m04-a10-includes.md) →

## Transcrição revisada pela plataforma

Continuamos a acessar aqui o nosso Docker para desenvolvimento. Agora nós vamos aplicar o que foi exposto na última aula sobre o endereço que permitirá que os containers acessem qualquer outro container ou qualquer aplicação da máquina que esteja rodando em qualquer porta, sem a necessidade de configurar aquelas networks. A ideia é justamente simplificar essa comunicação, o que será muito útil para o desenvolvimento, pois frequentemente será necessário comunicar com alguma coisa e, quanto mais fácil for, melhor.

Vamos imaginar que temos a nossa máquina, com os containers rodando sobre uma rede do Docker 1, e outros containers rodando sobre a rede 2, além de uma aplicação da máquina, que está representada nessa faixa cinza. Não utilizaremos mais essas networks; passaremos a utilizar um endereço denominado host docker interno. Na verdade, esse nome poderia ser qualquer outro, pois a comunidade adota esse termo. Esse conceito pode ser encontrado em qualquer pesquisa.

Como funcionará essa abordagem? Realizaremos a configuração do host docker interno no arquivo etc/hosts da máquina. No Windows, o caminho não é exatamente esse; no Mac e no Linux, utiliza-se esse caminho, enquanto no Windows o arquivo se encontra na pasta system32. O arquivo etc/hosts contém uma tabela de roteamento, com nomes e IPs. Quando esse nome for digitado no browser, antes de sair da máquina para o provedor de internet, ele será redirecionado para o IP correspondente. Por exemplo, se for configurado algo como google.com.br apontando para 127.0.1, ao acessar google.com.br, o redirecionamento ocorrerá para o localhost, impedindo o acesso real ao Google.

No host, será configurado o host docker interno. E, dentro de cada container, a mesma configuração será aplicada, embora se utilize localhost. Dentro de cada container, a configuração será feita, por exemplo, com o endereço 172.1701 host docker interno. Esse endereço é exatamente esse, sendo que o “P” pode variar. O que isso significa? Trata-se do gateway da rede do Docker. Quando o container precisa acessar a internet, não há um roteador externo, mas sim o gateway, que intercepta as requisições e as encaminha para o provedor. Portanto, o gateway da rede do Docker é utilizado para sair da rede para a internet, sendo normalmente o endereço da rede do gateway do Docker, embora esse endereço possa variar. Há uma forma mais eficiente de configurar essa situação, que será apresentada posteriormente.

O ponto é que, quando esse container precisar acessar, por exemplo, outro container que está rodando na porta 9000, será utilizado o host docker interno. Quando for necessário acessar um host docker interno na porta 9000, esse endereço será utilizado primeiramente pelo container, que opera da mesma forma na network. Ao tentar acessar esse host do Docker interno, a consulta será feita no próprio arquivo etc/hosts do container, resultando na saída da rede do Docker para atingir a máquina. Na máquina, como não há o mesmo tabelamento, o acesso ocorrerá para o localhost.

Então, acaba que ele sai do container; há uma imagem que ilustra muito bem: ele sai do container, vai para a máquina e, em seguida, vai para o container ou para outro container que se deseja acessar. Inclusive, é possível acessar o próprio container que está na mesma rede, mas nesse caso não faz sentido, pois é mais rápido utilizar o próprio nome. Dessa forma, ao sair do container, a comunicação ocorre com a máquina e, dela, com o container ou com qualquer outra aplicação. Se for configurado o host docker interno na porta 5000 e essa aplicação estiver rodando na porta 5000 (localhost na porta 5000), o acesso ocorrerá normalmente. Assim, trata-se de um endereço comum, sem mais limitações.

A questão é que, às vezes, pode ser necessário realizar um teste de alta performance. Sair da rede do Docker para acessar a máquina implica alguns milésimos de atraso, o que deve ser considerado. Trata-se de entender o que ocorre por debaixo dos panos no Docker Compose. A configuração deve ser feita no arquivo /etc/hosts do container, e, posteriormente, na máquina que se comunica. A questão da network ficará comentada apenas por motivos didáticos.

A seguir, será configurado um extra host, opção que também funciona no Docker Run. Basicamente, todas as opções disponíveis no Docker Compose funcionam também com o Docker, sendo executadas diretamente com a opção add host. Em extra host, são inseridos os dados que irão para o /etc/hosts. Aqui, a ordem é invertida, pois o formato é IP seguido do nome. Para evitar a inserção do endereço 172.17.0.1, utiliza-se o host gateway, uma palavrinha que o Docker usa para inserir o IP do gateway, o qual pode variar conforme o uso do docker compose.

Após essa configuração, o external API foi comentado, pois ele pode utilizar sua própria rede; dessa forma, não é mais necessário. Em seguida, o docker compose foi executado, demonstrando a questão da rede: há uma rede sobrando que não foi removida, e, se o container não encontrar o endereço, acusará erro, mas, uma vez encontrado, o container será executado. Ao entrar no container do Node, é possível verificar o arquivo /etc/hosts, confirmando que a configuração foi realizada corretamente.

Posteriormente, o container foi parado e reiniciado, sendo que o health check do banco de dados ocasionou um breve atraso. Após alguns segundos, a operação foi concluída com sucesso.

Então, cat /etc/hosts. Então, está vendo que o IP mudou? O IP do gateway do Docker está sendo justamente esse aqui. Toda vez que o meu container acessar host.docker.internal, vai bater nesse IP, vai sair na máquina, vai lá para o sistema operacional e depois volta novamente para o localhost.

E, o que você vai fazer no seu sistema operacional? Isso é importante. Se você estiver no Mac ou Linux, eu vou deixar aqui comentado para host.docker.internal. Você vai editar o /etc/hosts e colocar aqui embaixo: 127.0.0.1 host.docker.internal.

Para o caso do Windows, é diferente, porque o caminho é esse aqui: C:\Windows\System32\drivers\etc\hosts, que fica lá no C:. Não edite o /etc/hosts do WSL2, não é nele.

E um detalhe importante sobre o Docker Desktop. Deixa eu até abrir ele aqui. Quando você fizer essa configuração, faça o restart, se você estiver usando o Docker Desktop. E, no caso do Docker Engine também, faça o restart do seu serviço.

Inclusive, o que aconteceu com o meu Docker Desktop? Quebrou aqui. Agora apareceu. E você faz um restart. Chega aqui. Aqui é um pouquinho menor. Tem um restart aqui embaixo que não está aparecendo. Você faz o restart para poder funcionar.

Dessa forma, agora eu consigo chegar aqui e fazer um host.docker.internal. Então, vamos fazer um npm start. Vamos rodar aqui, colocar o chão na porta 3000 barra external API.

Estão aí os dados. Nossa API está rodando na porta 9000. Coloquei, acho que é /products. É /products. Está rodando normalmente. Agora não tem limitação.

Como eu falei, isso serve também para aplicações que não estão rodando em container. Se você tiver a aplicação rodando no próprio WSL, que tem o caso do WSL rodando no Windows, ou rodando no Linux, rodando no Mac, lá na porta XPTO da vida, você coloca esse endereço aqui dessa mesma forma e ela vai conseguir acessar, segundo o que a gente já viu aqui.

Mas isso aqui é muito mais simples, porque você vai ter que mexer apenas no container que precisa se comunicar com a external API e não vai precisar fazer mais nada. Somente aqui. Somente nesses carinhas. Não tem que ficar mudando todos os containers.

Então, vamos continuar nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos a acessar aqui o nosso Docker para desenvolvimento. Agora nós vamos aplicar o que eu falei na última aula sobre o endereço que todo mundo vai conseguir acessar, os containers vão conseguir acessar qualquer outro container ou qualquer aplicação da máquina que esteja rodando em qualquer porta que seja, sem que a gente tenha que ficar configurando aquelas networks ali. A ideia é justamente simplificar isso, e isso vai ser muito útil para desenvolvimento. O tempo inteiro você vai precisar comunicar com alguma coisa, e quanto mais fácil for, isso vai ser melhor. Então, bora aqui para esse desenho? Então vamos imaginar que a gente tem a nossa máquina, e aí tem os containers rodando ali sobre uma rede do Docker 1, e tem outros containers rodando sobre a rede 2, e você tem ainda uma aplicação da sua máquina, que ela está nessa faixa cinza aqui.

**[00:56]** Então nós não vamos mais utilizar essas networks, nós vamos acabar utilizando um endereço chamado de host docker interno. Na verdade isso aqui poderia ser qualquer coisa. É porque a comunidade usa dessa forma aqui. Você vai encontrar isso aí em qualquer pesquisa que você tiver. Então, como que vai funcionar essa história aqui? A gente vai fazer essa configuração do host docker interno no etc barra hosts da nossa máquina. É claro que se for no Windows, não está exatamente nesse caminho aqui. No Mac, no Linux, está. No Windows está lá dentro da system32. Mas quando você tem o etc barra hosts da sua máquina, ele tem uma tabela de roteamento, de nomes e IP.

**[01:42]** Você tem o IP e o nome do endereço. Então quando eu digitar esse nome aqui no meu browser, antes de sair da máquina e for lá para o provedor de internet, ele vai mudar para tal IP. Então se eu colocar alguma coisa tipo google.com.br e aqui 127.0.1, se eu acessar na minha máquina 127.0.1 ou localhost na porta 9000, ou melhor, se eu acessar google.com.br, ele vai redirecionar ali para o localhost. Vai ser isso que vai acontecer. Ele não vai acessar o Google mais. Então, no nosso host, a gente vai colocar aqui host docker interno.

**[02:35]** E aí dentro de cada container nós vamos fazer a mesma coisa, porém eu vou colocar aqui localhost. Dentro de cada container, a gente vai fazer assim. 172.1701 host docker interno. Vai ser exatamente esse endereço. Vou puxar esse container para baixo aqui. Tá. Na verdade, esse P aqui pode variar. O que significa isso?

**[03:22]** Esse aqui é o gateway da rede do Docker. Então, quando o seu container precisa acessar a internet, quando você precisa acessar a internet, você não tem o seu roteador, que é o gateway, que vai interceptar tudo e vai mandar lá para o seu provedor? Pois é. Então, tem o gateway da rede do Docker aqui. Para sair dessa rede para a internet, ele vai precisar bater nesse endereço, que é normalmente o endereço da rede do gate do docker. Mas esse endereço pode mudar. Tem uma forma mais eficiente de configurar isso, a gente vai ver isso daqui a pouco. Mas o ponto é que quando esse container precisar acessar, por exemplo, o outro container que está rodando na porta 9000, então eu coloco host docker interno, na verdade deixa eu mudar isso aqui.

**[04:10]** Quando ele precisar acessar aqui um host docker interno na porta 9000, Então, esse endereço vai ser usado primeiramente por quem? Aqui pelo container. O container tem o mesmo modo os operantes da network. Então, quando ele tentar acessar esse host do Docker interno, vai estar lá no etc barra hosts dele. Então, vai acabar saindo da rede do Docker e vai bater na máquina.

**[04:58]** Na máquina, nós não temos o nosso tabelamento também, então vai para o local host. Então, acaba que ele sai do container tem uma imagem que ilustra muito bem ele sai do container vai pra máquina e vai lá pro container, pro outro container que eu quero acessar, inclusive dá até pra acessar o próprio container que tá na mesma rede mas aí não tem sentido porque é mais rápido colocar o próprio nome aqui. Então, você sai do container, vai para a máquina e vai lá para o container ou vai para uma outra aplicação qualquer, não importa agora. Se você colocar host docker interno na porta 5000 e essa aplicação aqui está rodando na porta 5000, a localhost na porta 5000 e essa aplicação aqui ela está rodando na porta 5000, a localhost na porta 5000, então vou conseguir acessar. Então é um endereço comum e todo mundo vai ter acesso, não tem mais limitações. A questão é que às vezes você pode estar numa situação que você precisa fazer um teste de alta performance, obviamente, sair da rede do Docker, vai para a sua máquina, tem ali uns milésimos acrescentados, então, a gente tem que ter consciência disso.

**[06:17]** Mas isso vai ser algo muito específico, né? Mas a questão é entender o que está acontecendo por debaixo dos panos. Como que isso funciona aqui, então, no nosso Docker Compose, tá? acontecendo por debaixo dos panos. Como que isso funciona aqui então no nosso Docker Compose? Eu só preciso fazer essa configuração no etc barra host do container, primeiro, depois a gente faz na máquina, em quem vai se comunicar? Então, é aqui. Eu vou deixar comentada a questão da network apenas pela questão didática aqui. Então, nós vamos colocar um extra host, e essa opção de extra host também funciona no Docker Run, tá? Basicamente, todas as opções que tem no Docker Compose funcionam lá também com o Docker, não é o que a gente está querendo executar diretamente lá, aí chama add host, o que eu vou fazer aqui. Então, em extra host, a gente coloca tudo que vai lá para o etc hosts.

**[07:08]** E aqui é o contrário, porque eu falei que é IP mais o nome, aí aqui acaba se invertendo. Então, para não ter que colocar aqui o 172.17.0.1, a gente coloca esse host gateway, que é uma palavrinha mágica que o Docker vai usar para poder colocar o IP aqui do gateway, que esse IP pode ser ainda mais utilizando o docker compose ele pode ser totalmente diferente então show de bola vamos parar, na verdade aqui o external API eu não inclusive o external API eu comentei eu posso comentar essa parte aqui ele pode usar a rede dele agora não preciso mais inclusive o external api eu comentei eu posso comentar essa parte aqui ó ele pode usar a rede dele agora não preciso mais então vamos subir aqui e agora vem o nosso docker composto como mudou é tem a questão da rede aqui tem uma rede sobrando que eu deixei de tirar.

**[08:06]** Aqui. Está vendo que ele acusa quando ele não encontra, né? Pronto, ele vai rodar aqui o container. E aí eu posso entrar no container do Node. Ele está rodando agora. Eu vou fazer um catch em barra etc barra hosts. Eu fiz no lugar correto... Não, eu col fazer um cat em barra etc barra hosts é eu fiz no lugar correto não, eu coloquei no banco de dados eu não tinha visto então na verdade é aqui beleza então vamos parar o container aqui novamente e fazer um up demora um segundinho porque eu tenho o health check lá do banco Então vamos parar o container aqui novamente e fazer um up. Demora uns segundinhos porque eu tenho o health check lá do banco, né? Pronto. Então, cat etc hosts.

**[08:56]** Então tá vendo que o IP mudou? O IP do gate do docker tá sendo justamente esse aqui. Então, toda vez que o meu container acessar host docker interno vai bater nesse IP, vai sair na máquina e aí vai lá para o sistema operacional e aí ele volta de novo para o localhost. Aí o que você vai fazer no seu sistema operacional? Isso é importante. Se você estiver, aí eu vou deixar aqui comentado né para host docker interno se você tiver no mac ou linux você vai editar o barra etc barra host e colocar vou colocar aqui embaixo 127 001 host docker interno.

**[09:46]** Para o caso do Windows, é diferente, porque o caminho dele é esse aqui. 62 drivers etc hosts, fica lá no C2.0.0.1 Não edite o etc.hosts do WSL2, não é nele. E um detalhe importante sobre o Docker Desktop, deixa eu até abrir ele aqui, quando você fizer essa configuração, faça o restart, se você estiver usando ele. E no caso do docker engine também, faça o restart do seu serviço. Inclusive, o que aconteceu com o meu docker desktop? Que bichô aqui. Agora apareceu. Aí você faz um restart, chega aqui, né? Aqui, né? É um pouquinho menor.

**[10:35]** Tem um restart aqui embaixo que não está aparecendo. Você faz o restart para poder funcionar. Então, dessa forma agora, eu consigo chegar aqui, então então e fazer um host docker internal. Então vamos fazer um npm start. Vamos rodar aqui, colocar o chão na porta 3000 barra external API. Então está aí os dados, né? Nossa API está rodando na porta 9000. Coloquei, acho que é barra products. É barra products. Está rodando normalmente. Então, agora não tem limitação. Como eu falei, isso serve também para aplicações que não estão rodando em container. Se você tiver a aplicação aí rodando aqui no próprio WSL, que tem o caso do WSL rodando no Windows, ou rodando no Linux, rodando no Mac, lá na porta XPTO da vida, aí você coloca esse endereço aqui dessa mesma forma e ela vai conseguir acessar segundo o que a gente já viu aqui.

**[11:43]** endereço aqui dessa mesma forma, e ela vai conseguir acessar segundo o que a gente já viu aqui. Mas isso aqui é muito mais simples, porque você vai ter que mexer apenas no seu container que precisa se comunicar no external API e não tiver que fazer nada. Somente aqui. Somente nesses carinhas. Não tem que ficar mudando todos os containers. Enfim. Show de bola, pessoal. Então, vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Networks e host.docker.internal - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a08-networks-e-host-docker-internal-parte-1.md) · [Includes](../m04-compose-para-desenvolvimento/f403-m04-a10-includes.md) →
