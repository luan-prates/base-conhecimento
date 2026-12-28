---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Prompts elaborados"
aula: 7
titulo: "Comparativo e Combinações de CoT, SoT e ToT"
duracao: "05:09"
status: transcrita
conteudo_id: 15958
video_id: "2844259a-10e5-456f-84fd-6710e1ea7ca1"
temas: []
---

# Comparativo e Combinações de CoT, SoT e ToT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Prompts elaborados](f430-m04-prompts-elaborados.md)

← [Tree of Thought - ToT](../m04-prompts-elaborados/f430-m04-a06-tree-of-thought-tot.md) · [Conclusão do comparativo](../m04-prompts-elaborados/f430-m04-a08-conclusao-do-comparativo.md) →

## Resumo da plataforma

### Mapeamento de situações ideais por técnica
A escolha entre CoT, SoT e ToT depende menos do nome da técnica e mais do tipo de problema. Quando a tarefa exige explicar como se chegou a uma conclusão, CoT é o ajuste natural; quando o problema pede saída padronizada e comparável, SoT domina; quando há várias soluções plausíveis e a decisão precisa ser justificada por critérios, ToT passa a ser a melhor base. O ganho real aparece quando a técnica controla exatamente a dimensão que está faltando: raciocínio, estrutura ou exploração de alternativas.

### Comparação estruturada com raciocínio versus sem raciocínio
Existe uma diferença prática entre comparar alternativas com estrutura fixa e comparar alternativas com estrutura fixa mais raciocínio passo a passo. No primeiro caso, a resposta tende a ser mais curta, mais direta e mais fácil de transformar em documento; no segundo, ela fica mais auditável, porque cada critério pode ser desenvolvido com justificativa explícita. A decisão entre os dois formatos depende do objetivo: síntese operacional ou inspeção da lógica usada para escolher.

### Chain of Thought em explicação de bugs
Retomando o uso de CoT já estabelecido, ele continua sendo a escolha mais forte quando o objetivo é explicar bugs ou reproduzir a lógica de debugging. Um prompt como “explique passo a passo por que o código abaixo pode gerar um panic em Go” força o modelo a expor a sequência causal do erro, em vez de apenas nomear o problema. Acrescentar “analise como um engenheiro faria o debug em produção” eleva a resposta de diagnóstico para procedimento técnico.

### Skeleton of Thought em especificação de módulos
SoT funciona melhor quando a saída já precisa nascer no formato de artefato técnico. Em um módulo de autenticação JWT, definir tópicos como requisitos funcionais, modelos de dados, fluxo, validações, segurança e integração transforma a resposta em uma especificação revisável, não em texto livre. O valor aqui não está em explorar possibilidades, mas em garantir completude e consistência entre seções.

### Tree of Thoughts em comparação de tecnologias
ToT é a técnica adequada quando a tarefa exige comparar opções concorrentes antes de decidir. No cenário de cache para sistema web, pedir alternativas como in-memory, Redis e CDN, com vantagens, desvantagens e cenários ideais, faz o modelo construir ramos comparáveis em vez de responder com a primeira solução plausível. A instrução final com critérios como latência, custo e simplicidade converte exploração em decisão técnica.

### Combinação SoT + CoT para planejamento de arquitetura
Retomando o cenário de arquitetura, a combinação entre SoT e CoT separa duas necessidades: organizar a resposta por áreas e aprofundar o raciocínio dentro de cada área. Em um sistema de to-do list com autenticação, API REST e persistência, tópicos como visão geral, autenticação, banco de dados e fluxos principais funcionam como esqueleto, enquanto a instrução “pense passo a passo como um arquiteto de software” controla a qualidade analítica de cada seção. O resultado é um plano estruturado sem perder justificativa técnica.

### Combinação tripla para escolha de stack tecnológica
A combinação entre ToT, SoT e CoT é apropriada quando a decisão envolve múltiplas alternativas, critérios fixos e necessidade de raciocínio auditável. Ao comparar Go, Node.js e Python para microserviços, ToT cria os ramos de alternativa, SoT impõe critérios como performance, ecossistema, produtividade, complexidade de deploy e casos de uso recomendados, e CoT detalha o raciocínio dentro de cada critério. Essa composição é especialmente útil quando a escolha final precisa ser defendida para um sistema com vários microserviços interconectados.

### Como decompor um prompt combinado
Um prompt combinado pode ser lido como uma composição de camadas. “Compare as stacks Go, Node.js e Python” ativa a dimensão exploratória de ToT; “para cada uma, siga os tópicos...” ativa a estrutura de SoT; “dentro de cada tópico, pense passo a passo” injeta o raciocínio de CoT; “ao final, recomende a stack ideal” fecha a árvore com uma decisão única. Essa leitura ajuda a projetar prompts deliberadamente, em vez de juntar instruções de forma intuitiva.

### ToT + SoT sem CoT para documentos mais sucintos
Nem toda comparação precisa de raciocínio passo a passo. Em uma análise entre SQL, NoSQL e NewSQL para uma aplicação de leitura intensiva, usar ToT com SoT já produz alternativas organizadas por critérios como modelo de dados, escalabilidade e consistência, além de uma recomendação final. Ao remover CoT, a resposta fica menos burocrática e mais sucinta, o que é útil quando o objetivo principal é documentação comparativa e não auditoria detalhada da lógica.

