---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 14
titulo: "Modo watch - parte 1"
duracao: "12:23"
status: transcrita
conteudo_id: 14698
video_id: "66cc3d83-ffe4-43f9-bd1a-9ee1f4c40674"
temas: []
---

# Modo watch - parte 1

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Profiles](../m04-compose-para-desenvolvimento/f403-m04-a13-profiles.md) · [Modo watch - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a15-modo-watch-parte-2.md) →

## Transcrição revisada pela plataforma

Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Outro recurso novo também, e esse é muito importante. Dentre as aulas que a gente está vendo aqui, preste atenção nesse recurso, porque ele já está muito bom, ele vai tender a evoluir e também mudar a forma como a gente usa Docker para desenvolvimento, principalmente o Docker Compose, chamado de Docker Compose Watch.

Então, bora aqui para o nosso Docker Compose de desenvolvimento. O Docker Compose Watch vai ser um modo que a gente vai rodar o Docker Compose e ele vai sincronizar as coisas com o container. Logo de cara, a gente já começa a pensar assim: mas já não tem o volume? Na verdade, o volume não foi criado para dev. Ele foi criado para outra finalidade e acabou sendo adaptado para uma situação de desenvolvimento.

A gente não tem uma tecnologia que foi pensada especificamente para desenvolvimento. O volume é usado para poder fazer essa sincronia, mas do lado do volume o I/O é bloqueante. Então, dependendo da quantidade de arquivos que estão sendo alterados, você pode ter problemas. E ainda vão ser dois processos, um para observar o que mudou na sua máquina e outro para observar no container para fazer a sincronia.

O Docker Compose Watch parece com volume, mas na verdade não é. Ele foi feito para dev, justamente nessa ideia de ficar sincronizando container e máquina, para fazer o que você tem na sua máquina ir para o container. A ideia é essa. E ele não é I/O bloqueante. Acaba sendo mais leve do que a questão do volume.

Isso não significa que, a partir de agora, porque a gente está falando de Docker Compose Watch, você vai passar a usar ele para todas as suas aplicações Docker. Mas você deve considerar o uso e tentar fazer testes para ver se ele vai ser adequado. A gente vai ver algumas situações aqui durante a aula.

Vamos pegar aqui o caso do próprio Nginx. Eu tenho aqui um volume que está sincronizando um nginx.conf. Não adianta nada eu chegar aqui no arquivo do Nginx e fazer qualquer mudança, porque ela vai ser sincronizada lá para o container, mas o Nginx só vai pegar essa mudança se o serviço dele iniciar de novo.

Em um modo normal, com volume, o que a gente acaba fazendo? Faz a modificação, aí vai lá, docker compose stop, ou você faz um Ctrl+C, se você tiver rodado sem o -d, e aí roda de novo. Isso é complicado. Muitas vezes você tem aplicações assim e você está copiando, na verdade, na imagem, na montagem da imagem, você tem um Dockerfile e tudo mais.

Aí o que você tem que fazer? Docker Compose up --build. O ponto é que você tem que abrir o terminal, fazer um Ctrl+C, forçar comandos. Imagina se você está fazendo testes durante algumas horas para poder adaptar e isso acontece o tempo todo, o tanto de tempo que você vai perder.

Então, o Docker Compose Watch nos ajuda nesse tipo de situação. Agora, o primeiro detalhe é que nós temos que sempre trabalhar com build. Não dá para usar Docker Compose Watch usando apenas a imagem diretamente.

Então, nesse caso aqui do Nginx, eu criaria um Dockerfile. Inclusive, eu vou fazer uma mudança aqui. Para não mudar esse nginx.conf de dev, eu vou usar o próprio dev e vou colocar um watch, porque a gente está aqui em um contexto educacional, para vocês poderem estudar depois.

Eu vou acabar gerando um novo. Isso aqui seria como se fosse dev, como se fosse para dev colocar um novo arquivo apenas para fins didáticos.

Então, aqui eu vou colocar o build apontando para ./docker/index. Beleza. Nginx, beleza. Aí, aqui embaixo, eu vou colocar develop: watch. E aí tem o modo de sincronia. Qual é o modo que a gente quer usar?

Eu quero usar a ação. Eu quero que, nesse caso, eu não estou fazendo nenhuma cópia do arquivo aqui no build, eu só quero que ele mande o arquivo para lá e faça o restart do container. Então, eu tenho o modo sync mais restart. São esses modos que tem aqui.

Vamos ver. O modo sync só vai pegar o arquivo da sua máquina e mandar para dentro do container. Então, não tem o volume intermediário. O sync-restart manda o arquivo e reinicia o container, não faz o rebuild. E, às vezes, você precisa fazer o rebuild.

