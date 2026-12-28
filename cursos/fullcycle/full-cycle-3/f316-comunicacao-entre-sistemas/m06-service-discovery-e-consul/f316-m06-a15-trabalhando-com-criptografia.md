---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 15
titulo: "Trabalhando com criptografia"
duracao: "09:13"
status: transcrita
conteudo_id: 7278
video_id: "e0464314-c13b-42a7-8494-3fb9abd39a9c"
temas: []
---

# Trabalhando com criptografia

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Sincronizando servers via arquivo](../m06-service-discovery-e-consul/f316-m06-a14-sincronizando-servers-via-arquivo.md) · [User Interface e dicas para Produção](../m06-service-discovery-e-consul/f316-m06-a16-user-interface-e-dicas-para-producao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar de um assunto muito importante. Você deve ter percebido o seguinte, quando nós estamos trabalhando com console, a gente dá um console join e a gente entra na rede. Porém, poxa, será que não tem nenhuma proteção? Qualquer um consegue entrar na rede do console? Então a gente tem que tomar cuidado com isso. E por conta disso a gente tem dois tipos de criptografia. Uma criptografia é em relação à criptografia do membership, ou seja, toda essa falação, essa sincronização dessas informações de membros, de entrada no cluster e tudo mais. Um outro tipo de criptografia que utiliza TLS, inclusive, mútuo ao TLS, que é o seguinte, você gera o certificado, um certificado mesmo, através de uma entidade certificadora, nesse caso pode ser um dos servers, e daí você gera os certificados do client, e você passa esses certificados ali em cada client, etc, e todo mundo consegue trocar a informação do catálogo, ter acesso ao API, e aí você consegue garantir essa segurança nesse lado.

**[01:18]** A gente vai ver a primeira forma apenas aqui, que é o seguinte, nós vamos garantir que todos os caras estejam falando a mesma língua, para ninguém sair entrando no nosso cluster, pelo menos. Então como que a gente vai fazer isso? Você vai ver que o console tem algumas formas bem simples de fazer, bem seguras, e você vai gostar de a gente fazer isso aqui. Deixa eu entrar aqui na nossa máquina. Se você perceber de cara, no server 01, eu até tirei o retry join, porque esse cara vai ser o primeiro a subir. Depois, no server 02, eu deixei o retry join apenas do server 01, e o server 03 eu deixei exatamente como estava, eu apenas coloquei o node name dele, eu até vou colocar o node name dos outros caras aqui, que é muito importante, que eu não tinha colocado.

**[02:18]** Node name 02, legal? E agora, como que eu faço para conseguir garantir que esses caras aí, eles consigam falar de uma forma segura nesse processo todo? Então, o console tem uma parada de criptografia, você passa um parâmetro aqui chamado de encrypt, e esse encrypt vai pedir uma chave, e eu tenho que gerar essa chave, essa chave é facilmente gerada através do console, você vai dar um console keygen, ele vai gerar essa chave, e essa chave vai ter que ser igual em todos os caras. Então, deixa eu voltar aqui, eu vou colocar encrypt aqui, tem que copiar até o igualzinho aqui, tá galera?

**[03:10]** E daí eu vou pegar essa chave e vou colocar, tá no server 2, eu vou colocar essa chave também no server 1, e não vou colocar essa chave no server 3, para a gente ver como é que as coisas funcionam. Show de bola? Maravilha! Então agora, a gente vai ter aqui, server 1, 2 e 3, uma coisa que eu fiz aqui, pessoal, só para evitar qualquer tipo de problema, eu dei um rm-rf barra tmp, para ele apagar todos os dados antigos do console, todos os exemplos anteriores que a gente fez, para não dar nenhum rolo aqui para a gente, para ficar mais claro para a gente mostrar. Legal? Então agora, o que eu vou fazer aqui? Eu vou subir o console, né? Vamos ver se eu tenho o comando console agent, ele vai subir, pum, e ele falou aqui, console agent está rodando.

**[04:02]** Show de bola? Maravilha! Ele não está conseguindo fazer eleição, porque só está ele ali no cluster. Legal? Agora, o que eu vou fazer? Também dei um rm-f, vou subir o agente aqui também, o servidor 2. Legal? Então vamos lá, vou dar um enter, e agora, olha só que interessante, um já consegue falar com o outro, então ele falou assim, joined, né? Ele já conseguiu falar com o outro aqui. Legal? E está falando, ele está falando que ele está configurado com encriptação, mas a gente não está com aquele TLS que eu falei, da conversa entre outros caras, mas essa parada já está encriptada.

**[04:47]** Então, olha só que interessante, somente para você ver. Se eu chegar aqui, não, não é nem aqui, se eu chegar aqui, aqui eu estou no server, deixa eu ver, server 01, se eu dar aqui um consul members, você vai ver que eu tenho dois members aqui, eu tenho o 01 e o 02. Show de bola? Perfeito, os dois alive. Agora, o que eu vou fazer? Eu vou no meu 03, e vou tentar subir esse cara aqui. Tá? Então, vamos lá.

**[05:34]** Consul, agent, esse aqui é o 03, o 03 não tem configurações de criptografia. Então, eu vou dar um enter aqui para você, e olha só o que apareceu aqui para a gente, olha só. Deu failed na hora de tentar entrar no cluster. Legal? Por quê? Porque aquele cara está sem criptografia, apareceu aqui, failed to join, porque não está com criptografia rolando. Será que é verdade, Wesley? Vamos ver. Eu vou chegar aqui, vou dar um consul members novamente, e você vai ver que eu só tenho duas máquinas. Então, somente quando eu tenho, somente quando eu tenho aquela chave de criptografia entre as máquinas, que é possível de eu conseguir entrar no cluster.

**[06:30]** Então, isso aí é um ponto super importante para você conseguir se ligar. Uma outra forma de você ver, por exemplo, que está com criptografia rolando, é o seguinte, eu posso tentar, por exemplo, escutar uma porta, a minha interface de rede TCP, e ver se eu consigo enxergar as informações sendo trafegadas. Legal? Então, isso aí é um exemplo claro, se eu consigo ver se os dados realmente estão criptografados. Então, eu posso rodar, por exemplo, um TCP dump. Será que ele tem TCP dump aqui? apk-u add-bind-tools tcp-dump apk-add-tcp-dump Como é que eu subo?

**[07:26]** Aqui, tcp-dump. tcp-dump Eu posso dar um... Deixa eu ver qual que é a interface de rede nossa. ifconfig é eth0, né? Então, olha só. Eu dou um tcp-dump menos i eth0 menos an e a porta que ele vai utilizar é a 8301 Olha só a informação. A gente está lendo tudo o que está sendo passado ali, mas a gente não consegue pegar essa informação porque está criptografada. Então, isso aí é um ponto super importante. Agora, obviamente, se eu chegar nesse meu cara e passar a nossa encryption key para o nosso server 03 e agora eu tentar subir o meu server 03 que não estava dando certo agora eu vou subir, ele vai ter a chave de criptografia vai conseguir entrar tá?

**[08:40]** E agora, se eu chegar agora aqui dar um console members vai estar os três caras aqui dentro. Show de bola? Então, galera, essa é uma forma que você pode ter bem simples para você conseguir trabalhar aí com o console. Show de bola? Então, um grande abraço aí para vocês e até o nosso próximo vídeo.

---

← [Sincronizando servers via arquivo](../m06-service-discovery-e-consul/f316-m06-a14-sincronizando-servers-via-arquivo.md) · [User Interface e dicas para Produção](../m06-service-discovery-e-consul/f316-m06-a16-user-interface-e-dicas-para-producao.md) →
