---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 7
titulo: "Dependência entre containers"
duracao: "11:01"
status: transcrita
conteudo_id: 6747
video_id: "2a502d0b-881f-4430-a814-8c40c9c441d3"
temas: []
---

# Dependência entre containers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Node vs MySQL](../m08-docker-compose/f302-m08-a06-node-vs-mysql.md) · [Opções - Dependência entre containers](../m08-docker-compose/f302-m08-a08-opcoes-dependencia-entre-containers.md) →

## Transcrição

**[00:00]** Agora pessoal, eu quero que você preste muito a atenção aqui no que eu vou mostrar pra vocês. O que acontece é o seguinte, nem tudo com o docker são flores, tá? E por que que eu tô dizendo isso aqui pra você? Porque muitas vezes você tem uma dependência entre containers. Vou dar um exemplo, muitas vezes você só pode, por exemplo, iniciar o seu container, sei lá, Node, quando o MySQL estiver de pé. Quando eu subo os dois juntos, vamos dizer ali, ao mesmo tempo, o MySQL demora um pouco pra botar. E se o Node tentar se comunicar diretamente com o MySQL, ele pode dar pau, pode dar um erro e pode até matar o container. Então a nossa pergunta aqui, que não quer calar é, como que eu faço pra que um container tenha uma dependência clara um do outro, e um container possa esperar o outro ficar pronto?

**[01:02]** Então a primeira coisa que vem aqui na nossa cabeça é um comando que fica claro aqui no próprio docker compose, que ele é chamado de depends-on, tá? Depends-on. E normalmente esse depends-on, inclusive, na versão 2 do composer, ele servia exatamente para fazer um container e esperar o outro ficar 100% pronto, tá? Mas isso não acontece mais na versão 3, tá? Então o que que eu vou fazer? Eu vou falar aqui, por exemplo, que o meu container, a app depende do meu container DB. Isso aqui, galera, simplesmente vai falar o seguinte pro docker compose, sobe primeiro esse container e depois sobe esse aqui. Mas isso não significa, entenda bem, isso não significa que esse container aqui vai ficar esperando o MySQL ficar pronto. Isso não é responsabilidade dele.

**[02:06]** Então nesse caso a gente precisa pensar o seguinte, como que a gente pode esperar o MySQL ficar pronto aí nesse nosso caso? Então por conta disso nós temos, nesse caso, diversas soluções, que são alguns scripts que a gente bota pra rodar como comando e ele faz exatamente isso, esperar um outro cara ficar pronto. Tem um cara muito famoso chamado waitforit, tá? Que faz exatamente isso. E tem um outro cara chamado de dockerize. Eu gosto do dockerize porque inclusive tem outras funções, tá? Mas eu quero mostrar esse cara aqui pra você. Essa imagem aqui é o repositório do dockerize e aqui a gente tem uma opção que a gente roda pra instalar esse cara aqui, legal? Então aqui na nossa imagem onde a gente for rodar o node, o que que eu vou fazer? Simplesmente eu vou chegar aqui na minha imagem do node, legal? E eu vou instalar o dockerize. Simples assim, legal? Ele vai baixar e vai instalar o dockerize.

**[03:19]** Então quando eu rodar o dockerize aqui pra mim, o que vai acontecer? Eu vou poder fazer essa chamada. Agora a grande sacada do dockerize é a seguinte, ele consegue verificar se algum cara está pronto. Eu vou mostrar pra vocês como é que isso funciona. Então olha só o que eu vou fazer, eu vou sair desse meu container, eu vou dar um docker compose app -d --build pra ele recriar o meu container app com o dockerize aí dentro agora, né? Então perceba que ele está baixando o dockerize, maravilha! Vamos aguardar um pouquinho, beleza! Agora eu vou dar um docker exec -it app bash e prontinho. E agora eu posso rodar um comando chamado de dockerize, dockerize. Tá aqui ó, tá vendo? Eu consegui rodar o dockerize aqui pra gente.

