---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 3
titulo: "Fazendo build de nossa aplicação"
duracao: "08:38"
status: transcrita
conteudo_id: 14646
video_id: "393765f2-d1aa-450a-bc8c-987be20b230f"
temas: []
---

# Fazendo build de nossa aplicação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Criando os primeiros serviços](../m09-compose/f402-m09-a02-criando-os-primeiros-servicos.md) · [Dependências e builds específicos](../m09-compose/f402-m09-a04-dependencias-e-builds-especificos.md) →

## Transcrição revisada pela plataforma

Agora que já deu para pegar a ideia geral, vamos explorar com mais detalhes alguns aspectos do Docker Compose.

Primeiramente, vamos imaginar que agora desejo acessar a porta do meu Nginx. Para isso, é necessário exportá-la de modo a poder acessá-la de algum lugar. Assim, o que posso fazer é utilizar "Portes" para mapear as portas. Embora seja possível mapear várias portas, neste caso do Nginx, desejo mapear apenas a porta 8080 para a porta 80 do meu container.

Em seguida, executo o comando docker-compose-app-d e, como resultado, ele reinicia e recria o container. Ao executar um comando como curl localhost:8080, comprovo que o Nginx está funcionando. Assim, já aprendemos a trabalhar com portas de forma prática.

Além disso, há muitos outros recursos disponíveis além do mapeamento de portas. Podemos trabalhar com variáveis de ambiente, rede, volume, bind mounts, entre outros, permitindo praticamente qualquer configuração necessária.

Por exemplo, se eu quiser fazer um bind mount da minha máquina para o arquivo do Nginx, basta inserir na seção volumes que possuo uma pasta do meu computador chamada Nginx, a qual será mapeada para /usr/share/nginx/html. É importante incluir o "./" para indicar que se trata de um bind mount, pois aqui poderia ser colocado um volume. Essa pasta pode ser chamada de Nginx HTML para facilitar a identificação.

Após subir novamente o serviço, o Nginx é recriado. Ao verificar na pasta do Docker Compose, confirmo que a pasta Nginx HTML está presente. Contudo, ao realizar um curl para localhost:8080, recebo a mensagem "forbidden", pois a pasta está montada mas não contém nenhum arquivo. Dessa forma, se eu criar um index.html nessa pasta com o conteúdo "Hello World" e executar o curl novamente, o conteúdo é exibido corretamente.

Isso demonstra que a produtividade no dia a dia melhora consideravelmente com o Docker Compose. Com o bind mount configurado, posso compartilhar uma pasta do servidor web com meu computador, mantendo meu projeto sempre atualizado e facilitando o desenvolvimento.

Além disso, posso realizar outras operações interessantes. Por exemplo, pegarei uma aplicação simples que desenvolvi em Node.js, conhecida como Node Network. Copio toda a aplicação e a insiro dentro do Docker Compose, criando uma pasta chamada "Node" e colando todo o conteúdo nela. Dessa forma, mantenho, por enquanto, a parte de conexão com o MongoDB, demonstrando a flexibilidade e o potencial do Docker Compose na organização e automação dos meus serviços.

Então, o que vamos fazer aqui é o seguinte: eu tenho o meu Dockerfile, que chama o index.js e faz a conexão com o Mongo para mim. Contudo, há uma reserva: essa conexão está usando o nome DB, enquanto o Docker Compose define o nome do serviço como Mongo. Portanto, vou alterar para que o nome do serviço seja consistente.

Em seguida, precisamos rodar a aplicação Node dentro do Docker Compose. Para isso, defino um serviço chamado Node App e crio uma pasta, chamada build, onde informo que o Dockerfile está localizado na pasta node. Se o Dockerfile estivesse na mesma raiz do docker-compose, bastaria colocar um ponto. Quando não quero utilizar uma imagem pré-existente, utilizo a diretiva build para indicar o local do Dockerfile.

Com essa configuração, ao subir a aplicação, ela realizará o build automático sempre que necessário. Para testar, executo o comando docker-compose up -d, que inicia o build da aplicação. Em seguida, verifico com docker-compose-ps se a aplicação Node-App está funcionando e se ela se conecta corretamente ao MongoDB. Ao conferir os logs com docker-compose (por exemplo, docker-compose logs Node-App), observo a mensagem "connected to MongoDB". Essa integração demonstra um nível elevado de produtividade, pois o sistema realiza automaticamente o build e gerencia tudo o que precisamos.

