---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 15
titulo: "Modo watch - parte 2"
duracao: "17:46"
status: transcrita
conteudo_id: 14699
video_id: "35561662-85c1-4663-91b5-1774e12adfb5"
temas: []
---

# Modo watch - parte 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Modo watch - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a14-modo-watch-parte-1.md) · [Docker compose override](../m04-compose-para-desenvolvimento/f403-m04-a16-docker-compose-override.md) →

## Transcrição revisada pela plataforma

Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Nós vamos continuar com o modo watch, agora vendo um exemplo mais complexo.

Eu peguei um framework da comunidade Node chamado NestJS. É um framework que é bem utilizado e é uma aplicação mais complexa, e vai ser interessante ver tanto o Dockerfile, como que ele vai ficar, quanto o Docker Compose. Então, vamos lá.

Esse exemplo vai ficar aqui na pasta mais exemplos, modo watch, e aí tem a pastinha nest.js.example. Então, esse aqui é o Dockerfile. Ele utiliza os mesmos princípios que nós já vimos lá no capítulo anterior. Primeiro, nós delimitamos uma imagem Node, então a imagem Slim.

Aqui em cima especificamos o que é necessário para poder executar esse projeto em modo desenvolvimento. Inclusive esse procps aqui, ele vai colocar lá o proc do Linux. Porque quando esse framework roda, toda vez que você salva um arquivo, ele vai quicar o servidor Node e vai subir um novo. Então ele tem que saber, ele roda um comando ali do proc para saber o ID do processo que está rodando. Então, se ele não tiver isso aqui, ele vai acabar crashando.

E tem o usuário Node, que inclusive está criando ali a pasta app, o diretório de trabalho. Aí, daqui para baixo, que é a diferença, porque na hora que a gente tem o modo watch, nós não vamos, inclusive eu vou mostrar ele aqui, no modo watch a gente não vai sincronizar a node_modules que está aqui.

Por quê? O modo watch vai ser mais eficiente que um volume para poder fazer essa sincronização, mas como ele trabalha com multiprocessos, se você tiver muitos arquivos, vai ter um uso de CPU intenso. Então, não é recomendado. Isso vale também para a pasta do Composer do PHP, a vendor, pasta de libs com Python. Se você tiver muitos arquivos aqui, não vale a pena.

Inclusive, uma diferença que vai acabar acontecendo quando você trabalha com ele é determinar aquele dockerignore, porque você vai colocar tudo que vai ser ignorado aqui. Então, eu estou ignorando a node_modules, a .git, que inclusive eu até vou fazer uma coisa aqui. Eu vou entrar na pasta do Nest e já vou excluir, porque ele acaba criando uma pastinha de git, senão eu vou ter um git dentro do outro.

Então, o git eu não quero, porque você acabaria tendo aí, na raiz da sua pasta, o próprio docker-compose e o Dockerfile. Então, quando eu coloco essas informações aqui, uma vez que eu quero sincronizar, olha só, tudo. Se eu colocar uma pasta qualquer, o comportamento é pegar a pasta e todos os descendentes, ou seja, vai pegar todos os arquivos e pastas e arquivos descendentes.

Não tem, por enquanto, um regex ou um glob para você poder colocar algo tipo assim, ah, eu quero que você só pegue esses arquivos aqui. Não tem isso. Então, se você coloca uma pasta ou do jeito que está aqui, ele vai pegar todo mundo. Como eu tenho o meu dockerignore, então ele vai deixar de pegar tudo isso aqui. O restante eu preciso lá dentro do meu projeto, a pasta src, os testes, os outros arquivos.

Eu não preciso daquele initial sync que eu tinha mostrado na aula anterior, porque nós vamos acabar copiando os arquivos inicialmente para a imagem. Então, o container já vai estar com esses arquivos.

E aqui nós estamos utilizando aquela estratégia da duplinha de copy-run. E aqui eu estou até passando uma instrução que eu não tinha falado dela, que é o chown. Eu já tinha falado do chown, que é um comando Linux, e eu posso fazer o copy de alguma coisa na imagem utilizando o chown para falar que esses arquivos pertencem a esse usuário, para a gente não ter problemas.

Isso aqui, na verdade, como tem usuário Node, não precisa, mas pode deixar aqui para sempre lembrar também que eles pertencem. Então, essa vai ser a diferença, que eu já estou criando a node_modules na imagem, coisa que a gente não estava fazendo antes, e copiando os arquivos inicialmente para que a gente já tenha o projeto lá.