### Regra prática de escolha
A decisão operacional pode ser resumida assim: use CoT quando a prioridade for explicar o caminho lógico, SoT quando a prioridade for controlar o formato da saída e ToT quando a prioridade for explorar e decidir entre alternativas. Combine técnicas quando o problema exigir mais de uma dessas propriedades ao mesmo tempo. O erro comum não é usar a técnica errada em termos absolutos, mas deixar sem controle justamente a dimensão que mais importa para a tarefa.

## Transcrição

**[00:00]** Agora, pessoal, eu quero fazer esse vídeo rápido, somente para a gente conseguir consolidar um pouco os nossos conhecimentos, principalmente com resumo comparativo com alguns exemplos, tá? Principalmente quando a gente está falando do chain of thoughts, skeleton of thoughts e tree of thoughts, tá? Então, acho que isso aqui é bem importante, somente para fixar cada vez mais no que a gente está thoughts, tá? Então, acho que isso aqui é bem importante somente para fixar cada vez mais no que a gente está falando, tá? Então, chain of thoughts. Situação ideal, por exemplo, tá? Explicar bugs. Justificativa. O raciocínio encadeado com lógica explicada. Ou seja, ele consegue trazer a lógica pela qual ele está trazendo aquela linha de raciocínio.

**[00:46]** Exemplo de prompt. Explique passo a passo porque o código abaixo pode gerar um panic in goal. Analise como o engenheiro faria o debug em produção. Então, essa aqui é uma forma interessante e você está usando o chain of thoughts. Skeleton of thoughts. Explicar módulos com sessões fixas, por exemplo. Exige consistência e organização por tópicos. Cria uma especificação técnica para um módulo de autenticação JWT usando os seguintes tópicos. Requisitos funcionais, modelos de dados, fluxo, validações, segurança e integração. Ponto. Passei o esqueleto que eu quero o resultado. Tree of Thoughts, comparar opções, exemplo, cache, a exploração de alternativas e decisão justificada. Lembre-se, pessoal, o Three of Thoughts, a grande sacada dele também, não é só ele das alternativas, mas sim, além dele justificar, ele vai comparar as alternativas de acordo com a própria resposta dele.

**[01:45]** Então, considere três formas de aplicar cache em um sistema web, em memory, Redis e CDN. Para cada uma, descreva a sua estratégia, vantagens, desvantagens e cenários ideais de uso. Ao final, selecione o melhor com base em latência, custo e simplicidade. E aqui começa a ficar interessante, porque eu estou trazendo a comparação desses caras combinada. Por isso que eu acredito que essa tabela é interessante. Então, aqui eu tenho Skeleton of Thought com Chain of Thought, ou seja, planejamento de arquitetura. Ou seja, eu quero uma organização por tópicos com o nível de raciocínio detalhado. Estruture a arquitetura de um sistema de to-do list com autenticação, API REST e persistência. Responda por tópicos, visão geral, autenticação, banco de dados, fluxos principais.

**[02:34]** Em cada tópico, pense passo a passo como um arquiteto de software. E aí a gente começa a ter o encadeamento de chain of thoughts com skeleton of thoughts. Legal? E aqui eu tenho a junção do tree of thoughts, skeleton of thoughts e chain of Thought. Legal? E aqui eu tenho a junção do Tree of Thought, Skeleton of Thought e Chain of Thought. Isso aí, por exemplo, uma situação ideal. Qual que é a melhor stack tecnológica? Então, ele vai dar uma estrutura pra gente, ele vai dar múltiplas alternativas e o raciocínio. Compare as stacks, Go, Node.js, Python pra microserviços. Pra cada um, pra cada uma, siga os tópicos. Performance, ecossistema, produtividade, complexidade de deploy e casos de uso recomendado. Dentro de cada tópico, pense passo a passo. Ao final, recomende a stack ideal para um sistema com 10 microserviços interconectados.

**[03:20]** Eu sei que é um prompt bem chulo, tá? Mas dá para a gente perceber aqui, no comparar esses caras, aqui eu já estou indo para a tree of thoughts, ou seja, estou pedindo três alternativas. Para cada uma segue um tópico, skeleton of thoughts. Dentro de cada tópico, pense caso a passo, ou seja, chain of thoughts. Ao final, recomende stack. A gente tem aqui novamente o Tree of Thoughts, baseado no critério. Então, isso aqui é bem interessante. Aqui tem, por último, um exemplo de Tree of Thoughts com Skeleton of Thoughts. Por exemplo, comparação de banco de dados. Análise comparativa organizada por critério. Compare os tipos de banco de dados. SQL, NoSQL, NewSQL, para uma aplicação de leitura intensiva.

**[04:09]** Para cada um, responda usando os tópicos, modelo de dados, escalabilidade, consistência, etc. Ao final, indique qual abordagem é mais indicada para esse cenário. Então, se você começa a perceber, eu não pedi para ele raciocinar passo a passo, como eu fiz. Então, nesse caso, eu estou excluindo o chain of thought. Ele só está trazendo o ponto direto ali para mim. E aí, nesse caso, eu consigo ter um documento muitas vezes mais sucinto, um pouco menos burocrático, mas ainda comparandoando trazendo alternativas com critérios no final e trazendo uma estrutura bem clara do que eu quero como saída de cada item, tá? Então aqui tá uma comparação que eu acho bem bacana você ter apenas pra você conseguir materializar, tangibilizar a utilização desses caras de forma isolada e também combinada, fechou?

---

← [Tree of Thought - ToT](../m04-prompts-elaborados/f430-m04-a06-tree-of-thought-tot.md) · [Conclusão do comparativo](../m04-prompts-elaborados/f430-m04-a08-conclusao-do-comparativo.md) →
