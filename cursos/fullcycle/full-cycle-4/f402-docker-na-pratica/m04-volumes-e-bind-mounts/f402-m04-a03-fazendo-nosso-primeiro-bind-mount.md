---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Volumes e Bind-Mounts"
aula: 3
titulo: "Fazendo nosso primeiro bind mount"
duracao: "09:03"
status: transcrita
conteudo_id: 14607
video_id: "1abe04fe-e9ad-4f22-8aab-3212399214f8"
temas: []
---

# Fazendo nosso primeiro bind mount

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Volumes e Bind-Mounts](f402-m04-volumes-e-bind-mounts.md)

← [Bind mounts vs Volumes](../m04-volumes-e-bind-mounts/f402-m04-a02-bind-mounts-vs-volumes.md) · [Utilizando o parâmetro mount](../m04-volumes-e-bind-mounts/f402-m04-a04-utilizando-o-parametro-mount.md) →

## Transcrição revisada pela plataforma

Agora que ficou um pouco mais claro, eu acredito, a diferença de um bind mount para um volume, a gente vai começar a mexer com bind mount. Eu não queria ter saído falando de bind mount direto para vocês, para que não confundissem essa história de bind mount com volumes.

A forma mais fácil de você trabalhar com o bind mount é simplesmente usando um parâmetro -V. Então, eu vou fazer o seguinte: eu tenho no meu VS Code - Vamos colocar aqui. Eu vou criar uma pasta aqui no meu computador, chamada de my_nginx_html. Dentro dessa pasta... espere… eu criei um arquivo. Espere um pouco. Deixa eu renomear esse arquivo para index.html. E vou criar essa pasta que eu falei que eu ia criar, que é my_nginx_html. Vou jogar esse index.html aqui dentro. E eu vou colocar assim, por exemplo, content updated. 

Por que eu fiz isso? Eu vou pegar aqui o meu terminal e eu vou executar um container aqui para mim, usando um bind mount. Como funciona? Eu vou dar um docker run, como a gente já aprendeu para criar um novo container. E eu vou dar um "-d", para ele rodar detached. Vou colocar "-p" para eu poder expor a minha porta. vou colocar 8080 do meu computador para a porta 80 do meu container (8080:80).

Mas agora vem a parte legal, que é a parte da gente fazer a montagem do nosso bind mount. Eu vou dar um -V, e esse -V vai fazer o seguinte: eu vou escolher aqui a pasta do meu computador, onde vai, onde eu vou compartilhar, e também o caminho da pasta do meu container. Então, eu vou fazer o seguinte: sempre quando você for passar a pasta do seu computador, você tem que passar o caminho absoluto. Você não pode passar o caminho relativo. Ou seja, eu teria que passar, no meu caso: /users/Wesley/caminho onde eu estou aqui no meu VS Code.

Qual é o grande problema disso nesse nosso caso? O problema é que é muito grande a gente passar esse caminho completo. Então, existe um atalho muito fácil de você trabalhar para ele trazer a pasta atual que você está. E a pasta atual que eu estou é a pasta, até chegar nessa pasta aqui, SRC. Eu faço o seguinte: eu coloco “$(pwd)”. Isso funciona no Mac e Linux. No Windows o caminho é diferente, mas se você está usando o Windows, eu estou esperando que você esteja utilizando o WSL. Então, você não vai ter problema com isso. Então eu vou colocar: “(pwd)”, que é até a pasta src onde eu estou, /my_nginx_html. E agora, eu vou passar aqui “:” e vou passar a pasta onde eu quero montar isso no container.

E essa pasta vai ser, só para você saber, eu já sei disso, é o caminho onde fica gravado o arquivo index.html, que mostra o welcome to Nginx. Fica nesse caminho lá no container: usr, share/Nginx/ HTML aqui.

“src docker run -d -p 8080:80 -v $(pwd)/my_nginx_html:/usr/share/nginx/html”

