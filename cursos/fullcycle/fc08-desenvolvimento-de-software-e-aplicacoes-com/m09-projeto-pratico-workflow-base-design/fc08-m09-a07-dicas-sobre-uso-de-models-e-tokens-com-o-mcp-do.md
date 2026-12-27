---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 7
titulo: "Dicas sobre uso de models e tokens com o MCP do Figma"
duracao: "07:47"
status: transcrita
conteudo_id: 17925
video_id: "61e99723-ab09-4503-b168-c28668017401"
temas: []
---

# Dicas sobre uso de models e tokens com o MCP do Figma

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Usando os servidores MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a06-usando-os-servidores-mcp-do-figma.md) · [Processo de iniciar um design system](../m09-projeto-pratico-workflow-base-design/fc08-m09-a08-processo-de-iniciar-um-design-system.md) →

## Resumo da plataforma

### Janela de contexto e custo de implementação de design
A implementação de design com o MCP remoto do Figma consome muitos tokens porque cada operação injeta grande volume de contexto na conversa. Esse volume não vem só das mensagens textuais, mas principalmente das respostas das tools e dos payloads necessários para manipular elementos de interface. Quando a janela de contexto cresce demais, o modelo perde eficiência e passa a tomar decisões piores. Por isso, o custo de tokens não é um detalhe operacional: ele afeta diretamente a qualidade da implementação.

### Por que as tools do Figma enchem o contexto
Retomando o uso do MCP já configurado anteriormente, o ponto novo aqui é o impacto das tools sobre a janela de contexto. Tools como `UseFigma` podem carregar trechos grandes de JavaScript para descrever como criar, alterar ou estilizar elementos, enquanto `GetDesignContext` pode retornar árvores inteiras de nós com nomes, cores, subelementos, variáveis e até screenshots. Mesmo quando uma tool é carregada sob demanda, o custo relevante aparece na operação real e na resposta devolvida. Quanto maior a área inspecionada, maior o volume de contexto acumulado.

### Histórico útil versus contexto saturado
Manter respostas anteriores no histórico evita novas consultas ao Figma e pode acelerar tarefas subsequentes. O problema é que esse benefício vem junto com saturação da janela de contexto, especialmente quando a resposta inclui estrutura completa da tela ou imagens. O resultado é um trade-off: menos chamadas externas, mas mais pressão sobre o limite de contexto do modelo. Em fluxos longos, esse acúmulo aumenta a chance de drift entre o design original e a implementação.

### Granularidade de trabalho: uma tela ou um bloco por vez
A forma mais segura de controlar consumo e qualidade é dividir o trabalho em unidades menores. Implementar uma tela por vez, ou até um bloco específico, reduz a quantidade de elementos, propriedades e relações que o modelo precisa manter ativos ao mesmo tempo. Essa segmentação também facilita criar um step dedicado no workflow: primeiro puxar os elementos necessários, depois executar alterações pontuais. Quando o contexto fica abaixo de faixas críticas, a implementação tende a ser mais estável.

### Faixa de contexto e perda de eficiência
Uma regra prática útil é tratar algo em torno de 60% da janela de contexto como zona de perda de eficiência. Nessa faixa, o modelo ainda responde, mas começa a degradar em precisão, coerência e aderência visual. O efeito aparece como fricções e drifts mais evidentes, que depois exigem novas rodadas de correção e consomem ainda mais tokens. Controlar o contexto cedo custa menos do que corrigir desvios depois.

### Escolha de modelo para tarefas de design
A escolha do modelo influencia tanto a qualidade quanto a capacidade de sustentar contexto longo. Para esse tipo de tarefa, modelos com janela maior permitem implementar mais partes de uma vez sem colapsar rapidamente o histórico. O relato prático aponta melhor assertividade com Opus e bons resultados também com Sonnet, especialmente em configurações com um milhão de tokens. O critério central não é apenas “responder bem”, mas manter desempenho sob carga alta de contexto visual e estrutural.

