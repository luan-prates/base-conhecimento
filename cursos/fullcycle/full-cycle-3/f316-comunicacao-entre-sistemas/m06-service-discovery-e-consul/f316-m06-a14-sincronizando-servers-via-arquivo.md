---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 14
titulo: "Sincronizando servers via arquivo"
duracao: "10:44"
status: transcrita
conteudo_id: 7277
video_id: "374fa145-cf1f-4167-a0ab-750b9042ad5c"
temas: []
---

# Sincronizando servers via arquivo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Implementando checks](../m06-service-discovery-e-consul/f316-m06-a13-implementando-checks.md) · [Trabalhando com criptografia](../m06-service-discovery-e-consul/f316-m06-a15-trabalhando-com-criptografia.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente fez toda aquela parada de cheques e de forma geral eu mostrei já o que eu queria trazer aqui pra você em relação ao consul, que era essa parte de Service Discovery, como eu consigo registrar serviços, como eu não registro e tudo mais e etc. Por outro lado, eu quero deixar algumas coisas um pouquinho mais certas aqui pra você, para facilitar um pouco a sua vida quando você for subir os seus serviços, porque a gente está subindo serviços e digitando uma porrada de comando. Então o que eu vou fazer aqui para facilitar um pouco a nossa vida? Eu vou aqui na minha tela, eu vou fazer o seguinte, eu criei aqui uma pasta Clients, eu vou criar agora uma pasta chamada de Servers, nessa pasta de server eu vou colocar aqui uma pasta server01, nessa pasta de server01 eu vou criar um arquivo chamado de server.json E nesse server.json basicamente o que eu vou fazer vai ser o seguinte, eu vou passar tudo que eu preciso passar de parâmetros nesse arquivo e daí pra eu subir o agente do consul, vai ficar muito mais fácil.

**[01:27]** Então essa que é a grande pegada. Então vamos lá, vamos conseguir olhar essa parada aqui. Primeira coisa que eu quero fazer aqui é passar um parâmetro chamado de bind, underline ADDR e aqui o IP que a gente vai trabalhar. Wesley, como que eu pego o IP? Deixa eu olhar aqui os nossos IPs Consul, Members, nosso server01, o IP é esse cara aqui. Show de bola! Então eu tenho o IP agora do cara. Agora que eu tenho o IP, eu vou colocar assim por exemplo, bootstrap, bootstrap, underline, expect. Eu vou colocar aqui que ele espera dois servers, não tem problema. Três servers, ok? Agora eu vou colocar também um data, underline dir, que é onde ele vai guardar os arquivos do consul, que eu vou colocar um barra var, barra lib, barra consul. Também eu vou colocar o que?

**[02:36]** Isso aqui eu vou até colocar aqui em cima, que eu acho que é um principal. Vou colocar assim, server 2.true. É aqui que eu falo se esse meu agente vai ser servidor ou não. Se eu colocar falso, ele vai subir o meu agente ali, sem ser server, legal? E agora aqui eu posso colocar o node name, que por padrão vai pegar meu hostname, eu não preciso. E olha só que interessante, eu vou passar aqui um retry join, para toda vez que ele subir, ele já buscar os IPs. Então olha só que interessante, quais IPs que ele vai buscar aqui. Eu vou botar os IPs dos outros servers, tá? Então vamos lá, server 02, o IP é esse, e o 03, o IP é esse aqui.

**[03:31]** Maravilha! Então com isso aqui, galera, eu quando subir o meu server, automaticamente, o que vai acontecer? Ele já vai trabalhar nesse formato, legal? Wesley, como que eu sei que você não tá de conversinha? Porque a gente vai fazer isso, a gente vai matar o container de cara. E o datadir eu vou colocar a barra tmp, para não ter que ficar criando toda hora, tá? Então o que eu vou fazer aqui? No meu docker-compose.yaml, aqui em cima onde eu tenho o console.server, eu vou atachar um volume, igual o que eu fiz nos outros, mas adivinha só que eu vou colocar no volume? Eu vou colocar servers, barra server 01, é isso? Server 01, e aqui ele vai no etc console.d. Maravilha? Então olha só o que que eu vou fazer, eu vou aqui, e eu vou dar um docker-compose.app-d.

