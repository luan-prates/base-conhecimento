---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Iniciando com Prompt Engineering"
aula: 18
titulo: "Conclusões"
duracao: "07:07"
status: transcrita
conteudo_id: 16584
video_id: "e2f4d86f-c0fd-46ec-98ce-3da99e5806b0"
temas: []
---

# Conclusões

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Iniciando com Prompt Engineering](fc06-m02-iniciando-com-prompt-engineering.md)

← [Prompt Channing na prática com LangChain](../m02-iniciando-com-prompt-engineering/fc06-m02-a17-prompt-channing-na-pratica-com-langchain.md) · [Revisitando conceitos](../m03-conceitos-importantes/fc06-m03-a01-revisitando-conceitos.md) →

## Resumo da plataforma

### Escolha de técnica por critério, não por hábito
Prompt Engineering deixa de ser improviso quando a escolha da técnica passa a seguir critérios explícitos. Antes de escrever o prompt, defina o contexto da tarefa, o formato de saída desejado, o nível de detalhamento necessário e o quanto o processo precisa ser auditável. Técnicas diferentes podem resolver problemas parecidos, mas com custos, rastreabilidade e qualidade de resposta muito distintos. A decisão correta não é “qual técnica é mais sofisticada”, e sim “qual técnica atende melhor esta tarefa com o menor overhead aceitável”.

### Clareza de saída como ponto de partida
A qualidade do prompt depende primeiro da clareza sobre a saída esperada. Isso inclui estrutura, nível de precisão, compatibilidade com etapas posteriores e utilidade operacional do resultado. Quando a resposta será consumida por outro modelo, parser, agente ou sistema, o formato deixa de ser detalhe e vira contrato. Um prompt mal especificado costuma falhar menos por falta de inteligência do modelo e mais por indefinição do que deveria ser produzido.

### Pensamento passo a passo só quando houver necessidade real
Nem toda tarefa precisa expor raciocínio intermediário ou usar técnicas mais pesadas de deliberação. Retomando as técnicas já vistas, pedir passo a passo sem necessidade aumenta consumo de tokens, latência e complexidade operacional, especialmente em sistemas. O uso de raciocínio estruturado faz sentido quando há necessidade de auditabilidade, depuração, comparação entre alternativas ou redução de erro em tarefas complexas. Em tarefas simples, esse custo adicional tende a ser desperdício.

### Exploração de alternativas como prática deliberada
Explorar alternativas não é um luxo; é uma forma de reduzir decisões precipitadas e ampliar cobertura de solução. Quando o problema admite múltiplos caminhos, vale acionar técnicas já estudadas para comparar opções, reverificar respostas ou expandir possibilidades antes de concluir. Tree of Thought ajuda quando a meta é abrir caminhos concorrentes de raciocínio, e self-consistency ajuda a checar estabilidade entre respostas possíveis. O ganho aparece menos na primeira resposta e mais na qualidade da decisão final.

### Auditabilidade orienta a escolha da técnica
Auditabilidade não exige sempre a mesma estratégia. Em alguns casos, basta uma saída estruturada e verificável; em outros, compensa usar uma técnica que exponha etapas intermediárias ou permita revisão de hipóteses. Retomando o uso de ReAct em troubleshooting e análise, o valor está em tornar a sequência de investigação revisável quando a confiança importa mais do que a brevidade. A técnica escolhida deve refletir o quanto você precisa inspecionar o caminho, e não apenas o resultado.

### Documentação, debugging e agentes como casos de uso centrais
A utilidade prática das técnicas aparece com força em três frentes: documentação, debugging e agentes. Retomando o esqueleto documental já trabalhado, estruturar antes de expandir melhora a qualidade de artefatos técnicos e facilita revisão. No debugging, prompts intencionais ajudam a restringir hipóteses, evitar alucinação e orientar inspeção do problema. Em agentes, a escolha do prompt afeta diretamente como o sistema decide, integra ferramentas, controla custo e evita comportamento desgovernado.

### Intenção exige trabalho explícito
Escrever bons prompts dá trabalho porque exige projetar a interação, não apenas digitar um pedido. Isso inclui decidir o esqueleto da documentação, definir o formato de resposta para integração com outro modelo e revisar saídas ruins para ajustar o prompt seguinte. Esse esforço é parte do processo de engenharia: observar erro, refinar instrução, testar novamente e estabilizar comportamento. A alternativa é aceitar respostas inconsistentes e tratar falhas do modelo como inevitáveis, quando muitas delas são falhas de especificação.

### Prompt como artefato de engenharia iterável
Um prompt útil não é texto descartável; ele pode virar ativo reutilizável de trabalho. Quando você cria prompts para descobrir bugs, gerar documentação ou explorar decisões técnicas, está construindo ferramentas cognitivas que podem ser revisitadas, versionadas e refinadas. Isso aproxima Prompt Engineering de práticas normais de desenvolvimento, como debugging, documentação e melhoria contínua. O ganho acumulado vem da iteração consciente, não de uma única formulação perfeita.

### Complexidade justifica sofisticação
Técnicas mais elaboradas valem mais em tarefas complexas, ambíguas ou de alto impacto. Se a tarefa é simples, o custo adicional de estrutura, tokens e manutenção pode não compensar. Quando a tarefa envolve precisão, integração entre etapas, risco de alucinação ou necessidade de justificativa revisável, a sofisticação deixa de ser excesso e passa a ser controle. Escolher bem significa aplicar o mínimo de complexidade capaz de produzir o máximo de confiabilidade necessário.

