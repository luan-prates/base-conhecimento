---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 5
titulo: "Diretório de trabalho"
duracao: "04:50"
status: transcrita
conteudo_id: 14677
video_id: "f5f0f112-378a-4d9e-be30-3a95905e4c55"
temas: []
---

# Diretório de trabalho

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [Determinando um usuário padrão](../m03-dockerfile-para-desenvolvimento/f403-m03-a04-determinando-um-usuario-padrao.md) · [Dupla COPY e RUN](../m03-dockerfile-para-desenvolvimento/f403-m03-a06-dupla-copy-e-run.md) →

## Transcrição revisada pela plataforma

O diretório de trabalho é importante para o projeto, pois define onde o projeto será executado. Quando se entra no container via bash ou sh ou qualquer outro terminal, ele abre no diretório de trabalho. Além disso, outras ferramentas reconhecem essa configuração, como o Docker Desktop, o VS Code, outras IDEs etc. Não existe um local correto para o diretório de trabalho. Você verá que muitas imagens utilizam /app ou /usr/src, que é um diretório do Linux, que contém o código-fonte de bibliotecas e outras coisas, ou até mesmo o diretório /home. O importante é que seja um diretório no qual o usuário padrão tenha permissão de escrita.

Vamos realizar um teste. Uma vez que temos o usuário node na imagem, podemos escolher o diretório /home/node como diretório de trabalho, porque o usuário node tem permissão de escrita nesse diretório. Vamos criar a pasta e definir o diretório de trabalho. Podemos estabelecer diretamente a workdir; se a pasta /app não existir, ela será criada. Vamos realizar um teste no container.

Então, mais uma vez, eu vou realizar um build dessa imagem e um docker run com o comando que utilizamos anteriormente; mas aqui não preciso desse volume no momento. Agora, a pasta que é aberta no bash já aponta para a pasta /app. Quando a pasta não existe, ela será criada, mas o ponto aqui é justamente a quem ela pertence.

Então, mais uma vez, vamos executar o comando ls -la. E observe, ela está pertencendo ao usuário Node. Porque esse comando da workdir foi executado depois do usuário node. Eu poderia ter estabelecido a workdir antes? Sim, ela poderia ter sido definida anteriormente; mas a diferença é que o proprietário dessa pasta seria outro.

Vamos executar novamente os comandos de build, run e ls -la. Observe quem é o dono dessa pasta: apesar do usuário node ter permissão de escrita em /home/node, a pasta pertence ao root, e isso pode trazer problemas para a manipulação dos arquivos. Portanto, atenção: se você for realizar algo dessa natureza, poderá executar um run com o mkdir -p /home/node/app para criar a pasta /app. Além disso, poderia ser utilizado o chown, que funcionaria dessa forma, sem necessidade do "-r", para que ela pertencesse ao usuário node. Mas isso não é necessário.

Para evitar complicações, podemos simplesmente manter como estava anteriormente e permitir que a pasta /app pertença ao usuário Node, pois é isso que desejamos. Queremos que essa pasta pertença ao usuário, de modo que não se trabalhe com o usuário root, utilizando o mínimo de permissões necessárias. Assim, é assim que trabalharemos daqui para frente.

Sempre devemos lembrar que, uma vez estabelecido o workdir, qualquer comando executado – seja run, copy ou qualquer outro – levará em consideração o contexto do workdir, ou seja, o diretório em que o comando está sendo executado ou para onde você está copiando, caso se utilize o ponto como destino, por exemplo, se eu estiver copiando o dockerfile.dev. Sempre será copiado para o diretório de trabalho; portanto, aqui não precisarei especificar /home/node/app. Então, lembre-se do contexto, uma vez estabelecido o workdir.

Vamos continuar nossa jornada, é isso, e até a próxima.

## Transcrição

**[00:00]** Salve, Dés, beleza? O diretório de trabalho é importante para o projeto, pois define onde o projeto será executado. Quando se entra no container via bash ou sh ou qualquer outro terminal, ele abre no diretório de trabalho. Além disso, outras ferramentas reconhecem isso, como o docker desktop, o vs code, outras ids e etc. Não existe um lugar correto para o diretório de trabalho. Você verá que muitas imagens usam barra app ou barra usr barra source, que é um diretório do Linux, que fica com código fonte de libs e outras coisas, ou até mesmo o diretório barra home.

**[00:46]** O importante é que seja um diretório que o usuário padrão tenha permissão de escrita. Vamos fazer um teste. Uma vez que temos o usuário node na imagem, podemos escolher o diretório barra home barra node como diretório de trabalho, porque o usuário node tem permissão de escrita nesse diretório. Vamos criar a pasta e vamos fazer o diretório de trabalho. Podemos estabelecer diretamente a workdir com A pasta app não existe, mas ela será criada. Vamos fazer um teste no container. Então, mais uma vez, eu vou realizar um build dessa imagem e um docker run com o comando que nós utilizamos anteriormente.

**[01:39]** Mas aqui eu não preciso desse volume no momento. Então, agora, a pasta que é aberta aqui no bash já aponta para a pasta app. Quando a pasta não existe, ela vai ser criada. Mas o ponto aqui é justamente a quem ela pertence. Então, mais uma vez, vamos rodar o comando ls-la. E olha só, ela está pertencendo aqui ao usuário Node. Por quê? Por quê? Porque esse comando da workdir foi executado depois do usuário node.

**[02:39]** Eu poderia ter estabelecido a workdir antes? Sim, ela poderia ter ficado aqui em cima. Mas a diferença é que o usuário dono dessa pasta vai ser exatamente outro. Vamos fazer novamente o comando de build, o run novamente, e o ls-la. Olha só quem é o dono dessa pasta. Apesar do usuário node ter permissão de escrita em barra home barra node, mas a pasta pertence ao root e isso poderia trazer problemas para a manipulação dos arquivos. Então cuidado, se você vai fazer algo desse tipo aqui, aí você poderia fazer um run com o mkdir menos, na verdade menos p não precisa, barra on, barra node, barra app, para ele criar a pastinha app.

**[03:27]** E ainda, eu poderia fazer um chow. Que ficaria dessa forma, não precisaria do "-r", mas para ela pertencer ao usuário node. Mas isso não é necessário. Para que complicar-se, a gente pode simplesmente voltar como estava antes e deixar com que a pasta app pertença ao usuário Node, porque é isso que nós queremos. Nós queremos que essa pasta pertença ao usuário, que a gente não trabalhe com o usuário root, com o mínimo de permissões possíveis. Então, é assim que a gente vai trabalhar daqui para frente. Sempre devemos lembrar que, uma vez estabelecido o workdir, qualquer comando executado, seja o run, copy ou qualquer outra coisa, levará em consideração o contexto da workdir, ou seja, a pasta que está se rodando o comando ou para onde você está copiando, uma vez que você use o ponto como alvo, por exemplo, se eu estiver copiando aqui o dockerfile.dev.

**[04:32]** Sempre vai copiar para a pasta da workdir. Então aqui eu não precisaria colocar barra home, barra node, barra app. Então se lembre do contexto, uma vez estabelecido a workdir. Maravilha pessoal, então vamos continuar nossa saga, é isso aí e até a próxima.

---

← [Determinando um usuário padrão](../m03-dockerfile-para-desenvolvimento/f403-m03-a04-determinando-um-usuario-padrao.md) · [Dupla COPY e RUN](../m03-dockerfile-para-desenvolvimento/f403-m03-a06-dupla-copy-e-run.md) →
