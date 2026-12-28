---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Do Zero ao Docker Hub"
aula: 3
titulo: "Gerenciando Linha de Comando do APP com argparse"
duracao: "07:54"
status: transcrita
conteudo_id: 66054
video_id: "6115acf8-8fa0-4192-8c9a-c23cd3e55a2d"
temas: []
---

# Gerenciando Linha de Comando do APP com argparse

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Do Zero ao Docker Hub](da18-m03-do-zero-ao-docker-hub.md)

← [Customizando Devcontainer](../m03-do-zero-ao-docker-hub/da18-m03-a02-customizando-devcontainer.md) · [Configuração Avançada de Logging](../m03-do-zero-ao-docker-hub/da18-m03-a04-configuracao-avancada-de-logging.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, tudo bem? Bem-vindos novamente a nossa aula. Então, continuando da aula passada que a gente configurou o VS Code, o Dev Container. Eu já fechei o VS Code, tá? Eu prefiro que você feche para você acostumar a abrir o VS Code e ele começar a pedir algumas coisas. Tá? Então, vamos aqui no diretório da loja. Code. Ele possivelmente vai pedir para abrir o container. Tá aqui. Então, vamos botar aqui para reabrir no container. Vamos olhar aqui os logs. Nossa, ele tá abrindo bem rápido. Tá dando certo, bem rapidinho. Tá aqui já aberto com o nosso VMV e agora a gente pode começar a programar. Finalmente, ele fica recomendando um monte de coisa para instalar esse VS Code. Tá, vamos finalmente começar a programar mesmo o nosso aplicativo. Bom, a ideia é a gente construir um aplicativo de linha de comando que eu passe dois parâmetros para ele e ele baixe os produtos ou baixe os cards.

**[00:55]** Tá? Então, para isso, primeiro vou criar um arquivo que vai ser responsável por colocar uma mensagem de ajuda se você colocar os parâmetros errados e conferir se os parâmetros estão sendo passados. Tá? Então, vamos criar um arquivo chamado help.py que é o arquivo que vai ter todas essas configurações. A gente vai começar utilizando um pacote do Python chamado Arch Pass. Esse pacote já vem com o Python embutido e vamos criar uma função chamada help. O que essa função vai fazer? Determinar se você passou os parâmetros, por exemplo, quando eu executar o aplicativo. Vamos supor que o aplicativo é app.py e você passou cards.

**[01:42]** E aí ele vai verificar se você passou esse parâmetro colocando o valor boolean em uma variável ou se você passou produtos, aliás. Se você passar menos, menos cards, ele vai baixar todos os cards lá daquela loja virtual e se passar menos, menos produtos, você vai baixar todos os produtos. Tá certo? Então, para isso, nós vamos utilizar a seguinte situação. Vamos criar um parser, tá? Então, é Arch Pass, argument parser e nós vamos dar uma descrição para o aplicativo. É um programa para baixar dados de loja virtual com esse argumento description. Aí depois, você vai adicionar dois argumentos para o parser, tá? Então, parser é de argument, aí você coloca o nome do argumento que vai ser passado na linha de comando, no caso, menos, menos produtos e qual a ação a ser executada, que é guardar um valor true, se isso aqui for passado para a linha de comando. E o que ele faz? Salva os produtos. Outro argumento seria o cards, a ação também é guardar o valor true e ele salva o cards.

**[02:48]** E no final, você vai retornar parser.parserArgs, tá? Ok, salvei. Aí a gente vai agora no app para aproveitar essa rotina help, né? Que vai retornar o nosso parser, Args. Vamos apagar essa linha e vamos colocar aqui help é igual a função era help somente? Vai ficar um pouco chato, né? O nome help, help repetido. Vamos mudar o nome dela para confighelp, melhor. Tá fazendo a configuração, então aqui eu vou chamar confighelp e vou importar. Então, é import from help confighelp.

**[03:36]** Aliás, from help import, é o contrário. Senão ia ficar from help import help e depois help igual a help. Fica meio esquisito. É from help import confighelp e aí esse help vai ter tudo o que a gente precisa relacionado à linha de comando. Tá, então a gente pode verificar se help.produtos, que é o primeiro, né? Tá aqui. E help.cartes, se foram passados. Se nenhum dos dois foi passado, eu tenho que botar algum tipo de mensagem de ajuda. Quer dizer, se não passou produtos e não passou cartes como parâmetro para o programa, eu vou ter que dar alguma mensagem de ajuda ou de erro e sair do programa, porque eu tenho que baixar pelo menos ou produtos ou pelo menos cartes.

**[04:35]** Então eu vou imprimir a mensagem. Precisa executar com produtos ou cartes. Ok. Só que eu preciso sair do aplicativo, então eu vou importar o pacote sys para ter acesso a função exit. sys.exit e eu vou retornar um código aqui. Pode ser 1001, por exemplo, o código inventado meu. E aí se eu não passar esses dois parâmetros, ou pelo menos um deles, o aplicativo vai sair. Se eu passar o parâmetro produtos, aí eu vou fazer uma ação, que por enquanto eu não vou colocar. E se eu passar o parâmetro cartes, eu vou fazer uma ação que por enquanto eu não vou colocar no código.

**[05:33]** No caso aqui no produtos eu posso colocar um print com baixando produtos e no cartes um print com baixando cartes. Vamos ver se isso vai funcionar. Bom, eu não quero executar usando o VSCode toda vez, tá? Apertando aqui o play. Eu prefiro executar pela linha de comando. E eu quero tentar executar mais ou menos como vai ser lá em produção. Em produção eu vou passar o caminho do executável. Normalmente eu passo o caminho do executável. Então, eu vou colocar um shibang no começo do programa. O que esse shibang faz? Ele usa o comando env para determinar onde eu tenho o Python 3 instalado.

**[06:19]** No caso vai ser na própria ambiente virtual, env. E aí ele executa os comandos seguintes do arquivo usando esse Python 3. Aí a gente não precisa chamar Python e o nome do arquivo. A gente basta somente chamar o nome do arquivo. E para isso eu vou colocar esse arquivo como executável. Então, olhando aqui, ele está dentro de app. Então, eu vou fazer changemod mais x app.py. E agora eu posso somente executar fazendo app.py. Como eu não passei nada, ele diz que precisa executar com produtos ou cards, que foi esse primeiro, certo? E se eu passar somente produtos, ele vai dizer que está baixando produtos.

**[07:07]** E se eu colocar somente cards, ele vai dizer que está baixando com cards. Pronto. Então, toda a questão de linha de comando já foi resolvida. E é o que a gente precisa fazer logo em seguida. Nós vamos ver como fazer logs. Por que eu preciso de logs em vez de prints? Porque eu preciso colocar isso daqui, essas mensagens, se forem de erro ou de qualquer coisa desse tipo, em um arquivo. E esse arquivo vai ser exibido fora do Docker quando eu fizer o comando docker logs. Então, consigo de fora do Docker, no host, ter alguma observabilidade do que está acontecendo com o meu aplicativo. Então, não fica uma caixa preta totalmente escondida. Mas isso aí vai ser na próxima aula. A log está ficando longa. Logos vai ser na próxima aula. Então, até a próxima aula. Tchau, tchau.

---

← [Customizando Devcontainer](../m03-do-zero-ao-docker-hub/da18-m03-a02-customizando-devcontainer.md) · [Configuração Avançada de Logging](../m03-do-zero-ao-docker-hub/da18-m03-a04-configuracao-avancada-de-logging.md) →
