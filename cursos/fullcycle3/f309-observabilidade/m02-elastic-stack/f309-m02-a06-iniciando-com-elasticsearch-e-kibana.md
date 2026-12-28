---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 6
titulo: "Iniciando com Elasticsearch e Kibana"
duracao: "08:12"
status: transcrita
conteudo_id: 7126
video_id: "f3fe902b-ba94-4259-b81b-3ec21e12b889"
temas: []
---

# Iniciando com Elasticsearch e Kibana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Beats e Elastic Stack](../m02-elastic-stack/f309-m02-a05-beats-e-elastic-stack.md) · [Para usuários Linux](../m02-elastic-stack/f309-m02-a07-para-usuarios-linux.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou a hora de a gente começar a colocar a mão na massa, colocar Elasticsearch com Kibana para subir, para que então a gente consiga entender todos esses aspectos que a gente acabou falando aí sobre a parte de monitoramento, observabilidade, métricas, logs, tracing e tudo mais. Então, para que a gente possa fazer isso, o que eu vou fazer é o seguinte, eu quero mostrar algumas coisinhas aqui pra você. Seguinte, esse é o site da Elastic, e no site da Elastic é bem bacana você sempre dar uma olhada, porque grande parte da documentação que você vai encontrar sobre tudo isso que a gente está falando vai vir daqui.

**[00:51]** Então, é elastic.co e você vai ver aqui que só na parte de produtos ele já vai falar sobre o Elasticsearch, o Elastic Observability e a parte de security também que ele acaba tendo. Então, uma grande sacada aqui que eu dou pra você é fique de olho e todas as vezes que você for buscar no Google dê uma olhada se a pesquisa que você está fazendo está saindo ali no fórum ou até mesmo na documentação do Elastic. A gente vai ter alguns contatos com isso durante todo o nosso ponto. Uma outra coisa bem bacana aqui também que eu queria trazer pra você é essa parte aqui de exemplos de implementações prontas que já estão aqui no próprio repositório da Elastic. Inclusive, muitos dos exemplos que a gente vai usar, obviamente eu vou deixar muita coisa pronta para que você já pegue e já saia utilizando aí no seu computador, vem aqui desses repositórios aqui da Elastic. A própria Elastic tem diversos pontos prontos aqui para você conseguir trabalhar, desde para você subir um Elasticsearch, para você conseguir ter acesso aos agents que a gente vai utilizar, a parte do bits e tudo mais. Então, esse repositório aqui são coisas extremamente importantes para a gente se ligar.

**[02:19]** Recados dados em relação a isso, o que eu quero fazer agora nesse momento aqui pra você? Eu quero pegar aqui o meu Visual Studio Code e no meu Visual Studio Code eu tenho um arquivo do Docker Compose. Então, de forma geral, tudo o que a gente vai rodar aqui no nosso laboratório, no nosso computador, nós vamos rodar aqui no Docker, porque vai ficar muito mais fácil a gente conseguir trabalhar e você conseguir entender os componentes que a gente vai conseguir utilizar durante todo o processo, conforme a gente for utilizando toda a Elastic Stack.

**[03:06]** Então, por conta disso, eu já quero trazer alguns pontos importantes aqui pra você ficar ligado. Seguinte, eu tenho dois services aqui configurados. Um é do Elasticsearch, que no momento que a gente está gravando esse vídeo está na versão 7.13. Então, o que acontece? Tudo isso aqui é a parte de configuração do Elasticsearch. Um ponto importante que eu quero colocar aqui pra você é o seguinte, a parte de volume. Eu estou criando uma pasta chamada de Elasticsearch-underlinedata pra ficar no nosso computador. Assim, todas as vezes que a gente vir o Elasticsearch, a gente não vai perder os dados, porque a gente está trabalhando com containers Docker. Se a gente não cria um volume, não compartilha. Quando o container morrer, os dados são perdidos e, por conta disso, a gente está trabalhando dessa forma. Eu poderia ter criado um volume e passado direto o nome do volume aqui, ou eu poderia criar um Elasticsearch-data aqui e pedir pra ele criar no formato de uma pasta aqui pra mim, que é o que eu vou escolher pra ficar mais claro ali pra gente o que está acontecendo. Então, todos os dados do Elasticsearch ficam gravados aqui nessa pasta data dentro do container. Um outro ponto importante aqui também que eu estou utilizando, eu criei uma rede chamada de Observability. Por que eu estou criando essa rede? Porque você vai perceber que mais pra frente a gente vai ter um outro Docker Compose e uma aplicação que a gente tem e essa aplicação tem que conseguir falar, está na mesma rede do Elastic para que ele consiga monitorar. Então, por isso que eu estou colocando tudo dentro dessa mesma rede.

