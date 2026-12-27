---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 7
titulo: "Visão Geral, End-to-End, Arquitetura"
duracao: "08:43"
status: transcrita
conteudo_id: 18541
video_id: "40cd6fd6-de31-4836-84c7-aed985416c8d"
temas: []
---

# Visão Geral, End-to-End, Arquitetura

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Ferramentas & Prática (Postmortem Generator)](../m05-resposta-a-incidentes/fc15-m05-a06-ferramentas-pratica-postmortem-generator.md) · [Deploy do Fault Injection MCP](../m05-resposta-a-incidentes/fc15-m05-a08-deploy-do-fault-injection-mcp.md) →

## Transcrição

**[00:00]** Ok, automação criada. E agora a gente vai desativar ela aqui também, para a gente não precisar gastar recurso aqui à toa. Tá bom? A outra aqui ainda está rodando. Meu computador começou a fritar de novo, porque ela está processando muita coisa. Então eu vou provavelmente parar a execução dela lá, porque a gente tem muito... Ela gasta muito recurso. Vou parar a execução, mas quero que vocês testem aí depois. A execução desse cara agendado, para ele te entregar alguns resultados ali de maneira automática. Ele inicia, faz o processamento para você e te entrega o resultado de tempo em tempo com essas automações. Eu vou inclusive injetar aqui o meu modelo, porque o computador aqui começou a rodar muito forte aqui, não está aguentando rodar o modelo.

**[00:53]** Mas acontece, nas melhores famílias. Vamos subir aqui o modelo de novo. Download do modelo aqui. Vou pegar só o monitor de atividade aqui. E ver como é que eu subi a requisição aqui. Estava bem travado aqui mesmo. Ok. Vamos criar a última automação aqui que é esse postmortem remember. Ele vai criar para a gente um postmortem. A cada nove horas ele vai gerar um postmortem para a gente aqui. Se houver problema, né? Vamos gerar aqui mais uma automação. Nova automação. O nome dela é PostMortemReminder. Vamos pegar aqui o texto dela, PostMortemReminder. O description dela.

**[01:43]** Simples. E aqui o prompt. Tem prompt aqui. Para evitar que ela faça muita operação ou algo do tipo, vocês podem refinar o prompt. Vocês podem dar uma melhorada nele para evitar que ela faça tanta... Tanta coisa assim. Quando você colocar para rodar. Então ela vai usar o Pós-Mortem Generator. Cadê o nosso Pós-Mortem Generator? Está aqui. E vai executar a cada 9 horas aqui. Personalizado. E criado. Essa criou até rápido. Criado aqui o nosso Pós-Mortem. Que vai executar a cada 9 horas. Ok?

**[02:30]** Vamos também desativar ela. Porque a gente não precisa que ela rode agora. Então, pessoal, criamos aqui toda a nossa infraestrutura para a gente chegar na integração completa, que é a nossa demo lá do módulo 5. Legal? Então, a verificação aqui de end-to-end, a gente conseguiu simular um fault lá quando a gente criou o nosso MCPL para inserir um problema dentro dos nossos pods. A gente conseguiu configurar um SRE, Trace to Road, dentro do OpenMBY, que ele consegue receber alertas e MCP, gerar alguns pós-mortems, gerar algumas coisas que a gente precisa para fazer o diagnóstico de algum problema dentro da nossa infraestrutura.

**[03:18]** Basicamente... A gente conseguiu pegar alguns incidentes, a gente consegue pegar uns incidentes com linguagem natural, tá bom? Então aqui é bem possível a gente fazer com linguagem natural, É bem legal a gente fazer isso, tá? A gente conseguiu fazer uma consulta no Gnome de Base, claro que a gente não rodou, mas a gente vai rodar no próximo módulo aí, essa consulta no Gnome de Base, que a gente vai lidar, e a governança. A gente tem a governança bem feita aí que a gente consegue aprovar se ele vai tomar alguma ação de write dentro do nosso servidor. Então, qualquer ação de write que ele for tomar dentro do servidor, ele precisa de uma determinada aprovação lá dentro.

