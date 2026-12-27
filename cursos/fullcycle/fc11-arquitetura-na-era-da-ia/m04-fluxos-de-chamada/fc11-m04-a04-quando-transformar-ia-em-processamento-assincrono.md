---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Fluxos de Chamada"
aula: 4
titulo: "Quando transformar IA em processamento assíncrono"
duracao: "03:52"
status: transcrita
conteudo_id: 18314
video_id: "2adc4dc7-82f7-4ecb-9698-845ea0474fc4"
temas: []
---

# Quando transformar IA em processamento assíncrono

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Fluxos de Chamada](fc11-m04-fluxos-de-chamada.md)

← [Streaming e latência percebida](../m04-fluxos-de-chamada/fc11-m04-a03-streaming-e-latencia-percebida.md) · [Trabalhando de forma síncrona na prática](../m04-fluxos-de-chamada/fc11-m04-a05-trabalhando-de-forma-sincrona-na-pratica.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre streaming e sobre como ele ajuda bastante quando a resposta pode aparecer em partes para o usuário. Só que tem uma situação onde mesmo o streaming não resolve tão bem, que é quando a tarefa é mais pesada, é mais longa ou quando simplesmente não deveria ficar presa em uma requisição HTTP. E é aqui que entra o processamento assíncrono. A ideia é simples. Ao invés do usuário disparar uma ação e a aplicação ficar esperando a IA terminar tudo para devolver uma resposta, a aplicação cria uma tarefa, devolve um identificador e continua ali processando em background. Então, imagina o seguinte cenário. O usuário quer gerar uma análise completa de vários tics de suporte. a IA precisa ler cada ticket, classificar, resumir, identificar a prioridade, talvez sugerir uma ação para cada caso e, no final, montar um resultado consolidado. Então, isso pode levar um tempo.

**[00:55]** Se a gente tentar fazer tudo isso dentro da mesma requisição, a chance de dar ruim é grande. Pode estourar timeout, pode falhar no meio, o usuário pode fechar a tela, pode clicar mais de uma vez. Então, a aplicação fica amarrada num fluxo que não foi feito para esse tipo de processamento. Então, nesse caso, faz muito mais sentido pensar num job. O fluxo fica mais ou menos assim. O usuário faz um post para pedir análise. A aplicação cria um job com status pendente, salva essa informação em algum lugar e devolve um job ID. A partir daí, um worker pega esse job, executa a chamada para IA, processa o resultado e atualiza o status. Depois, o usuário pode consultar esse job ID para saber se ele ainda...

**[01:43]** Está processando se ele terminou ou se ele deu erro. Quando terminar, a aplicação retorna o resultado final. Percebe que a chamada da IA saiu do caminho principal da requisição? O usuário não ficou preso esperando tudo terminar. A aplicação também não precisou manter a conexão aberta até o fim do processamento. Então isso é muito comum quando a gente fala de geração de relatório, análise de documentos, extração de PDF, enriquecimento de muitos registros e etc. E um ponto importante aqui é que isso não é uma invenção por conta da IA. A gente já usa processamento assíncrono há muito tempo no software. O que muda é que a IA aumenta bastante a frequência desses casos, porque muitas features deixam de ser operações rápidas e elas passam a ser processos que demoram, custam dinheiro e podem falhar de diferentes formas.

**[02:33]** Por isso, a arquitetura precisa tratar... essas tarefas aí com mais cuidado. Um job normalmente precisa ter estado, ele pode começar como um pending, depois ir para processing, depois ir para completed ou failed. Dependendo do caso, também pode salvar logs, mensagens intermediárias ou algum resultado parcial. E isso ajuda tanto na experiência do usuário... quanto na operação do sistema. Se alguma coisa falha, Se a aplicação sabe qual job falhou, Se esse usuário volta depois e o resultado ainda está lá, Se ele precisar tentar de novo, Dá para ele clicar em retry ou a gente fazer qualquer tipo desse tipo de coisa. Então, o assíncrono não é uma forma de rodar depois. Na realidade, ele muda o desenho da feature. A IA, ela deixa de ser uma resposta imediata e passa a fazer parte de um fluxo de processamento.

**[03:26]** Na prática agora, a pergunta que a gente precisa fazer é, Essa tarefa precisa terminar dentro da requisição original? Se não precisa, Talvez ela seja uma boa camada, uma boa candidata a virar um job. E aí, no próximo vídeo, a gente vai continuar em cima disso, Pensando nesses aspectos. Beleza? Um grande abraço e vamos nessa!

---

← [Streaming e latência percebida](../m04-fluxos-de-chamada/fc11-m04-a03-streaming-e-latencia-percebida.md) · [Trabalhando de forma síncrona na prática](../m04-fluxos-de-chamada/fc11-m04-a05-trabalhando-de-forma-sincrona-na-pratica.md) →