**[04:49]** Vou subir esse cara, maravilha, subi meu servidor, agora olha só o que eu vou fazer, eu vou entrar nonde que tá o meu server, meu server tá aqui, né? Ele deve ter caído meu terminal, legal? E agora o que que eu vou fazer? Eu vou dar um docker exec-it console.server01.sh, entrei no server, e agora eu vou rodar console.agent-config-dir, é igual a barra etc barra console.d. Somente isso, por quê?

**[05:42]** Porque agora ele vai ler o nosso arquivo JSON, e na hora que ele lê o nosso arquivo JSON o que que vai acontecer? Ele vai subir baseado em todas aquelas configurações. Então vou dar um enter, invalid key, retry join, o que que eu fiz aqui de errado? O que que você fez de errado Wesley? servers.join, retry underline join. Vamos rodar, prontinho, subiu e já sincronizou o meu member, legal? Então olha só que bacana galera, agora quando meu server subiu ele já entrou direto, digitei um pequeno comando e já ajudou pra caramba a minha vida, tá? E eu posso replicar todo esse processo, tanto pro meu server quanto pro meu client. Vamos fazer isso rapidamente com os outros servers, tá? Porque eu quero mostrar algo meio de bônus aqui pra você, tá um pouco fora do nosso escopo, mas eu não vou resistir, eu vou mostrar pra vocês. Então vou duplicar aqui pra ser server 02, e vou duplicar aqui pra ser server 03, legal? E aqui a cópia do server 02 é que o members do 02 o IP desse cara é esse, então vou colocar o bind pra esse cara aqui, e o IP

**[07:28]** do server 1 é 3, legal? Então ele vai buscar esses dois caras na hora que ele subir, achou? Agora no server 03 aqui, deixa eu renomear mais diretório, o que vai acontecer? Eu vou subir esse server, e no 03 o final dele é 4, e ele vai precisar aqui 2 e 3 aqui na hora de subir. Show de bola? Maravilha? Então agora que a gente tem esses arquivos configurados o que que nós vamos fazer? Vamos lá no nosso docker compose e vamos fazer a mesma alteração que a gente fez nos caras aqui, ó. Vamos botar o volume, a única coisa que muda é o 02, volume, a única coisa que muda aqui é o 03. Show de bola? Agora o que que eu vou fazer? Vou naquele cara, vou dar um docker compose app-d e ele vai recriar os meus dois servers. Opa, ele recriou um client meu? Não, né? Só recriou os updates, recriou o server 02 e 03. É, eu acho que foi isso, eu acho que deu certo, vamos torcer. Então vamos lá. Agora o que que eu vou fazer? Eu vou chegar nesse cara aqui, perceba que ele tá tentando se conectar com os outros caras e não tá conseguindo, tá dando connection refused. E agora eu vou subir o 02, legal? Então vamos lá. Console, agent, menos config-dir,

**[09:22]** é igual a, o config-dir é igual a barra etc, barra console.d, vou dar um enter, subiu e pode ver aqui que ele já conectou com um. Então se a gente chegar agora aqui, eu vou dar um console-members, já conectou. E esse aqui se você olhar, ele tá que falhou, porque o nosso serviço caiu, tá vendo? Então a gente tá com dois serviços de servidor no ar, então a gente tem que subir o serviço 03. Então vamos lá, subir o serviço 03, console-agent, legal? Menos config-dir, é igual a barra etc, barra console.d, sincronizou, vamos chegar agora aqui, vou dar um console-members, serviço tá no ar e agora a gente tem tudo num arquivo de configuração que nós precisamos pra botar pra rolar. Show de bola no nosso próximo vídeo, tem uma surpresinha pra você, com o que que eu vou mostrar, legal?

**[10:41]** Então vamos nessa, até o nosso próximo vídeo.

---

← [Implementando checks](../m06-service-discovery-e-consul/f316-m06-a13-implementando-checks.md) · [Trabalhando com criptografia](../m06-service-discovery-e-consul/f316-m06-a15-trabalhando-com-criptografia.md) →