Então, vamos fazer aqui um sync-restart. Aí eu vou colocar aqui o path, que vai ser o arquivo que está aqui na minha máquina, e o target, para onde ele vai lá dentro do container, que é justamente a quebra disso aqui.

Eu não preciso mais do volume. Não preciso mais do volume. 

Vamos fazer aqui o comando docker compose up. E eu tenho que passar o profile do Nginx, porque senão ele não vai subir o arquivo. Menos o watch. Tem como você fazer também o watch apenas, mas acho que isso vai ser desativado depois.

Logo, vai ser assim. O que você deve ficar atento: às vezes você pode rodar o de dev e ele não mostra se o watch está enabled aqui, então o modo watch não estará ativo. Então cuidado, verifique se está ok.

Então, ele subiu aqui todos os containers. Vamos dar uma olhadinha no Nginx, nos logs aqui do Nginx. O Nginx continua de pé. E não era para ele estar de pé.

Vamos fazer aqui um exec nginx sh. Fazer um cat /etc/nginx/nginx.conf. O arquivo do Nginx está vindo padrão, não é o que a gente colocou ainda, porque ele não faz quando o container sobe. Ele não faz essa sincronia logo de cara, não manda lá.

Ele está vendo que você está subindo. Está vendo que agora eu salvei. E ele mandou o arquivo e já caiu logo em seguida. Por quê? Se eu voltar ele aqui, agora sim está com o trecho que eu coloquei para esse caso.

Normalmente, eu teria um copy aqui. Poderia fazer um copy para já criar aquela imagem ali. Mas quando eu tenho volume dessa forma, isso inclusive depois vai ficar, se não me engano, na documentação. O pessoal está discutindo como colocar isso. Vai colocar assim, iniciar o sync para quando o container iniciar ele fazer a sincronia. Mas, por enquanto, é uma instrução experimental.

Então, a gente coloca exatamente dessa forma. E, para poder testar, vamos quebrar tudo aqui. Só para garantir que está tudo ok.

Faço ali um down. É importante fazer o down aqui com o profile, porque ele faz o fechamento com os containers desse tipo de Docker Compose. Aí vamos fazer aqui de novo o up, --watch, que eu quebrei tudo.

Agora ele já tem que subir o Nginx com o arquivinho. Aí já quebrou, que é o que ele deveria fazer.

Agora toda vez que eu editar esse arquivo, ele vai sincronizar e vai restartar o container. Ele não faz o build novamente. Se eu colocasse para fazer o build, ia ser bem rápido também.

Mas isso aqui é muito legal, porque veja, você pode estar fazendo várias edições no MySQL. Às vezes, no banco de dados também, você pode colocar aqui aquele My, no caso do MySQL, my.cnf. Outros bancos de dados também têm arquivos de configuração ali para você poder fazer a configuração de memória, buffer e outras coisas.

Imagina que você está trabalhando com um banco e você quer fazer vários testes. Você apenas edita o arquivo e ele vai reiniciando de novo. Então, fique claro, se eu tivesse aqui o copy do ponto nginx dessa forma aqui, eu vou deixar aqui comentado, com watch teria que ser build, teria que ser rebuild toda vez que fosse alterado. Então, aqui seria um outro modo.

Mas a gente vai ainda, na próxima aula, ver como seria um desenvolvimento com o watch para entender os trade-offs na hora de escolher essa opção também na hora de desenvolver. Mas isso aqui é fantástico.

Isso aqui serve muito também. Vamos imaginar que você tem um Docker Compose de produção. Não quero entrar nessa seara aqui, mas acaba ficando um pouco relacionado. Um Docker Compose de produção, você já teria sua imagem lá definitiva, com código compiladinho e etc. Mas, às vezes, você já tem a sua imagem em produção e você quer ainda brincar com algumas coisas, fazer algumas modificações.

Então, você poderia programar nesse Dockerfile de produção um modo watch, sincronizando ali alguns arquivos, ou pode ser até a source do seu projeto. Ele faz o rebuild automático e você já vai vendo. Coisa que você teria que ficar fazendo de forma manual, ou ficar reativando ali a ferramenta de desenvolvimento. Mas, às vezes, na imagem de produção, você não tem essa ferramenta, você não tem o hot reload mais.

Nós temos um salto. Pela primeira vez no Docker, nós temos um hot reload. Isso é muito comum, principalmente no JavaScript, mas também em outras linguagens. Nós temos um hot reload nativo do Docker.

A gente já viu como isso é legal e, na próxima aula, a gente vai ver em uma aplicação um pouco mais complexa.

Então, é isso. Até a próxima.

## Transcrição