**[04:47]** O segundo ponto agora aqui é o Kibana, também aqui versão 7.13, o nome do container Kibana, porta 5601. E aqui tem duas variáveis de ambiente extremamente importantes. Uma variável de ambiente, que basicamente é o URL e o host, da onde que o Kibana vai acessar os dados do Elasticsearch. E nesse caso aqui, é nesse host aqui que é o Elasticsearch, porque ele vem do nome desse serviço. Somente pra você já ir se ambientando também, a porta padrão do Elasticsearch é 9200. Então, já vai se acostumando com toda essa parada, Kibana 5601, Elasticsearch 9200. Então, tem a definição aqui da rede.

**[05:36]** Então, nesse momento, o que eu vou fazer? Eu vou dar um Docker Compose app "-b", e vou pedir para esses dois camaradas subirem. Uma outra coisa que eu preciso que você fique ligado sempre, deixa eu até aumentar um pouco mais essa fonte aqui, para ficar um pouco melhor pra você ver. Mas, de qualquer forma, esses arquivos vão ficar disponibilizados aí. É o seguinte, o Elasticsearch demora um pouquinho para subir, principalmente na primeira vez. Então, se você dá um Docker Log Elasticsearch, você vai perceber aqui se esse camarada já subiu. Então, você vai ver se os logs continuam mudando, etc. e tudo mais. Como que eu vou acessar esse camarada? Como que eu vou ver se essas coisas estão funcionando aqui? Basicamente, o que a gente vai fazer é entrar aqui e dar um localhost 2.5601 para entrar no Kibana.

**[06:42]** Então, deixa eu aumentar aqui o meu zoom, para ficar um pouquinho mais fácil para você. E aqui é o nosso ambiente que a gente vai passar maior parte do tempo. E é isso que eu quero que você fique ligado, ou fique ligada com tudo que a gente está fazendo. No próximo vídeo, a gente vai dar uma exploradinha, um pouco a mais aqui no Kibana, para que depois a gente comece a pensar e organizar como que a gente vai trabalhar com as nossas métricas. Lembrando que o Elasticsearch, ele trabalha aqui para a Enterprise Search, ou seja, ele é um banco de dados, consegue fazer busca de tudo compilado. Ele trabalha na área de Security também e ele trabalha na área de observabilidade, que é exatamente essa parte que a gente vai utilizar.

**[07:34]** Então, ele até fala aqui pra gente, observabilidade aqui pra gente é logs, APM, metrics e uptime. A gente já vai ver no próximo vídeo que cada um desses pontos representa e como que a gente vai organizar esses caras para que eles sejam incrementados durante todo o nosso processo. Maravilha? Então, basicamente é isso aí galera. Espero que você esteja animado, animada, para que nós possamos dar seguimento e conseguir aprender mais sobre essa esteque que realmente é fantástica. Um grande abraço, tudo de bom e vamos que vamos!

---

← [Beats e Elastic Stack](../m02-elastic-stack/f309-m02-a05-beats-e-elastic-stack.md) · [Para usuários Linux](../m02-elastic-stack/f309-m02-a07-para-usuarios-linux.md) →
