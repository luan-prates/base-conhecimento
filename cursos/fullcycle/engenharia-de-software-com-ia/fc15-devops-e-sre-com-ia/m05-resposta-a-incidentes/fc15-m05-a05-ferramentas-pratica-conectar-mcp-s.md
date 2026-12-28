---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 5
titulo: "Ferramentas & Prática (Conectar MCP's)"
duracao: "12:13"
status: transcrita
conteudo_id: 18515
video_id: "7c66c17c-90ab-4649-bd15-94f6019f7f1a"
temas: []
---

# Ferramentas & Prática (Conectar MCP's)

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Ferramentas & Prática](../m05-resposta-a-incidentes/fc15-m05-a04-ferramentas-pratica.md) · [Ferramentas & Prática (Postmortem Generator)](../m05-resposta-a-incidentes/fc15-m05-a06-ferramentas-pratica-postmortem-generator.md) →

## Transcrição

**[00:00]** Agora, o próximo passo, a gente vai conectar os MCPs lá dentro do OpenWebWire. Lá já temos Kubernetes, K8S MCP, Prometheus MCP, Fault Injection MCP, que a gente construiu no vídeo anterior, e o Incident MCP que a gente acabou de colocar agora. Vamos pegar aqui a URL dele e já vamos adicionar. Lá dentro do nosso Open Web UI. Então vamos aqui, painel do admin, configurações, integrações, e vamos adicionar esse novo carinha aqui.

**[00:46]** Então ele vai se chamar, vamos copiar, colar o URL aqui, já está copiado, colei o URL. Ele vai se chamar Incidente MCP. Vou aproveitar que esse caso já está aberto, já copiar o nome aqui. Incidente MCP, Incidente MCP, colocar a mesma descrição aqui, tá? Testar a conexão. Ah, deu problema aqui na conexão, provavelmente porque está faltando parte da URL aqui. Então é .svc .cluster .local. Ah, deu problema na conexão de novo. Vamos entender o porquê? Vamos lá no Kubernetes. Segue-se. A gente tem um Incident MCP aqui na porta 8000. Vamos olhar lá por que está dando esse problema.

**[01:39]** Incident MCP, CRVC, porta, cluster, ponto, local. Está com problema aqui para salvar esse cara. Vamos copiar essa URL aqui. Vamos dar uma olhada como está esse... Ah! Minto. Faltou aqui uma parte. Vamos tirar aqui pra fazer um teste. Vamos ver se só com o nome do... Acredito que só com o nome aqui do... Do namespace ele já consegue conectar lá. Faltou um SSO aqui. Tá? Opa, não funcionou. Vamos ver como é que tá esse cara. Ah, não é SSO não. Barra MCP. E eu tô configurando no lugar errado também, gente.

**[02:32]** Estou configurando como OpenMPI. Aqui é diferente. Aqui é MCP. Estou configurando no lugar errado. Nunca vai funcionar. Agora funcionou certinho. Temos uma conexão bem-sucedida lá com o nosso serviço. Fechou? Então, salvei. Temos o nosso MCP aqui com uma conexão bem-sucedida. Podemos tentar fazer um teste aqui, mas eu não garanto nada que vai funcionar. Vamos fazer um teste? Vamos... Queen 3.5. Vamos ativar aqui o nosso Incident MCP e o nosso Kubernetes. Agora, o nosso Kubernetes tem a capacidade de fazer rollout, tá? Então, beleza? Ferramentas ativas aqui. Vamos aqui nas propriedades, nos controles aqui da nossa chamada.

**[03:21]** E vamos ativar aqui a chamada de função nativa. Então, vamos lá. Vamos fazer um teste aqui. Vou pedir para ele fazer o rollout dos meus serviços aqui, dos meus pods do meu app. Temos dois pods aqui, tá bom? Estão ambos como running. Faz cinco minutos que ambos estão rodando. Eu vou pedir para ele fazer o rollout restart desses carinhas aqui. Então, vamos lá. Preciso fazer o rollout restart dos Meus... do meu, né? Do meu deploy app API deployment. Ok?

**[04:06]** Vamos mandar para ele lá. Vamos verificar o que ele vai fazer. Então aqui ele me deu a resposta. Me deu aqui um kubectl get. O que ele trouxe? Olha, ele trouxe aqui para mim todos os deployments que eu tenho. Está tudo aqui listado. Legal? Depois que ele trouxe, ele veio aqui. Ação pendente registrada. Ação alguma coisa. Como esta operação é um rollout restart que pode acessar, que pode causar interrupção temporária dos pods, preciso de uma aprovação para seguir. Isso aqui que é o legal. A gente consegue pedir à IA para fazer e pedir para ela confirmar se você quer de fato fazer aquela ação.

**[04:53]** Então aqui é uma ação, rollout, restart deployment API. Pedi aqui, ele me deu o comando que ele vai rodar, kubectl rollout restart deployment, o nome do pod, "-n", que é o meu namespace. Ele me deu aqui impacto médio. Pods serão reiniciados com rollout, causando breve indisponibilidade durante o processo. Vamos falar com ele que eu vou aprovar. Aprovado. Vou mandar para ele que está aprovado. Em teoria, ele deve continuar o processo de rollout dos meus serviços agora. Ok? Registrou que sua aprovação foi registrada. Agora vou executar o rollout restart. Acabou de executar o rollout restart. Ele conseguiu reiniciar o meu pod.

