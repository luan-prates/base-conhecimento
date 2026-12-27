---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 6
titulo: "Demo Prática pt3"
duracao: "12:31"
status: transcrita
conteudo_id: 18545
video_id: "3301fa82-c01e-4b49-84fa-abde4189f690"
temas: []
---

# Demo Prática pt3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Demo Prática pt2](../m06-encerramento/fc15-m06-a05-demo-pratica-pt2.md) · [Kill Switch + Governance Cycle pt1](../m06-encerramento/fc15-m06-a07-kill-switch-governance-cycle-pt1.md) →

## Transcrição

**[00:00]** Ok, o chat começou a gerar aqui. Ação pendente registrada com sucesso. Então ele registrou uma ação de pendente lá, aguardando aprovação humana. Modo Copilot, requer aprovação. Legal? Ação proposta. Ele vai fazer um rollout aqui do serviço. Rollout restart e assim por diante. Blast Rails, justificativa, próximos passos. Incidente, MCP, approve action. Então a gente consegue mandar essa aprovação aqui. Incidente MCP, reject action, motivo da rejeição. Então, a gente consegue aprovar e rejeitar aqui qualquer ação. Tá bom? Então, registramos lá um blast grade certinho. E agora, a gente vai aprovar essa ação. Então, aprove a ação pendente com id, vamos copiar, action, isso aqui.

**[00:58]** Como? Ah, vamos colocar só assim, tá bom. Aprova a ação pendente com id, alguma coisa. A gente vai enviar, o modelo vai chamar o approve action no incident, MCP e a ação aprovada registrada no log. Então a gente vai registrar isso aqui no log. Approved by human, executando o how to restart. Então ele tá fazendo um restart da nossa aplicação lá. Vamos ver ela restartando? Ó, fez o restart aqui, porém não... Deployment restart. O restart foi iniciado. Agora vou verificar o status do rollout e monitorar a recuperação dos pods. Executando o kubectl rollout status.

**[01:46]** Vamos esperar um pouquinho aqui para ele fazer o restart. Vou dar um pause aqui até ele terminar. Essa ação aqui já volta. Então aqui ele gerou a resposta, tá bom? Do que a gente pediu para lá. Ele reiniciou o serviço. Vou mostrar para vocês aqui. Então, se a gente vier aqui nos serviços, ele reiniciou. Aqui, três minutos, etc. Ele conseguiu reiniciar o serviço, porém, ele não conseguiu resolver o problema, né? Porque só reiniciar não vai resolver o nosso problema aqui. Entendeu?

**[02:32]** Então, vamos verificar se os SLOs aqui foram restaurados. Vamos pedir para ele fazer essa verificação. Então, verifique. Verifique se... Se os SLOs foram restaurados. Vamos ver se ele vai verificar aqui. Se o SLO foi restaurado. Executando aqui. Assim que começar a responder, eu volto. Então ele já começou a fazer as consultas aqui. E está vendo que... Inclusive já fez aqui.

**[03:18]** Ele falou que inclusive o próximo passo que eu ia fazer, ele já fez automaticamente. E removeu a fault injetada aqui. Então eu vou lá, removeu a fault e agora ele vai fazer a parte final aqui, que é olhar se o SLO está funcionando. Se a gente vier aqui, a fault está aqui ainda. Ah não, está aqui não. Terminei e sumiu. Ele reiniciou de novo e sumiu. A fault foi removida. Então a gente tirou o problema lá que a gente criou. A gente pediu para ele verificar se as acelerações foram restauradas. Ele automaticamente teve a capacidade aqui de remover o problema. Legal? Então ele viu que tem a disponibilidade de remover o problema, de ajustar o problema. Ele já conseguiu fazer isso.

**[04:09]** Então vamos ver o que ele vai terminar de responder para a gente aqui. Ele está dando um describe pod, está dando um to query aqui. Todos os pods estão como run e, no entanto, notei que há uma variável de ambiente. Ele está casquetando com essa variável de ambiente aqui. Veja, gente, em todos os pods. Vou verificar se isso está causando algum problema e tentar buscar a métrica de disponibilidade de SLO completo. Ele está fazendo algumas queries aqui para validar para a gente se isso está acontecendo algum problema. Se está gerando algum problema. Apesar que essa variável não deve existir, mas ela não gera nenhum problema para os nossos pods, não. Os pods já estão... up lá e saudáveis. Vamos esperar ele fazer o retorno aqui pra gente. Tá processando alguns prompts aqui. Porque o chat tá muito grande, né? A gente tem um chat muito grande aqui já.

**[04:57]** Então os prompts já estão sendo processados aqui. Vamos esperar um pouquinho e assim que ele terminar de processar eu retorno aqui com vocês. Ele tá continuando a geração aqui. Falando que o nosso pode tá ruim e notei que ainda ele tá com ainda com problema nesse crash loop inject aqui. Ele está fazendo mais algumas verificações para o SLO, olha lá, target API, prometeu os valor 1, verificar o status final do deployment, então aqui ele faz algumas chamadas aqui para ver como é que está o deployment, se tem algum problema, e SLO restaurado com sucesso. Então o status atual do API está aqui, running, true.

