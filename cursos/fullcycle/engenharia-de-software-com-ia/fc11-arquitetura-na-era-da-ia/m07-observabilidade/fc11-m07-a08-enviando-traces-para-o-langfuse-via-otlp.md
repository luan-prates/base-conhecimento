---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 8
titulo: "Enviando traces para o Langfuse via OTLP"
duracao: "06:57"
status: transcrita
conteudo_id: 18755
video_id: "53a8db2b-5890-4e36-9eee-c57e82e3a7d6"
temas: []
---

# Enviando traces para o Langfuse via OTLP

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Enviando traces para o Jaeger via OTLP](../m07-observabilidade/fc11-m07-a07-enviando-traces-para-o-jaeger-via-otlp.md) · [Código e Docker Compose](../m07-observabilidade/fc11-m07-a09-codigo-e-docker-compose.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora eu fiz algo diferente, tá? O que eu fiz no final das contas? Eu comentei a linha aqui do OpenTelemetry, tá? E o que acontece aqui no meio de toda essa história? Ao invés de agora a gente mandar a informação para o Jaeger, com o endpoint em branco, tá? Já está configurado, inclusive, nas variáveis de ambiente. Se você for olhar no Docker Compose, eu não vou abrir ele agora aqui. Para ele enviar o quê? As informações aqui para a porta padrão que é a 3000, e aqui eu estou passando a Langfuse Public Secret Key para a stack do Langfuse funcionar, mas o interessante é que, por padrão, onde a gente tem um set default, vamos dizer assim, ele vai mandar todas as informações no formato, com os headers, inclusive, padrão, que o Langfuse precisa para fazer a parte de autenticação e tudo mais.

**[00:55]** Então, o que isso significa agora? Que quando eu rodar... aqui a minha aplicação, de cara você já percebe que eu pedi para colocar um localhost 3000, api / public / hotel, ou seja, aqui é o URL padrão que ele já vai enviar. Os headers, eu estou mandando um authorization e também o ingestion version aqui que ele pede. O que no final das contas isso quer dizer? Que agora os traces que eu estou fazendo, eles vão ser apontados para um outro backend, que nesse caso é o Langfuse. Então, quando eu digitar, por exemplo, me dê mais detalhes sobre SLA. Então, agora a gente vai passar por todo aquele processo, onde ele vai fazer o query planner, onde ele vai fazer o re-ranking, vai fazer a pergunta de volta, vai trazer as informações que eu estou querendo para montar.

**[01:50]** Então, ali é que ele achou os documentos, aqui tem todo o texto que ele colocou, e basicamente é isso que a gente tem. Agora, o que acontece? Se eu chegar aqui, eu estou no Langfuse, tá? E o Langfuse, ele é uma plataforma, assim, fantástica, tá? E uma das coisas interessantes, é bom que ela é open source, inclusive, tá? E ela compete com diversas outras plataformas muito boas também. A gente tem o Phoenix, a gente tem, inclusive, ferramentas proprietárias, como o Langsmith da vida, tá? Aqui, por padrão... foi criado um projeto chamado FCIA Reg, se eu vou aqui para o meu projeto, você vai começar a perceber aqui que eu tenho sete traces, porque eu fui testando, fui mexendo e tudo mais, por padrão, ele está trazendo aqui o meu projeto, utilizando aqui o GPT-4.1 Mini, é um modelo antigo já no momento que eu estou gravando esse curso, mas tudo bem, mostra a quantidade de tokens que foi utilizado, o quanto que eu gastei, ele traz os gráficos e tudo mais, tá? Agora, uma coisa que é importante é que, se você for nessa parte aqui de tracing, olha só que interessante. Quando eu vou aqui em tracing, você vai começar a perceber que eu tenho um monte de informação aqui para mim.

**[03:04]** E se você começa a olhar, cada informação dessa acaba sendo, No final das contas, um span que acabou acontecendo. E toda vez que eu tenho esse ícone aqui de type, é porque provavelmente ele fez uma chamada a um modelo. Então, isso aí que é uma das coisas importantes para a gente conseguir olhar. Se eu vou fazendo os filtros aqui, eu consigo filtrar pelo nome do meu projeto, que nesse caso aqui é o AI Pipeline. E aqui são as fases que eu consigo testar e etc, as tags e tudo mais. Então... Quando eu chego nos meus tracings, eu posso inclusive ver aqui como gráficos, linhas e tudo mais, eu consigo chegar em um desses caras aqui, por exemplo, no meu pipeline, e aqui nesse meu pipeline, deixa eu esconder esse cara aqui, deixa eu entrar aqui no meu pipeline aqui.

**[03:58]** Quando eu entro nesse meu pipeline, o que vai acontecer no final das contas? Ele mostra o histórico, aqui nesse caso, no formato de árvore. Então ele mostra o pipeline, nesse caso demorou 11 segundos, a somatória do que gastou foi isso. Então ele passou no query planner, um retrieval, um re-ranking e o answer generation. E aqui ele mostra o tempo que ele demorou em cada uma das etapas. Se eu clicar aqui em cada etapa agora, ele vai me mostrar. Query planning, o que aconteceu? Qual foi o path? Quais são os pontos, os atributos que acabaram a gente trabalhando aqui? E eu tenho... os dados todos em relação ao que ele trouxe de pipeline, quais são os atributos, quais são os atributos de query. Então, eu consigo ver os logs que foram enviados no meio de toda essa história.

**[04:48]** Se eu chegar no retrieval, eu tenho a mesma coisa aqui. Eu tenho os atributos, eu tenho as informações que foram enviadas, o re-ranking, mesma coisa em relação a tudo isso. Agora, uma coisa que é interessante é que eu também posso ver isso no formato de timeline. Então, quando eu venho para cá, olha só que interessante, eu começo a ter exatamente aquela visualização que eu tinha no Jaeger. Então, se eu clico aqui em Retrieval, eu clico e eu tenho as informações aqui de Retrieval para mim. Então, isso aqui que é uma das coisas muito, mas muito importantes. Por quê? Porque no final das contas, eu tenho nesse caso aqui, em uma plataforma grande como o Malang Fuse, uma forma de...

**[05:34]** conseguir, de forma geral, integrar, por exemplo, todas as chamadas que estão sendo feitas para os modelos, a minha parte de avaliação, a minha parte de custos, os meus prompts, eu consigo navegar sobre esses montes de recursos. Um desses recursos é essa parte de tracing. Então, se você perceber, eu acho que o grande ponto aqui de toda essa nossa explicação sobre observabilidade é... quais são, no final das contas, as possibilidades que eu tenho para conseguir medir o que está acontecendo em cada etapa da minha aplicação. E nesse caso, com o OpenTelemetry, nesse exemplo, que é o padrão, o protocolo e a ferramenta, o kit padrão de desenvolvimento para essa parte de observabilidade, você consegue fazer isso com a IA. Ou seja, ter isso é quase que obrigatório para você colocar uma aplicação em produção para saber de onde está a demora, de onde está saindo o dinheiro, o que está acontecendo, porque sem isso você começa, é como se estivesse pilotando um avião, mas sem nenhum dashboard, ou se você fosse dirigir um carro e não saber quanto de gasolina ele tem ainda para seguir.

**[06:48]** Então você fica cego. Nesse caso, você consegue olhar e entender cada etapa. Beleza? Espero que você tenha curtido e até o nosso próximo vídeo.

---

← [Enviando traces para o Jaeger via OTLP](../m07-observabilidade/fc11-m07-a07-enviando-traces-para-o-jaeger-via-otlp.md) · [Código e Docker Compose](../m07-observabilidade/fc11-m07-a09-codigo-e-docker-compose.md) →