### Sem preguiça: prática intencional muda o nível de uso
A diferença entre usar IA de forma casual e usar IA como ferramenta de engenharia está na intencionalidade. Prompt bem feito melhora resposta, reduz erro e aumenta utilidade principalmente em tarefas difíceis, onde improviso costuma falhar. A disciplina prática é simples: parar antes de pedir, decidir o que precisa sair, escolher a técnica adequada e refinar com base no erro observado. Esse hábito muda como se programa, como se documenta, como se depura e como se constroem fluxos com agentes.

## Transcrição

**[00:00]** Bom, pessoal, depois dessa jornada nos tipos de prompts que a gente tem, e existem mais, e a gente vai acabar topando com eles aqui no curso, eu queria apenas, vamos dizer, concluir esse capítulo dizendo o seguinte, a partir de hoje, todas as vezes que você for criar um prompt, tente realmente entender Qual é o contexto em que você está? Para que esse prompt vai servir? Como você quer a saída desse prompt? Como você quer poder auditar o que ele está pensando? Como você, por exemplo, quer explorar opções? porque a gente tem muitas variações. E, às vezes, eu posso usar um ou outro tipo de prompt para fazer tarefas similares. O que vai mudar muito é o nível de detalhamento que eu vou querer. Então, principalmente quando a gente começa a cair de prompts de chain of dots para baixo, ignorando zero shot, one shot, few shot, etc., tudo começa a ficar mais complexo porque geram, de uma forma e outra, linhas de pensamento ou formas que a IA começa a se reutilizar para conseguir dar as respostas. Então, o primeiro ponto que eu queria trazer aqui para você é o seguinte, tenha clareza do que você quer como saída. Verifique se há a real necessidade da IA pensar passo a passo, porque a gente vicia nisso e, de repente, a gente começa a utilizar isso para sistemas e sistemas gastam tokens. Abuse na exploração de alternativas

**[02:05]** em qualquer tipo de coisa, na hora que você estiver trabalhando, na hora que você estiver desenvolvendo. Obviamente que, novamente, em aplicações de alta escala, raramente você vai trabalhar dessa forma. Então, se você tem clareza do que você quer, se você realmente está ali com aquela preocupação de auditar o resultado. Então, não necessariamente eu preciso pedir passo a passo. Eu preciso saber, até o que eu não sei, cara, eu quero abusar na exploração de como que isso pode acontecer. E aí eu posso trabalhar com Tree of Thoughts, eu posso trabalhar eventualmente com React, tá? Eu posso reverificar, tá? Reverificar. Reverificar.

**[02:55]** respostas com self-consistency, por exemplo, a gente pode gerar muita documentação. A gente pode buscar e resolver muitos bugs. Assim, as opções são quase que ilimitadas, uma vez que você tem tantas alternativas de prompt. Então, o que eu não quero é que você tenha assistido esse vídeo até aqui e que hoje ou amanhã você continue produzindo os seus prompts da forma como você sempre produziu. Dá trabalho. ser intencional em qualquer coisa. Dá trabalho de você pensar em como que você quer o esqueleto da documentação que você quer que ele gere. Dá trabalho de conseguir definir como que ele vai responder a resposta que você está esperando para essa resposta ser compatível com a chamada de um outro modelo.

**[04:00]** Dá trabalho quando a IA gera um monte de código ruim para você, e você ter que entender o que de ruim ela gerou, para que no seu prompt você consiga ajustar para ela não cometer esse erro. Por exemplo, com o fill shot. Nunca faça isso mais, ou qualquer coisa parecida. Entenda que todos esses tipos de prompt podem mudar o jogo de como você programa, de como você integra e desenvolve agentes e como você usa IA no seu GPT, no seu Cloud, no seu Gemini, ali na interface mesmo, tirando dúvidas do dia-a-dia ali no seu celular. Muda completamente. E a última coisa que eu iria pedir muito para você é que toda vez que você sentir preguiça, Tire isso da sua cabeça. Sem preguiça. Quanto mais você usar e abusar de promptes bem feitos, melhor vai ser a sua resposta, melhor vai ser o resultado. Principalmente quando você vai fazer tarefas complexas. Se você for fazer tarefas que são realmente bem simples, não tem tanto sentido, mas são coisas mais complexas, meu, agora você tem recurso, agora você tem ferramento suficiente para que você realmente consiga...

**[05:35]** ter munição, vamos dizer assim, para ter respostas mais precisas, para evitar alucinações, minimizar, como a gente pode ver, ia, delira, alucina, cria linhas de raciocínio errado, mas sem dúvidas, trabalhando de forma intencional, você vai, a partir de agora, estar em um outro nível, você vai estar em um outro nível no novo jogo. Agora, o seguinte, nós terminamos a nossa primeira etapa aqui, porque eu precisava que você entendesse realmente de criar prompts. ver a utilização desses prompts, entender bem esses prompts, para quando a gente falar, a gente está na mesma língua, para você começar a utilizar hoje, e eu provoco você para você criar um prompt para você conseguir descobrir bugs, um prompt para você conseguir gerar documentação, um prompt para você, por exemplo, fazer exploração de alternativas de qualquer coisa, de decisões técnicas que você vai tomar, tá? Então, eu provoco que você crie esses prompts, brinquem, tá? Use os exemplos que eu acabei de trabalhar, você tem acesso ao repositório disso, exatamente para você entender e revisitar tudo isso que eu acabei falando. Fechou? Então, um grande abraço e é isso que a gente tinha para ver nesse capítulo, foi bastante coisa, bastante informação. Prompt é muita leitura, eu sei disso, mas eu espero que você tenha entendido e visto o valor nisso que a gente acabou de ver. Um grande abraço e até mais!

---

← [Prompt Channing na prática com LangChain](../m02-iniciando-com-prompt-engineering/fc06-m02-a17-prompt-channing-na-pratica-com-langchain.md) · [Revisitando conceitos](../m03-conceitos-importantes/fc06-m03-a01-revisitando-conceitos.md) →
