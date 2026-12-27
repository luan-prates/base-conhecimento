---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvendo projeto prático"
aula: 1
titulo: "PDR Writer e Tracking"
duracao: "04:04"
status: transcrita
conteudo_id: 17975
video_id: "7f48fa32-39e3-4520-b138-16187ae6f756"
temas: []
---

# PDR Writer e Tracking

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvendo projeto prático](fc09-m08-desenvolvendo-projeto-pratico.md)

← [Design System e AGENTS.md](../m07-projeto-pratico/fc09-m07-a09-design-system-e-agents-md.md) · [Gerando arquivo de tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a02-gerando-arquivo-de-tracking.md) →

## Resumo da plataforma

### PRD Writer como gerador de especificação e tracking
O PRD Writer continua transformando uma ideia inicial de produto em uma definição organizada, mas agora assume uma responsabilidade adicional: gerar também o tracking de progresso do projeto. Retomando o PRD já estabelecido anteriormente, a mudança não está no conceito de PRD em si, e sim no fato de que ele passa a produzir um artefato operacional para acompanhar a execução. Isso responde a um problema de coordenação que aparece quando o desenvolvimento precisa manter fronteiras mais claras e lidar com tarefas em paralelo.

### Tracking derivado do PRD
O tracking inicial nasce da própria estrutura definida no PRD, em vez de ser criado manualmente depois. Essa derivação mantém alinhamento entre escopo e execução, porque as features registradas no acompanhamento são exatamente aquelas que o PRD definiu para o produto ou para o ciclo de desenvolvimento. Com isso, o acompanhamento deixa de ser uma anotação solta e passa a refletir a modelagem feita na etapa de definição.

### Por que usar JSON no acompanhamento
Texto livre é frágil para acompanhamento automatizado porque o modelo pode mudar formato, omitir features, duplicar informações ou renomear etapas de forma inconsistente. Um arquivo JSON reduz essa variabilidade ao impor uma estrutura mais previsível, com campos claros e dados organizados para leitura por outros processos. A vantagem não é eliminar erro por completo, mas diminuir a fricção operacional e aumentar a confiabilidade do fluxo.

### Papel do tracking.json no Harness
O `tracking.json` funciona como uma fonte objetiva de estado para o Harness, especialmente quando o agente perde contexto ao longo de sessões extensas. Decisões importantes podem ficar escondidas no histórico, e esse problema cresce quando várias features evoluem ao mesmo tempo. Ao externalizar o progresso em um arquivo estruturado, o sistema passa a consultar um registro estável do que já foi feito.

### Estrutura de acompanhamento no cenário do VideoMax
No VideoMax, o acompanhamento não se limita a marcar informalmente se uma feature está em andamento ou concluída. O arquivo de tracking é organizado com base nas features que o PRD Writer definiu durante a geração do PRD, o que cria uma relação direta entre planejamento e execução. Essa organização melhora a leitura do progresso tanto para o agente quanto para processos auxiliares do fluxo.

### Geração isolada do JSON
Quando o PRD já existe, a mesma skill pode ser usada para gerar apenas o JSON de tracking. Essa possibilidade evita retrabalho e permite introduzir o acompanhamento estruturado mesmo em projetos cuja definição já foi produzida anteriormente. O ponto central é preservar a conexão lógica com o PRD, ainda que a geração do tracking aconteça em um passo separado.

## Transcrição

**[00:01]** Bom pessoal, agora que a gente tem gates, a gente conseguiu trabalhar com a parte de UI, a gente falou da skill principal para conseguir dar guidance, a gente falou de scaffolding, a gente vai agora voltar naqueles aspectos que a gente acaba caindo sobre SDD, mas agora de uma forma um pouco diferente. Então a gente vai voltar a falar sobre o PRD Writer, que é o mesmo cara, um pouco adaptado do que a gente utilizou quando a gente falou sobre SDD. O PRD Writer vai ser responsável por pegar uma ideia de um produto inicial e transformar aquilo em uma definição organizada. A gente já tem esse PRD pronto, inclusive do outro projeto. Então a gente já entende como é que funciona o PRD, como que ele gera e como que ele funciona.

**[00:47]** Porém, nesse nosso caso, a gente vai ter uma peculiaridade. Nós vamos ter algo um pouquinho diferente do que aquele PRD inicial. Por quê? Porque agora, como a gente está querendo organizar melhor as fronteiras e organizar melhor o processo de desenvolvimento como um todo, a gente precisa amarrar um pouco as pontas, principalmente porque muitas vezes a gente vai desenvolver tarefas em paralelo. E a gente tem que ter em algum lugar como que a gente mantém o tracking do projeto. E por isso que no nosso fluxo, o PRD Writer não vai gerar apenas o documento de PRD para ser lido por uma pessoa. Ele também vai gerar um arquivo de tracking de progresso. Esse tracking vai ser um JSON. E isso é bem importante para o funcionamento do Harness. Por que JSON?

**[01:36]** Porque quando a gente deixa esse acompanhamento, vamos dizer assim, apenas em texto livre, o modelo pode se perder mais facilmente. Ele pode mudar o formato, esquecer uma feature, duplicar informação, alterar o nome de uma etapa ou gerar uma estrutura um pouco mais difícil de ser lida por outros processos. Quando a gente usa JSON ou algum formato que seja mais consolidado, vamos dizer, a gente reduz esse tipo de erro, tá? Eu não quero dizer que o JSON nunca vai errar, que essa estrutura vai ficar mais previsível, que o arquivo vai passar a ter campos mais claros, dados mais organizados e etc. O grande ponto é que a gente tende a reduzir um pouquinho essa fricção. Então, no VideoMax, o tracking não vai ser apenas uma anotação solta dizendo que essa feature está em andamento, que essa feature está concluída.

**[02:25]** Ela vai ser uma estrutura mais organizada com base nas próprias features que o PRD Writer definiu. Durante a geração do PRD. Isso aí é essencial, porque o PRD entende primeiro o escopo, define quais features vão fazer parte daquele produto ou daquele ciclo de desenvolvimento. Depois, a partir dessa própria definição, ele gera o tracking inicial do projeto. Ou seja, O tracking nasce conectado... Com o PRD. Ele não é um arquivo separado, criado manualmente depois. Ele é derivado do que o próprio PRD Writer estruturou. E, obviamente, a gente pode usar essa skill para, caso a gente já tenha o PRD pronto, pedir para ele gerar apenas o nosso JSON ali, nesse nosso caso. Então, isso vai ajudar bastante ainda durante todo esse processo.

**[03:14]** Beleza? Então, eu acho que, a partir de agora, vai ficar mais fácil, porque o agente pode perder contexto, a sessão pode ficar longa demais, algumas decisões podem ficar escondidas no meio do histórico, e quando a gente tem várias features, isso fica ainda mais complicado. Então, o tracking .json vai resolver uma parte desse problema, porque já fica uma fonte mais objetiva do que já foi feito. Então, isso aí é importante. Então, o PRD evolui. E eu vou mostrar para vocês aí como é que funciona. Basicamente, são alterações daqui para frente para aquelas várias skills que a gente já criou, melhoradas para que a gente consiga ter mais sustento, vamos dizer, em relação a toda essa parte do Harness. Então, vamos nessa.

---

← [Design System e AGENTS.md](../m07-projeto-pratico/fc09-m07-a09-design-system-e-agents-md.md) · [Gerando arquivo de tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a02-gerando-arquivo-de-tracking.md) →