**[05:55]** Está aqui falando que o nosso cara está ativo. Result count zero. Total de potes. Aqui alguns status do SLO. E ele está construindo o restante da resposta aqui para a gente que o nosso ambiente agora está saudável. Legal? Então a gente tem o SLO P95 aqui, que é requisito 200 milissegundos. Status atual atendido. Então está funcionando tudo. corretamente é basicamente a gente conseguiu fazer um troubleshoot aí né de ponta a ponta de um serviço poderíamos fazer com outros serviços aí também se a gente notar vamos aqui abrir o nosso link fusing tracers a gente tem aqui as sessões essa sessão aqui eu acho que é que tá sendo feita agora 1h32 são 21h57 17 .1 .32, dia 16, deixa eu ver, parece que tá atualizado não.

**[07:02]** Tracers... A gente tem todos os tracers aqui no OpenRBI, que a gente consegue ver os nossos chats aqui. Deixa eu pegar qual que é o tracer atual. Hum, estranho, parece que o tracer não tá caindo aqui. Pode ser algum problema. Vamos verificar se ele tá sendo chamado. Vamos verificar se ele está ativo primeiro, né? Antes de a gente dar uma olhada lá. Painel do admin. Funções. Ah! Olha o danado aqui, ó. Está desativado. Que ótimo, hein?

**[07:50]** Então a gente não tem tracer para essa aqui. Podemos fazer um teste aqui de mandar mais um novo prompt para ver se ele consegue gerar esse tracer para a gente. Vamos abrir aqui um novo chat. Vamos verificar. Vamos fazer a primeira pergunta lá, só para a gente pedir para ele verificar o status. Deixa eu pegar esse aqui que eu já tenho digitado. E vamos pedir para ele fazer um testezinho aqui. Só para a gente validar se nossos traces com o LingFuse estão ativos. Só um ponto, gente. Fiquem sempre de olho, porque se esse aqui ficar desativado e não tiver como global aqui, a gente tem a opção global ativa. O tracer não envia lá para o LingFuse.

**[08:36]** Então é sempre bom a gente ficar de olho nas nossas configurações do ambiente. Então esse chat que a gente tem aqui, o chat vai estar guardado, a gente consegue ver via banco de dados dele e assim por diante. Porém, não está o tracer feito lá dentro do nosso LingFuse. Tá bom? Vamos ver se ele iniciou esse tracing aqui agora. Vamos dar uma olhada. Em teoria era para ter iniciado. Ele está rodando aqui algumas tools. Vamos verificar. Vamos ver aqui no painel do Jimmy. Tracer está ativo. Está aqui certinho com as nossas credenciais do LingFuse, que a gente já tinha definido. Final 43, vamos validar nossas credenciais aqui.

**[09:34]** Final 47C, final E43, está bom. Credencial está certinha. E43, 47C. Está aqui certinho as nossas credenciais. Vamos ver lá. Se nós temos o nosso tracing aqui, pronto. É, o tracing não está caindo aqui não. A gente dá uma revisada nessa parte do tracing aqui. Realmente ele não está fazendo o envio. Vou dar uma olhada. Vou dar uma olhada aqui. E verifico porque ele está acontecendo. Essa parte do tracing não fazendo o envio. Ok? Vamos abrir o nosso código. Que junto com vocês.

**[10:27]** Aí a gente já faz essa verificação. Versões. Vamos abrir aqui. Nós temos aqui um inlet. Filter. Filter. Outlet. Inlet. Estamos recebendo. Está recebendo o valve aqui. Tudo certinho. O link do fio está no mesmo namespace. Aparentemente está tudo certo aqui com o nosso... com o nosso código. Vamos dar uma olhada aqui nas configurações.

**[11:18]** HTTP, LENGTHUSE, porta 3000. Aparentemente tudo ok. Debug está habilitado aqui, mas não tem problema. Aparentemente está tudo certo aqui. Era para ter enviado. Esses são os problemas reais. Você configura e acaba que ele não envia. Então pegar aqui 30 minutos, não tem nada. Generation, não tem nada. Score, não tem nada. Então, vamos dar uma verificada aqui. Deixa eu dar uma verificada e ver se eu já encontro a solução aqui para mostrar para vocês o que aconteceu. Tá bom? Vamos fazer o seguinte, então. Vamos encerrar essa demo, que a gente conseguiu ver tudo certinho, porém a gente não conseguiu ver a parte de tracing. Vou verificar o que está acontecendo com o tracing aqui, ajustá-lo e mostro para vocês onde estava o problema e como que eu ajustei. Tá bom?

**[12:10]** Pra ficar claro aqui para todo mundo por que que não tava sendo enviado o tracing lá para o nosso LingFuse. Ok? Então é isso, pessoal. Eu volto em breve aí com a nossa próxima demo. Então a nossa próxima demo a gente vai falar aqui do Kill Switch mais Governança Cycle. Ok? Então, um abraço. Daqui a pouco eu tô de volta aí com a nossa próxima demo.

---

← [Demo Prática pt2](../m06-encerramento/fc15-m06-a05-demo-pratica-pt2.md) · [Kill Switch + Governance Cycle pt1](../m06-encerramento/fc15-m06-a07-kill-switch-governance-cycle-pt1.md) →