Então significa que ele vai pegar o que tem dentro dessa minha pasta, My_nginx_html, e vai colocar aqui dentro dessa pasta HTML. Significa que todo o conteúdo dessa pasta vai ser montado nessa pasta aqui.

E agora eu vou passar simplesmente qual é o container, qual é a imagem que eu preciso, que é a minha imagem do Nginx. Agora que eu fiz isso, eu vou executar esse cara. Meu container está rodando. Inclusive, eu tenho dois Nginx. Deixa eu matar isso aqui na pasta 9999. Docker rm-f. Esse cara aqui, só para a gente ficar com o nosso Nginx atual que está rodando.

Agora que eu tenho isso aqui, simplesmente, o que a gente vai fazer como experiência? Eu vou dar um curl localhost:8080 e olha só o que apareceu: Content updated.

Isso significa que eu estou acessando o meu container, no Nginx, e, ao invés de eu receber aquela mensagem padrão do Nginx, eu estou recebendo a mensagem que está nesse meu arquivo HTML. Ou seja, eu estou mexendo no meu arquivo HTML e isso já está sendo refletido no meu container.

Então, vamos abrir esse arquivo HTML de novo e eu vou colocar aqui: "content updated 2". E agora eu vou rodar de novo o curl e você vai ver que o nosso Nginx está com essa pasta montada.

O mais legal de tudo isso é o seguinte: eu posso remover esse container sem nenhum medo, porque eu não vou perder os meus arquivos. Porque esses arquivos estão no meu computador. Eles estão no meu computador; eles não estão no container. Se eu entrar no container e alterar esse arquivo, ele vai ser alterado no meu computador também. Então, não tem como eu perder os arquivos dos meus projetos.

Logo, isso aqui, no mundo, quando a gente está trabalhando com desenvolvimento, é uma das coisas mais importantes, porque isso possibilita que você trabalhe em tempo real dentro de um container, mas com os arquivos dentro do seu computador, com a IDE que você está trabalhando, e você simplesmente está trabalhando tranquilamente, sem perigo de perder os arquivos. Isso é um ponto importante.

Se eu remover esse container, vamos lá: docker ps, vou remover esse container, docker rm-f; removi esse container. Perceba que o meu arquivo continua intacto aqui. Se eu criar um novo container — com docker run — o que vai acontecer? Observe que vou dar um curl. Está aqui: "content updated". Então, eu posso criar quantos containers eu quiser; se eu montar esses containers direito, fazendo o meu bind mount, eu não vou ter nenhum desses problemas.

Agora, por exemplo, observe que interessante: eu vou dar um docker ps, vou remover esse container e, agora, vou fazer exatamente o que eu fiz agora, sem o bind mount. Então, simplesmente eu vou fazer assim: “docker run --rm -d -p 8080:2.80 nginx”. Rodei meu container, agora eu vou rodar o curl. E olha só: aqui eu estou recebendo o padrão do nginx. Porque eu não fiz o meu bind mount aqui, nesse caso. Perceba que eu não fiz a minha montagem do meu bind mount. Então, isso aqui fecha o jogo para você.

Agora, uma coisa interessante é que eu não sei se você percebeu: a gente está usando o "-v" como parâmetro para a gente trabalhar e fazer o bind mount. Mas, assim, essa é a forma mais fácil e, na real, é a forma que eu recomendo no dia a dia, porque não tem muito como você errar em relação a fazer isso no nosso container. Mas existe, vamos dizer assim, como se fosse uma forma um pouco mais avançada de você fazer isso. E, dependendo da situação, você vai querer fazer. Isso é quando você passa um pouco mais de detalhes no seu bind mount. Eu vou mostrar isso para você no próximo vídeo.

## Transcrição

