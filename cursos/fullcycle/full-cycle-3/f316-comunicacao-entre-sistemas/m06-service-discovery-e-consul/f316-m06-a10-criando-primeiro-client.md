---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 10
titulo: "Criando primeiro client"
duracao: "08:04"
status: transcrita
conteudo_id: 7273
video_id: "e35bf4a4-9fdf-4625-96ec-ccc75ae08bc7"
temas: []
---

# Criando primeiro client

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Criando nosso cluster](../m06-service-discovery-e-consul/f316-m06-a09-criando-nosso-cluster.md) · [Registrando serviço](../m06-service-discovery-e-consul/f316-m06-a11-registrando-servico.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior, adivinha o que a gente fez? Nós subimos o nosso cluster, claro. E agora, o que a gente vai fazer? Nós vamos subir o nosso primeiro client. E esse nosso client, a nossa ideia é que nós possamos registrar um service nesse nosso client, legal? Então vamos brincar, vamos entender um pouco melhor como é que funciona toda essa dinâmica, maravilha? Então, vamos aqui na tela do meu computador, legal? Então vou chegar agora aqui, vou copiar, vou colar, e aqui eu vou chamar de consoleClient01, consoleClient01, conto consoleClient01, legal? Por outro lado, eu quero fazer algo para facilitar um pouco a nossa vida, tá? Então vou fazer o seguinte, para organizar um pouco aqui, eu vou criar um folder aqui chamado de clients. Está difícil, hein? Clients. Dentro desse clients aqui, eu vou criar um outro folder chamado de console01, legal? E essa pasta aqui, eu vou compartilhar aqui para a gente, tá? Deixa eu até dar um enter aqui. Eu vou compartilhar essa pasta aqui com a gente, para ficar no diretório de config, tá? Na hora que o console subir para a gente poder trabalhar, bacana? Então, vamos fazer o

**[01:44]** seguinte aqui, eu vou fazer assim, eu vou colocar aqui um volume, volumes, e aqui nesse meu volume, eu vou colocar ponto clients, barra console01, foi isso que eu coloquei aqui, console01, isso aí, console01, dois pontos, barra etc, barra consoleD, show? Então quando eu subir esse client, a gente vai estar compartilhando, então eu consigo digitar, né? Tudo que a gente precisar criar de arquivo nessa configuração aqui. Maravilha? E agora, galera, eu vou fazer o seguinte, tá? Para que a gente não fique com esse terminal super apertado, que a gente ficou da última vez, eu vou pegar o meu terminal aqui, tá?

**[02:36]** Espero que fique melhor para você conseguir enxergar, tá? Mas é melhor eu pegar esse terminal, porque vai ficar com mais espaço aqui na tela. Daí qualquer coisa, você coloca em full screen aí, para a gente trabalhar. Então agora, eu vou dar um docker compose app-d, e ele vai criar, basicamente, para a gente, o que? O nosso consoleClient01. Então você dá um docker compose ps, você vai ver aqui que eu tenho os nossos caras, opa, eu subi dois hostnames iguais, deixa eu dar uma olhada, acho que eu fiz alguma besteira, consoleClient01, consoleClient01, console01, por que que ele está aparecendo aqui? Ah não, tá certo, consoleClient01, consoleServer1, consoleServer2 e consoleServer3. Perfeito. E agora, o que que eu vou fazer? Eu vou dar um docker exec-it, consoleClient01, sh, e estou aqui dentro do nosso cara. Por enquanto, eu vou aumentar melhor a fonte aqui, para vocês conseguirem ver um pouco melhor, legal? Agora, para a gente conseguir subir melhor o nosso client aqui, eu vou fazer o seguinte, tá? Deixa eu deixar sempre um espacinho aqui, para eu conseguir acessar o nosso cara aqui, vai ficar melhor.

**[04:10]** O que que eu vou precisar fazer? Eu vou precisar rodar, basicamente, comandos aqui para a gente trabalhar. Então, eu vou fazer o seguinte, qual que vai ser o nosso comando aí, nesse nosso caso, galera? Vai ser um comando muito parecido que a gente fez no nosso outro console, no nosso server, que vai ser o seguinte, a gente vai rodar isso, mas dessa vez, o nosso agente não vai ser server, ele vai ser um client. Então, eu vou dar aqui, um console, agent, e aqui eu nem preciso passar o nome, se ele é client, se ele é server, etc. Ele já vai entender que ele é um client. Se eu colocar menos server, ele vai entender que ele é server, se eu não colocar nada, ele entende que ele é client, legal? E agora, eu também preciso fazer o que? Dar um ifconfig, ver qual que é o IP desse cara aqui, é o 05, né?

**[05:08]** Então, eu vou fazer o seguinte, eu vou rodar aqui, um console, agent, agora aqui eu vou colocar menos bind, é igual ao IP que a gente precisa, menos data dir, data traço dir, que é igual a barra var, barra lib, barra console, legal? E agora, eu vou precisar também do config dir, né? Menos config traço dir, que é igual a barra etc, barra console.d. Vou dar um enter. Ah, eu não criei o barra var, barra lib, barra console, pronto, criando.

**[05:56]** Será que eu esqueci de subir uma flag? Deixa eu ver, barra config dir, data dir é igual a esse cara aqui, isso aí, faltou igual. Prontinho, subiu o nosso cara, mas se você olhar agora aqui, você vai perceber que ele está reclamando aqui pra mim, que ele não conseguiu encontrar nenhum console, e ele é um client, lembra? Então, o que eu vou fazer agora aqui pra gente, pra facilitar um pouco a nossa vida? Eu vou criar uma nova abinha aqui pra gente, vou dividir essa nossa tela, tá? Mas, diferente da outra, eu consigo, agora, entrar aqui no meu container docker, e eu consigo fazer o seguinte, console members, a gente vai ver que ele tá sozinho nesse cara, e ele é um client, legal? Então, agora, o que que eu vou fazer? Eu vou dar um console join, legal? E como é que era o IP do outro cara? 172.20.0 O ponto 4 era server, né? O ponto 4, pronto, ele entrou no cluster, tá? Agora, se eu der aqui um console members, a gente tem os nossos três servers, e a gente tem esse nosso um client aqui rodando pra gente. Maravilha, né? Show de bola, se a gente olhar agora aqui o nosso comando, você vai ver aqui desse lado que

**[07:39]** ele estava reclamando, que agora o agente conseguiu sincronizar. Maravilha? Ok Wesley, a gente fez isso, mas, e agora? O que que a gente vai fazer? Pra esse vídeo não ficar muito grande, a gente para por aqui. No próximo vídeo, a gente vai registrar o nosso próximo, o nosso serviço, nosso primeiro serviço que a gente vai fazer. Maravilha? Então, vamos nessa, até o nosso próximo vídeo.

---

← [Criando nosso cluster](../m06-service-discovery-e-consul/f316-m06-a09-criando-nosso-cluster.md) · [Registrando serviço](../m06-service-discovery-e-consul/f316-m06-a11-registrando-servico.md) →
