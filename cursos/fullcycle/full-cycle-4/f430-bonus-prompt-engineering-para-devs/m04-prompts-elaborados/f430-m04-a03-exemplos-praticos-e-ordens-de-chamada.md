---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Prompts elaborados"
aula: 3
titulo: "Exemplos práticos e ordens de chamada"
duracao: "08:20"
status: transcrita
conteudo_id: 15954
video_id: "0b1d40cb-36b1-4ebf-848e-872f474b2126"
temas: []
---

# Exemplos práticos e ordens de chamada

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Prompts elaborados](f430-m04-prompts-elaborados.md)

← [Limitacoes e estrutura do CoT](../m04-prompts-elaborados/f430-m04-a02-limitacoes-e-estrutura-do-cot.md) · [CoT Estilo Anthropic](../m04-prompts-elaborados/f430-m04-a04-cot-estilo-anthropic.md) →

## Resumo da plataforma

### Ordem das instruções altera a resposta
A ordem dos comandos dentro do prompt muda o comportamento do modelo porque define se ele deve agir primeiro ou raciocinar primeiro. Quando o pedido começa por “reescreva” e só depois pede explicação, a tendência é produzir a solução antes da análise. Quando o prompt começa por “explique passo a passo como modificar” e só depois pede a refatoração, o modelo constrói um plano antes de editar o código. Essa inversão costuma aumentar a assertividade em tarefas de desenvolvimento porque reduz mudanças prematuras.

### Debugging com raciocínio explícito
Retomando o uso de raciocínio passo a passo já visto, o ganho prático no debugging aparece quando o modelo justifica cada inferência antes de concluir. No exemplo do `slice` em Go, a análise identifica que `lista` foi declarada, mas não inicializada, portanto tem tamanho zero; em seguida conclui que acessar `lista[0]` viola os limites e causa pânico. O valor aqui não está só no diagnóstico final, mas na trilha lógica auditável que permite validar ou contestar cada etapa.

### Refatoração com justificativa técnica
Pedir refatoração com justificativa transforma uma alteração de estilo em decisão técnica inspecionável. No caso de `Early Return`, o modelo pode apontar lógica encadeada desnecessária, retorno imediato em condições de erro e eliminação de variáveis intermediárias como `erro`. Isso produz uma saída mais útil do que apenas o código final, porque cada modificação vem acompanhada do motivo estrutural que a sustenta.

### Fazer e depois explicar versus pensar e depois fazer
Há uma diferença operacional entre “faça e explique” e “explique como faria e depois faça”. No primeiro formato, o modelo tende a executar diretamente e racionalizar depois; no segundo, ele precisa decompor o problema, listar condições e só então implementar. Em tarefas como refatoração, migração e correção de bugs, a segunda abordagem costuma ser mais confiável porque a implementação nasce de um plano explícito, não de uma reação imediata.

### Pedir plano antes de implementar
Uma estratégia prática é sempre solicitar primeiro como o problema seria resolvido, antes de pedir qualquer alteração no código. Esse plano inicial funciona como contrato de execução: você inspeciona a abordagem, corrige premissas erradas e só então autoriza a implementação. Em IDEs e agentes que podem editar múltiplos arquivos, isso reduz o risco de mudanças dispersas, porque o modelo passa a operar com um escopo definido.

### Transformar plano em tarefas e subtarefas
Depois que o plano foi aceito, o próximo passo é convertê-lo em tarefas e subtarefas executáveis. Essa decomposição transforma raciocínio abstrato em sequência operacional: identificar o problema, separar etapas, detalhar dependências e só então codificar. O efeito prático é melhor controle do fluxo de trabalho, especialmente em features maiores, onde uma instrução única como “implemente isso” tende a gerar respostas desorganizadas.

### Parada para validação humana
Inserir uma pausa explícita entre etapas impede que o modelo continue executando sem revisão. Um comando como “faça tarefa por tarefa e pare para eu validar” cria checkpoints humanos entre planejamento, decomposição e implementação. Isso é especialmente útil quando a IA está integrada à IDE, porque evita edições em cascata baseadas em premissas ainda não confirmadas.