**[04:08]** Criamos algumas automações, tá? Só que essas automações eu vou fazer alguns testes com ela aqui pra ver se a gente consegue refinar. Só pra demonstrar como funciona, porque senão o meu servidor não vai conseguir rodar meu... Minha máquina local não vai conseguir rodar a parte do LLM, tá bom? Porque demora bastante para gerar, que é muito contexto. E o aluno vai revisar, editar e aprovar o pós-mortem aí no final, tá bom? A gente vai fazer tudo isso lá na próxima aula, ok? No próximo módulo. Então essa verificação vai confirmar que está tudo pronto para a nossa demo completa do módulo 5, tá bom? Então, aqui a gente tem a arquitetura completa para o nosso módulo 5. Temos o Open UI, que vai registrar tudo no LingFuse, vai chamar os nossos serviços de MCP.

**[04:55]** Aqui está só via StreamHttp, mas ele está chamando através de MCP-OLA também. Vamos conseguir ver coisas dentro do Kubernetes, prometer os incidentes do MCP, que a gente vai conseguir confirmar ou não. uma ação de WART dentro da nossa infraestrutura e a gente vai ter um fault injection ali para a gente propositalmente inserir um problema dentro do nosso cluster, dentro do nosso serviço. Então a gente vai conseguir diagnosticar, ter governança e fazer um pós-morte no final do incidente. Beleza? A gente aqui vai ter um Lengfuse Pipeline, que é um Dual Audit Track, ou seja, a gente tem um audit lá que é do nosso incidente MCP, lá também a gente consegue ver os audits, tá? E a gente vai ter a observabilidade ainda dentro do Lengfuse.

**[05:56]** Se a gente testar aqui, deixa eu ver aqui aquele que a gente fez, ah, é esse cara aqui. Posso ver os logs de auditoria do... do restart. Vamos ver se ele vai retornar aqui. Tudo certinho nos logs. Vamos validar. Deixa eu ver se o serviço aqui está rodando. Serviço não, né? O modelo. Cadê o nosso LLM? LLM Studio. Está rodando. Está rodando lá. Vamos esperar ele retornar aqui. Perdi. Docker rollout. Log de auditoria. Ah, que legal. Então, a gente tem que buscar o log de auditoria. Então, ele deu um get audit log.

**[06:50]** A gente tem todo o registro de audit logs lá dentro do nosso pod, dentro do nosso serviço de incidentes. Então, a gente tem aqui ação recente, timestamping, action register, que é o número da ação, rolling start e ação. Tá bom? Então, a gente consegue ver tudo o que aconteceu dentro desse cara. Podemos criar até, talvez, um... um serviço de exportação para dentro de um data lake, onde a gente consegue tomar ações, mostrar para auditoria, etc., o que foi feito e assim por diante. A gente tem aqui que ela foi aprovada, o histórico adicional e assim por diante. A gente consegue puxar tudo aqui certinho na parte de audit log aqui. Legal? E ainda temos o link Fuse ali para a gente conseguir validar se precisar, se for necessário também. E...

**[07:41]** Passando aqui para o próximo slide, a gente tem um pós-mortem 2.0, que basicamente a gente vai ter a IA gerando 80% do conteúdo do pós-mortem. Então temos aí uma geração de 80% do conteúdo para você validar somente os outros 20%. Então você vai conseguir refinar os outros 20% ali, que é melhor do que fazer os 100%. Bem mais fácil a gente fazer os 20% do refinamento do que digitar todos os pós-mortem do zero, então você não vai ter esse trabalho. O LLM mesmo vai conseguir fazer a geração para você pegar o que ocorreu nas últimas 24 horas, criar um pós-mortem e te entregar então, o que o LLM não vai fazer por você? Ele não vai entender o contexto institucional. Então, se der um problema em alguma coisa, qual é o risco da sua operação? Qual é o risco da sua empresa?

---

← [Ferramentas & Prática (Postmortem Generator)](../m05-resposta-a-incidentes/fc15-m05-a06-ferramentas-pratica-postmortem-generator.md) · [Deploy do Fault Injection MCP](../m05-resposta-a-incidentes/fc15-m05-a08-deploy-do-fault-injection-mcp.md) →
