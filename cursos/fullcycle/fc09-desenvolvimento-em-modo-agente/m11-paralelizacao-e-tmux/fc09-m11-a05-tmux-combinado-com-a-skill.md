---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Paralelização e tmux"
aula: 5
titulo: "Tmux combinado com a skill"
duracao: "05:19"
status: transcrita
conteudo_id: 18050
video_id: "19e1f3ef-e063-480f-bf21-16a1751f254c"
temas: []
---

# Tmux combinado com a skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Paralelização e tmux](fc09-m11-paralelizacao-e-tmux.md)

← [Entendendo tmux](../m11-paralelizacao-e-tmux/fc09-m11-a04-entendendo-tmux.md) · [Trabalhano com multi-sessão na prática](../m11-paralelizacao-e-tmux/fc09-m11-a06-trabalhano-com-multi-sessao-na-pratica.md) →

## Resumo da plataforma

### Janela zero como dashboard da wave
A sessão organizada pela skill reserva a janela zero para um dashboard operacional da wave. Esse painel centraliza o estado das execuções e mostra quais times estão rodando, quais concluíram, quais falharam, quais entraram em timeout e quais ainda aguardam na fila. O valor dessa janela não está em sofisticação visual, mas em reduzir o custo de acompanhamento quando várias features avançam em paralelo.

### Uma janela por feature
Retomando a estrutura de janelas por unidade de trabalho já estabelecida, a skill nomeia cada janela com o identificador da feature, como `F03-video-upload`. Essa convenção transforma o tmux em um índice navegável da execução paralela, porque cada janela passa a representar uma feature específica e seu contexto isolado. O ganho prático é localizar rapidamente onde uma implementação está acontecendo sem depender de inspeção manual dispersa.

### Divisão interna da janela em três painéis
Cada janela de feature é particionada em três painéis com funções distintas. O painel principal, normalmente à esquerda, executa o Cloud Code com `/implement-and-evaluate F03`, que é onde a implementação efetivamente ocorre. No lado direito superior ficam os logs de serviços, como back-end e front-end, e no lado direito inferior aparece a visualização das portas TCP abertas naquela worktree.

### Observabilidade operacional da execução
Esses painéis formam uma camada de observabilidade leve para o workflow paralelo. Em vez de observar apenas o agente emitindo comandos, você passa a enxergar o ambiente ao redor da execução: servidor subindo, erro se repetindo em log, porta esperada aberta ou processo que permaneceu vivo. Isso acelera o diagnóstico de travamentos e falhas sem exigir uma pilha completa de tracing, métricas e dashboards web.

### Paralelismo de agentes e comportamento semelhante a sistemas distribuídos
Quando múltiplos agentes executam ao mesmo tempo em worktrees diferentes, surgem problemas operacionais parecidos com os de sistemas distribuídos. Cada execução evolui em ritmos distintos, falha por motivos diferentes e produz artefatos próprios, o que torna insuficiente uma visão linear de terminal único. O tmux atende bem esse estágio porque oferece inspeção local, persistência e segmentação visual sem introduzir infraestrutura adicional.

### Preservação do TTY e do comportamento interativo
Ferramentas como o Cloud Code dependem de um terminal interativo real e podem se comportar incorretamente quando a saída é redirecionada de forma inadequada. Encadear a execução em pipes ou usar `tee` sem cuidado pode degradar ou quebrar o TTY esperado pela ferramenta. A skill evita esse problema executando o processo dentro de um painel do tmux e capturando a saída com recursos do próprio tmux, preservando a interatividade.

### Dois papéis do tmux nessa integração
Nessa composição, o tmux não serve apenas para abrir vários terminais. Ele cumpre simultaneamente um papel de organização visual das execuções e outro de suporte operacional ao ambiente interativo e persistente de cada time. Essa combinação é o que torna viável acompanhar implementações paralelas sem perder controle do estado de cada feature.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou um pouco de como é que funciona o Tmux. Agora a gente vai falar como que a nossa skill está utilizando, nesse caso, o Tmux. Então, como é que funciona? A janela zero, vamos dizer assim, vamos pensar nos números, a janela zero é o dashboard. Essa janela roda um script que mostra a visão geral da nossa wave. Ali você consegue ver quais times estão rodando, quais terminaram, quais falharam e quais deram timeout. E ainda quais ali ainda estão na fila. É como se fosse um painel de controle de execução. Nada ali muito fancy, muito bonito e etc. É uma janela simples que você consegue ver simplesmente os processos. Não tem muita coisa ali chique. Obviamente, se você quiser caprichar, você pode ajustar esse script, deixar o dashboard muito mais bonito e tudo mais.

