---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Iniciando com Prompt Engineering"
aula: 9
titulo: "Conceitos básicos de Chain of Thought"
duracao: "05:35"
status: transcrita
conteudo_id: 16575
video_id: "45d2e770-967c-4879-b6c7-68de3a2eba30"
temas: []
---

# Conceitos básicos de Chain of Thought

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Iniciando com Prompt Engineering](fc06-m02-iniciando-com-prompt-engineering.md)

← [One e Few-shot e situações críticas](../m02-iniciando-com-prompt-engineering/fc06-m02-a08-one-e-few-shot-e-situacoes-criticas.md) · [CoT na prática e seus conflitos](../m02-iniciando-com-prompt-engineering/fc06-m02-a10-cot-na-pratica-e-seus-conflitos.md) →

## Resumo da plataforma

### Chain of Thought

Chain of Thought é a técnica de instruir o modelo a produzir ou seguir um raciocínio em etapas antes de entregar a resposta final. Ela se torna útil quando a tarefa depende do caminho, e não apenas do resultado, como em cálculos, explicação de lógica de algoritmo, análise de bug ou decomposição de um plano. A mudança central é esta: a saída deixa de ser apenas “qual é a resposta?” e passa a incluir “como o modelo chegou nela”. Isso altera tanto a forma de interação quanto a forma de avaliar a qualidade da resposta.

### Quando usar raciocínio explícito

A técnica faz sentido em problemas nos quais o processo intermediário ajuda a validar a solução ou a tornar a resposta mais útil para quem vai consumi-la. Se você precisa ver etapas de correção de um bug, justificar uma conclusão em debate técnico ou decompor uma tarefa complexa em subtarefas, pedir pensamento passo a passo aumenta observabilidade. Retomando o repertório de técnicas já visto, aqui o ganho não está em estilo ou formato, mas em expor a sequência de inferências. Em tarefas simples, esse benefício normalmente não compensa.

### Efeito do prompt sobre o roteamento para reasoning

Modelos mais recentes podem decidir internamente se respondem de forma direta ou se ativam um modo de reasoning mais elaborado. Esse roteamento funciona como uma camada de decisão: a pergunta é analisada e o sistema escolhe entre resposta curta ou processamento mais profundo. Ao adicionar instruções como “pense passo a passo antes de responder”, você pode induzir esse desvio para um caminho mais custoso e mais detalhado. Isso importa porque o prompt não afeta apenas o texto gerado; ele também pode alterar qual regime de inferência o modelo vai usar.

### Auditabilidade da resposta

O valor mais forte do Chain of Thought é a auditabilidade. Quando o modelo expõe as etapas, você consegue inspecionar onde a conclusão começou a se desviar, em vez de observar apenas um resultado errado no final. A analogia do “justifique” é precisa: não basta dizer que a resposta é 22; é preciso mostrar como se chegou a 22. Em desenvolvimento de software, isso ajuda a depurar prompts e a localizar falhas de interpretação, regra ou cálculo.

### Raciocínio inconsistente com a resposta final

Expor o passo a passo não garante correção. O modelo pode apresentar uma linha de raciocínio aparentemente plausível e ainda assim terminar com uma conclusão incompatível, ou até cometer erro dentro das próprias etapas intermediárias. O caso de “1 + 1” que é explicado como 2 e concluído como 3 ilustra uma falha de consistência entre processo e saída. Por isso, Chain of Thought melhora inspeção, mas não substitui validação.

### Verbosidade, custo e latência

Como o modelo passa a gerar mais texto e, em alguns casos, aciona reasoning mais pesado, o consumo de tokens tende a subir. Esse aumento afeta custo operacional e também latência, especialmente em sistemas com alto volume de chamadas ou agentes que executam múltiplas etapas. A referência anterior sobre custo de tokens continua valendo aqui, mas com um agravante: o ganho de transparência pode vir acompanhado de desperdício quando a tarefa já era simples. Usar Chain of Thought por padrão é uma decisão cara e frequentemente desnecessária.

### Uso estratégico em depuração de prompts

Quando um software responde errado e a causa não está clara, ativar temporariamente Chain of Thought é uma estratégia de diagnóstico. Em vez de ajustar o prompt no escuro, você observa a sequência de inferências e identifica onde o modelo interpretou mal a instrução ou aplicou uma regra incorreta. Esse uso é especialmente valioso porque transforma um erro opaco em um erro inspecionável. Depois da correção, faz sentido reavaliar se o passo a passo precisa continuar exposto em produção.

## Transcrição