O que é interessante na hora que a gente usa esse modo watch é que a imagem fica muito mais próxima de uma de produção. Isso aqui está muito mais próximo da de produção do que aquela que a gente estava usando.

Isso aqui gera um efeito legal no nosso desenvolvimento. Então, no modo watch, nós vamos sincronizar tudo que está aqui, exceto os que estão ignorados, para a pasta do diretório de trabalho.

E eu até coloquei uma ação aqui de rebuild para o nosso modo de desenvolvimento. Ela nem seria necessária, porque toda vez que tiver uma mudança aqui, essa aqui de cima acaba sincronizando o package.json, mas eu estou colocando assim: toda vez que tiver uma mudança no package.json, ele faria o rebuild. Para essa situação que nós vamos testar aqui, que é já rodando o start dev, que já vai rodar a aplicação logo quando o container iniciar, aí essa configuração valeria a pena. Eu coloquei aqui um comentário para justamente falar sobre isso.

Se eu usar apenas o command, que é o tail -f /dev/null, aí eu não tenho necessidade disso aqui, porque se o package.json vai mudar ali, eu vou estar logado ali no terminal do container, eu paro as coisas e rodo de novo o comando.

Mas olha que interessante, a gente já está criando uma execução da aplicação sem volume e com tudo sincronizado. Então, vamos fazer aqui o mesmo comando. Agora essa aplicação é mais simples, não tem banco de dados e tudo mais. A gente vai fazer então o modo watch dela aqui.

E aí aqui entra no ponto que você poderia escolher desenvolver assim direto, mas a gente sabe que em desenvolvimento você pode querer não rodar exatamente esse comando toda hora, enfim. Aí você poderia até, inclusive, eu estou na pasta errada, mais exemplos modo watch, você pode até logar para poder fazer outras coisas aqui, mas você tem a aplicação rodando.

Mas aqui entraria muito naquele exemplo que eu estava falando de uma aplicação versão de produção, que você queira fazer alguns testes, tem que ser produtivo ali, fazer algumas modificações para que você consiga realizar esse teste. Para desenvolvimento nem tanto, mas olha só, eu consegui aqui já ter a aplicação rodando.

Se eu chegar num arquivo qualquer, vamos pegar aqui esse main.js, só vou salvar alguma coisa e vou rebootar. Quem está fazendo esse reboot aqui não é o docker-compose watch, é o próprio processo do Node, que ele mata o servidor e roda de novo.

Está aqui o resultado, nós temos um hello world, é o que o Nest devolve como resposta. Inclusive, se eu acessar uma rota aqui que não existe, ele retorna ali um 404, num formato de JSON que é bom para poder criar APIs REST.

Então a gente já tem esse exemplo aqui. E aí tem que tomar um cuidado, por exemplo, no caso de você estar editando e rodando aqui um comando que vai, às vezes, compilar a aplicação, deixar ela disponível. Às vezes isso aqui pode crashar por algum motivo.

Eu deixei aqui um restart always. Obviamente isso aqui tem um efeito que ele pode ficar fazendo restart infinito ali, se você não acabou resolvendo o erro, mas você pode parar o processo a qualquer momento também.

Esse modo watch serve para esses casos, como lá do Nginx, editar arquivos que você precisaria reiniciar manualmente o processo. Então esses casos de Nginx, MySQL, Postgres, você está fazendo qualquer coisa, isso aqui vai ficar bem produtivo.

E o modo watch você pode usar ele para o modo de desenvolvimento padrão, um dev padrão, ou testes de versões definitivas para CI, produção, alguma coisa desse tipo, porque você já pode colocar o seu… Imagina que você está fazendo aqui o teste na sua imagem de produção. Mudaria um pouquinho aqui o Docker Compose, eu não quero entrar nessa seara, mas o nosso command aqui seria o npm run build.

Na verdade, o build ficaria antes e aqui ficaria só o start. Então toda vez que eu quero fazer modificações, eu tenho que forçar ele a realizar o build e o start novamente. Então toda vez que eu sincronizasse aqui um arquivo, eu poderia fazer um rebuild.