**[00:00]** Bom pessoal, agora que ficou um pouco mais claro, eu acredito, a diferença de um bind mount para um volume, a gente vai começar a mexer com bind mount. Eu não já queria ter saído falando de bind mount direto para vocês, para que vocês não confundissem essa história de bind mount com volumes. Então vamos lá galera, a forma mais fácil de você trabalhar ali com o bind mount, tá? A forma mais fácil de você fazer isso é simplesmente usando um parâmetro ali, menos V, tá? Então, eu vou fazer o seguinte. Olha só que interessante. Eu tenho aqui no meu VS Code, tá? Vamos colocar aqui. Eu vou criar uma pasta aqui no meu computador, tá? Chamada de my-enginex.html.

**[00:46]** Legal? Dentro dessa pasta... Opa, pera aí, eu criei um arquivo. Pera um pouquinho. Deixa eu renomear esse arquivo para index.html, tá? E vou criar essa pasta que eu falei que eu ia criar, que é my nginx underline html. Vou jogar esse index.html aqui dentro, tá? E eu vou colocar assim, por exemplo, content updated. Legal? Então, beleza. Por que que eu fiz isso? Olha só que interessante agora, pessoal. Eu vou pegar aqui o meu terminal e eu vou executar um container aqui pra mim, tá? Usando um bind mount.

**[01:32]** Como é que funciona? Eu vou dar um docker run, tá? Como a gente já aprendeu pra criar um novo container. Aí eu vou dar um "-d", pra ele rodar detached. Vou colocar "-p", né? Para eu poder expor a minha porta. Vou colocar dar detached, vou colocar menos P para eu poder expor a minha porta, vou colocar 80, 80 do meu computador para a porta 80 do meu container. Mas agora que vem a parte legal, que é a parte da gente fazer a montagem do nosso bind mount. Como é que funciona? Eu vou dar um menos V, e esse menos V, o que ele vai fazer? nosso bind mount. Como é que funciona? Eu vou dar um "-v", tá? E esse "-v", o que que ele vai fazer? Ele vai fazer o seguinte, eu vou escolher aqui a pasta do meu computador, tá? Onde vai, onde eu vou compartilhar, e também o caminho da pasta do meu container, tá? Então eu vou fazer o seguinte, sempre quando você for passar a pasta do seu computador, você tem que passar o caminho absoluto.

**[02:32]** Você não pode passar o caminho relativo. Ou seja, eu teria que passar, no meu caso, barra users, barra Wesley, barra caminho onde eu estou aqui no meu VS Code. Qual que é o grande problema disso aqui nesse nosso caso? barra caminho onde eu estou aqui no meu VS Code. Qual que é o grande problema disso aqui nesse nosso caso? O problema é que é muito grande a gente passar esse caminho completo. Então, existe um atalho muito fácil de você trabalhar para ele trazer a pasta atual que você está. E qual que é a pasta atual que eu estou? A pasta, até chegar nessa pasta aqui, SRC. Como que eu faço isso? Eu faço o seguinte, ó. Eu coloco o dólar, PWD. Isso funciona no Mac, Linux, tá, galera? No Windows o caminho é diferente. Mas se você tá usando o Windows, eu tô esperando que você está utilizando o WSL.

**[03:20]** Claro, né? Então você não vai ter problema com isso. Então eu vou colocar pwd, que é até a pasta src onde eu estou, legal? Barra my enginex.html. E agora, eu vou passar aqui dois pontos e vou passar a pasta onde eu quero montar isso no container. E qual que vai ser essa pasta? Esse, só para você saber, eu já sei disso, é o caminho aonde fica gravado o arquivo index.html que mostra ali o welcome to Nginx, tá? Fica nesse caminho lá no container. User, share, Nginx, tá? HTML aqui para mim.

**[04:05]** Então significa que ele vai pegar o que tem dentro dessa minha pasta, My Nginx HTML, e vai colocar aqui dentro dessa pasta HTML. Significa que todo o conteúdo dessa pasta vai ser montado nessa pasta aqui. E agora, o que eu vou passar? Simplesmente eu vou passar qual é o container, qual é a imagem que eu preciso, que é a minha imagem do Nginx. Legal? Agora que eu fiz isso, eu vou executar esse cara. Meu container está rodando. Inclusive, eu tenho dois Nginx. Deixa eu matar isso aqui na pasta 9999. Docker rm-f. Esse cara aqui, só para a gente ficar com o nosso Nginx atual que está rodando. Legal?