**[00:01]** Bom pessoal, e agora a gente vai começar a entrar em tipos de prompts que são mais elaborados e mais complexos. Porque até agora a gente conseguiu entender que você dá um exemplo para a IA e a IA vai tentar imitar aquilo e adaptar aquilo com o contexto. Basicamente é isso que a gente fez, grosso modo falando. Mas nós temos aí um tipo de prompt, uma técnica, e que ela mudou completamente, inclusive, como que os modelos trabalham, que é chamado de Chain of Thought, ou C.O.T. O que significa o Chain of Thought, no final das contas? Ele vai instruir o modelo a pensar em etapas antes de dar a resposta final. Então, quando que eu uso? Quando eu quero resolver um cálculo matemático passo a passo, eu quero explicar a lógica de um algoritmo, eu quero listar etapas da correção de um bug, eu quero mostrar como a Iala chegou a uma conclusão em um determinado debate, como que eu estruturo passo a passo de um plano de projeto. Então, eu tenho tudo que você pensar em passo a passo, você está pensando em chain of thought.

**[01:11]** Depois, você faça um teste, entre no GPT ou em qualquer IA, e faça uma pergunta. Ele vai responder. Aí, coloque a mesma pergunta e escreva no final. Pense passo a passo. Você vai perceber que a resposta vai mudar completamente. Hoje em dia, com o GPT-5, ele tem algo bem interessante que é um roteador. O que é um roteador? Basicamente, quando você chama o GPT-5 na interface, ele entende a sua pergunta e ele determina se ele vai... responder direto ou se ele vai criar uma linha de pensamento, essa parte de reasoning que ele faz. Então, esse roteador verifica isso e aponta para o modelo de reasoning ou não, tá? Agora, se você quiser forçar, vá, por exemplo, no GPT-5 da vida, no chat GPT, Escreva alguma pergunta e, no final, coloque, pense passo a passo antes de responder. Você vai perceber que o roteador dele vai mudar para a parte de reasoning simplesmente porque você escreveu, pense passo a passo. Isso é um ponto importante. Quais são limitações ou problemas que a gente tem? Resposta longa e verbosa, ou seja, porque ele pensa passo a passo, ele vai mostrar passo a passo para você.

**[02:30]** Às vezes, ele pode inventar passos irreais, e isso aí é um problema até em modelos mais avançados. Tem pesquisas e tem algo que é chamado, se não me engano, inclusive, de deception e coisas desse tipo, que ele mostra a linha de raciocínio que ele fez, mas aquela linha de raciocínio não bate com a resposta final. Então, como que soma um mais um? Ele coloca, primeiro eu vou pegar um, depois eu vou pegar outro um, aí eu vou somar, eu vou ter a resposta 2, e daí ele fala, conclusão final, 3. E daí existem esses problemas, e a não é perfeita. Melhora muito conforme os lançamentos e os modelos e o seu prompt. Mas ela não é perfeita, então, chain of thought, você pode encontrar esse tipo de problema. Ou seja, nem sempre porque você falou para ela pensar passo a passo, a sua resposta vai ser correta. Às vezes ela erra no passo a passo dela na hora de fazer as contas. E quando a tarefa é simples, você não vai usar isso, tá? Quando são coisas mais simples, ficar simplesmente usando isso vai te atrapalhar e vai fazer você gastar token, vai demorar mais para você ter a resposta e, às vezes, o resultado da resposta, a qualidade que você tinha sem fazer isso ia ser exatamente a mesma, tá? E vai aumentar bastante o custo de token. Então, você tem que pensar dez vezes antes de usar chain of thought na hora de desenvolver um agente de A ou um sistema que vai trabalhar às vezes, você escreveu no prompt ali de um jeito, meu amigo, ele vai moer token ali para você. Então, tome muito cuidado na hora de você optar por isso. O importante agora é que você conhece e entende melhor esse chain of thought, e uma vez que você entende isso, o passo a passo, já fica muito mais claro as coisas para você.

**[04:20]** Uma coisa interessante também, em relação ao Chain of Thought, é que ele te ajuda a auditar a resposta. Ou seja, imagina que a professora vai lá e dá uma prova para você e faz uma pergunta, e daí você responde. A resposta é 22. E daí, a gente sempre esquece que quando a gente estava na escola, a professora também, no final da pergunta, ela colocava justifique, né? Então, o justifique nesse caso é o chain of thought. Você vai ter que mostrar passo a passo como você chegou no 22, tá? Então, essa aí que é a grande sacada que a gente tem que pensar. Você precisa justificar, auditar uma resposta para você entender... Imagina que você desenvolveu um software, aí ela está respondendo errado, cara. E você mexe no prompt, etc., assim, cara, como ela está chegando errado? Aí, você pode mudar o prompt temporariamente, colocar para ela trabalhar com chain of thought, e aí ela vai mostrar o passo a passo dela, e aí você vai entender o porquê que ela está respondendo errado, porque naquela linha de raciocínio ela está raciocinando errada, e daí você pode corrigir isso no prompt. Então, isso aí é uma forma de você conseguir pensar. Para o vídeo não ficar muito grande, eu vou cortar aqui e a gente vai no exemplo prático para a gente ver.

---

← [One e Few-shot e situações críticas](../m02-iniciando-com-prompt-engineering/fc06-m02-a08-one-e-few-shot-e-situacoes-criticas.md) · [CoT na prática e seus conflitos](../m02-iniciando-com-prompt-engineering/fc06-m02-a10-cot-na-pratica-e-seus-conflitos.md) →