**[00:00]** Salve, das beleza? Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Outro recurso novo também, e esse é muito importante, tá? Dentre as aulas que a gente está vendo aqui, preste atenção nesse recurso, porque ele já está muito bom, ele vai tender a evoluir e também mudar a forma como a gente usa Docker para desenvolvimento, principalmente o docker compose chamado de docker compose watch então bora aqui pro nosso docker compose de desenvolvimento docker compose watch vai ser um modo que a gente vai rodar o docker compose e ele vai sincronizar as coisas com container e logo de cara a gente já começa a pensar assim, mas já não tem o volume?

**[00:49]** Na verdade, volume não foi criado para dev. Foi criado para dev. Ele está sendo adaptado para uma situação de desenvolvimento. Então, a gente não tem uma tecnologia que está adequada ao desenvolvimento. Ela é usada para poder fazer essa sincronia. Também o lado do volume, ele é IO bloqueante. Então, dependendo do tanto de arquivos que estão sendo alterados, do tanto de arquivos que estão sendo alterados, você pode ter problemas e vão ser dois processos, um para poder olhar o que mudou aqui na sua máquina e outro para poder olhar lá no container para ele poder fazer a sincronia.

**[01:44]** Então, o Docker Compose Watch Parece com volume, mas na verdade não é Ele foi feito para dev Para justamente Nessa ideia de ficar sincronizando Container e máquina É para poder fazer O que você tem na sua máquina Ir para o container A ideia é essa E aí ele não é IO bloqueante com o que você tem na sua máquina, ir para o container. A ideia é essa. E aí ele não é IO bloqueante. E acaba sendo mais leve que a questão do volume. Isso não significa que a partir de agora, que a gente está falando de Docker Compose Watch, que você vai passar a usar ele para todas as suas aplicações Docker. Mas que você deve considerar o uso e tente fazer um teste se ele vai ser adequado, a gente vai ver algumas situações aqui durante a aula. Então vamos pegar aqui o caso do próprio Nginx.

**[02:44]** Eu tenho aqui um volume que está sincronizando um Nginx.conf não adianta nada eu chegar aqui no arquivo do Nginx fazer qualquer mudança porque ela vai ser sincronizada lá para o container mas o Nginx só vai pegar essa mudança se o serviço dele iniciar de novo. Então, num modo normal, com o volume, o que a gente acaba fazendo? Faz a modificação, aí vai lá, docker, compose, stop, né? Ou você faz um ctrl-c, enfim, se você tiver rodado sem o "-d", e aí roda de novo. Isso é complicado, né? Isso é bem complicado. Muitas vezes você tem essas aplicações assim e você tá copiando, na verdade, lá no...

**[03:34]** Na imagem, na montagem da imagem, você tem um Dockerfile, etc. Aí o que você tem que fazer? Docker, Compose e tal, Up, menos, menos, Build. docker-compose-up-build o ponto é, você tem que abrir o terminal fazer um ctrl-c, forçar comandos imagina se você está fazendo testes durante algumas horas para poder adaptar e isso acontece o tanto de tempo que você não vai perder então o docker-compose nos ajuda nesse tipo de situação aqui agora o primeiro detalhe é que nós temos que sempre trabalhar com o build aqui. Não dá para poder fazer o docker-compose-watch usando a imagem diretamente. Então, nesse caso aqui do Nginx, eu criaria um docker-file.

**[04:23]** Aí é... na verdade eu coloquei certo por que que ele não dockerfile ah, porque eu tô com uma pasta peraí dockerfile por isso que eu tô vendo o ícone, ele não muda ali então eu pego essa parte aqui e jogo pra cá beleza e aí, inclusive eu vou fazer uma mudança pessoal, pra não mudar esse docker.conf post dev, mas eu usaria o próprio dev, eu vou colocar um watch porque a gente está aqui em propostas educacionais, para vocês poderem estudar depois. Então, eu vou acabar gerando um novo.

**[05:12]** Isso aqui seria como se fosse dev. Como se fosse para dev colocar um novo arquivo apenas para fins didáticos. Então aqui eu vou colocar o build apontando para .barra .docker barra index. Beleza. de next, beleza aí aqui embaixo, eu vou colocar develop, dois pontos watch, e aí tem o modo de sincronia, qual o modo que a gente quer usar? Eu quero usar a ação, eu quero que nesse caso eu não estou fazendo nenhuma cópia do arquivo aqui no build eu só quero que ele mande o arquivo para lá e faça o restart do container.

**[06:09]** Então, eu tenho o modo sync mais restart. São esses modos que tem aqui. Vamos ver. O modo sync, ele só vai pegar o arquivo da sua máquina, mandar para dentro do container, então não tem o volume intermediário. O sync restart, ele manda e reinicia o container, não faz o rebuild, e às vezes você precisa fazer o rebuild. Então, vamos fazer aqui um sync-restart, e aí eu vou colocar aqui o path, que vai ser o arquivo que está aqui na minha máquina, e o target para onde ele vai lá dentro do container, que é justamente a quebra disso aqui. Então, eu não preciso mais do volume, tá? Não preciso mais do volume. Show de bola. Então, vamos fazer aqui o comando do docker-compose up, aí eu tenho que passar o profile do Nginx, porque senão ele não vai subir o arquivo, menos o watch.

