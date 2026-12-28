---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Pontapé inicial"
aula: 2
titulo: "Onde Container é executado"
duracao: "09:51"
status: transcrita
conteudo_id: 16295
video_id: "05bf15a2-3a52-4c95-8521-98847bd3892d"
temas: []
---

# Onde Container é executado

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Pontapé inicial](f405-m02-pontape-inicial.md)

← [Boas vindas e apresentação do curso](../m02-pontape-inicial/f405-m02-a01-boas-vindas-e-apresentacao-do-curso.md) · [Diferenças entre desenvolvimento e produção](../m02-pontape-inicial/f405-m02-a03-diferencas-entre-desenvolvimento-e-producao.md) →

## Transcrição

**[00:00]** Nesta aula eu quero conversar sobre onde que container é usado, mas talvez a gente poderia pensar assim, seria melhor falar onde que Docker é usado? Na verdade, não. Porque Docker é apenas uma das tecnologias que utiliza esse padrão de container, que é um padrão aberto de mercado. Então você vai encontrar outras N tecnologias que rodam também esses containers. Então é algo muito comum que você ali no seu desenvolvimento, na concepção da imagem para produção, você use Docker, mas em produção é uma ferramenta, uma tecnologia totalmente diferente, mas que vai ser compatível com essa imagem.

**[00:49]** Pode ser que eu utilize alguma tecnologia de Docker para poder rodar a minha aplicação em produção ou não. A questão é que nós temos que entender justamente essas várias ferramentas, saber a existência delas, entender que container é usado em vários lugares que não são somente cloud, porque quando a gente pensa container, fica imaginando só as nossas aplicações web, mas container é uma realidade em várias outras áreas que não são somente cloud, tá? Então, vamos conversar aqui sobre todo esse emaranhado de execução desses containers, começando pela ferramenta mais famosa em produção, que é usada para poder orquestrar esses containers, que é o próprio Kubernetes, que é chamado de sistema operacional da cloud.

**[01:41]** Teve uma época, inclusive, que Kubernetes usava o Docker como um motor de containers, mas foi decidido abandonar o Docker como motor de containers e foi substituído por outro. Isso fez com que Docker fosse menos usado em produção? Na verdade, não. A questão é que o motor foi substituído, mas as imagens Docker continuaram funcionando sem problema nenhum. Não teve que fazer diferença nenhuma. Mas vejam, faço as minhas imagens com Docker, mas o que roda em produção não é tecnologia Docker. Kubernetes é a principal tecnologia hoje para poder fazer essa orquestração de alto nível, que eu tenho esses múltiplos nós aqui como um exemplo, que são essas áreas em lilás.

**[02:29]** Aí eu tenho mais resiliência, mais escalabilidade para poder rodar a minha aplicação. E esses pods, que são essas áreas em verdinho aqui. Na verdade, o pod não é um container necessariamente, ele é chamado de uma unidade que roda um ou múltiplos containers. Então posso ter múltiplos containers rodando dentro de apenas um pod. Inclusive a Fullcycle utiliza Kubernetes. Você está vendo agora a sua aula num pod que está rodando dentro da nossa infraestrutura. Mas para muitas empresas Kubernetes não é necessário, acaba sendo uma bazuca para poder matar uma formiga. Apenas um Docker Compose em produção já é suficiente. Você pode pegar aí alguma cloud que já instala ele para você, já deixa o ambiente pronto, ou você faz a sua configuração.

**[03:18]** E aí você tem os seus containers igualzinho quando a gente faz o nosso Docker Compose local. quando a gente faz o nosso Docker Compose local. A questão é que quando você vai fazer os updates das imagens, vai ter downtime, sua aplicação vai cair, não tem múltiplos nós, e também se a máquina cai como um todo, você deixa os seus serviços totalmente fora. Mas é a realidade para muitas empresas. Aí se eu não quero trabalhar com Kubernetes, não preciso, vejo que é uma solução muito grande. Mas eu quero algo melhor que o Docker Compose, posso ir para o Docker Swarm, que é o Docker Compose tunado, vamos dizer assim. Ele trabalha múltiplos nós, então tem várias máquinas que vão abrigar os containers, aqui eu não tenho o conceito de pod, mas aí eu consigo fazer esses updates de forma mais eficiente, consigo continuar fornecendo os meus serviços caso algum dos nós caia, enfim.