### Thinking tokens e decisões melhores no código
Quando a implementação exige analisar design e código ao mesmo tempo, tokens de inferência fazem diferença real. Modos de reforço mais alto e recursos como thinking tokens ajudam o modelo a lidar com ambiguidades, dependências escondidas e decisões menos óbvias durante a implementação. Isso não elimina o custo de contexto, mas melhora a qualidade das escolhas feitas dentro desse orçamento. Em tarefas híbridas de inspeção visual e alteração de código, esse ganho costuma compensar.

### Otimização por URL e seleção direta de elementos
Em vez de pedir para o modelo descobrir sozinho onde está o elemento, forneça a URL exata ou o endereço do nó relevante no Figma. Esse detalhe reduz o número de tool calls necessárias para localizar o alvo, evita leituras amplas da tela e diminui a quantidade de contexto desperdiçada com exploração. Quando a alteração é localizada, como trocar uma imagem, apontar diretamente para o elemento é mais eficiente do que reenviar o contexto da interface inteira. Menos busca significa menos tokens queimados.

### Custo maior no início do trabalho
Implementações iniciadas do zero tendem a gastar mais tokens porque o modelo ainda precisa ler estrutura, contexto visual e relações entre elementos antes de agir. Depois que a tela já foi criada ou implementada, mudanças futuras costumam ser menores e exigem menos reconstrução de contexto. Isso torna o início do fluxo mais caro e as iterações posteriores mais baratas. Planejar esse pico inicial ajuda a distribuir melhor o orçamento de tokens no projeto.

## Transcrição

**[00:00]** Nesta aula eu quero falar sobre a janela de contexto quando nós estamos implementando o design ou até fazendo criação de novas coisas lá no design, uma vez que nós estamos utilizando esse servidor remoto do Figma, servidor MCP remoto. A última interação que nós fizemos na aula, veja só, foi apenas a implementação do design. Tanto faz aqui se fosse o servidor local ou remoto. Veja. Quantos por cento foram consumidos? Claro que eu já tenho aqui outras coisas como as rules e etc. Nós podemos digitar /context para analisar como que ficou tudo. Então ele consumiu quase 100 mil tokens.

**[00:52]** Essa parcela aqui foi de mensagens que são exatamente 7%. Então só as mensagens foram 70 mil. Exatamente por quê? As tools envolvidas, nós conseguimos ver essas tools aqui, o servidor remoto está habilitado, então ele tem todas essas tools para trabalhar. Quando essas tools são utilizadas, é gastado muito token, porque tem que passar muitas informações, principalmente se você está usando aqui o UseFigma. Então, ele passa um monte de JavaScript na tool call. que é como ele vai manipular o elemento, vai criar, vai adicionar cor e etc. É um código muito grande. Quando você está usando também o GetDesignContext, cadê ele? É esse aqui.

**[01:53]** Na verdade é porque aqui ele mostra os que estão disponíveis e os que foram carregados, porque ele carrega só sob demanda. Esse aqui também, eu não estou falando exatamente desse uso, não é que ele gastou... 1200 tokens, é que na verdade esse MCP aqui, ele utilizou isso para poder ser carregado. Mas na hora que ele teve que fazer a operação e retornar a resposta lá do Figma, então foi enchendo a janela de contexto, porque são muitas informações. Se eu pego o contexto dessa página inteira, então ele vai ter que me retornar uma árvore de elementos com... o nome do elemento, a cor dele, qual é o sub-elemento, uma série de outras propriedades, as variáveis, e às vezes pode até retornar o screenshot, a imagem também vem nessa resposta e ela acaba enchendo a janela de contexto, apesar de ela já ficar ali no histórico e aí acaba sendo produtivo para que a IA continue a desempenhar as próximas tarefas sem ter que bater lá no Figma novamente.