### Justificativa de etapas em migração técnica
Em problemas maiores, como migrar um monólito para microserviços baseados em eventos, o prompt precisa pedir não só etapas, mas também pré-requisitos, riscos e validações. Essa estrutura força o modelo a tratar a migração como sequência técnica verificável: identificar domínios, definir fronteiras de contexto, extrair serviços, introduzir mensageria, adicionar observabilidade e validar com testes de regressão. O resultado é menos uma resposta genérica e mais um plano de execução que pode ser revisado antes da implementação.

### Regra prática para uso em IDE
Ao trabalhar com IA durante programação, evite começar com “desenvolva isso” ou “corrija isso”. Prefira uma sequência operacional: peça o raciocínio passo a passo, revise o plano, converta em tarefas, execute uma tarefa por vez e exija parada para validação ao final de cada etapa. Esse fluxo reduz divagação, evita edição aleatória de arquivos e transforma o raciocínio em processo controlado de desenvolvimento assistido por IA.

## Transcrição

**[00:00]** Bom pessoal, falei pra vocês que eu ia dar alguns exemplos aí, né? Então, por exemplo, debugging com raciocínio lógico. Então eu tenho um prompt que você é um desenvolvedor Go, analise o seguinte código, explique passo a passo porque ele pode causar um erro. Então eu tenho, por exemplo, aqui uma resposta esperada. A variável lista é declarada como slice de strings, mas não foi inicializada. Um slice não foi inicializado tem tamanho zero. Acessar a lista zero viola o limite do slice, pois não há elementos. Resultado final, o programa entra em pânico por acesso fora de limites. Então, se você começa a perceber, você entende não só a resposta, mas ele te dá um encadeamento de raciocínio, porque ele está chegando lá.

**[00:47]** E o mais interessante é, eventualmente, você começar a conseguir entender o passo a passo do porquê ele está fazendo alguma coisa. Então, sempre assim, tenha um passo a passo, step by step ou qualquer coisa desse tipo. Lembre-se que é você trabalhando com chain of thoughts. Um exemplo aqui de Chain of Thoughts. Refaturação com justificativa técnica. Reescreva função abaixo, seguindo o padrão Early Return, e explique cada modificação passo a passo. Então, eu tenho aqui um exemplo de um código com vários ELCs aqui. Se você programa dessa forma, por favor, aprenda Early Return. Mas eu tenho um exemplo desse cara aqui no GPT, que eu acabei de pedir para ele. Então, eu copiei aquele prompt ali, baseado ali para mim.

**[01:35]** Então, coloquei a mesma função, botei aqui o passo a passo, e agora, olha só, segue a versão reescrita do early return. Então, a primeira coisa que você percebia é, reescreva a função abaixo. Então, a primeira coisa que ele fez foi reescrever a função. E agora, explique passo a passo. E agora, nesse momento, ele traz para mim, etapa 1, identificar o uso de lógica encadeada desnecessária. A função original usava blocks e if-else alinhados que resultavam em múltiplas verificações. Etapa 2. Aplicar o Early Return para condições de erro. A técnica Early Return consiste em retornar o erro o mais cedo possível quando uma condição é satisfeita. No caso, o e-mail estiver vazio, já retornamos. Se o e-mail estiver preenchido, já pode verificar e etc.

**[02:23]** Etapa 3. Eliminar tiver preenchido, já pode verificar e etc. Etapa três, eliminar variável erro. Como o caso de erro é retornado diretamente e etc. Então, se você olhar aqui, a gente consegue ver, tá? O passo a passo do que ele tá fazendo, do que ele tá pensando e te justificando inclusive ele mesmo se autoajuda para resolver esse tipo de problema. E provavelmente você vai ver diferenças no meu prompt se eu fizer o seguinte, olha só. Seguindo o padrão early return, explique passo a passo, olha só o que eu vou fazer, preste atenção. explique passo a passo olha só o que eu vou fazer, preste atenção seguindo o padrão return explique passo a passo explique passo a passo como modificar a função abaixo e faça a refatoração.

**[03:29]** Estou colocando aqui para mim. Basicamente isso que eu estou falando. Então, agora eu inverti um pouco a história. Eu falei, seguindo o padrão early return, explique passo a passo como modificar a função abaixo e faça a refatoração. Basicamente, o que eu fiz aqui foi inverter a ordem do que eu estou pedindo aqui para mim. E agora, olha só o tipo de retorno como ele vai mudar para mim. Agora, ele não está querendo sair refatorando e depois me explicar. Primeiro, ele tá gerando a linha de raciocínio inicial pra depois refatorar. Então, ele explica na cabeça aqui, o padrão early return faz isso.