**[04:22]** que algum dos nós caia, enfim. Mas aqui nós vimos duas ferramentas que são providas pela Docker, são apenas algumas das ferramentas mais Kubernetes que rodam, contêm produção. Existem N ferramentas, Rancher e por aí vai. A questão é justamente essa. Nós vamos até brincar com o Docker Compose, com o Docker Swarm aqui no curso, mas a questão aqui é justamente criar essa imagem ou entender o que rodeia ela para que ela seja de fato uma imagem que atenda os requisitos de produção independ independente de onde ela vai ser executada, qual dispositivo ou qual ferramenta que vai prover esse container.

**[05:13]** Mas, falando em termos de cloud, nós poderíamos voltar àquela comparação de máquina virtual com container, que justamente o container melhorou tanto para a gente que está querendo hospedar a aplicação, quanto para as empresas que querem alugar os servidores. Porque antes a gente alugava a máquina virtual inteira com o sistema operacional, com tudo que muitas vezes a gente não utilizava, e aí cada nova instância da aplicação era uma nova máquina virtual, um desperdício enorme de recursos. Pode ser para determinados contextos, máquina virtual seja mais adequado, mas para a maioria dos casos container vai ser melhor. As clouds vão acabar tendo um motor por debaixo, pode ser o Docker, pode ser o Kubernetes, pode ser qualquer outra ferramenta e aí você vai apenas alugar da cloud o pod, ou melhor, o pod não, os containers que você quer executar.

**[06:13]** Ah, minha aplicação precisa de três containers. Então você vai alugar um, dois e três. Ok. Para a cloud, ela está fornecendo apenas aqueles recursos ali. Se torna muito mais barato. Nós encontramos muitos serviços autogerenciados. Vamos falar desses serviços agora. Pegando aí das principais clouds, temos ali na AWS, na Amazon. O Amazon SS, que é o Elastic Container Service, você pode criar a sua aplicação web apenas num container, você está alugando apenas o container, quando ele não está rodando você não paga nada, isso funciona também para Microsoft, para Google tem a outra variação que é o Fargate, tudo isso aqui utiliza container sabe o que está por trás na verdade? é um Kubernetes então não tem dock a sua imagem pode ser dock mas não tem dock por trás aí tem da Azure, da Microsoft, o Container Services, do Google tem Google Cloud Run.

**[07:10]** Na verdade, hoje qualquer serverless permite que você execute um container que muitas das vezes acaba tendo um Kubernetes por detrás. Mas é muito mais conveniente. Também outros players que não são esses principais. Você sempre vai encontrar um serviço autogerenciado. Você não precisa mais alugar um servidor inteiro ou uma máquina virtual. Você quer apenas o container ou os containers que você quer rodar. Mas container é usado também em outras áreas, como em Edge Computing, que são essas computações que estão na borda. Nós temos esses dispositivos ali que podem rodar os containers também.

**[07:57]** Os dispositivos IoT. Vamos pensar em cenários que são mais restritos, como IoT, nós teríamos que ter imagens extremamente enxutas, muito leves, seguras. Então, dependendo do contexto que eu estiver, eu vou ter que fazer várias configurações na concepção da minha imagem para que ela atenda aquele contexto. Pode ser que para a minha aplicação que vai rodar ali na cloud, ela não precisa ser extremamente enxuta, seria bom se ela fosse a menor possível.

**[08:42]** Mas se ela for leve e segura também vai ajudar para que eu otimize também o consumo de recursos. Então nós temos várias técnicas e fundamentos e boas práticas para fazer a configuração dessa imagem, da escolha da imagem base que você tem ali no seu Dockerfile para que você gere essa imagem que vai atender esse contexto e também coisas que vão envolver a imagem que nós vamos discutindo ao longo do curso. Por isso que é importante entender esses princípios, fundamentos e boas práticas, porque nós vamos utilizar Docker que se destaca para poder criar essa imagem rapidamente, que seja leve, segura e eficiente, para ela poder ser executada em qualquer dos ambientes em produção.

**[09:32]** A questão não é onde ela vai ser executada. A questão é criar a imagem adequada ao contexto que ela será executada, porque ela vai seguir o padrão de containers e qualquer outra ferramenta vai conseguir executar essa imagem.

---

← [Boas vindas e apresentação do curso](../m02-pontape-inicial/f405-m02-a01-boas-vindas-e-apresentacao-do-curso.md) · [Diferenças entre desenvolvimento e produção](../m02-pontape-inicial/f405-m02-a03-diferencas-entre-desenvolvimento-e-producao.md) →