**[02:59]** Mas esse é o ponto, que nós devemos entender que trabalhar... com design usando IA, independente da ferramenta que você está utilizando, consome muito token. Então, a recomendação é que você implemente uma tela por vez ou talvez algum bloco, dependendo da maneira que você vai trabalhar. Isso, obviamente, está ligado ao tipo de modelo que você está utilizando. Então, nós temos que ficar atentos a essa questão. Como sempre vai consumir bastante token. Então, se planejar, criar ali no nosso workflow um step de implementação. Somente para que ele puxe os elementos, Depois faça algumas implementações, fazer a divisão desse trabalho, É o que vai fazer com que você consiga implementar o design muito bem.

**[03:49]** Porque dependendo do modelo que você utilizar, se você, Lembre-se daquela regra, se você está utilizando ali... Na faixa de 60%, você já perdeu eficiência, Aí corre o risco do designer ter as fricções, Ter os drifts, que são essas diferenças que acontecem de uma forma, Às vezes, natural, e ela vai acontecer de uma forma mais gritante, Que vai fazer com que você gaste ainda mais tokens para fazer as correções. Então, aqui esse cenário está bem demonstrado. Em questão de modelos, O modelo que eu tenho tido mais sucesso, mais assertividade com o design é o Opus. Se você puder utilizar para poder fazer essa implementação Do design e também para poder criar coisas, Tanto criar coisas no Figma e Pegar as coisas de lá e implementar o design. Vou colocar aqui implementar o design, É criar as coisas no código.

**[04:51]** Mas também com o Sonnet eu tenho tido muito resultado. E principalmente o Sonnet com um milhão de tokens. Normalmente eu tenho usado sempre essas duas ferramentas com Um milhão de tokens e no modo, No Reforço mais alto. Pelo menos aqui, Na verdade agora com o Opus nós temos o X-Ray e o Max, Pelo menos o Ray, tanto para o Sonnet quanto para o Opus. Porque no momento que ele estiver... fazendo a implementação, Ele tiver que analisar coisas no código, Esses tokens de inferência, os thinking tokens, Vão fazer total diferença na hora dessas decisões.

**[05:40]** Ele vai conseguir identificar questões obscuras, tomar decisões melhores. Então, saiba muito bem escolher o modelo. Eu não testei todos os modelos, Pode ser que às vezes existam outros modelos que podem ser interessantes também, Mas utilize o modelo que tem uma janela maior, Porque assim você vai conseguir implementar mais coisas diretas. Porque Às vezes dá muito trabalho ficar implementando cada etapa por vez. Se eu conseguir implementar... uma janela inteira, E claro que eu criei essa janela aqui, Depois eu não tenho que reimplementá-la novamente, Vão ser apenas algumas mudanças. Então, vai se gastar um pouco mais de token. Então, Nesse começo que você está fazendo do zero, uma implementação através do Figma, Vai gastar um pouco mais de tokens.

**[06:38]** E também lembre-se sempre da questão de otimizar O trabalho para IA. Lembra da URL do Figma? Pois é. Se você passar a URL, que é do que você precisa, Às vezes você não vai implementar a tela totalmente. É um detalhe. Ah, eu quero mudar aqui a imagem. Então, selecione, Pegue o endereço ou copie ele aqui desse lado de cá e já coloque direto, Porque aí você vai evitar que ele tenha que ficar entendendo, Fazer várias chamadas de tool call, Enchendo mais a janela de contexto para saber o... Qual é o elemento que ele tem que passar, Porque na hora que ele tiver que tanto implementar No código ou fazer uma criação lá, Ele vai ter que saber o node ID, saber outras questões. Então, São mais tokens que estão sendo queimados. Então, essas dicas aqui são dicas, São maldades, entre aspas, Que nós precisamos ter ao lidar com o Figma MCP.

---

← [Usando os servidores MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a06-usando-os-servidores-mcp-do-figma.md) · [Processo de iniciar um design system](../m09-projeto-pratico-workflow-base-design/fc08-m09-a08-processo-de-iniciar-um-design-system.md) →
