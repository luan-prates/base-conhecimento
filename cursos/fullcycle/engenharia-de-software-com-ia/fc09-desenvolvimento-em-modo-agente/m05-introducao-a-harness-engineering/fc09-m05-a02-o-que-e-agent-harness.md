---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Introdução a Harness Engineering"
aula: 2
titulo: "O que é Agent Harness"
duracao: "05:21"
status: transcrita
conteudo_id: 17878
video_id: "2ee60fac-a20a-4b9a-aa5e-d14387c8545b"
temas: []
---

# O que é Agent Harness

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Introdução a Harness Engineering](fc09-m05-introducao-a-harness-engineering.md)

← [Introdução e o que esperar](../m05-introducao-a-harness-engineering/fc09-m05-a01-introducao-e-o-que-esperar.md) · [General-purpose harness](../m05-introducao-a-harness-engineering/fc09-m05-a03-general-purpose-harness.md) →

## Resumo da plataforma

### Agent Harness

Agent Harness é a camada que envolve o modelo para transformá-lo em algo útil para um problema real. A formulação “agente = modelo + harness” resume bem a ideia: o modelo fornece a inteligência, enquanto o harness cria as condições para essa inteligência operar com direção, restrições e contexto. Sem essa camada, o modelo continua genérico, mesmo quando foi otimizado para código. O valor do harness está em converter capacidade bruta em comportamento aplicável.

### Harness Engineering como construção de sistemas ao redor do modelo

Harness Engineering consiste em construir sistemas em volta do modelo para que ele funcione como uma engine de trabalho. Isso inclui tudo o que conecta o modelo ao problema que precisa ser resolvido: limites, ambiente, instruções e estruturas de apoio. A frase “se você não é o modelo, você é o harness” delimita bem o escopo: quase toda a engenharia do agente acontece fora do core do LLM. O foco, portanto, não é treinar o modelo, mas moldar como ele atua.

### Limites não são controle absoluto

Colocar limites no modelo não significa mantê-lo rigidamente preso a um conjunto fixo de regras ou ferramentas. Modelos melhoram com o tempo e passam a executar tarefas mais complexas com mais autonomia, o que torna contraproducente um ambiente excessivamente restritivo. Se o harness for apertado demais, ele reduz o espaço de ação do modelo e desperdiça capacidades que poderiam gerar melhores resultados. Se for solto demais, o modelo pode agir de formas indesejadas.

### Granularidade de tarefas e aproveitamento do potencial do modelo

Um modelo com alta capacidade de codificação perde valor quando recebe apenas tarefas excessivamente granulares, porque passa a operar como executor mecânico de instruções mínimas. Nesse cenário, o harness limita o modelo a reproduzir passos, em vez de explorar sua capacidade de resolver problemas com mais amplitude. O equilíbrio está em permitir autonomia suficiente para aproveitar o potencial do modelo, sem abrir mão de restrições que preservem o comportamento esperado. Esse ajuste é uma decisão de engenharia, não uma configuração universal.

### Evolução contínua do harness

O harness precisa evoluir junto com o modelo e com os erros observados no uso real. Quando o agente falha repetidamente em um mesmo ponto, esse padrão de erro indica que o ambiente precisa ser ajustado. Uma forma prática de fazer isso é refinar artefatos como `agent.md`, alterando instruções e limites para reduzir reincidências. O harness, portanto, não é estático: ele é calibrado continuamente conforme o comportamento do agente.

### Especificidade por projeto

Harness Engineering tende a ser específico para cada projeto, porque os limites e o ambiente necessários dependem do tipo de problema, do fluxo de trabalho e dos erros recorrentes daquele contexto. Por isso, não faz sentido assumir que um mesmo repositório ou configuração será reutilizável sem adaptação entre projetos diferentes. Mesmo dentro de um time, dois projetos podem exigir harnesses distintos. A unidade de ajuste costuma ser o problema concreto, não a organização.

### Leitura de referências técnicas

A construção de harnesses depende fortemente de repertório técnico consolidado em artigos e referências da área. Como esse campo evolui rapidamente, acompanhar essas fontes ajuda a entender por que certos limites funcionam, quando devem ser removidos e como adaptar o ambiente à evolução dos modelos. Esse hábito evita decisões baseadas apenas em tentativa e erro local. Em engenharia de agentes, leitura técnica faz parte da prática de implementação.

## Transcrição