Um ponto importante é a atualização da aplicação. Ao modificar o index.js e inserir um asterisco na frente do MongoDB, e em seguida executar novamente docker-compose up -d, a alteração não é refletida imediatamente. Isso ocorre porque o Docker Compose nem sempre identifica automaticamente as mudanças. Em situações assim, é necessário forçar o rebuild do NodeApp com o comando docker-compose up -d, o que fará com que a alteração seja aplicada na próxima execução.

Com isso, vimos que é possível trabalhar com mapeamento de portas, build local utilizando o Dockerfile, comunicação entre containers, publicação de portas e bind mounts. No próximo vídeo, abordaremos outros recursos. Vamos seguir em frente!

## Transcrição

**[00:00]** Bom, pessoal, agora que já deu para pegar a ideia, né? Como que a coisa começa ficando, fica mais fácil para a gente trabalhar, nós vamos começar a brincar um pouquinho mais com alguns aspectos aqui do Docker Compose, tá? Então, vamos lá. Primeira coisa é, vamos imaginar que agora eu quero poder acessar a porta do meu Nginx. Como é que eu posso fazer isso? Eu preciso de alguma forma exportar isso para que eu consiga acessar essa porta de algum lugar. Então o que eu posso chegar aqui e colocar? Portes. E aqui eu posso fazer o mapeamento das portas. Eu posso mapear várias portas, inclusive. Nesse caso do Nginx, eu só quero mapear das portas. E eu posso mapear várias portas, inclusive, tá? Nesse caso do Nginx, eu só quero mapear a minha 8080 apontando para a 80 do meu container.

**[00:54]** Nesse caso agora, eu vou dar um docker-compose-app-d e olha só o que ele vai fazer. Ele vai restartar e recriar esse cara aqui. Se eu der agora um curl localhost 2.8080, você vai ver que o meu Nginx já está funcionando. Então, a gente já aprendeu a trabalhar aqui com portas. Olha só, galera, é muito mais fácil, né? Dá para perceber que as coisas são muito mais fáceis quando a gente trabalha dessa forma. Mas a gente tem muitos outros recursos sem ser a parte de portas. Lembra quando a gente estava falando de variável de ambiente, por exemplo? Então, variáveis de ambiente, a gente pode trabalhar. A gente pode trabalhar com rede, a gente pode trabalhar com volume, a gente pode fazer bind mounts, a gente consegue fazer basicamente o que a gente quiser.

**[01:40]** Olha só que interessante. Vamos imaginar agora que eu quero fazer aquele bind mount da minha máquina para o arquivo do meu querido Nginx aqui. Então, simplesmente, eu posso fazer assim. Eu vou colocar aqui volumes. E nos volumes aqui eu vou colocar que eu tenho uma pasta do meu computador chamado Nginx, e ela vai apontar para a barra USR, share Nginx barra HTML, tá? Vou chamar esse cara aqui de HTML, ponto barra HTML. É importante, tá, ter o ponto barra para ele saber que é um bind mount, beleza? Isso aí é importante mesmo, porque aqui você pode colocar um volume também, caso você queira. Beleza? Então eu vou chamar isso aqui de Nginx HTML, só para a gente saber.

**[02:31]** Vamos subir de novo o serviço. Ele recriou o Nginx, você percebeu agora aqui. Se eu for agora aqui na minha pasta do meu Docker Compose, você vai ver que eu tenho o meu Nginx HTML. Deixa eu dar um curl aqui, curl. Local host 2.8080. E aqui eu estou recebendo forbidden. Por quê? Porque ele fez a montagem dessa pasta, mas não tem nenhum arquivo dentro dessa pasta. Então significa que se eu criar agora o meu index.html aqui, né? E criar qualquer coisa aqui noshtml aqui, né? E criar qualquer coisa aqui nos meus documentos, né? Vou colocar aqui, ó. Hello World aqui. Vou rodar novamente o curl e agora eu já tenho o meu Hello World. Então já dá pra perceber que a produtividade do dia a dia ela já melhora bastante com o Docker Compose.

**[03:24]** Porque eu já fiz o meu bind mount aqui, estou super feliz, já estou compartilhando uma pasta de um servidor web com o meu computador, meu projeto já poderia estar aí, e eu também estou aí super feliz, contente e tudo mais. Mas, além disso, eu ainda consigo fazer algumas coisas bem interessantes. Eu vou dar um exemplo aqui para vocês. Preste bem atenção e olha que bacana isso aqui. Eu vou pegar uma aplicação aqui minha que eu fiz aqui com o Node.js. Deixa eu tentar pegar uma bem simples. Aquela meio Node Network, né? Então, eu vou fazer o seguinte. Eu vou copiar toda essa aplicação, e eu vou chegar aqui dentro, e eu vou, deixa eu só pensar a melhor forma de eu fazer isso, e eu vou colar ela aqui mesmo dentro do Docker Compose.