**[04:51]** Agora que eu tenho isso aqui, simplesmente, o que a gente vai fazer como experiência? Eu vou dar um curl localhost 2.8080 e olha só o que apareceu. Content updated. Isso significa que eu estou acessando o meu container, no Nginx, e ao invés de eu receber aquela mensagem padrão do Nginx, eu estou recebendo a mensagem que está nesse meu arquivo HTML. Ou seja, eu estou mexendo no meu arquivo HTML e isso já está sendo refletido no meu container. Então vamos abrir esse arquivo HTML de novo e eu vou colocar aqui, content updated to. Ok? E agora o que vai acontecer?

**[05:37]** Eu vou rodar de novo o curl e você vai ver que o nosso Nginx ele está com essa pasta montada. O mais legal de tudo isso é que é o seguinte, eu posso remover esse container sem nenhum medo. Porque eu não vou perder os meus arquivos. Porque esses arquivos estão no meu computador. Eles estão no meu computador. Eles não estão no container. Se eu entrar no container e alterar esse arquivo, ele vai ser alterado no meu computador também. Então não tem como eu perder os arquivos dos meus projetos. Então, isso aqui no mundo, né, quando a gente tá trabalhando com desenvolvimento, é uma das coisas mais importantes, porque isso possibilita que você trabalhe em tempo real dentro de um container, mas com os arquivos dentro do seu computador, com a IDE que você está trabalhando e você simplesmente está trabalhando tranquilamente e você não tem perigo ali de perder os arquivos, tá?

**[06:40]** Então, isso aí é um ponto importante. Se eu remover esse container, tá? Vamos lá. Docker ps, vou remover esse container, ó, docker rm-f, removi esse container, perceba que o meu arquivo continua intacto aqui. Se eu criar um novo container, né, com docker run, cadê? Com docker run aqui, o que que vai acontecer? Olha só, vou dar um curl. Está aqui, content updated. Então, eu posso criar quantos containers eu quiser, se eu montar esses containers direitinho lá no meu container, fazer o meu bind mount, eu não vou ter nenhum desse problema. Agora, por exemplo, olha só que interessante, eu vou dar um docker ps, vou remover esse container, e agora eu vou fazer exatamente o que eu fiz agora sem o bind mount, tá? Então, simplesmente eu vou fazer assim, ó, docker run menos menos rm menos d, menos p 8080, 2.80 enginex.

**[07:54]** Legal? Rodei meu container, agora eu vou rodar o curl. E olha só. Aqui eu tô recebendo o padrão do enginex. Por que que eu tô recebendo o index padrão Nginx. Por que eu estou recebendo o index padrão do Nginx? Porque eu não fiz o meu bind mount aqui nesse caso. Perceba que eu não fiz a minha montagem do meu bind mount. Então, isso aqui fecha o jogo aqui para você. Agora, uma coisa interessante é que eu não sei se você percebeu, a gente está usando o "-v", né, como parâmetro para a gente trabalhar ali e fazer o bind mount, tá? Mas, assim, esse é a forma mais fácil e, na real, é a forma que eu recomendo no dia a dia porque não tem muito como você errar em relação a fazer isso no nosso container.

**[08:42]** Mas existe, vamos dizer assim, como se fosse uma forma um pouco mais avançada de você fazer isso, tá? E dependendo da situação, você vai querer fazer. É que quando você passa um pouco mais de detalhes, ali tá no nosso bind mount. Eu vou mostrar isso pra você no próximo vídeo. Vamos nessa.

---

← [Bind mounts vs Volumes](../m04-volumes-e-bind-mounts/f402-m04-a02-bind-mounts-vs-volumes.md) · [Utilizando o parâmetro mount](../m04-volumes-e-bind-mounts/f402-m04-a04-utilizando-o-parametro-mount.md) →