**[00:00]** Bom, pessoal, então vamos lá começar a falar sobre esse conceito de Harness, tá? Então, seguinte, Harness, ele já é um termo que ele é utilizado já faz muito tempo e não necessariamente no mundo da IA, tá? Mas nesse nosso caso, quando a gente está falando em Harness e principalmente em Agent Harness, a gente quer dizer o seguinte, como que eu consigo colocar limites no meu modelo, né? Como que eu consigo criar um ambiente propício para isso, né? Existe um artigo no blog da Langchain que os caras colocam o seguinte, que um agente é igual ao modelo mais o Harness. Então ele fala que o Harness Engineering é como que você consegue construir sistemas em volta do modelo. para torná-los como se fosse uma engine de trabalho, ou seja, uma máquina realmente de trabalho. Então, a ideia é que o modelo tem a inteligência e o Harness faz com que essa inteligência realmente seja útil. Então, o que define o Harness é aquilo que deriva o core componente, daquilo que a gente vai ter hoje ou amanhã nas necessidades do agente.

**[01:16]** Então, basicamente, tem uma frase que eles acabam colocando ali, que é o seguinte, se você não é o modelo, você é o Harness, tá? E isso aí muda muito o conceito. Por quê? Pensa que um modelo de LLM, por mais que ele tenha sido treinado, mesmo que ele seja um modelo treinado ou otimizado para código, de forma geral, ele é um agente... geralzão, vamos dizer assim. Ele serve ali para resolver qualquer tipo de problema. O grande ponto no meio de toda essa história é como que você consegue fazer com que esse modelo resolva o seu problema. E é aí que é o grande ponto. Quando ele fala que se você não é o modelo, você é o Harness, significa que tudo que está conectando e sendo pedido pelo modelo, aquilo é considerado um Harness de forma geral.

**[02:13]** O grande ponto é que o Harness consegue limitar e gerar um ambiente favorável ali para o modelo. Agora, uma das coisas que ali é muito importante que você entenda é o seguinte, tá? Quando a gente está falando de Harness Engineering, não é que você vai construir um framework ou um monte de ferramenta em torno do modelo, para que ele fique ali no cabresto, basicamente, fazendo exatamente as coisas da forma como você quer. E por que eu estou dizendo isso? Porque cada dia os modelos ficam melhores. Cada dia os modelos conseguem fazer coisas que antes eles não conseguiam fazer. E isso pode se tornar, na realidade, uma grande vantagem. Mas ao mesmo tempo, se você não souber lidar com essa situação, pode ser o maior tiro no pé que você pode dar.

**[03:08]** Imagina que você tem um modelo que conseguiu chegar a um nível muito alto de codificação, que se você começar, por exemplo, a passar tarefas extremamente granulares para ele, você vai limitar esse modelo a fazer exatamente aquela tarefa E não vai deixar aquele modelo usar todo o potencial dele. O grande ponto é que quando você deixa ele utilizar todo o potencial dele, Às vezes esse potencial pode fazer as coisas da forma como você não gostaria. E aí que é aquele grande limite onde o harness evolui conforme o modelo. Conforme o modelo vai melhorando, por exemplo, você vai podendo tirar alguns limites, colocar outros limites. Você vai ter que ir ajustando isso conforme o tempo vai passando.

**[03:55]** Conforme o seu agente erra persistentemente em algum local, em alguma parte daquilo que você está fazendo, você começa a perceber aquele erro padrão e você vai ajustando aquele ambiente, aquele seu agent.md, por exemplo, para evitar que ele continue fazendo aquele mesmo erro. Então, o que é importante é que você entenda que o Harness Engineering não é algo que eu vou compartilhar um repositório com meu amigo e naquele meu projeto e no seu projeto vai funcionar. Não. Isso aí acaba, na maioria das vezes, sendo inclusive individual para cada projeto e não necessariamente para um determinado time. Um outro lembrete que eu queria trazer extremamente forte aqui é que eu vou passar uma série...

**[04:46]** mesmo de artigos, eu preciso muito que vocês leiam esses artigos. Muito do que eu estou trazendo aqui para vocês vem desses artigos e, obviamente, eu tento trazer as coisas de uma forma mais mastigada, mais didática, que consiga fazer sentido dentro desse nosso contexto, mas, novamente, eu queria sempre lembrar para que vocês leiam esses artigos que eu vou trazer aqui para vocês. Beleza? No próximo vídeo, a gente vai falar sobre Harness Base ou Harness Building. Isso aí é super importante para a gente entender algumas diferenças aqui daqui para frente.

---

← [Introdução e o que esperar](../m05-introducao-a-harness-engineering/fc09-m05-a01-introducao-e-o-que-esperar.md) · [General-purpose harness](../m05-introducao-a-harness-engineering/fc09-m05-a03-general-purpose-harness.md) →