**[00:53]** Mas o ponto é que eu tenho um dashboard no meio de toda essa história. Aí, o que acontece? Essa skill vai criar uma janela para cada feature. Então, se a feature 03, F03, ali com o slug, vídeo, traço, upload, a janela pode se chamar algo como F03, traço, vídeo, traço, upload. E dentro dessa janela, a skill divide a tela em três partes. O painel principal, que normalmente na esquerda, por exemplo, a gente vai manter rodando o Cloud Code, com o comando barra implement -endevaluate, F03. Ou seja, dentro dessa... parte à esquerda, a gente roda o Cloud Code com essa skill chamando o Implementing Evaluate Feature 03.

**[01:47]** Esse é o painel onde a implementação acontece de verdade. Já no lado direito de cima, fica um painel para acompanhar os logs de serviços. Por exemplo, os logs do back-end, o log do front-end, dependendo de como o projeto está configurado. Lembrando que você pode customizar depois disso para você escolher onde os arquivos de log vão ficar. E no lado direito de baixo, fica um outro painel que vai mostrando ali para a gente as portas TCP abertas para os processos daquela WorkTree. Isso parece detalhe, mas é muito útil. Então, quando a gente está implementando uma feature, ele pode subir o servidor, rodar testes, iniciar o processo, usar uma porta, gerar log, quebrar uma coisa no ambiente. E se você não tem a visibilidade, fica mais difícil de entender por que uma execução travou ou falhou.

**[02:35]** Então, com esses painéis, você não vê só o cloud escrevendo e executando os comandos. Você também vê o ambiente em volta da execução. Você consegue perceber se o backend subiu, se um log está repetindo o erro, se uma porta esperada está aberta, se algum processo ficou vivo. Então, isso aí vai transformar a janela de cada feature em um pequeno painel operacional daquele time que está fazendo o desenvolvimento. E aqui vale a pena a gente pensar no seguinte. Quando a gente começa a rodar vários agentes ao mesmo tempo, o agente passa a ter problemas parecidos com os sistemas distribuídos. Então você tem múltiplos work trees, cada um está no seu estado, cada um pode falhar de um jeito, cada um pode demorar mais ou menos, e ali cada um tem que produzir os seus artefatos completamente diferentes. Então, de uma forma geral, eu acabo precisando de uma espécie de observabilidade.

**[03:28]** Não necessariamente uma observabilidade sofisticada, com dashboard web, etc., com tracing, métricas e tudo mais, mas algo mais básico, operacional, onde eu vejo as coisas acontecendo. Então o Tmux acaba resolvendo isso muito bem para esse estágio. Ele te dá a sessão, a janela, a persistência, a inspeção e tudo mais. Um outro ponto importante é que o Tmux... Preserva a característica interativa do terminal. O que isso significa? Ferramentas como o Cloud normalmente esperam rodar o terminal real. Então, elas podem depender ali do TTY para funcionar corretamente. Então, se você roda essas ferramentas de qualquer jeito, por exemplo, jogando a saída em um pipe, usando o T, por exemplo, o TEE. de forma errada, você pode quebrar o comportamento interativo ali da ferramenta.

**[04:18]** Então, essa skill também acaba tomando cuidado com isso. Então, não coloca o Cloud em um fluxo que pode destruir, entre aspas, o terminal. Ele vai colocar o Cloud dentro de um painel Tmux e vai usar os recursos do próprio Tmux para capturar a saída sem interferir no TTY. Então, esse detalhe aí é importante e vale a pena eu acabar falando, porque às vezes a gente chama isso... como se fosse um pipe, ou seja, executa um comando que roda uma saída e aí a gente perde o processo interativo e aí acaba perdendo a execução e etc. Então, essa que é a ideia de como que as coisas funcionam. Então, esse Tmux vai cumprir ali dois papéis ao mesmo tempo. O primeiro, ele vai organizar visualmente as execuções e o segundo, ele vai fornecer um ambiente persistente e interativo para cada time.

**[05:07]** Então, eu acho que isso aí... é um ponto interessante. No próximo vídeo, eu continuo só para a gente fechar um nível de raciocínio aqui ainda sobre o T-Max.

---

← [Entendendo tmux](../m11-paralelizacao-e-tmux/fc09-m11-a04-entendendo-tmux.md) · [Trabalhano com multi-sessão na prática](../m11-paralelizacao-e-tmux/fc09-m11-a06-trabalhano-com-multi-sessao-na-pratica.md) →