Isso aqui entraria toda vez que eu fizesse uma modificação. É claro que se eu fizesse uma modificação nesses arquivos aqui, não mudaria a forma com… Quer dizer, até esse nest clean mudaria a forma do rebuild, mas a questão é que eu já faço a modificação e ele já deixa o container totalmente disponível para mim.

Tem os modos também que eu posso fazer o ignore.

Então, isso torna o nosso ambiente muito produtivo. É essa a ideia que eu quero que você pegue. E você pode testar para a aplicação que você tem se faz sentido.

A gente tem os três modos aqui da action que já fazem tudo que a gente precisa. O sync apenas sincroniza, o sync-restart manda os arquivos para lá e faz o restart do container, e o rebuild vai acabar fazendo a construção da imagem de novo.

E no caso, a construção da imagem não significa que ele vai construir tudo. Se ele fosse fazer igual está nesse caso aqui do rebuild com o package.json, vamos avaliar o quanto tempo que ele vai demorar. Vamos pegar aqui, por exemplo, o caso em que a gente vai acabar tendo o npm local aqui. Eu quero instalar a lib axios, que acho que até já vem, pelo que eu não lembro, mas pronto, teve aqui a instalação.

E, olha só o que ele vai fazer, ele vai fazer um trigger do rebuild ali. Então, na hora que ele faz o rebuild, a gente nem vê detalhes sobre ali, mas essa parte aqui do copy-run está cacheada, aqui também, aqui também não teve mudança.

Aí, como aqui o copy vai identificar uma nova mudança, inclusive esse copy copia também o package-lock, que seria uma boa prática. Aí entraria em detalhes do próprio Node. Ele copia tudo que tem package.json, que tem o lock ali também, e vai acabar tendo o npm install.

No caso, ele vai acabar gerando o node_modules novamente, mas nesse caso aqui é bem rápido porque eu tenho o lock. E a cópia seria bem rápida porque eu estou copiando apenas os arquivos. Então ele demoraria ali um, dois segundos para poder fazer o reboot.

Enfim, é assim que funcionaria. Aí você pode fazer as suas configurações, os testes. Muitas vezes o modo watch é bacana. Por isso que eu estou falando que ele não é bala de prata, pelo menos por enquanto. Você tem certas restrições, mas vale a pena você usar em algum momento na sua aplicação, ou às vezes para um desenvolvimento inteiro.

Mas fique de olho nesse cara, porque a Docker tem acrescentado muitas coisas nele.

E vamos continuar nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, belezas? Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Nós vamos continuar com o modo watch, agora vendo um exemplo mais complexo. Eu peguei um framework da comunidade Node chamado de NestJS. É um framework que é bem utilizado e é uma aplicação mais complexa e vai ser interessante ver tanto o Dockerfile como que ele vai ficar, quanto o Docker Compose. Então, vamos lá. Esse exemplo vai ficar aqui na pasta mais exemplos, modo watch, e aí tem a pastinha nest.js.example, tá? Então, esse aqui é o dockerfile. Ele utiliza os mesmos princípios que nós já vimos lá no capítulo anterior. Primeiro, nós delimitamos uma imagem Node, então a imagem Slim. Aqui em cima especificamos o que é necessário para poder executar esse projeto em modo desenvolvimento. Inclusive esse PROC PS aqui, ele vai colocar lá o PROC do Linux, né?

**[01:06]** Porque quando esse framework roda, toda vez que você salva um arquivo, ele vai quicar o servidor Node e vai subir um novo. Então ele tem que saber, ele roda um comando ali do proc pra saber o ID do processo que tá rodando. Então se ele não tiver isso aqui aqui ele vai acabar crashando. Aí tem o usuário Node que inclusive está criando ali a pasta app, o diretório de trabalho, aí daqui para baixo que é a diferença, porque na hora que a gente tem o modo watch, Nós não vamos, inclusive eu vou mostrar ele aqui, no Modo Watch a gente não vai sincronizar a NodeModules que está aqui.

**[01:53]** Por quê? O Modo Watch vai ser mais eficiente que um volume, para poder fazer essa sincronização, mas como ele trabalha com multiprocessos, se você tiver muitos arquivos, vai ter um uso de CPU intenso. Então, não é recomendado, tá? Isso vale também para a pasta lá do Composer do PHP Avendor, pasta... você tem suas libs com Python, se você tiver muitos arquivos aqui, não vale a pena. Inclusive, uma diferença que vai acabar acontecendo quando você trabalha com ele é determinar aquele docker ignore, porque você vai colocar tudo que vai ser ignorado aqui, então eu estou ignorando a node modules, uma .git que inclusive eu até vou fazer uma coisa aqui, eu vou entrar na pasta do nest e já vou excluir, porque ele acaba criando uma pastinha de git, senão eu vou ter um git dentro do outro. Então o git eu não quero, porque você acabaria tendo aí na raiz da sua pasta, o próprio docker-compose e o docker-file.

