---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Prompts elaborados"
aula: 9
titulo: "Self Consistency"
duracao: "07:37"
status: transcrita
conteudo_id: 15960
video_id: "f000bafd-548b-4bfc-adf8-c06a144d9160"
temas: []
---

# Self Consistency

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Prompts elaborados](f430-m04-prompts-elaborados.md)

← [Conclusão do comparativo](../m04-prompts-elaborados/f430-m04-a08-conclusao-do-comparativo.md) · [Direction Stimulus](../m04-prompts-elaborados/f430-m04-a10-direction-stimulus.md) →

## Resumo da plataforma

### Self-Consistency como camada de confiabilidade
Self-Consistency é uma técnica que executa o mesmo prompt várias vezes para comparar respostas produzidas por cadeias de raciocínio diferentes. Ela parte da base do Chain of Thought, já conhecida, mas adiciona uma dimensão nova: não basta raciocinar passo a passo; é preciso verificar se conclusões semelhantes reaparecem de forma recorrente. O objetivo é reduzir a dependência de uma única execução, que pode falhar por um erro local e contaminar todo o restante do raciocínio. Quando várias execuções convergem para a mesma resposta, essa frequência passa a funcionar como sinal de confiabilidade.

### O problema da cadeia única
Uma única cadeia de raciocínio pode errar cedo e carregar esse erro até a conclusão final. Esse efeito dominó é especialmente problemático em tarefas matemáticas, estruturais ou técnicas, nas quais um passo incorreto compromete todos os seguintes. Self-Consistency existe para contornar esse risco sem mudar a tarefa em si: em vez de confiar em uma resposta isolada, compara-se o comportamento do modelo em múltiplas tentativas. A resposta escolhida deixa de ser apenas a que parece boa e passa a ser a que se sustenta com mais repetição.

### Como a técnica funciona
O fluxo é simples: o prompt pede raciocínio passo a passo, a tarefa é executada tipicamente de 5 a 10 vezes, e as saídas são coletadas para comparação. Depois disso, a seleção final pode usar votação majoritária ou alguma métrica de consistência entre respostas equivalentes. O ponto central não é inspecionar apenas um caminho lógico, mas observar quais conclusões sobrevivem quando o modelo tenta resolver o mesmo problema por rotas diferentes. Isso transforma variabilidade probabilística em critério prático de validação.

### Temperatura e diversidade controlada
As LLMs operam com amostragem probabilística, então a temperatura influencia o quanto as execuções vão divergir entre si. Se a temperatura for baixa demais, as respostas podem ficar artificialmente parecidas e a técnica perde parte do valor, porque quase não há exploração de alternativas. Se for alta demais, surgem caminhos excessivamente dispersos, incluindo raciocínios fracos ou alucinatórios. Uma faixa moderada, como 0.5 e, em alguns testes, 0.6 a 0.8, serve para estimular diversidade controlada sem abandonar coerência.

### Votação majoritária e frequência como critério
A votação majoritária escolhe a resposta que aparece mais vezes entre as execuções. Esse mecanismo não prova que a resposta está correta em termos absolutos, mas aumenta a chance de selecionar uma conclusão estatisticamente mais sólida do que uma saída isolada. A frequência funciona como evidência de estabilidade: se 8 execuções produzem resultados próximos e 2 se desviam fortemente, os desvios tendem a ser tratados como ruído. Em tarefas suscetíveis a variação de raciocínio, esse critério é mais robusto do que confiar na primeira resposta gerada.

### Normalização de saídas equivalentes
Comparar respostas brutas pode gerar falsos desacordos quando o conteúdo é o mesmo, mas a forma textual varia. Por isso, antes da votação, é necessário normalizar saídas equivalentes, convertendo expressões como “10 shards”, “10” e “dez” para uma representação comum. Sem essa etapa, o sistema pode contar como respostas diferentes aquilo que, semanticamente, é idêntico. A normalização é uma etapa operacional indispensável quando a comparação será automatizada por script.

