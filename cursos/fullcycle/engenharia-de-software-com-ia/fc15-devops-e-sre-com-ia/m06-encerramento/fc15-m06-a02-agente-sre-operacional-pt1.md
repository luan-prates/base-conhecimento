---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 2
titulo: "Agente SRE Operacional pt1"
duracao: "05:25"
status: transcrita
conteudo_id: 18550
video_id: "2e392c36-5218-4b3d-946f-807297ad088e"
temas: []
---

# Agente SRE Operacional pt1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Introdução](../m06-encerramento/fc15-m06-a01-introducao.md) · [Agente SRE Operacional pt2](../m06-encerramento/fc15-m06-a03-agente-sre-operacional-pt2.md) →

## Transcrição

**[00:00]** Fala pessoal, sejam todos bem-vindos ao nosso módulo 5, nosso último módulo dessa matéria. Vamos falar um pouco mais aqui de como operar tudo o que a gente construiu no módulo 4. Então esse módulo é mais voltado para a prática mesmo, nós vamos praticar aqui, mostrar como vai funcionar, mostrar os agents funcionando, tudo lá dentro. Do nosso cluster Kubernetes. Então, a gente vai ter vários agents voltados para SRE e assim por diante. Então, vamos focar bastante aqui em prática. Então, se você ainda não construiu todo o ambiente, igual eu te fiz aqui durante nossos módulos aqui, construa o ambiente para você conseguir entender como esse módulo aqui vai funcionar, tá bom? Então, a gente vai ver sem scripts, sem...

**[00:57]** sem rodar nada assim manualmente, nós vamos falar somente com linguagem natural, escrever textos, mandar para a IA, ela vai fazer o processamento, nós vamos confirmar e ela vai executar o que a gente confirmar para ela, o que a gente aprovar. Tudo via Open Web UI, tudo com governança e tudo rastreável, que é o mais importante, a gente ter o rastreamento aí. Ok? Então, vamos aqui começar falando um pouco mais das ferramentas que vamos usar aqui no módulo, tá? É um pouco de chover no molhado aí, porém eu acho que é interessante a gente passar pelas ferramentas aqui. A maior parte dessas ferramentas a gente construiu no módulo anterior. Então, por exemplo, os Agents aqui nós construímos no módulo anterior, tá? O SRE Thresholder, o Postmortem Generator, o SRE Health Monitor, a gente construiu tudo no módulo anterior.

**[01:49]** O OpenMBI a gente subiu ele no módulo 3, ok? E a gente vai usar esses caras aqui para fazer as nossas orquestrações. Infraestrutura, K3D, com os namespaces da web MBA, observability, open-end UI, o ChromaDB para rodar a nossa base de conhecimento, guardar o nosso keynote de PACE, os MCPs que a gente construiu no último módulo, que a gente tem um Kubernetes MCP, que é o K8SMCP, o Prometheus MCP, o Fault Injection, e os incidentes MCP, ok? Governança e auditoria, que a gente vai falar aqui do LangFuse, nós já construímos, já está de pé, o QSuite e o BlastRadius, ok?

**[02:37]** Que a gente também já construiu tudo aí, legal? Então a gente vai focar aqui em quatro demos práticas, que a gente vai inserir um problema, diagnosticar aquele problema, Olhar como vai funcionar a governança daquilo e depois fazer um pós-mortem desse problema que a gente inseriu. Legal? Então, somente falando aqui da parte de aspecto de autonomia e assistivo. Aqui no assistivo, nós temos a IA sugerindo E explicando as coisas pra você. O humano decide e age, ok? Então é o que fazemos com Open Coding ou Copilot, por exemplo. Seguro, mas limitado.

**[03:25]** Então ele simplesmente vai te sugerir e você vai fazer as coisas. É limitado ali pra gente. O assistivo, a AI abre por requests, sugere mudanças e o humano aprova cada ação. Exemplo, o Security Agent que a gente criou lá no módulo 2. Tá bem? O supervisionado, a AI vai agir dentro de um Blast Range aprovado, ou seja, tudo que for aprovado ela vai conseguir agir ali. Então você primeiro aprova e depois a IA vai fazer a ação. Então aqui é o nosso SRE Agent que vai operar, por exemplo. Então nós vamos pedir para o SRE Agent fazer alguma coisa e vamos aprovar ele fazer aquela ação antes dele seguir.

**[04:13]** E o autônomo, a IA decide e executa. O humano defende as políticas. Porém, em ambientes de alto risco, não é legal a gente aplicar isso. Ambientes simples, ambientes de desenvolvimento, ambientes de HML, de homologação, nós podemos até aplicar. Mas ambientes de produção e de alto risco, não é bom a gente aplicar isso aí. Então, o nosso eixo vai operar no nível 3. Ele vai operar com MCPs, mas com um kill switch, que a gente pode parar qualquer coisa a qualquer momento, tipo, ah, não quero deixar ele fazer mais, eu bloqueei ele todo pra fazer isso. Com governança via incidentes MCP, tá bom? Então a gente tem um kill switch e governança dentro dos incidentes MCP.

**[05:01]** E vale notar que o nível 2 aqui, que é o assistido, corresponde ao modo de governança Copilot. Então o humano aprova cada ação, tá bom? É uma correspondência aí que a gente tem. O módulo semi-autônomo, onde a gente age a cada execução, opera dentro do nível 3, com tudo aprovado, igual eu já tinha dito.

---

← [Introdução](../m06-encerramento/fc15-m06-a01-introducao.md) · [Agente SRE Operacional pt2](../m06-encerramento/fc15-m06-a03-agente-sre-operacional-pt2.md) →
