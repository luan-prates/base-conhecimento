---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 8
titulo: "Testando disponibilidade das filas quorum"
duracao: "12:45"
status: transcrita
conteudo_id: 16082
video_id: "486c3593-2722-4405-902d-cd88e3559d00"
temas: []
---

# Testando disponibilidade das filas quorum

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [Exemplo prático com filas quorum](../m07-quorum-queue/f418-m07-a07-exemplo-pratico-com-filas-quorum.md) · [Número de nós recomendados para filas quorum](../m07-quorum-queue/f418-m07-a09-numero-de-nos-recomendados-para-filas-quorum.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos testar o funcionamento do cluster com as filas quorum. Nós vamos ver como ele se comporta quando o quorum não estiver funcionando. Então, utilizando o exemplo da última aula, nós temos três nós, nó 1, 2 e 3, esses que estão descritos aqui na tela. Nós vamos brincar de parar, subir novamente e ver como que ele vai se comportar aqui com a fila que eu e um ponto teste. O mesmo ambiente que nós estávamos utilizando na última aula. Então essa fila no momento ela tem o nó 3 como líder e os outros dois nós como followers, o nó 2 e 1.

**[00:47]** Ok, então nós temos aqui aqueles dois arquivos que eu vou reusar da última aula, o arquivo de publicação, que eu acabei comentando aquela parte de quantos nós essa fila vai ser replicada, porque ele mantém o padrão de 3, mas ele está no meio do código. E na hora do consumo, eu fiz uma limitação para o consumidor, colocando o prefet de 1 e ainda 5 segundos de atraso quando ele for consumir a mensagem, porque em determinado momento nós não vamos ter o quórum. Eu vou rodar o consumidor para ver como ele se comporta. Ótimo. Então, a primeira coisa que eu vou fazer é parar um nó. Vamos pegar aqui o próprio nó 3, que é o nó líder daquela fila. Eu posso parar aqui pelo docker desktop nesse stop que é bem simples, ou rodando um comando. A gente pode fazer docker-compose-f apontando para o arquivo do quorum, que nós estávamos utilizando, stop mais reptmq-node3.

**[02:00]** Vamos parar ele por aqui. Então pronto, ele já está fora. Então quando eu voltar agora para o Raptime QManagement, estou rodando na porta 15672 e ele está ativo no nó 1, então não tem problema que nós vamos ter esse management funcionando ainda. Mas olha só que ele começa a ficar lento, porque ele sabe que tem o terceiro nó e ele está tentando se comunicar com ele e não tem nenhuma resposta. O teu browser mostrou ali um aguarde, porque demorou um pouco. Vamos aqui para a fila, ou melhor, primeiro para overview, onde mostra os nós, nós vamos ver que o nó 3 vai estar lá totalmente off.

**[02:54]** E aí ele demora um pouco para poder dar essa resposta, exatamente por conta dessa comunicação, e tem como mudar alguns parâmetros para o timeout ser um pouco menor. Então, o nó 3 não está rodando. Qual é o impacto disso para a minha fila 1 aqui? No momento, nenhum, porque ela vai continuar operando. Ele elegeu o nó 2 como líder. Está vendo? Então, o nó 1 continua como follower. Então, vamos fazer aqui uma publicação. Então, eu vou rodar o comando do exec no node.js, npx node.mon, source apontando para a pasta 17, publisher.ts.

**[03:48]** Se ele der aqui o clean exit, então significa que deu certo. Pronto, então tenho mais mensagens, provavelmente ele vai mostrar aqui 36 mil, que são as mensagens que eu tinha. Eu tenho alguma coisa ativa aqui? Pior que eu tenho. Eu estava com o consumidor ativo, eu parei ele aqui. E nesse contexto, como eu já havia falado, e é importante relembrar, não importa em qual nó que eu me comunique. Eu não posso me comunicar agora com o 3. Se tivesse o 3 aqui, eu não iria conseguir fazer nada no Raptime Queue. Então, o que seria aconselhável é a gente ter aqui uma lista de hosts do Raptime Queue e um código para poder fazer o reconnect. dá para poder implementar isso na mão, tem libs que permitem você já usar a funcionalidade da biblioteca, por exemplo, no Node.js tem o amqp-connection-manager, justamente para poder ajudar a fazer essa conexão, porque com a lib padrão, só aponto aqui um endereço.

**[05:05]** Então, ele fica verificando ali se o RaptimeQ está funcionando, caso contrário, ele tenta reconectar com o endereço ou vai para outro, enfim. Seria até um bom exercício de programação. Então, nós conseguimos publicar, e aqui eu estava rodando o consumo. Vamos ver aqui que ele está consumindo a mensagem. Então, ótimo, ele vai demorar bastante para consumir a mensagem. Mas e se agora nós pararmos o 2? Vou parar aqui direto. pararmos o 2 para aqui direto. O estado da fila está como running.

**[05:53]** Agora eu vou atualizar. E aí ele também vai ficar um pouquinho lento, justamente porque ele tenta esperar o nó da resposta que está ok. Mas ele já vai aparecer aqui. Ele vai carregando de forma lenta o management. É só ter a boa paciência. É bom mostrar isso aqui para que quando você for fazer o teste não ache que está acontecendo alguma coisa de errado. Então, eu parei, foi o 2, não foi? Ah, foi o 2, mas não ia funcionar. Eu parei aqui o 2, então o quórum de 3 é 2.

**[06:48]** Eu tenho as informações da fila ainda como nó 2 aqui, mas ele está mostrando que nós estamos em minoria. E agora eu só vou ter um ativo. E aí, será que eu consigo fazer um consumo de mensagens? Deixa eu vir aqui para ver, viu? O ruim é só de ficar lento para carregar, se você quiser dar uma olhada no que acontece por trás, tem chamadas que elas ficam ali, pendem, ele está fazendo com o http do browser, aí ele fica guardando, nós temos os dois nós que estão fora. Então vamos tentar rodar aqui o consumidor. Ele estava até rodando na verdade, mas eu vou rodar ele aqui. E o consumidor tem um console.log antes de iniciar o consumo, falando que o consumo está guardando tarefas.

**[07:40]** Pronto. Então, veja só que ele não consegue pegar nenhuma nova mensagem, porque nós tínhamos milhares de mensagens ali na fila. Então, é um comportamento comum de acontecer. Ele já teria mostrado aqui um console.log de alguma mensagem. Então, não consigo consumir mensagens e publicar também, vou rodar aqui o publisher. Se bem que o publisher nós não temos nenhum console.log para poder ver, vamos colocar aqui vamos colocar aqui para poder publicar mensagens, vamos ver se ele chega nesse console.log.

**[08:31]** Está vendo que ele está agarrando para poder chegar no console.log? Na verdade, aqui em cima nas acessões que ele tenta comunicar lá com o AppChemQ, e o AppChemQ fica lento para poder responder em relação à fila, porque ela está com o quórum minoritário. Então aqui ele publica, mas para ele publicar ele tem que mostrar essa mensagem que é quando o NodeMon termina o processo. Está vendo que ele não consegue também?

**[09:19]** Então nós temos uma falha. E aqui nesse ponto nós podemos implementar melhorias, tipo, se você estiver publicando e ele não conseguir, porque olha só, ele está engasgado ali, né? Vou colocar de novo o console.log. Ele vai chegar ali na publicação de mensagens. Pronto. ele vai chegar ali na publicação de mensagens então ele tem as 10 mil mensagens publicadas mas aí que está a questão, vamos lembrar exatamente do Publisher Confirms que aqui ele está fazendo um file forget, mas mesmo assim ele demorou um pouquinho para poder fazer todo esse processo que costuma ser muito rápido.

**[10:16]** Como nós fizemos lá no Publisher Confirms de ter um timeout por causa do Pub a confirm, nós podemos implementar ali também para todos os casos do... está usando o rep team queue. Se eu estou fazendo a sessão e demorar um tempo, eu poderia lançar um erro. Se eu estou fazendo aqui um send queue e ele demora, também vou lançar o erro. Dá para poder implementar isso no JavaScript com um set timeout organizado para não ficar fazendo um setTimeout. E em outras linguagens de programação, vai ser uma função que vai envolver isso aqui de alguma forma e ela vai dar o strike passando aquele tempo ali. Então, nós podemos fazer isso tanto no consumidor quanto no publicador, mas quando você tem um ambiente desse, é muito importante ver a saúde do seu cluster, porque nós precisamos saber se tem como pegar essas informações do OptimQ, se a gente tem filas com estado minoritário, então elas não estão funcionando.

**[11:27]** Então isso deveria criar alertas, aí a gente entraria aqui em uma outra seara. Mas também dá para poder fazer configurações aqui na produção. Porque imagina que você está fazendo uma venda, que você vai publicar a mensagem na fila para que seja gerada a nota fiscal. A gente está usando muito esse exemplo. O seu site está recebendo muito acesso. Se você tem um delay alto por conta que o ReptimiQ está lento, esse delay pode acabar com o seu sistema, porque você está prendendo a sua requisição. Então, a gente deve sempre se preocupar com o timeout em cenários mais complexos. E também até usar health check nos próprios programas. Eu posso ter um health check nessa aplicação minha de publicação, que é o AppChemique, que não está ok.

**[12:12]** No consumo também, eu poderia ter um health check para até quicar o consumidor, para ele não ficar rodando à toa. Já que ele não consegue consumir, não tem porque ele ficar usando recursos desnecessários. Mas a gente viu aqui que as filas quorum garantem essa segurança. Então, a gente sempre olha pela maioria em relação ao número de nós.

---

← [Exemplo prático com filas quorum](../m07-quorum-queue/f418-m07-a07-exemplo-pratico-com-filas-quorum.md) · [Número de nós recomendados para filas quorum](../m07-quorum-queue/f418-m07-a09-numero-de-nos-recomendados-para-filas-quorum.md) →