**[04:29]** Então o que esse dockerize faz? Eu vou rodar um comando e você já vai se tocar na hora do que que esse cara faz. Olha só que interessante, eu vou dar um docker, opa, eu vou dar um dockerize, ok? Menos o wait tcp 2.//db 2.3306 Quando eu der um enter aqui, o que que ele vai fazer? Ele vai ver se esse cara tá pronto. Se o nosso MySQL não estiver pronto, ele vai ficar tentando até esse cara ficar pronto. Como assim, Wesley? Olha só, eu vou dar um docker compose mais se quer db down, né? db down, opa, dá um db, dá um db docker compose dá um db, oxe, não sei mais fazer down Ah, tô dando um stop no meu db, não é down, é stop. Legal, então se eu dar um docker compose ps agora aqui pra você, o meu db saiu, tá? Meu db tá fora do ar.

**[05:58]** Então se eu chegar agora aqui ó, e dar um dockerize, olha o que ele vai fazer ele vai ficar esperando, legal? Enquanto esse cara não subir, ele vai ficar esperando e você escolhe qual que é o timeout. Aqui ele tentou por 10 segundos eu posso rodar e colocar assim ó, menos timeout 50 segundos e agora ele vai esperar por 50 segundos, por exemplo, legal? E depois que ele fizer isso, aí sim que esse cara, no final das contas, ele vai, como que eu posso dizer, rodar o comando final, que vai ser o nosso entry point, que vai manter o nosso container no ar, legal? Então é basicamente essa a ideia principal.

**[06:53]** Deixa eu ver qual que é o nosso entry point desse MySQL mesmo, do nosso MySQL aqui não, do nosso Node, deixa eu ver docker, docker-entrypoint.sh, esse que é o nosso entry point do nosso Node.js. Bom, é esse cara aqui, docker-entrypoint, legal? Então o que a gente vai fazer agora? Eu vou chegar aqui no nosso docker-compose, legal? .yml, e agora aqui o que eu vou fazer?

**[07:38]** Eu vou mudar o entry point desse cara, eu vou falar o seguinte, o entry point vai ser docker as-wait tcp://db3306, então agora ele vai ficar esperando esse cara aí, sei lá, por 20 segundos, timeout igual a 20 segundos, legal? E depois que ele conseguir subir, esse camarada, eu quero que ele chame o meu entry point, legal? Esse entry point, pessoal, é padrão dessa imagem do docker, tá? É o cara que está sendo chamado para o padrão, eu só colei aqui o nome dele porque é o que o nosso Node.js faz, legal? Então o que vai acontecer nesse nosso caso? Ele vai verificar se tem o nosso Node.js, o nosso MySQL de pé, se ele não tiver, ele fica aguardando por 20 segundos antes do container morrer, legal?

**[08:38]** Se ele conseguir conectar, aí o container sobe completamente, legal? Então vamos ver se essa parada funciona, o que eu acabei de fazer aqui pra gente. Então vamos sair do container, eu vou dar um docker com posap-b, menos menos build, apesar que o menos menos build nem precisaria, mas vamos rodar aqui o menos menos build mesmo. Perceba que o banco de dados começou a subir primeiro, por quê? Porque a gente tem aquele depends on, né? Então o DB sobe primeiro e a nossa app subiu depois. Então vamos lá, docker com posipf, os dois estão de pé, legal? Mas agora eu vou fazer o seguinte, eu vou dar um docker log app, vamos ver o que tem no log? Olha só, no nosso log, ele ficou esperando esse cara se conectar com o MySQL, quando o MySQL ficou pronto, ele deu connected e daí rodou o Node aqui pra gente. Se o nosso MySQL tivesse dado algum tipo de pau, ele ia ficar tentando, tentando, tentando até o nosso MySQL subir.

**[10:00]** Então isso aí galera, fiquem muito esperto, fica muito esperto em relação a todas essas informações, porque isso é muito comum de acontecer e tem, eu vou dizer, eu já perdi muito tempo tentando fazer um monte de coisa parecida. Existem alguns outros containers, etc, que eles já prevêem isso, então no script de entry point ele fica aguardando, sei lá, o postgres ficar pronto, faz um monte de rolo, mas o dockerize, o waitforit, tem diversos scripts que fazem isso aí pra você. Então eu realmente espero que você tenha entendido e compreendido a importância de ter um cara desse quando você tem dependências entre container.

**[10:45]** Ainda mais se um container só consegue subir se o outro estiver completamente pronto no ar. Beleza? É isso aí!

---

← [Node vs MySQL](../m08-docker-compose/f302-m08-a06-node-vs-mysql.md) · [Opções - Dependência entre containers](../m08-docker-compose/f302-m08-a08-opcoes-dependencia-entre-containers.md) →