**[05:42]** Vamos ver? Olha lá, eles reiniciando aqui. Legal? A gente tem um que reiniciou até 15 segundos e esse aqui com 6 segundos. Então a gente conseguiu fazer isso tudo. Com linguagem natural lá dentro do Kubernetes. Isso é muito legal, porque a gente consegue fazer bastante coisas interessantes aqui. Então, agora, eu vou pedir para ele pegar o status dos pods para mim. Vamos ver. Está pegando get, kubectl get, kubectl get pods, status detalhado do rollout. Olha lá, os pods reiniciados, criados em...

**[06:32]** 4h39, 19 aqui, provavelmente está no horário que é uma hora, está no horário 34. Ele está no horário aqui de UTC. Então, ele pegou aqui 4h e pouquinho da madrugada aqui. Foi completado o rollout com sucesso. Escreveu errado aqui, né? Foi completamente, não, está certo. O deployment foi completamente rolloutado com sucesso. Ok? Então temos uma ferramenta que consegue registrar as aprovações dos usuários e devolver todos esses dados aqui e fazer ações dentro do cluster Kubernetes para a gente facilitar nossa vida com linguagem natural. Isso é super interessante para a gente, tá bom?

**[07:20]** Próximo passo, vamos criar aqui no banco de dados. Não tem como a gente fazer um teste breve aqui, mas não vai ser muito aplicado. Vamos criar essas Keynote Base aqui, bem simples de fazer. O nome da Keynote Base vai ser SRE Runbooks, então vou copiar aqui do slide de uma vez. Vamos voltar lá no nosso OpenRBI, deixa eu colocar ele mais pertinho aqui para ficar mais fácil. A gente vai vir aqui em espaço de trabalho, conhecimento e novo conhecimento. Então a gente vai colocar SRE Runbooks, vamos colocar somente uma descrição simples aqui. Ele vai ser criado, ok? Agora nós vamos adicionar os arquivos aqui do Runbook que eu vou disponibilizar para vocês aí também. Legal?

**[08:09]** Vamos pegar aqui os arquivos do Runbook. Knowledge. Temos aqui quatro arquivos que a gente falou agora há pouco lá. Vou precisar adicioná-los aqui. Então vem aqui, carregar arquivo. A gente aqui vem carregar arquivo. Módulo 4. A gente tem aqui referência. Dentro de referência a gente tem... OpenUI. Knowledge. A gente vai recarregar esses quatro arquivos aqui. Vamos subir eles aqui para dentro. Já temos a nossa base de conhecimento pronta. Bem simples de fazer.

**[08:57]** Ok? Base de conhecimento pronta. A gente pode vir aqui, vamos colocar aqui, por exemplo, temos um agent aqui, nesse agent que eu quero editar ele. Vamos nesse agent e a gente pode selecionar a base de conhecimento aqui dentro, SRE, Rambux, ou até os próprios arquivos diretamente, tá bom? O mais interessante para a gente é selecionar a base de conhecimento como um todo. Então, base de conhecimento criada, bem simples de fazer essa parte. Vamos aqui atualizar o nosso Lengfuse Pipeline, porque agora eu vou precisar mandar informações adicionais para o Lengfuse. Então eu vou colocar aqui, vou pegar as pipelines, eu tenho o arquivo .filter aqui, Lengfuse Filter.

**[09:44]** A gente já tinha criado ele na última aula, no último módulo. Vamos aqui em painel do admin, funções, a gente vai editar ele. Vamos simplesmente... copiar tudo e colar o novo aqui. Vai estar disponível para vocês lá também. Então colou. Salvou. E pipeline nova disponível aqui do Lengfuse. Já enviando as informações para lá. Ok? Vamos aqui para o próximo. O que a gente vai fazer? A gente vai criar três modelos aqui. Lá dentro do OpenRUI. Um modelo de SRE Thresholder. Que vai ter o System Prompt, Knowledge, e as tools, os quatro tools que a gente tem de MCP.

**[10:31]** A gente vai ter um Post-Mortem Generator, que vai ser o System Prompt, mais Tool Incidentes, mais o Prometheus, mais o K8S, e a gente vai ter o Health Monitor, que vai ter Tools do K8S, Prometheus e Incidentes. Ok? Vamos lá, vamos fazer a criação. Bem simples também, a gente já criou alguns Agents na última aula, então é bem simples da gente fazer a criação aqui. Novo modelo, vamos selecionar aqui, primeiro vai ser esse SRE Threshold aqui. Copiar o nome dele, vamos dar o nome dele aqui em cima. O modelo base vai ser o GPT-3.5. Aqui no prompt de sistema, eu já tenho algum prompt de sistema pronto aqui para esse...

**[11:22]** para esse modelo que a gente está criando. Então esse é o SRE Threshold, vou copiar o prompt dele aqui e vou colocar aqui, tá bom? Temos alguns detalhes aqui do prompt, etc, depois se vocês quiserem é bom parar aí e dar uma olhada melhor, tá bom? Temos aqui os detalhes de tudo que ele vai fazer, a orientação de que ele vai fazer. Parâmetros avançados, vamos sempre habilitar aqui chamada de função nativa, ativo, e lá a gente vai selecionar a base, o system prompt, a base de conhecimento, o knowledge, vamos selecionar o nosso knowledge e vamos selecionar as quatro ferramentas conforme está descrito lá.

**[12:11]** Beleza? Feito isso, salvei.

---

← [Ferramentas & Prática](../m05-resposta-a-incidentes/fc15-m05-a04-ferramentas-pratica.md) · [Ferramentas & Prática (Postmortem Generator)](../m05-resposta-a-incidentes/fc15-m05-a06-ferramentas-pratica-postmortem-generator.md) →
