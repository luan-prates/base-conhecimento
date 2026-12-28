---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 1
titulo: "Como resolver problemas gerais que acontecem no Docker"
duracao: "03:57"
status: transcrita
conteudo_id: 14702
video_id: "79e8afca-7768-4fab-ae9f-ab1d2d106f7b"
temas: []
---

# Como resolver problemas gerais que acontecem no Docker

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Docker compose project name](../m04-compose-para-desenvolvimento/f403-m04-a17-docker-compose-project-name.md) · [Docker compose com e sem o -d](../m05-comandos-no-dia-a-dia/f403-m05-a02-docker-compose-com-e-sem-o-d.md) →

## Transcrição revisada pela plataforma

Continua a nossa saga aqui no nosso curso de Docker para Desenvolvimento. Nesse capítulo, nós vamos ver várias dicas em cima dos comandos do Docker e também outras dicas relacionadas ao manuseio dele no dia a dia, questões que você tem que observar para resolver problemas e também para ser mais eficiente com ele.

A gente vai começar falando sobre esses problemas comuns que acontecem com o Docker, e a gente tem que ter noção de que eles vão acontecer independentemente do seu sistema operacional. Aquela história que eu contei. É efêmero. Então, a gente já tem que ter ciência de que, no momento em que você estiver fazendo um docker build, um docker compose up ou outros comandos quaisquer, pode ser que o comando não execute corretamente e dê algum erro estranho com o Docker.

Mas, logo de início, não necessariamente isso é um erro do próprio Docker. Com o conhecimento dos fundamentos e das mensagens de erro, a gente vai acabar vendo ali se não é alguma coisa que eu estou fazendo errado no comando, se não é um Dockerfile que está com algum problema. Mas, depois de você verificar esses pontos, você vai aprendendo no meio do Docker, à medida que você vai mexendo com ele, e aí sim podem ser problemas do próprio Docker que está executando.

Isso vale tanto para o Docker Desktop quanto para o Docker Engine, tanto faz, esses problemas podem acontecer. Às vezes você está fazendo um docker build e dá um erro estranho, que ele não consegue terminar. Ou até mesmo você subiu os containers de modo correto e, no caso, por exemplo, dessa aplicação Node aqui que faz a conexão com o banco de dados, ele não consegue achar o banco de dados de jeito nenhum. E você colocou aqui o host como db e ele não consegue achar. Por exemplo, tem um problema de rede. Então, problemas de rede também podem acontecer.

E você vai lá, mata seus containers, roda de novo, e ele não funciona. Para esses problemas, nós temos uma solução bem simples. Por isso que a gente deve verificar se não é algo que a gente está fazendo de errado.

No caso do Docker Desktop, você simplesmente abre ele e faz o restart. Acredito que ele não vai aparecer aqui. Deixa eu reduzir um pouquinho, que ele aparece. Você chega aqui e faz o restart, que está logo aqui abaixo, porque a interface joga a mensagenzinha para baixo, e faz o restart.

No caso de um Docker Engine, você vai lá e faz o seu sudo docker restart. Isso aqui já soluciona a maioria dos problemas. O Docker restart costuma resolver a maioria dos problemas.

Para uma situação mais agressiva, a gente tem que reiniciar o sistema operacional. E eu estou incluindo aqui o próprio WSL. O WSL é uma virtualização e, muitas vezes, acontecem problemas. Então você vem aqui no seu PowerShell, DOS, enfim, o que for, aí você faz um shutdown e reinicia de novo. No caso do Docker Desktop, se ele estiver sendo usado aí na sua máquina, ele vai pedir para fazer o restart da integração ali, enfim.

É importante falar isso porque eu vejo muitos alunos com esses problemas. Você fica rateando ali. Não fica rateando muito tempo, a não ser que seja algo muito específico. Mas esse restart costuma resolver esses problemas aí.

Eu mesmo, às vezes, já fiz restart e depois fui perceber que era erro meu. Mas aí você vai ganhando casca, vai percebendo o que vai acontecendo. Esse ponto aqui é importante.

Então, vamos seguir a nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Conte Nossa sai aqui no nosso curso de Docker para Desenvolvimento. Nesse capítulo nós vamos ver várias dicas em cima dos comandos do Docker e também outras dicas relacionadas ao manuseio dele do dia a dia, questões que você tem que observar para resolver problemas e também para ser mais eficiente com ele. A gente vai começar falando sobre esses problemas comuns que acontecem com o Docker e a gente tem que ter noção que eles vão acontecer independente do seu sistema operacional, tá? Aquela história que contei, né? É efêmero. Então, a gente já tem que ter ciência que no momento que você estiver fazendo um docker build um docker compose up ou outros comandos quaisquer, pode ser que o comando não execute corretamente, deu algum erro ali estranho com o docker, mas logo de cara não necessariamente que é erro do próprio docker, com o conhecimento dos fundamentos e das mensagens de erro, a gente vai acabar vendo ali se não é alguma coisa que eu estou fazendo errado no comando, se não é uma dockerfile que está com algum problema. Mas depois de você verificar esses pontos, você vai aprendendo no meio do o Docker à medida que você vai mexendo com ele, aí sim podem ser problemas do próprio Docker que está executando.

**[01:30]** Isso vale tanto para o Docker Desktop quanto para o Docker Engine, tanto faz, esses problemas podem acontecer. Às vezes você está fazendo um Docker Build e dá um erro estranho, que ele não consegue terminar, ou até mesmo você subiu os containers de modo correto, aí no caso, por exemplo, dessa aplicação Node aqui que faz a conexão ali com o banco de dados, ele não consegue achar o banco de dados de jeito nenhum, e você colocou aqui o host como DB, ele não consegue achar, por exemplo, tem um problema de rede, então problemas de rede também podem acontecer. Aí você vai lá, mata seus containers, roda de novo, ele não funciona. Para esses problemas, nós temos uma solução bem simples, por isso que a gente deve verificar se não é algo que a gente está fazendo de errado. No caso do Docker Desktop, você simplesmente abre ele aqui e faz o restart, tá? Acho que ele não vai aparecer aqui.

**[02:23]** Deixa eu reduzir um pouquinho que ele aparece você chega aqui e faz o restart que está logo aqui abaixo porque a interface ela joga a mensagenzinha para baixo e faz o restart no caso de um docker engine você vai lá e faz o seu sudo docker restart tá isso aqui já soluciona a maioria dos problemas do docker restart tá o que já soluciona a maioria dos problemas para a situação mais agressiva a gente tem que reiniciar o sistema operacional e eu estou incluindo aqui o próprio wcl wcl é uma virtual, muitas vezes acontecem problemas, então você vem aqui no seu PowerShell, DOS, enfim, que for, aí você faz um shutdown, e aí já reinicia de novo, no caso do Docker Desktop, se ele estiver sendo usado aí na sua máquina, ele vai pedir para poder fazer o restart da integração ali, enfim.

**[03:27]** Então, é importante falar isso porque eu vejo muitos alunos com esses problemas, você fica rateando ali, não fica rateando muito tempo, a não ser que é algo muito específico, né? Mas esse restart aqui costuma resolver esses problemas aí. Eu mesmo, às vezes, já fiz restart e depois que eu fui perceber que era erro meu. Mas aí você vai ganhando casca, você vai percebendo o que vai acontecendo, mas esse ponto aqui é importante. Então, pessoal, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Docker compose project name](../m04-compose-para-desenvolvimento/f403-m04-a17-docker-compose-project-name.md) · [Docker compose com e sem o -d](../m05-comandos-no-dia-a-dia/f403-m05-a02-docker-compose-com-e-sem-o-d.md) →