**[04:18]** O código original é esse. A refatoração passo a passo é 1. Identificar as condições de erro. 2. Retornar imediatamente a condição de erro. Três, eliminar os blocos. Código refatorado com early return. Aí ele trouxe alguns exemplos. Então você consegue perceber como a mudança, inclusive de ordem que você fez no prompt, muda completamente a forma da resposta e não só a forma, tá? a forma da resposta e não só a forma, tá? Muitas vezes, a qualidade da resposta ou a assertividade. Porque aqui, o que eu fiz ele fazer? Eu fiz ele pensar primeiro o que ele tinha que resolver e depois que ele pensou o que ele tinha que resolver, ele refatorou o código.

**[05:04]** Tá? Então, são coisas diferentes. Você pensar e fazer ou fazer e depois pensar. E tudo isso tem a ver com o Chain of Thoughts aqui pra você conseguir se ligar ao nível de importância que a gente tem com isso. Tá? Existem mais exemplos aqui que eu posso trazer. Eu gosto de focar bastante nessa parte de chain of thought, porque ele começa a virar a base para as outras formas de encadeamento de pensamento, tá? Então aqui, por exemplo, descreva todas as etapas envolvidas na migração de uma aplicação monolítica para microserviço baseado em eventos, para cada etapa inclua pré-requisitos, riscos e validações, organize o raciocínio em sequência lógica e valide antes de concluir. Então, aqui obviamente é um exemplo simplificado, mas ele trouxe identificação dos domínios, definição das fronteiras de contexto, extração de serviços, implementação de mensageria, implementação de observabilidade, teste de regressão, resultado final, arquitetura distribuída, validada com ganhos de resiliência e escalabilidade.

**[06:10]** Óbvio que é um exemplo bem simplificado, mas se você começa a perceber, olha só que interessante, quando você quer pedir para a IA desenvolver algum software para você ou para ele desenvolver uma tarefa, você tem aquele desafio. Então você pode chegar e falar, olha, eu tenho esse problema, tá? Mostre para mim como você resolveria esse problema passo a passo. Aí ele mostra para você como ele resolveria passo a passo esse problema. Aí você pode questionar, esse passo você poderia mudar para isso? Sim. Ok, então você tem esse passo a passo para resolver esse problema. Então, faça o seguinte, vamos fazer com que esse passo a passo vire tarefas, tá? E subdivida essas tarefas em passo a passo. Aí, ele gerou essas subtarefas, agora você fala, agora siga cada uma dessas tarefas e implemente cada passo pra o desenvolvimento dessa feature.

**[07:07]** Então você conseguiu entender como isso muda a forma de você trabalhar com a IA na hora de programar, por exemplo? O passo a passo é o que faz a IA não ficar viajando, abrindo um monte de arquivo e editando, porque ela sabe o que ela tem que fazer. O mais interessante é que você pode deixar ela definir o passo a passo, você pode concordar ou não, e aí, baseado nesse passo a passo, você pede pra ela implementar. Nunca, já uma dica que eu dou agora pra você, você vai começar a programar, a desenvolver na sua IDE, tá? Nunca saia falando, desenvolva isso, corrija isso. Sempre coloque. Pense passo a passo como resolver o problema assim, assim, assado. Aí ela vai gerar a ideia pra você. Aí você pode concordar ou não com a ideia. Daí você fala, baseado nesse passo a passo, então faça tarefa por tarefa.

**[07:55]** Assim que você terminar, pare para eu validar. Então, isso aí já muda completamente a forma de você programar. Tá? Então, importantíssimo você se ligar. Então, no próximo vídeo eu quero falar sobre estratégias e como você criar e escrever esses prompts. Baseado na Anthropic. Então, vamos nessa. Não quero deixar esse vídeo tão longo.

---

← [Limitacoes e estrutura do CoT](../m04-prompts-elaborados/f430-m04-a02-limitacoes-e-estrutura-do-cot.md) · [CoT Estilo Anthropic](../m04-prompts-elaborados/f430-m04-a04-cot-estilo-anthropic.md) →
