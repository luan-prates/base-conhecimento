---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 10
titulo: "SSE e Webhooks no A2A"
duracao: "01:48"
status: transcrita
conteudo_id: 18622
video_id: "529b5a1b-9a30-4346-a9c5-799b7137fd27"
temas: []
---

# SSE e Webhooks no A2A

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [Implementando o Server A2A](../m06-google-a2a/fc16-m06-a09-implementando-o-server-a2a.md) · [Multi-Turno e Input Required](../m06-google-a2a/fc16-m06-a11-multi-turno-e-input-required.md) →

## Resumo da plataforma

### Observando a mesma Task por Webhook e streaming
Retomando o fluxo de Task já estabelecido, a novidade aqui é a observação simultânea de dois mecanismos de acompanhamento na mesma execução. O servidor envia push notifications por Webhook enquanto também produz `stream chunks`, sem conflito entre os dois canais. Isso permite acompanhar progresso operacional pelos logs e, ao mesmo tempo, receber texto incremental durante a geração da resposta. Em termos práticos, coexistência aqui significa que a Task continua única, mas sua visibilidade é distribuída por mais de um meio.

### Interpretando os logs de Webhook
A leitura correta dos logs começa pelo payload com estado `submitted`, que confirma que a Task foi aceita e registrada pelo servidor. Em seguida aparece o estado `working`, sinalizando que a execução saiu da submissão e entrou em processamento. O ponto importante não é redefinir esses estados, mas reconhecer sua ordem no tráfego real para validar conformidade e diagnosticar onde uma execução parou. Quando essa sequência aparece nos logs, o acompanhamento assíncrono está funcionando de ponta a ponta.

### Reconhecendo a chegada dos artifacts
O payload com `artifacts` marca a transição entre progresso operacional e entrega do resultado formal da Task. Nos logs, esse momento deve ser lido como evidência de que o servidor não apenas processou a solicitação, mas publicou a saída reutilizável no formato esperado pelo protocolo. Se o estado avançou, mas o `artifact` não apareceu, o problema não está mais na aceitação da Task e sim na etapa final de publicação do resultado. Essa distinção encurta bastante o troubleshooting.

### Identificando a finalização da execução
A finalização aparece no log como `task finished`, acompanhada do conteúdo final já consolidado. Esse ponto encerra a leitura operacional da execução: houve submissão, trabalho em andamento, publicação de artifacts e término observável. Em uma inspeção E2E, esse fechamento é o que diferencia uma Task apenas ativa de uma Task realmente concluída. Sem esse evento terminal, o fluxo permanece incompleto mesmo que tenha havido atividade intermediária.

### Por que vários chunks continuam chegando
O envio de vários chunks não indica duplicação de Task, mas o uso de streaming para montar o texto incrementalmente, como já visto anteriormente com `sendStreamingMessage`. O que muda aqui é a interpretação conjunta: enquanto os chunks mostram a resposta sendo construída, os Webhooks registram mudanças de estado e publicação de resultado. Essa combinação melhora observabilidade porque separa claramente geração progressiva de texto e sinais formais do lifecycle. Quando ambos aparecem em paralelo, o comportamento esperado é exatamente esse volume maior de eventos no log.

## Transcrição

**[00:02]** Pessoal, problemas resolvidos. A vantagem é que quando vocês receberem o código dessa aula, né? Vocês não passarão por eles. Bem, então onde eu estava, né? Vamos colocar aqui e ver o E2E com o WebHooks em ação, tá? Vamos ver aqui. Vocês podem ver, ó. Primeiro mudou para o status de work, agora recebeu. Então vamos ver o fluxo, ó. Que legal. Muita coisa, né? Mas olha só esse limite. Nós checamos passivamente o nosso círculo de WebHooks, ó. Tem o payload. Fala importância, aí ele fica mandando os retornos, stream chunks, então beleza, então olha só.

**[00:57]** Agora recebemos a push notification do servidor ETA perfeitamente, vejam os logs, o payload veio com o estado de task submitted, depois task state work e por fim os artefatos, tá? Beleza? Deixa eu ver o artefato no final, artefato... task finish e o conteúdo final está aqui, ó. Tá vendo só que ele foi, ó, ele foi, tá vendo? Ele também usou stream também, tá? Por isso que fica enviando vários, tá vendo, para fazer o texto, tá? Beleza Isso aí, pessoal.

---

← [Implementando o Server A2A](../m06-google-a2a/fc16-m06-a09-implementando-o-server-a2a.md) · [Multi-Turno e Input Required](../m06-google-a2a/fc16-m06-a11-multi-turno-e-input-required.md) →