**[07:03]** Tem como você fazer também o watch apenas, mas acho que vai ser desativado depois. Então vai ser assim, o que você deve ficar atento, às vezes poderia rodar o de dev, ele não mostra se o watch enabled aqui, então o modo watch não estará ativo. Então cuidado, verifique se está ok. Então ele subiu aqui todos os containers. Vamos dar uma olhadinha no Nginx. Nos logs aqui do Nginx. O Nginx continua de pé. E não era para ele estar de pé. Vamos fazer aqui um exec nginx sh fazer um cat barra etc barra nginx nginx conf o arquivo do nginx está indo padrão, não é o que a gente colocou ainda porque ele não faz quando o container sobe, ele não faz Quando o container sobe Ele não faz essa sincronia Logo de cara Não manda lá Ele tá vendo que você tá subindo Tá vendo que agora eu salvei E aí ele Mandou o arquivo e já caiu logo em seguida Por quê?

**[08:20]** Se eu voltar ele aqui se eu voltar ele aqui agora sim está com o trecho que eu coloquei para esse caso que normalmente eu teria um copy aqui poderia fazer um copy para já criar aquela imagem ali mas quando eu tenho volume dessa forma isso inclusive depois vai ficar, se não me engano, na documentação, o pessoal está discutindo como colocar isso, vai colocar assim, iniciar o sync para quando o container iniciar ele faz a sincronia, mas por enquanto é uma instrução experimental, então a gente coloca exatamente dessa forma. Aí para poder testar, vamos quebrar tudo aqui, Aí para poder testar, vamos quebrar tudo aqui, só para garantir que está tudo ok, faço ali um down, é importante fazer o down aqui com o profile, porque ele faz o fechamento com os containers desse tipo de Docker Compose.

**[09:20]** Aí vamos fazer aqui de novo o up, menos menos o watch, que eu quebrei tudo, então agora ele já tem que subir o indnex com o arquivinho, aí já quebrou, que é o que ele deveria fazer. Então agora toda vez que eu editar esse arquivo, ele vai sincronizar e vai restartar o container. Ele não faz o build novamente. Se eu colocasse para faz o build novamente. Se eu colocasse para fazer o build, ia ser bem rápido também. Mas isso aqui é muito legal, porque veja, você pode estar fazendo várias edições no MySQL, às vezes o banco de dados também, você pode colocar aqui aquele My, no caso do MySQL, MyCNF, outros bancos de dados também tem arquivos de configuração ali para você poder fazer a configuração de memória, buffer e outras coisas.

**[10:12]** Imagina que você está trabalhando com um banco e você quer fazer vários testes. Você apenas edita o arquivo e ele vai reiniciando de novo, então fique claro, se eu tivesse aqui o copy do ponto nginx dessa forma aqui, eu vou deixar aqui comentado, com watch teria que ser build, teria que ser rebuild, toda vez que fosse alterado. Então aqui seria um outro modo. Mas a gente vai ainda na próxima aula ver como seria um desenvolvimento com o watch para ver os trade-offs na hora de escolher essa opção também na hora de desenvolver, mas isso aqui é fantástico. Isso aqui serve muito também, vamos imaginar que você tem um Docker Compose de produção, não quero entrar nessa seara aqui, mas acaba ficando um pouco relacionado.

**[11:20]** Um Docker Compose de produção, você já teria sua imagem lá definitiva com código compiladinho e etc. Mas, às vezes, você já tem a sua imagem em produção, você quer ainda brincar com algumas coisas, fazer algumas modificações. Então, você poderia programar nesse Docker File de produção um modo watch, sincronizando ali alguns arquivos, ou pode ser até a source do seu projeto, ele faz o rebuild automático, e você já vai vendo, coisa que você teria que ficar fazendo de forma manual, né, ou ficar reativando ali a ferramenta de desenvolvimento, mas às vezes na imagem de produção, você não tem essa ferramenta, você não tem o hot reload mais. Então, nós temos um lote, pela primeira vez no Docker, nós temos um hot reload, que isso é muito comum, principalmente no JavaScript, mas também em outras linguagens, nós temos um hot reload nativo do Docker. A gente já viu como que é legal, e na próxima aula a gente vai ver com uma aplicação um pouco mais complexa. Então, é isso aí, pessoal. Até a próxima.

---

← [Profiles](../m04-compose-para-desenvolvimento/f403-m04-a13-profiles.md) · [Modo watch - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a15-modo-watch-parte-2.md) →