**[03:00]** Então quando eu coloco essas informações aqui, uma vez que eu quero sincronizar, olha só, tudo, né? Se eu colocar uma pasta qualquer, o comportamento é de pegar a pasta e todos os descendentes, ou seja, vai pegar todos os arquivos e pastas e arquivos descendentes. Não tem, por enquanto, um regex ou um glob, pra você poder colocar algo tipo assim, ah, eu quero que você só pegue esses arquivos aqui, não tem isso, então se você coloca uma pasta ou do jeito que tá aqui, ele vai pegar todo mundo, como eu tenho o meu docker ignore, então ele vai deixar de pegar tudo isso aqui, o restante eu preciso lá dentro do meu projeto, a pasta source, o teste, os outros arquivos.

**[03:49]** Beleza. Então, eu não preciso daquele initial sync que eu tinha mostrado na aula anterior, porque nós vamos acabar copiando os arquivos inicialmente para a imagem. Então, o container já vai estar com esses arquivos. E aqui nós estamos utilizando aquela estratégia da duplinha de copy-run, e aqui eu estou até passando uma instrução que eu não tinha falado dela, que é o shao, eu já tinha falado do shao, que é um comando Linux, e eu posso fazer o copy de alguma coisa na imagem utilizando o SHAW para falar esses arquivos pertencem a esse usuário para a gente não ter problemas. Isso aqui na verdade como tem usuário Node não precisa mas pode deixar aqui para sempre lembrar também que eles pertencem.

**[04:41]** Então essa vai ser a diferença que eu já estou estou criando anode modos na imagem, coisa que a gente não estava fazendo antes, e copiando os arquivos inicialmente, para que a gente já tenha o projeto lá. Então, o que é interessante na hora que a gente usa esse modo watch, é que a imagem fica muito mais próxima de uma de produção. Isso aqui está muito mais próximo da de produção do que aquela que a gente tava usando. Então, isso aqui gera um efeito legal no nosso desenvolvimento, né? Então, no modo watch, nós vamos sincronizar tudo que tá aqui, exceto os que estão ignorados para a pasta diretório de trabalho. E eu até coloquei uma ação aqui de rebuild pro nosso modo de desenvolvimento, ela nem seria necessária, porque toda vez que tiver uma mudança aqui, essa aqui de cima acaba sincronizando o package.json, mas eu estou colocando assim, toda vez que tiver uma mudança no package.json, ele faria o rebuild.

**[05:44]** o rebuild. Para essa situação que nós vamos testar aqui, que é já rodando o start dev, que já vai rodar a aplicação logo quando o container iniciar, aí essa configuração valeria a pena. Eu coloquei aqui um comentário para justamente falar sobre isso. Se eu usar apenas o command que é o tail-f barra dev barra null, aí eu não tenho necessidade disso aqui, porque se o package.json vai mudar ali, eu vou estar com logado ali no terminal do container, eu paro as coisas, rodo de novo o comando. Mas olha que interessante, a gente já está criando uma execução da aplicação sem volume e com tudo sincronizado. Então, vamos fazer aqui o mesmo comando, agora essa aplicação é mais simples, não tem ali banco de dados e tudo mais, a gente vai fazer então o modo watch dela aqui.

**[06:36]** E aí aqui entra no ponto que você poderia escolher desenvolver assim, direto, mas a gente sabe que em desenvolvimento você pode querer não rodar exatamente esse comando toda hora, enfim, aí você poderia até inclusive eu estou na pasta errada, mais exemplos modo watch você pode até logar para poder fazer outras coisas aqui mas você tem a aplicação rodando mas aqui entraria muito naquele exemplo que eu estava falando de uma aplicação versão de produção que você queira fazer alguns testes, tem que ser produtivo ali fazer algumas modificações para que você consiga realizar esse teste. Para desenvolvimento nem tanto, mas olha só, eu consegui aqui já ter a aplicação rodando, se eu chegar num arquivo qualquer, vamos pegar aqui esse main.js, só vou salvar alguma coisa e vou rebootar. Quem está fazendo esse reboot aqui não é o docker-compose-watch, é o próprio processo do node que ele mata o servidor e roda de novo. Está aqui o resultado, nós temos um hello world, é o que o nest devolve como resposta, inclusive se eu acessar uma rota aqui que não existe, ele retorna ali um 404, um formato de um JSON que é bom para poder criar APIs REST.

