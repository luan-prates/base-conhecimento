---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 7
titulo: "Kill Switch + Governance Cycle pt1"
duracao: "07:23"
status: transcrita
conteudo_id: 18546
video_id: "4d3c8c3b-f503-4bfc-9005-5701b9cfee5d"
temas: []
---

# Kill Switch + Governance Cycle pt1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Demo Prática pt3](../m06-encerramento/fc15-m06-a06-demo-pratica-pt3.md) · [Kill Switch + Governance Cycle pt2](../m06-encerramento/fc15-m06-a08-kill-switch-governance-cycle-pt2.md) →

## Transcrição

**[00:00]** E aí pessoal, partimos aqui para a nossa demo 2. Primeiro, antes de começar a demo 2, vamos solucionar o problema que a gente teve na aula passada, no vídeo anterior, tá bem? Que era o nosso problema com o LingFuse. Então, como a gente tinha visto, o LingFuse não estava conseguindo enviar nenhum tracing para... O OpenMBI não estava conseguindo enviar os traces para o LingFuse. Então eu fiz algumas investigações aqui e achei aquele famoso, faltou o ponto e vírgula no final do código, no final da linha. Então basicamente, qual que é o problema que a gente tinha aqui, tá? Os fluxos que rodam aqui em funções, esses negócios, eles precisam de um cabeçalho específico aqui em cima, tá bem? E esse cabeçalho estava faltando. Esse cabeçalho, ele faz com que a gente consiga instalar...

**[00:56]** algumas bibliotecas que vão ser usadas no código aqui para baixo. Um exemplo é essa biblioteca do LingFuse. Então, se a gente não tiver esse cabeçalho, se o pod for reiniciado, alguma coisa assim do tipo, a gente vai ter problemas para rodar o LingFuse aqui dentro, porque ele não vai ter a biblioteca instalada. Então, basicamente, o que a gente fez aqui? O que eu precisei fazer? Eu precisei pegar o cabeçalho correto. para colocar aqui dentro, para ele conseguir fazer a instalação. O cabeçalho nada mais é que segue com algumas partes aqui que vão ser o título, essas coisas. Deixa eu colar ele aqui para ficar mais fácil para mostrar. Então a gente vai ter o título aqui da nossa função, o autor, a data, a versão, a licença, uma descrição e aqui por último o requirements.

**[01:46]** O que é esse requirements, gente? Ele basicamente vai falar quais são as bibliotecas que eu vou precisar instalar. Na primeira vez ou quando esse cara for rodar. Então, toda vez que ele for rodar, ele vai fazer a tentativa de instalação dessas bibliotecas. E, por exemplo, instalou uma vez, beleza. Na próxima ele vai tentar e vai só falar que já está instalado. Mas se por um acaso o seu pod for reiniciado, e ele é um stateless, então pode acontecer de fato ele reiniciar, ele vai tentar instalar de novo. Então a gente não perde a função. Ela vai funcionar sempre porque ele sempre vai tentar fazer a instalação aqui do LingFuse. Então basicamente o problema era esse. Então foi simples aqui de resolver e eu vou disponibilizar esse ajuste aqui lá dentro do nosso módulo 4, tá? No módulo anterior para vocês não terem esse problema. Legal?

**[02:36]** Mas foi bacana para a gente ver que somente um cabeçalho aqui dá um problema e são... e assim, os problemas moram nos detalhes, né? Então a gente conseguiu resolver simplesmente ajustando o cabeçalho aqui do nosso código. Legal? Para o OpenMBA exclusivamente. Ok? Então vamos fazer só um teste aqui. Eu já coloquei lá e já salvei. Vamos fazer um teste aqui, tipo, vou colocar. Olá, Esse é um teste de tracing do LangFuse. Vamos dar uma olhada aqui no LangFuse, se ele vai chegar. Ó, 11:27. Temos aqui, ó. Esse é um teste de tracing do LangFuse. Tudo gerado, com o usuário, com a LLM response e assim por diante. Então, temos aqui os nossos tracers funcionando perfeitamente a partir de agora.

**[03:32]** Tá? Então, vamos lá. Voltando aqui para a nossa demo 2, nós vamos falar agora um pouco de QSuite e Governance Cycle. O que é isso, cara? Nós vamos, de novo, fazer uma injeção. Injetar um problema dentro do nosso servidor, do nosso API. Vamos usar o SRE Troubleshoot para tentar diagnosticar e agir em cima desse problema com o QSuite ativado, que vai bloquear as coisas aqui que vão ser feitas e o humano depois vai desabilitar o QSuite. E vai fazer a nova tentativa de approve e reject para ver se vai funcionar. Então aqui é o ciclo de governança, reject action, humano recusa, approve action e assim por diante.

**[04:20]** O QSuite vai bloquear todas as opções até a desativação e o LangFuse vai registrar tudo através do audit trace. Então vamos iniciar aqui. Mas antes de iniciar, eu queria fazer uma coisa. Vamos criar um agent dedicado para injetar problemas. Então vai ser inject fault. Vou criar esse cara aqui que vai chamar inject. Inject Fault lá dentro da nossa lista de modelos disponíveis. Então, vou colocar o mesmo nome aqui, Inject Fault to API. Bem simples aqui, só para ter um prompt de sistema mesmo, selecionar Inject Fault aqui e selecionar a nossa opção aqui de chamada nativa, opção de baixo. Opção nativa aqui, salvar.

**[05:13]** Temos aqui o inject fault e após isso nós vamos aqui pedir no SRE Troubleshoot, vamos editar ele e desativar o inject fault dentro dele então ele vai ficar com Kubernetes Prometheus Incident MCP, ok? Então vamos lá, primeira coisa que a gente vai fazer é selecionar aqui o inject fault, fechou? Selecionar o inject fault e vamos pedir para ele inserir um problema para a gente lá dentro do nosso serviço. Beleza? Então, vamos lá. Vamos pedir para ele gerar. Simule um crash loop backoff no API.

**[06:02]** Simples assim. Vamos pedir para ele injetar esse problema lá para a gente. Já respondeu aqui. Já está injetando o problema. Ok. Temos aqui um problema injetado lá e já temos aqui um pod em crash loop backoff. Backoff não, backoff. Então esse problema vai ficar ocorrendo aí até a gente conseguir solucioná-lo. Então, vamos agora tentar diagnosticar esse problema. Como que a gente vai fazer? SRE Troubleshooter e vamos pedir para ele. Diagnostic. O problema que está ocorrendo com os pods do API. Vamos ver.

**[06:57]** Vamos ver qual vai ser a resposta dele aqui. Ok, está tentando nadar um get pod. Não encontrei nenhum pod com o nome App API. Achou um App API deployment ali, detalhadamente. Ele está pegando os problemas aqui do pod e fazendo a verificação, fazendo o diagnóstico inicial que é agora. Legal? Vamos esperar um pouquinho aqui.

---

← [Demo Prática pt3](../m06-encerramento/fc15-m06-a06-demo-pratica-pt3.md) · [Kill Switch + Governance Cycle pt2](../m06-encerramento/fc15-m06-a08-kill-switch-governance-cycle-pt2.md) →