**[04:20]** Eu vou criar uma pastinha aqui chamada de Node, tá? E dentro dessa pasta Node eu vou colar todo esse conteúdo aqui dentro. Bacana? Então tem todo o meu conteúdo ali que a gente fez e eu vou deixar aqui a parte de conexão com o MongoDB nesse momento. Beleza? Então, o que a gente vai fazer aqui? Eu tenho o meu Dockerfile, que ele vai chamar o index.js, que vai fazer a conexão com o Mongo aqui para mim. Mas, eu tenho algumas reservas aqui. Por quê? Porque essa minha conexão aqui tá chamando de DB. O meu Docker Compose tá falando que o nome do meu serviço aqui é Mongo. Então, o que eu vou fazer? Eu vou colocar aqui Mongo, vou chegar aqui e vou mudar aqui pra Mongo também com o nome do meu serviço. Feito isso, como que eu consigo rodar a minha aplicação Node aqui dentro desse cara do Docker Compose?

**[05:11]** Então, isso que é uma coisa bem interessante. Olha só que legal. Eu posso colocar aqui, vou colocar Node App como serviço, e aí eu consigo criar uma pastinha uma pastinha não, chamado de build, e aqui dentro desse build, eu vou falar que o meu docker file está dentro da pasta node aqui pra mim se o meu docker file tivesse na mesma raiz do meu docker compose eu ia colocar apenas ponto então, quando eu não quero tá, quando eu não quero, tá? Quando eu não quero utilizar imagem, eu coloco o build e eu falo aqui aonde está o meu Docker file.

**[05:57]** Feito isso, na hora que eu subir essa minha aplicação, simplesmente ela vai funcionar aqui pra mim. Porque ela vai fazer toda vez, o quê? Aquele Docker Build automático pra gente. Vamos fazer um teste aqui pra ver se esse cara funciona. Então, vamos lá aqui. Um Docker Compose App menos D. Perceba agora que ele tá fazendo o Build da aplicação pra mim. Legal? E agora eu vou ter um docker-compose-ps com a minha aplicação Node-App aqui funcionando. Será que ela vai conseguir realmente se conectar com o MongoDB? Então vamos lá. Eu vou dar um docker-compose. Eu acho que é logs, né? Node-App.

**[06:44]** E olha só que ele trouxe aqui pra mim connected to MongoDB então isso aqui pra gente, galera, assim é outro nível de produtividade porque ele já faz o build, ele já trabalha e ele já faz tudo que a gente precisa uma coisa interessante também é o seguinte, preste bem atenção agora, eu vou chegar nessa minha aplicação em Node cadê o meu index.js Uma coisa interessante também é o seguinte, preste bem atenção agora. Eu vou chegar nessa minha aplicação em Node, cadê o meu index.js, e eu vou colocar um asterisco aqui na frente do MongoDB. Eu vou rodar novamente um docker-compose-app-d. Vamos ver o que acontece? Ele não mudou. Concorda comigo? Se eu dar um docker logs aqui no node app, você vai ver que isso aqui não refletiu em nada.

**[07:30]** Por que não refletiu no final das contas? Porque quando o docker compose, ele roda, não necessariamente ele consegue, às vezes, identificar que houve alteração. Se ele identificaifica de alguma forma, ele vai fazer o build, mas na maioria das vezes você vai ter que forçar ele gerar o build de novo. Como que você faz isso? docker compose app-d . Aí você vai forçar ele refazer o build do nosso NodeApp aqui pra mim. E aí ele vai fazer o build novamente desse cara. Aí provavelmente quando a gente acessar, a gente vai ver aquela alteração ali em efeito. Então vou colocar aqui LogNodeApp e agora a gente consegue ver o asterisco. O asterisco não.

**[08:16]** O exclamação. Beleza? Então aqui a gente já viu algumas coisas. A gente já trabalhou com porta, a gente já conseguiu fazer o build local, só com o Dockerfile, a gente conseguiu também entender essa comunicação entre os containers, publicação de portas e o bind mount, né? Próximo vídeo a gente vai seguindo com outros recursos. Vamos nessa!

---

← [Criando os primeiros serviços](../m09-compose/f402-m09-a02-criando-os-primeiros-servicos.md) · [Dependências e builds específicos](../m09-compose/f402-m09-a04-dependencias-e-builds-especificos.md) →
