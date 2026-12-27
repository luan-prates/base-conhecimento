---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 11
titulo: "CleanUp (Removendo as faults)"
duracao: "05:18"
status: transcrita
conteudo_id: 18547
video_id: "8bcebe21-9880-43d1-86ed-a41bf4978aa1"
temas: []
---

# CleanUp (Removendo as faults)

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Postmortem Automático](../m06-encerramento/fc15-m06-a10-postmortem-automatico.md)

## Transcrição

**[00:00]** Passando aqui para a nossa última demo, eu não vou cortar entre essas duas, porque essa aqui é bem rápida, então a gente vai fazer um clean up aqui, fazer remover todos os problemas que estão no nosso ambiente, restaurar todos os faltos injetados, tudo que a gente injetou, a gente vai remover, apesar que já está tudo funcionando normalmente lá, mas vamos ver o que ele vai fazer aqui quando a gente pedir para ele remover. Falta injector, restaura o deploy original. K8S verifica o suporte saudável e o prompt confere o SLO normal. O audit completo, todo o ciclo registrado no LingFuse, timestamp de cada ação e decisão, quem aprovou, quem rejeitou, quem ativou e assim por diante, ações executadas e resultados, pós -mortem gerado dentro do Trace.

**[00:46]** Então a gente consegue ter toda essa auditoria completa do que aconteceu. Então a primeira coisa que a gente vai fazer... Vamos voltar aqui no nosso chat, vamos manter nesse chat aqui e voltar ele para o SRE troubleshoot aqui. Primeira coisa, vamos pedir para ele remover. Então, remova todas as faults injetadas no app API e verifique que o deploy... Deployment está em estado normal.

**[01:35]** Vamos esperar aqui para ele fazer a resposta para a gente. Vou remover todas as falhas injetadas. Ele está olhando aqui. Ele pediu para remover todas. Status Restored. Ele voltou para todas as falhas removidas. Deployment restaurado em estado normal. Um patch aplicado. Então aqui ele fez uma tool call para verificar como está o estado do nosso ambiente. Ver se está ok. Agora ele vai verificar o estado, a saúde dos pods e assim por diante. E vai mostrar o audit log completo que a gente já conseguiu ver lá na parte anterior.

**[02:20]** Então aqui estão as réplicas, tudo que está rodando, tudo bonitinho, pode a conclusão. Então agora a gente está tudo no estado normal e operacional. Essa última demo aqui é bem simples, só pedir para ele remover tudo que a gente consegue pedir também, a gente tem essa possibilidade e a gente consegue fazer N outras coisas aqui. Basta usar a criatividade e usar a necessidade, fazer a necessidade que você tem, que você consegue criar diversas MCPs que vão te ajudar na operação do seu ambiente no dia a dia. Inclusive MCPs que você pode usar para... Fazer aquele deploy automático que a gente fez lá, eu precisava fazer um git add, precisava fazer um git checkout, etc. A gente tem a possibilidade de criar MCPs que fazem isso automaticamente, né? Em conjunto com um LLMI, ok? Então aqui, no final, a gente tem a entrega do nosso projeto.

**[03:14]** Um repositório, um GitHub progressivo, do módulo 1 até o 5, com vários regions aqui executáveis. Quatro MCPs configurados, o OpenMBA funcional com modelo e Keynote Base, o LangFuse, AuditLog, Key, OnChase, na execução real, o Rascunho de pós-morte gerado, o pós-morte generator, demo gravada, a gente criou a demo aqui, mostrando o ciclo completo do OpenMBA. Legal? Alguns critérios aqui de avaliação, funcionalidade end-to-end, governança, clareza do README e reprodutibilidade. Acredito que vocês vão conseguir fazer o README bem construído aí, para o pessoal conseguir reproduzir isso. E a qualidade do pós-morte ali.

**[04:07]** A gente consegue atingir isso aí também. O que demonstramos aqui, né? Da nossa arquitetura, fizemos as quatro demos aqui, criamos governança para administrar os nossos sistemas e tivemos a oportunidade de conseguir fazer ações dentro de um cluster Kubernetes simplesmente com linguagem natural, mandando mensagens para um chat e esse chat fazendo a operação para você e te dando o retorno. Isso é bem interessante para ajudar o dia a dia de trabalho nosso para diminuir a nossa carga de trabalho de SRE e de outras atividades também, se for necessário, a gente consegue diminuir também. Beleza, pessoal? Então vou encerrar essa parte por aqui.

**[04:55]** Volto no próximo vídeo para a gente fazer o encerramento, para ter um papo, falar um pouco sobre o que foi o curso, o que a gente fez até aqui. Propor esse desafio para vocês aí de fazer toda essa arquitetura internamente aí no computador de vocês, tá? Então, é isso aí. Um abraço. Até a próxima.

---

← [Postmortem Automático](../m06-encerramento/fc15-m06-a10-postmortem-automatico.md)