**[08:11]** Então a gente já tem esse exemplo aqui e aí tem que tomar um cuidado, por exemplo, no caso de você estar editando e rodando aqui um comando que vai, às vezes, compilar a aplicação, deixar ela disponível, às vezes isso aqui pode carachar por algum motivo, então eu deixei aqui um restart always obviamente isso aqui tem um efeito que ele pode ficar fazendo restart infinito ali você não acabou resolvendo o erro, mas você pode parar o processo a qualquer momento também, então esse modo watch ele serve para esses casos de acum como lá do Nginx, editar arquivos que você precisaria reiniciar manualmente o processo.

**[09:01]** Então esses casos de Nginx, MySQL, Postgres, você está fazendo qualquer coisa, isso aqui vai ficar bem produtivo. E aí o modo watch você pode usar ele para o modo de desenvolvimento padrão, um dev padrão, ou testes de versões definitivas para CI, produção, alguma coisa desse tipo, porque você já pode colocar o seu... Imagina que você está fazendo aqui o teste na sua imagem de produção, mudaria um pouquinho aqui o Docker Compose, eu não quero entrar nessa seara, mas o nosso command aqui seria o npm run build, né? Na verdade o build ficaria antes e aqui ficaria só o start. Então toda vez que eu quero fazer modificações eu tenho que forçar ele a realizar o build e o start novamente, então toda vez que eu sincronizasse aqui um arquivo, eu poderia fazer um rebuild.

**[10:07]** Isso aqui entraria toda vez que eu fiz uma modificação. É claro que se eu fizesse uma modificação nesses arquivos aqui, não mudaria a forma com... Quer dizer, até esse nest clean mudaria a forma do rebuild, mas... A questão é que eu já faço a modificação e ele já faz, deixa o container totalmente disponível pra mim. Tem os modos também que eu posso fazer o ignore, tá? Então, por exemplo, se eu não tivesse colocado aqui no dockerignore que seria uma boa prática, eu posso colocar um ignore aqui, por exemplo, da node-mods. Eu não quero sincronizar às vezes o... Ah, aquele git ignore também eu não quero sincronizar ali, não faria muita diferença. Você pode passar instruções desse tipo aqui também. Tem um detalhe importante que a gente tem que entender sobre o dockerwatch para esse desenvolvimento é que essa node modules que tá aqui, que ela foi gerada no momento que eu fiz o comando com o node aqui no meu terminal, fiz o nest.js porque eu tenho esse nest aqui, essa node modules, ela não é a mesma node modules que está lá dentro do container, tá não é essa node modules aqui, ela foi gerada no processo da imagem.

**[11:32]** Essa NodeModules foi gerada no momento que eu gerei o projeto. Então, essa NodeModules precisa estar dentro do container, porque senão a aplicação não vai rodar. Eu preciso de ter uma NodeModules na minha máquina, porque senão a aplicação não vai rodar. Eu preciso de ter uma NodeModules na minha máquina porque senão a minha IDE não vai me dar o autocomplete e vai ser complicado quando estou fazendo aqui um import de alguma coisa lá do Nest ela não vai conseguir entender. Então nós temos duas NodeModules, aí você pode pensar assim, poxa então não é legal. Na verdade volume também você tem duplicação Por quê? Você vai ter a NodeModius Que está no host, na sua máquina E a do volume Que vai estar numa pastinha Barra var, lib, docker, etc, etc, etc Você vai ter essa pastinha Que ela é montada No container Então você tem essa duplicação também.