### Exemplo de estimativa de custo na AWS
Considere a estimativa de custo mensal de uma infraestrutura com 10 instâncias EC2 T3 Large em US-East, 1 TB de EBS, 1 load balancer e 100 GB de transferência de saída por mês. Em vez de aceitar uma única estimativa, a tarefa é executada várias vezes e os valores finais são comparados. Se a execução 1 e a execução 3 convergem para números muito próximos, enquanto a execução 2 se afasta das demais, a resposta repetida tende a ser escolhida como a mais confiável. O ganho aqui não está em descobrir uma fórmula nova, mas em validar a estabilidade da estimativa.

### Exemplo de particionamento com shards
Retomando um cenário técnico mais estrutural, a mesma lógica pode ser aplicada à definição do número ideal de shards para uma base multi-tenant com 80 mil clientes. O prompt pede uma recomendação considerando escalabilidade, performance e isolamento, e a resposta é gerada oito vezes com temperaturas variando entre 0.6 e 0.8 para forçar caminhos distintos. Depois da normalização, se 5 de 8 execuções sugerem 10 shards com justificativas compatíveis, como cerca de 8 mil clientes por shard, balanceamento operacional e flexibilidade, essa frequência sustenta a escolha final. A decisão continua técnica, mas agora vem acompanhada de validação por recorrência.

### Casos de uso e limite prático
Self-Consistency é especialmente útil em estimativa de custo e capacidade, sizing de ambientes, validação de resultados numéricos, previsões algorítmicas, verificação de hipóteses técnicas e comparação lógica em testes de arquitetura. O custo adicional costuma ser baixo porque a tarefa não muda; o que aumenta é o número de execuções e a etapa de comparação. Ainda assim, a técnica não elimina a necessidade de validação externa quando o domínio exige precisão forte. Ela melhora confiabilidade relativa da saída do modelo, não substitui uma fonte autoritativa de verdade.

## Transcrição

**[00:00]** E agora, galera, a gente vai pra mais um cara. Sim, existe vida depois do chain of thought, tá? E na realidade, é um cara bem interessante. Eu poderia ter citado ele até antes de ter ido pros outros, mas eu preferi fazer essa separação proposital. Existe um camarada que é chamado de self-consistency, tá? Por padrão, ele é um chain of thought de forma geral. Como que ele funciona? O prompt induz o modelo a pensar passo a passo usando o chain of thought. A tarefa é executada diversas vezes, tipicamente de 5 a 10 vezes. As respostas são geradas e coletadas e comparadas.

**[00:46]** A saída final é definida por uma votação majoritária ou por métrica de consistência. O princípio é simples. O modelo pode cometer erros em uma cadeia específica. Mas com múltiplas execuções, as respostas mais confiáveis tendem a convergir. O que acontece? Lembra que eu falei para vocês que quando a gente está trabalhando no chain of thought, a gente tem um problema que às vezes a gente pede para ele pensar passo a passo, mas se em um dos raciocínios ele errar, o próximo raciocínio vai estar errado e vai gerar um efeito dominó na sua resposta. Então, a ideia do self-consistence é basicamente pegar aquela informação, executar várias vezes, tá? E daí você vai comparar essas linhas de raciocínio e ver quais são as respostas que têm mais consistência depois de várias execuções.

**[01:42]** Quando você começa a ver várias respostas que acabam chegando no mesmo lugar, você fala, opa, eu tenho consistência baseado nisso. Agora, olha, essa resposta aqui que ele colocou está muito diferente das outras. Então, provavelmente, essa resposta, ele deu alguma vacilada, tá? Pessoal, vocês conseguem sacar a importância da gente fazer isso? Então, quando utilizar, quando há ambiguidade ou contradição matemática ou estrutural, você tá pensando uma lógica, uma linha de raciocínio, você quer uma estrutura organizacional da forma de como algo deve ser feito. A tarefa é suscetível a variações de raciocínio. Tenho várias formas de resolver a mesma coisa. O modelo, ele tende a dar boas respostas às vezes, mas não sempre.

**[02:30]** Então, se você executar várias vezes, você vai conseguir ter essa ideia aí pra gente, tá? Você aumenta a confiabilidade de saída com pouco custo computacional adicional, porque você já está pedindo a mesma coisa. Por que que funciona? As LLMs operam com amostragem probabilística, tá? E a gente escolhe a temperatura, né? Ou seja, conforme a gente escolhe essa temperatura, ela pode ser mais, entre aspas, criativa ou não. E essa criatividade pode gerar, né? Um encadeamento, por exemplo, de pensamento viajado. Entendeu? Então, quando você acabar tendo essas variações muito grandes, o que acontece? Eu realizar várias execuções, a gente reduz a alucinação.

