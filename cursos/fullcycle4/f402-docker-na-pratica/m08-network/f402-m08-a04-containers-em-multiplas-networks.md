---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Network"
aula: 4
titulo: "Containers em múltiplas networks"
duracao: "08:10"
status: transcrita
conteudo_id: 14641
video_id: "3835ce26-f26a-4e53-82b5-9f9b7942661b"
temas: []
---

# Containers em múltiplas networks

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Network](f402-m08-network.md)

← [Conectando no MongoDB através de nossa aplicação](../m08-network/f402-m08-a03-conectando-no-mongodb-atraves-de-nossa-aplicacao.md) · [Network do tipo Host](../m08-network/f402-m08-a05-network-do-tipo-host.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, mostramos a aplicação com um Node se conectando no MongoDB e, por isso, colocamos tudo isso dentro de uma network. Agora vamos fazer uma experiência um pouco diferente: vou criar duas networks distintas, uma para back-end e outra para banco de dados. Eu apaguei aquela my network de exemplo que havíamos criado; ao consultar com docker network ls, você verá apenas as networks padrão.

Vou proceder da seguinte forma: dar um docker network create e chamar essa network de back-end net, e criar outra, chamada db net. Assim, teremos duas networks separadas. A ideia é subir a aplicação Node na rede de back-end e o MongoDB na network de DB para observar o que acontece.

Primeiro, vou rodar o MongoDB com o comando docker run -d, utilizando a flag --name para chamar esse container de DB, e especificar a network como DB-net. Ao executar docker ps, você verá o container DB rodando com o MongoDB.

Em seguida, vou rodar a aplicação em Node que desenvolvemos. Essa aplicação será colocada em uma network diferente, a network de back-end. Estou utilizando o mesmo arquivo index.js, que ainda mostra "db connected to mongo". Para evitar problemas, faço um novo build com:
my docker build -t my network, my node app network .
Isso gera a imagem para o build.

Após o build, tenho a back-end net. Agora, dou um docker run -d, utilizando --name para chamar o container de app, e especifico a network com --network, colocando backend-net, seguido do nome da imagem, que é mynode app network. O container sobe.

Ao executar docker ps, verifico que o container está rodando. Para confirmar a conexão, uso o comando docker logs app, que deveria retornar algum log. No entanto, não há retorno, o que indica que a aplicação em Node não conseguiu se conectar ao MongoDB. Esse comportamento ocorre porque os containers estão em redes diferentes.

O erro ocorre porque a aplicação tentou se conectar ao host DB na porta 27017, mas não conseguiu encontrar o endereço na network. Dessa forma, a conexão não foi estabelecida e surgiram efeitos colaterais. No caso do Node, acredito que esse container tenha caído. Ele caiu porque ocorreu um problema no processo do index.js, e, por consequência, o container morreu. Se eu executar o comando docker ps -a, provavelmente verei esse container informando que saiu.

Neste ponto, tentarei realizar uma ação em um container que saiu para verificar se o procedimento funciona. Caso contrário, recriaremos o container. É interessante notar que esse tipo de problema ocorre devido ao fato de os containers estarem em redes diferentes.

Uma solução interessante é fazer com que a aplicação participe de mais de uma rede. Normalmente, o comando utilizado para isso é docker network connect, que permite conectar um container a uma rede específica.

Portanto, conectarei a rede dbnet à aplicação, ou seja, ao container denominado app. Após a execução deste comando, o container em Node passa a integrar também a rede dbnet.

Em tese, ao iniciar a aplicação novamente, o container deverá ser iniciado. Verificando com docker ps, a aplicação aparece em execução há 4 segundos.

Ao analisar o log com docker logs app, percebe-se que o log anterior, que indicava erro, foi substituído por um novo log, informando que a conexão com o MongoDB foi estabelecida com sucesso. Essa mudança ocorre porque, na nova execução, o container foi incluído na mesma rede que o banco de dados.

O que aprendemos aqui é que é possível conectar um container a uma rede após seu início. Vale lembrar que essa ação não é necessária apenas na primeira vez; pode-se incluir o container na rede já durante o comando docker run.

Para exemplificar, removo o container com docker rm -f app e, em seguida, inicio um novo container com docker run especificando a rede backend-net. Adicionalmente, posso incluir outra rede, como a dbnet, utilizando a flag --network. Dessa forma, o container inicia e, ao consultar os logs com docker logs app, é possível verificar que a conexão com o MongoDB ocorre imediatamente, sem os logs antigos, pois trata-se de um container novo.

Isso demonstra de forma clara que é possível definir, de maneira seletiva, as redes nas quais um container participará. Ressalto que, em uma situação prática, não será necessário realizar essa configuração manualmente o tempo todo, pois, posteriormente, aprenderemos a utilizar o Docker Compose, o que tornará esse processo mais simples.

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente mostrou a nossa aplicação com um Node se conectando no MongoDB, né? E por isso a gente colocou tudo isso dentro de uma network. Agora a gente vai fazer uma experiência um pouco diferente, tá? O que nós vamos fazer? Eu vou criar duas networks diferentes. Uma network para back-end e uma network para banco de dados. Legal? Eu apaguei aquela my network lá de exemplo que a gente acabou fazendo. Então, se você for em docker network ls, você vai ver que eu só tenho aquelas networks padrões. Então, eu vou fazer o seguinte, eu vou dar um docker network create, eu vou chamar esse aqui de back-end net, e vou fazer uma outra de db net bacana, então eu tenho duas networks diferentes aqui separadas qual que é a minha ideia? a minha ideia aqui é eu vou subir a nossa aplicação com o node na rede de backend e vou subir o nosso mongo db na nossa aplicação, na nossa network de DB. Vamos ver o que acontece aí nesses casos.

**[01:11]** Vamos lá. Então, o que eu vou fazer primeira coisa é rodar o nosso MongoDB. Então, eu vou dar um docker menos docker run menos d docker run menos d menos menos name, eu vou chamar esse cara de DB, o nome do meu container, "-network", e o nome do network é DB-net aqui pra mim, rodando o meu Mongo. Então, agora aqui, eu dando docker ps, você vai ver que eu já tenho a minha aplicação chamada DB, aqui rodando bonitinha com o meu MongoDB. Perfeito. Agora, a minha outra coisa que eu vou fazer aqui vai ser o seguinte. Eu vou rodar a nossa aplicação em Node que a gente fez, novamente, tá? E essa aplicação que nós fizemos em Node, eu vou colocar ela numa outra network.

**[02:01]** Perfeito? Então, esse aí é um ponto importante. Eu vou colocar ela numa outra network, que é a nossa network de backend, então vamos lá só pra garantir que eu tô falando do mesmo arquivo index.js aqui aqui ainda tá como db connected to mongo, então basicamente a gente tá falando da mesma coisa, só vou rodar um build novamente aqui pra não dar ruim, tá? Então ó, my docker build-t, my network, my node app network, que é o nome da minha imagem, ponto para ele dar o build aqui para a gente, tá? Feito isso, o que a gente vai fazer agora então? Nós temos a backend net, que é a nossa network. Então eu vou dar um docker run menos d, menos menos name, eu vou chamar essa minha aplicação de app mesmo, beleza?

**[02:52]** Menos menos network, e eu vou colocar backend traço net aqui para mim. E agora o nome da minha imagem, que é mynode app network. É isso aí. Vou dar um run aqui pra mim, e o meu container botou pra subir. Então eu vou rolar agora aqui um docker ps, e você em tese vai perceber algumas coisas aqui, tá? Rodando o meu container. Primeira coisa, como que eu sei que esse cara se conectou? Eu posso dar um docker logs app, e ele vai retornar aqui pra mim algum log mas olha só que estranho galera, ele não tá retornando ainda nada pra mim, por que será? será que a minha aplicação com o node ela tá tentando se conectar ainda com o meu mongo db e não tá conseguindo?

**[03:41]** e o por que que eu poderia dizer isso aqui? por um único motivo, tá? Porque eles estão em redes diferentes, né? Então, olha só, ele ficou tentando por algum tempo se conectar com o Mongo, não conseguiu se conectar e a gente teve um erro agora aqui, ó. E esse erro foi basicamente, ó, ele tentou aqui se conectar, né, do DB 27017 e não conseguiu tá? a conexão ele não conseguiu simplesmente entrar, então assim o erro principal é que ele não conseguiu encontrar um endereço da network ele não conseguiu se conectar nesse host aqui chamado de DB e daí quando isso acontece, simplesmente a gente vai ter alguns efeitos colaterais.

**[04:30]** No caso do Node, eu acho que esse container deve ter caído. É isso mesmo. Ele caiu porque ele deu um pau no processo do index.js e daí o container morreu. Se eu der um docker ps-a, provavelmente a gente vai ver esse container aqui falando que ele saiu, né? Então, aqui é um ponto importante. Agora, eu vou tentar fazer uma coisa num container que saiu e ver se isso funciona. Se não funcionar, a gente recria. Olha só que interessante. Você concorda comigo que esse tipo de problema só está acontecendo porque eles estão em redes diferentes? Mas, uma coisa bacana é que eu posso fazer com que a minha aplicação, ela participe de mais de uma rede. E normalmente o comando pra isso é docker network connect e eu posso fazer que eu tenha uma conexão de uma determinada rede com um container.

**[05:26]** Então aqui eu vou colocar dbnet com a minha aplicação, com o meu container chamado app. Vou dar um enter aqui. E agora, o que aconteceu simplesmente? Eu falei que aquele meu container que está em Node, ele também faz parte agora da nossa net, dessa dbnet aqui pra gente. Então, em tese, se eu der um docker e pedir pra ele startar a minha aplicação, o que vai acontecer? Vamos lá. Docker ps, minha aplicação tá de volta aqui faz 4 segundos. Vamos ver como é que tá o log desse cara. Docker logs, app. E olha só, aqui era o erro anterior que a gente tinha, e aqui é o novo log que ele gerou, que ele conseguiu se conectar com o MongoDB, porque essa nossa nova execução fez com que a gente conseguisse fazer essa comunicação, porque essa nossa nova execução fez com que a gente conseguisse fazer essa comunicação, porque a gente colocou o container na mesma rede que o nosso banco de dados.

**[06:33]** Então, o que você aprendeu aqui? Como que eu consigo fazer um container se conectar numa rede depois que esse container foi iniciado? Mas lembrando, você não precisa fazer isso só da primeira vez. Eu posso botar ele na mesma rede, no mesmo meu Docker Run. Então, eu vou dar um aqui, por exemplo, docker rm-f app. Então, ele removeu o meu container. E agora eu vou dar um docker run de novo, app. E aqui tem network backend, net. removeu o meu container, e agora eu vou dar um docker run de novo, app, e aqui tem network backend net, e aqui, o que eu posso fazer? Eu posso passar também, né, a outras networks, caso eu queira trabalhar, então eu posso colocar db net aqui para mim, também, nessa parte da network, tá?

**[07:23]** Opa, na realidade, eu tenho que colocar menos menos network aqui também, tá? Opa, na realidade eu tenho que colocar menos menos network aqui também, né? Menos menos network, dbnet aqui pra mim. E agora, esse cara rodou meu container, vou dar um docker logs app, e pode ver que ele se conectou no meu MongoDB de cara, e não tem mais aquele log antigo porque esse container é um cara novo. Então, isso aí pessoal, faz uma diferença danada para você entender que eu consigo fazer de forma seletiva as redes que o meu container vai participar. E novamente, você não vai precisar ficar fazendo isso o tempo todo na mão, porque mais para frente a gente vai aprender a trabalhar com Docker Compose e as coisas vão ficar um pouco mais simples. Fech

---

← [Conectando no MongoDB através de nossa aplicação](../m08-network/f402-m08-a03-conectando-no-mongodb-atraves-de-nossa-aplicacao.md) · [Network do tipo Host](../m08-network/f402-m08-a05-network-do-tipo-host.md) →