**[12:25]** A questão é que como essa duplicação é totalmente diferente, porque essa NodeMods aqui nunca é tocada pelo Modwatch, enquanto no volume o volume fica vendo isso aqui, tem aquela questão que eu expliquei de você tem a IO bloqueante, dois processos para fazer essa... apenas dois processos para poder ficar fazendo essa gerência da sincronização, enfim. Então, esse é o trade-off do modo watch. Você tem que ter a linguagem na sua máquina que é isso, enquanto com o volume você tenha o espelhamento você não precisaria de ter o node aqui na máquina acaba que você tem que ter o node na máquina nesse caso, ou ter que ter o PHP ou algo assim porque você vai precisar de ter uma cópia, de ter ali as suas libs instaladas.

**[13:31]** Apesar de que daria para a gente poder fazer um comando, por exemplo, eu vou falar disso no próximo capítulo, posso fazer um copy de arquivos de dentro do container pra cá, a gente poderia copiar a NodeModius que tá lá dentro do container pra cá e manter ela aqui como uma copy, mas aí você teria que fazer isso eventualmente pra poder manter ela meio que atualizada lá com a do container. Então, esse é o trade-off, né, a gente tem que manter a pasta de libs atualizada, e eu tenho que lembrar também outra coisa, quando eu faço um touchtxt, touchtest.txt, esse arquivo, ele não vem para cá mais, ele só fica dentro do container, eu não tenho mais a sincronia, esse bind bidirecional, é só um bidirecional, ele copia do seu host pro container.

**[14:25]** Então, por isso que muitas vezes o Docker Watch, por exemplo, se você vai trabalhar com DevContainer, você pode até ter o Watch, só não dá pra ativar, né? Eu vou falar disso também, já vou adiantando, né? Mas repetir as informações é bom pra vocês poderem conseguir pegar. Eu posso ter o modo Watch, mas ele não funciona, eu não posso colocar o watch no momento, né? Depois, eu acredito que o DevContainer deve ter suporte para isso aí. Mas, de modo geral, ele ajuda demais. Você pode ter aplicações aí que seria muito difícil ficar usando volume e tal, você pode fazer que a maneira de sempre ele vai ali, rebuilda, ou só faz o restart. Então, isso torna o nosso ambiente muito produtivo. É essa a ideia que eu quero que você pegue, né? E aí você pode testar pra aplicação que você tem se faz sentido, mas a gente tem os três modos aqui da Action que já fazem tudo que a gente precisa. Sincronizar ele apenas sincroniza, tem o sync-restart que ele manda os arquivos pra lá e faz o restart do container e tem o rebuild que ele vai acabar fazendo a construção da imagem de novo e no caso a construção da imagem não significa que ele vai construir tudo se ele fosse fazer igual tá nesse caso aqui ó do rebuild com o package.json vamos avaliar o quanto tempo que ele vai demorar vamos pegar aqui por exemplo é o caso que a gente vai acabar tendo o npm local aqui eu quero instalar a lib axios que acho que até já vem, pelo que eu não lembro, mas pronto.

**[16:08]** Teve aqui a instalação, aí olha só o que ele vai fazer, ele vai fazer um trigger do rebuild ali. Então, na hora que ele faz o rebuild, a gente nem vê detalhes sobre ali, mas essa parte aqui do C-Run está cacheada, aqui também, aqui também não teve mudança. Aí como aqui o copy vai identificar uma nova mudança, inclusive esse copy ele copia também o package lock, que seria uma boa prática, né? Aí entraria em detalhes do próprio Node, ele copia tudo que tem package.json, que tem o traço lock ali também, vai acabar tendo o npm install, no caso ele vai acabar gerando a Node modules novamente, mas nesse caso aqui é bem rápido porque eu tenho o lock, né?

**[17:00]** E aí a cópia seria bem rápida porque eu estou copiando apenas os arquivos, né? Então ele demoraria ali 1, 2 segundos para poder fazer o reboot. Enfim, é assim que funcionaria. Aí você pode fazer as suas configurações aí, os testes. Muitas vezes o modo watch, ele é bacana. Por isso que eu estou falando que ele não é bala de prata, pelo menos por enquanto, né? Você tem certas restrições, mas... Vale a pena você usar em algum momento na sua aplicação, ou às vezes pra um desenvolvimento inteiro. Mas fique de olho nesse cara, porque a Dock tem acrescentado muitas coisas nele. Show de bola, pessoal. Então, vamos continuar nossa saga. É isso aí, e até a próxima.

---

← [Modo watch - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a14-modo-watch-parte-1.md) · [Docker compose override](../m04-compose-para-desenvolvimento/f403-m04-a16-docker-compose-override.md) →