**[03:20]** Se ele alucinou duas vezes, mas eu rodei o negócio dez vezes, as oito vezes teve resultado parecido, eu vou ignorar as das outras duas vezes, tá? Então, eu tenho uma chance maior de ter uma resposta estatisticamente sólida e a gente acaba priorizando coerência entre caminhos lógicos distintos, tá? Então, aqui a gente tem o paper só de self-consistency. Vou deixar aqui para vocês darem uma olhada aqui também. Beleza? Então, está aí para que a gente consiga se ligar à parte de self-consistency. Então, vamos pensar uma situação aqui. Você está desenvolvendo a estimativa de um custo mensal para uma aplicação em produção na AWS. A aplicação usa, por exemplo, 10 instâncias EC2-T3-Large na região US-East, 1 TB de armazenamento EBS, 1 load balancer, 100 GB de transferência de dados saindo por mês.

**[04:20]** Como pequenos desvios podem ocorrer entre as execuções, você pode decidir aplicar self-consistency para gerar múltiplas estimativas e selecionar mais confiável. Então, por exemplo, calcule o custo mensal dessa infraestrutura. Pense passo a passo. E aí ele faz uma execução e gera um valor. Aí ele faz uma outra execução e gera outro valor. Aí ele gera uma outra execução e gera outro valor. Nesse caso aqui eu forcei bem a barra. Se você olhar a execução 1 e execução 3, está trazendo as respostas mais parecidas aqui para mim. E como ela está fazendo isso, e a opção 2 está trazendo uma resposta diferente, adivinha com qual eu vou ficar? Então, eu estou pensando na self-consistence. Então, como eu tive o resultado estimado repetido em duas execuções, provavelmente eu vou dizer que ela é a resposta mais confiável.

**[05:11]** Legal? Essa é a ideia principal do self-consistence. Então, aplicações práticas. Estimativa de custo de capacidade, planejamento de sizing de ambientes, validação de resultados numéricos ou previsões algorítmicas, verificação de hipóteses técnicas sobre múltiplos critérios, comparação lógica interna em testes de arquitetura, dicas de aplicação, gere de 5 a 10 respostas com uma temperatura de 0.5 para estimular caminhos diversos. Porque se você tiver algo, vamos dizer, com uma temperatura que vá fazer com que ele, de forma geral, não explore, não fique, entre aspas, criativo, você vai ter também respostas muito consistentes e daí também você perde oportunidades de ter outras opções, tá?

**[06:06]** Então, exemplo completo usando as dicas de aplicação. Você quer estimar o número ideal de charges para uma base de dados multi-tenant com 80 mil clientes. Pronto. Qual o número ideal de charges para participar, para particionar uma base de 80 mil clientes considerando escalabilidade, performance e isolamento. Pense passo a passo. E daí, eu testo, por exemplo, diferentes temperaturas, por exemplo. Então, eu vou gerar oito respostas variando de temperaturas, de 0.6 a 0.8, para ele explorar caminhos realmente diferentes. Aí, normalização da saída. Antes de comparar, remove as diferenças como 10 shards, 10, 10.

**[06:51]** Tudo é convertido para 10, galera. Ou seja, uma simples variação na saída, aqui a gente pode ter problemas. E a seleção da resposta final. 5 ou 8 execuções sugerem 10 shards, como raciocínio de 8 mil clientes por shard, balanceamento operacional, flexibilidade. Você implementa o script simples, resultado final, 10 shards justificado pela frequência, coerência técnica e compatibilidade. Então, essa que é a ideia interessante de você aplicar todo essa ideia de self-consistency, tá? E daqui a pouco, em seguida, próximo vídeo, a gente vai falar sobre directional stimulus, tá? Ou directed prompt. Então, a gente vai falar isso daqui a pouquinho. Vamos nessa.

---

← [Conclusão do comparativo](../m04-prompts-elaborados/f430-m04-a08-conclusao-do-comparativo.md) · [Direction Stimulus](../m04-prompts-elaborados/f430-m04-a10-direction-stimulus.md) →
