---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Engenharia de Prompt Mais a Fundo"
aula: 5
titulo: "Tree of Thoughts (ToT)"
duracao: "20:48"
status: transcrita
conteudo_id: 1290
video_id: "1a53a52d-0bdf-4386-b35d-48eacfc805f3"
temas: []
---

# Tree of Thoughts (ToT)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Engenharia de Prompt Mais a Fundo](dp20-m03-engenharia-de-prompt-mais-a-fundo.md)

← [Chain-of-Thought Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a04-chain-of-thought-prompting.md) · [Self-Consistency](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a06-self-consistency.md) →

## Material complementar

### Resumo da aula

<https://devfullcycle.notion.site/ebd/24a1423c03888041b3a1de3216bea0d0>

###### Estratégia de Deploy para Aplicação Crítica

**Cenário:**
Precisamos fazer o deploy de uma nova versão da API de pagamentos que processa R$ 2 milhões por dia. Zero downtime é obrigatório. O time DevOps possui 3 pessoas. A infraestrutura atual utiliza Kubernetes, ArgoCD e Istio.

**Objetivo:**
Escolher a melhor estratégia de deploy que garanta zero downtime, baixo risco e boa capacidade de rollback, considerando o contexto técnico e humano.

###### Chain of Thoughts

```markdown
Cenário: Precisamos fazer o deploy de uma nova versão da API de pagamentos que processa R$ 2 milhões por dia. Zero downtime é obrigatório. O time DevOps possui 3 pessoas. A infraestrutura atual utiliza Kubernetes, ArgoCD e Istio.

Objetivo: Escolher a melhor estratégia de deploy que garanta zero downtime, baixo risco e boa capacidade de rollback, considerando o contexto técnico e humano.

Vamos analisar esta decisão passo a passo:

1. Primeiro, identifique as principais opções de estratégia de deploy disponíveis para nosso stack (Kubernetes + ArgoCD + Istio)
2. Em seguida, avalie os requisitos críticos: zero downtime, baixo risco, boa capacidade de rollback
3. Depois, considere as limitações do contexto: time pequeno (3 pessoas), aplicação crítica (R$ 2 milhões/dia)
4. Analise como cada opção atende aos requisitos técnicos e restrições de equipe
5. Avalie os trade-offs entre complexidade de implementação vs benefícios de cada abordagem
6. Por fim, recomende a melhor estratégia com justificativa detalhada e plano de mitigação de riscos
```

###### Tree of Thoughts

```markdown
Cenário: Precisamos fazer o deploy de uma nova versão da API de pagamentos que processa R$ 2 milhões por dia. Zero downtime é obrigatório. O time DevOps possui 3 pessoas. A infraestrutura atual utiliza Kubernetes, ArgoCD e Istio.

Objetivo: Escolher a melhor estratégia de deploy que garanta zero downtime, baixo risco e boa capacidade de rollback, considerando o contexto técnico e humano.

**Etapa 1 – Exploração de estratégias possíveis:**

Analise, de forma independente, as seguintes estratégias:

- **Opção 1: Blue-Green Deployment**
- **Opção 2: Canary Deployment**
- **Opção 3: Rolling Update com Health Checks**

Para cada estratégia, siga este raciocínio passo a passo:

1. Como seria a implementação técnica dessa estratégia com Kubernetes, ArgoCD e Istio?
2. Quais os principais benefícios desta abordagem no contexto apresentado?
3. Quais os riscos envolvidos? E se a nova versão apresentar falhas específicas (como bugs em produção, problemas sob alta carga, erros em requisições críticas)?
4. Como funcionaria o rollback nesta estratégia?
5. Qual o impacto dessa estratégia sobre o time DevOps (em esforço de implementação, monitoramento e manutenção)?
6. Qual o impacto da escolha sobre os usuários e no tráfego da aplicação?

**Etapa 2 – Comparação e avaliação cruzada:**

- Compare as três estratégias com base nos critérios:
  - Confiabilidade da entrega
  - Complexidade de setup e operação
  - Facilidade e rapidez de rollback
  - Aderência ao conceito de zero downtime
  - Compatibilidade com o stack Kubernetes + ArgoCD + Istio
  - Capacidade do time DevOps atual

- Atribua uma pontuação relativa a cada critério para cada opção, se necessário.

**Etapa 3 – Escolha da melhor opção:**

- Com base na análise das etapas anteriores, eleja a melhor estratégia.
- Justifique de forma clara e detalhada por que essa opção é a mais indicada para o cenário proposto.
- Se houver ressalvas, indique o que deve ser feito para mitigar possíveis riscos.
```

###### 📊 ANÁLISE COMPARATIVA

| Aspecto | Tree of Thoughts | Chain-of-Thought |
|---|---|---|
| **Estrutura** | 3 etapas explícitas + 6 critérios | 6 passos sequenciais |
| **Abordagem** | Explora múltiplas opções simultaneamente | Processo linear de análise |
| **Profundidade** | Análise detalhada de cada opção | Análise integrada e progressiva |
| **Complexidade** | Alta – estrutura rígida | Média – mais flexível |
| **Outputs esperados** | Matriz comparativa + ranking | Recomendação fundamentada |
| **Tokens consumidos** | 800–1200 | 400–600 |
| **Tempo de execução** | Longo (análise detalhada) | Médio (processo estruturado) |

###### **ANÁLISE DO CENÁRIO CRIADO**

Contexto: 

Sou Tech Lead de uma empresa de logística migrando sistema ERP crítico (Java Spring Boot + PostgreSQL, 1000 usuários simultâneos) de on-premises para AWS em 6 meses.

Restrições:

- Equipe: 2 DevOps com experiência Docker básica, pouco Kubernetes
- Budget limitado para treinamentos extensivos
- Tolerância a risco baixa (sistema crítico)
- Timeline agressivo (6 meses)

Objetivo: 

Escolher entre Amazon ECS ou Amazon EKS para containerização, analisando riscos técnicos, operacionais e de cronograma.

###### Chain of Thoughts

```markdown
Contexto: Sou Tech Lead de uma empresa de logística migrando sistema ERP crítico (Java Spring Boot + PostgreSQL 2TB, 1000 usuários simultâneos) de on-premises para AWS em 6 meses.

Restrições:
- Equipe: 2 DevOps com experiência Docker básica, pouco conhecimento em Kubernetes
- Budget limitado para treinamentos extensivos  
- Tolerância a risco baixa (sistema crítico para operação)
- Timeline agressivo (6 meses para migração completa)
- Sistema atual: 99.2% uptime, não pode piorar

Desafio: Picos sazonais (Black Friday) causam lentidão atual, precisa escalar melhor.

Objetivo: Escolher entre Amazon ECS ou EKS analisando riscos técnicos, operacionais e de cronograma.

Vamos analisar esta decisão crítica passo a passo:

1. Primeiro, avalie o perfil atual da equipe e identifique as principais lacunas de conhecimento para cada opção (ECS vs EKS)
2. Em seguida, analise os riscos de cronograma: qual opção tem maior probabilidade de ser implementada nos 6 meses disponíveis considerando a curva de aprendizado?
3. Depois, examine os riscos operacionais pós-migração: qual será mais fácil de operar e manter com apenas 2 DevOps?
4. Considere os riscos financeiros: custos de infraestrutura, treinamento obrigatório e possível consultoria externa
5. Avalie os riscos técnicos: performance para 1000 usuários, escalabilidade para picos sazonais e disaster recovery
6. Por fim, recomende a opção que oferece o melhor balance risco vs benefício para este contexto específico, incluindo plano de mitigação dos principais riscos identificados
```

###### Tree of Thoughts

```markdown
Contexto: Sou Tech Lead de uma empresa de logística migrando sistema ERP crítico (Java Spring Boot + PostgreSQL, 1000 usuários simultâneos) de on-premises para AWS em 6 meses.

Restrições:
- Equipe: 2 DevOps com experiência Docker básica, pouco Kubernetes
- Budget limitado para treinamentos extensivos  
- Tolerância a risco baixa (sistema crítico)
- Timeline agressivo (6 meses)

Objetivo: Escolher entre Amazon ECS ou Amazon EKS para containerização, analisando riscos técnicos, operacionais e de cronograma.

**Etapa 1 – Análise individual de cada opção:**

Analise separadamente cada alternativa:

- **Opção 1: Amazon ECS (Elastic Container Service)**
- **Opção 2: Amazon EKS (Elastic Kubernetes Service)**

Para cada opção, avalie sistematicamente:

1. **Complexidade de implementação:** Considerando o conhecimento atual da equipe (Docker sim, Kubernetes pouco)
2. **Riscos técnicos:** Quais são os principais pontos de falha e como mitigá-los?
3. **Curva de aprendizado:** Quanto tempo/esforço para a equipe dominar a tecnologia?
4. **Capacidade de scaling:** Como cada opção atende aos picos sazonais de demanda?
5. **Operação e manutenção:** Overhead operacional para uma equipe pequena (2 DevOps)
6. **Custos:** Tanto de infraestrutura quanto de treinamento/consultoria
7. **Vendor lock-in vs portabilidade:** Implicações de longo prazo
8. **Disaster recovery:** Facilidade de implementar backup e recuperação

**Etapa 2 – Análise comparativa de riscos:**

Compare as duas opções considerando:

- **Risco de cronograma:** Qual tem maior probabilidade de atrasar a migração?
- **Risco operacional:** Qual pode causar mais problemas em produção?
- **Risco de equipe:** Qual sobrecarrega mais a equipe atual?
- **Risco financeiro:** Custos ocultos ou não previstos
- **Risco de performance:** Impacto na experiência dos 1000 usuários
- **Risco de compliance:** Considerando se tratar de sistema ERP crítico

Classifique cada risco como Alto/Médio/Baixo para cada opção.

**Etapa 3 – Recomendação baseada em análise de risco:**

- Com base na análise anterior, recomende a melhor opção para este contexto específico
- Justifique detalhadamente por que esta escolha minimiza os riscos identificados
- Proponha um plano de mitigação para os riscos residuais da opção escolhida
- Sugira marcos de validação ao longo dos 6 meses para garantir que a migração está no caminho certo
```

###### 📊 COMPARAÇÃO DAS ABORDAGENS

| Aspecto | Tree of Thoughts | Chain-of-Thought |
|---|---|---|
| **Foco principal** | Análise detalhada de cada opção | Processo integrado de análise de risco |
| **Estrutura** | 3 etapas + 8 critérios por opção | 6 passos sequenciais |
| **Profundidade** | Análise exaustiva (16 análises) | Análise focada nos riscos críticos |
| **Tempo esperado** | 10–15 minutos de resposta | 5–8 minutos de resposta |
| **Adequação** | Decisão crítica com tempo para análise | Decisão sob pressão de tempo |
| **Output esperado** | Matriz detalhada + classificação de riscos | Recomendação fundamentada + plano de ação |

## Transcrição

**[00:00]** Bom, eu tenho certeza que a sua cabeça explodiu depois de ver o Chain of Thoughts, mas o Chain of Thoughts é utilizado para criar essa estrutura de raciocínio, onde eu vou passar em um contexto e a inteligência artificial vai me ajudar na análise para ver os tópicos e me dar esse raciocínio, essa análise preliminar. Mas o Chain of Thoughts trabalha de uma forma linear. O que significa isso? Eu vou pedir para ele fazer o passo a passo da análise. Ele pode pegar e criar os seus próprios tópicos de análise. Ou eu posso passar os tópicos, como a gente já fez. Mas essa estrutura de raciocínio é linear. Ela vai de uma forma sequencial.

**[00:48]** E a gente sabe que tem cenários que esse raciocínio linear não é o suficiente. Ele vai ajudar, mas não tem a eficiência, principalmente quando a gente fala em análise de múltiplas opções. Por exemplo, arquitetura de software. Quando a gente fala em definir uma arquitetura, eu não tenho uma receita pronta, eu não tenho uma solução definitiva. Eu tenho um contexto e eu tenho com múltiplas possibilidades que vão fazer com que eu raciocine sobre essas possibilidades para tomar a melhor decisão naquele contexto, naquela solução que eu quero trabalhar. E isso precisa ser feito pensando nessas possibilidades e criar uma árvore de decisão. Eu vou ver cada uma dessas possibilidades, dessas opções, e vou analisar os pontos positivos, negativos e por aí vai, de cada uma dessas soluções.

**[01:42]** E aí o Chain of Thoughts não vai ser eficiente, porque eu preciso dessa árvore de decisão, eu preciso dessa árvore de raciocínio. É aí que entra o Tree of Thoughts. O Tree of Thoughts é uma técnica mais avançada que permite você explorar múltiplas possibilidades de raciocínio de forma simultânea, como realmente uma árvore de decisão. E diferente do Chain of Thoughts, como a gente viu, que segue uma estrutura linear, o Tree of Thoughts ele explora diferentes ramos de pensamento. Ele avalia cada um e escolhe o melhor caminho. Então, com o Tree of Thoughts, eu tenho uma exploração maior de múltiplas possibilidades. Eu consigo gerar várias linhas de raciocínio. Eu consigo fazer uma avaliação comparativa. Eu consigo analisar os prós e os contras de cada abordagem. Eu consigo criar uma tomada de decisão. Eu consigo verificar essas possibilidades, analisar a característica de cada uma delas, como essa árvore, e no final decidir qual é a melhor opção. E aí eu não tenho um raciocínio linear, eu não vou me limitar a uma única sequência de pensamento. Então as possibilidades em cima do Tree of Thoughts são muito maiores do que o Chain of Thoughts. Quer dizer que você vai agora só utilizar o Tree of Thoughts? Não, você vai utilizar o Chain of Thoughts mas quando você não tem essas múltiplas possibilidades. Só para você ter uma ideia, eu vou mostrar aqui para você uma comparação aqui entre os dois. Então, por exemplo, eu tenho um gráfico do Chain of Thoughts, eu tenho uma ilustração aqui mostrando o Chain of Thoughts e eu tenho aqui um prompt.

**[03:30]** Aplicação web com alta latência, CPU em 90%. Como otimizar? E aí ele vai fazer essa análise passo a passo. E aí percebe que eu tenho um problema e ele vai fazer essa análise passo a passo. Vai identificar cada um ali e vai me dar aqui o output final. Esse gráfico vai ficar disponível para vocês depois. Mas eu tenho essa estrutura aqui de análise feita de forma linear para ter o meu resultado final. Quando a gente fala no Tree of Thoughts, olha só a diferença. Eu tenho aqui o mesmo problema, a aplicação web com alta latência, só que eu solicito para ele para explorar múltiplas abordagens e avaliar cada uma delas. E aí ele abre essa árvore de possibilidades, ele vai fazer aqui essa quebra e vai criar aqui um ramo.

**[04:25]** Ele vai falar sobre o scale up vertical scaling, essa abordagem para fazer com que eu tenha essa otimização. Eu tenho aqui o scale out, horizontal scaling, e eu tenho aqui otimização via performance tuning. São formas que eu tenho para resolver esse problema. Não é só uma solução definitiva, são várias possibilidades que ele vai abrir aqui para mim. E aí eu vou analisar aqui cada um deles. Então percebe que eu quebrei aqui a minha solução em possibilidades. Eu criei aqui uma cadeia de raciocínio, uma sequência aqui de raciocínio relacionado a custo, tempo, risco e impacto. E aí depois ele vai fazer uma análise de cada um deles e vai fazer aqui uma decisão juntando todas essas possibilidades.

**[05:18]** Isso aqui é um exemplo. Eu posso fazer o Tree of Thoughts de diversas formas diferentes, mas aqui eu acho que fica claro com a ilustração qual é a diferença entre um e outro. Então, quando você tem essas múltiplas possibilidades, você quer quebrar essas múltiplas possibilidades em análise. Para analisar aqui o mais eficiente, você vai utilizar aqui o Tree of Thoughts. Vamos ver isso na prática agora aqui com alguns prompts e vamos ver isso funcionando realmente e ver como é que ele vai se comportar. Vamos lá, vamos ver aqui um primeiro exemplo. Eu estou utilizando aqui o Playground de modelos do GitHub e eu vou utilizar aqui o OpenAI GPT 4.1 Nano, que é o mesmo princípio. Vou seguir aqui o princípio do modelo mais simples para a gente conseguir identificar melhor a diferença de resultado entre os dois, sem que o modelo que tem mais possibilidades comprometa o resultado. Então, eu vou pegar aqui um cenário e o objetivo. Vou colar aqui, vai estar aí embaixo, prontos para vocês, tudo certinho.

**[06:30]** E aí aqui eu tenho um cenário. Precisamos fazer o deploy de uma versão da API de pagamento que processa, 2 mil requisições, zero downtime, enfim. Coloquei aqui um cenário. E eu defini aqui o objetivo. Escolher a melhor estratégia de deploy que garanta zero downtime, baixo risco, boa capacidade de rollback, considerando o contexto técnico e humano. E aí, eu vou colocar aqui para ele utilizar o Chain of Thoughts primeiro. Então, vou vir aqui e vou completar aqui o prompt. E aí, eu vou botar, ó. Vamos analisar essa decisão passo a passo. E aí, eu vou botar aqui cada passo aqui que ele vai fazer de análise e de reflexão. Então, eu vou executar aqui e vamos ver esse resultado. Ele vai levar aqui o tempo dele. Deixa eu tirar aqui, só para a gente ter o prompt realmente.

**[07:21]** E aí ele vai gerando aqui para mim. E olha lá, ele mostra para mim o plano de implementação e mitigação de risco. Ele vai falando aqui sobre a preparação, o deployment, a progressão do deployment, o rollback e automação com o Argo CD. Aqui em cima tem mais informações. Então aqui vai mostrando as principais, só que você vê que essa análise é uma análise sequencial, ela não me dá muitos insumos em relação a cada estratégia, ele bota aqui os prós simples nativo no Kubernetes, ele me dá aqui poucas informações. Vamos tentar Vou contar agora com o Tree of Thoughts. Inclusive, ele me mostra aqui o output. O input foi de 236, de inputs, tokens, e aqui de output, 1.402 tokens. E ele me dá aqui o tempo de resposta. Essa ferramenta, inclusive, é muito boa por conta disso e dá essas informações também. Então, eu vou limpar aqui e agora eu vou botar o Tree of Thoughts, criando essa árvore de pensamento, essa árvore de reflexão.

**[08:31]** E aí, mesmo cenário, só que agora eu coloco as etapas sobre a exploração de estratégia, e aí eu boto a opção Blue Green, Canary Deployment e o Rolling Update. Ou seja, eu estou dando aqui já as estratégias que eu quero que ele faça a análise. E aí eu digo aqui, para cada estratégia, siga esse raciocínio passo a passo. Então você vê que Aqui eu tô criando as opções. Eu coloquei aqui o Bullring, o Canary e o Hole-in. E aí, aqui embaixo, eu dou os itens que eu quero que ele analise. Então, crio aqui a minha árvore de decisão. E aí, coloco aqui cada um dos itens e eu falo pra ele depois fazer uma comparação cruzada. Uma comparação e avaliação cruzada. Ver o que tem ali em comum em relação a cada um desses itens.

**[09:26]** escolher a melhor opção, ou seja, ele vai pegar as três opções, vai ver o meu contexto, vai analisar e no final ele vai chegar a uma conclusão, eu executo aqui e aí ele vai começar aqui a processar, já está gerando aqui o meu output, você vê que o output ele vai ser maior, porque cara, eu estou gerando aqui uma reflexão muito maior, o tempo aqui de resposta também foi maior, o tempo para ele me responder, E aqui, é claro, o input também foi maior, mas você vai ver que a informação vai ser muito mais rica. Olha lá, eu tenho aqui, deixa eu ver, beleza, aqui ó, etapa 1, exploração das estratégias possíveis, implementação técnica, e aí ele fala aqui sobre a parte técnica do BlueGreen, os benefícios, o risco, como é que eu faço o rollback, o impacto no time de DevOps e o impacto nos usuários. Depois ele pega a opção aqui do Kenner e vai criando toda a minha cadeia aqui de reflexão e de pensamento. Então você vê que é uma análise mais rica. Ele faz a comparação cruzada, criando aqui os elementos em comum, certo?

**[10:38]** E aí depois ele vai me dar a melhor opção. A melhor opção aqui é o Blue-Green Deployment. E ele justifica isso para mim. Então, se você está num processo de decisão, isso aqui vai te ajudar. Mas aí o importante é, ele vai te ajudar. Você precisa entender esses conceitos, o que é um Blue-Green, o que é um Canary. o que é um rolling update, você precisa conhecer isso no Kubernetes, precisa conhecer de Argo CD, precisa conhecer aqui cada uma dessas ferramentas para você não só enriquecer aqui o prompt, porque eu coloquei aqui um prompt bem mais simples, se você colocar mais insumos aqui, a resposta vai ser muito melhor, mas também analisar se isso aqui faz sentido. E aí, putz, não, é verdade, às vezes nem vai fazer uma análise que você nem pensou, e aí você vai olhar aqui, putz, é verdade, faz sentido utilizar aqui o Blue Green Deployment. Então, cara, você vai não concordar, você pode colocar aqui, olha, não concordo por conta desses fatores aqui e aí você vai aprimorando aqui a sua decisão. Então você percebe que o Tree of Thoughts tem aqui muito mais possibilidades em relação a múltiplas opções. Quando eu tenho trabalho com múltiplas opções de análise, mas ao mesmo tempo ele consome mais tokens.

**[11:55]** Vamos ver aqui um outro cenário. Apaguei aqui. E aí eu vou colocar aqui um outro cenário. Vamos lá, deixa eu pegar aqui. Eu tenho aqui, por exemplo, um contexto de um tech lead de uma empresa de logística migrando num sistema RP crítico, utilizando Spring Boot, PostgreSQL, com mil usuários simultâneos, de um ambiente on-premise para AWS em seis meses. Aí eu falo aqui sobre as restrições, falo aqui a minha equipe, quanto que eu tenho aqui de equipe, o meu budget e tudo mais. Boto aqui os desafios e o objetivo. Escolher entre Amazon ECS ou o EKS. E aí eu vou colocar aqui, utilizando o Chain of Thoughts.

**[12:43]** de novo e aí vai criar pra mim esse raciocínio sequencial me dando informações mas de uma forma linear muito mais simples pensando em uma única estratégia ou trabalhando com múltiplas estratégias de uma forma mais pobre em relação à análise. E aí ele vai me dando aqui as informações. Então aqui ó, perfil da equipe, lacuna de conhecimento, ele vai me falando aqui ó, a quantidade de tokens, o input, o output e o tempo de resposta, o risco do cronograma em cada um deles. Você vê que as informações são muito menores aqui, os insumos são muito Riscos, ele vai fazendo aqui a comparação de uma forma linear. Ele vai aqui fazendo de forma sequencial. E aí ele dá aqui como resposta o excesso. Ele me ajuda no processo de decisão, só que com pouco insumo, com pouco raciocínio. Agora, eu vou pegar aqui o Tree of Thoughts. E aí, o Tree of Thoughts, ele tem aqui essa etapa aqui inicial também.

**[13:49]** Só que eu já falo aqui para ele fazer a análise separadamente, análise individual de cada opção, ou seja, ele vai criar aqui os meus ramos e depois ele vai avaliar cada um deles aqui de forma sistêmica, criando aqui a minha sequência depois que eu crio a árvore de raciocínio. Vai fazer aqui uma análise comparativa dos ritmos e vai me dar a análise final. Vou executar. De novo, ele vai levar mais tempo aqui, o processo demora muito mais, porque ele vai raciocinar muito mais, e aí aqui ó, levou 11.646 milissegundos, e você vê que o output foi bem maior, claro que o input vai ser maior também.

**[14:34]** E aí ele vai falar aqui ó, contexto resumido, análise individual, e aí mostra aqui ó, opção 1, USS. Você vê que cara, os dados aqui que ele vai me fornecer, a análise é muito mais profunda, é muito mais detalhada. Aqui ó, ele fala sobre o Vendor Lock-in, ele fala aqui depois pro EKS, a parte de Vendor Lock-in, ele não tem, ou melhor, ele tem menos E aí ele me dá aqui o resumo dos critérios que ele utilizou de avaliação. Ele faz a análise comparativa, que é a outra sequência de análise que eu coloquei, e a recomendação optar pelo Amazon ECS. Ah, Fabrício, mas a gente chegou na mesma resposta. Não é só o resultado final, não é só a resposta. É a forma que foi feita a análise. Para você criar um documento depois para justificar essa resposta, ou até para você entender melhor o contexto, entender melhor o motivo dessa resposta, isso aqui vai ajudar muito mais. Então, para casos em que você tem essas múltiplas opções, o Tree of Thoughts, ele entra justamente para te ajudar nesse sentido, para ajudar você a ter muito mais insumos, para você entender muito melhor os critérios de avaliação. Então, de novo, quais são os casos que você vai utilizar aqui o Tree of Thoughts? Quando você vai trabalhar com definições de arquitetura de software, que vai te ajudar a avaliar diferentes padrões e tecnologias, troubleshoots complexos, cara, você tem um problema.

**[16:09]** Você está resolvendo um problema. Você precisa investigar a causa raiz e resolver esse problema. Trabalhar com Tree of Thoughts vai te ajudar a encontrar a causa raiz e resolver o problema. Por quê? Porque quando a gente está trabalhando na causa raiz de algo, um problema de código, de infraestrutura, enfim, Eu tenho várias causas possíveis. Você pode definir ali o que você acha, quais são as suas suposições, ou você pode colocar ele para avaliar a suposição ali e fazer uma análise de cada suposição e chegar num... Denominador comum. Você vai ter essas múltiplas análises de causa raiz. Planejamento de migração. Comparar aqui as estratégias de migração. Está indo do on-premise para AWS, por exemplo, como a gente viu aqui. Pô, eu quero comparar aqui os serviços. SAS e EKS. Cara, uma excelente estratégia você utilizar o Tree of Thoughts. Para Code Review, também vai te ajudar, porque você consegue visualizar ali diferentes cenários de implementação também para você fazer uma análise de capacidade, você comparar, por exemplo, as estratégias que você pode fazer para a escalabilidade de uma solução. Agora, um ponto muito importante, não é simplesmente pegar aqui o prompt, copiar e colar. Você tem que pensar nas boas práticas de construção. Primeira coisa, A gente já falou isso no Chain of Thoughts. Você precisa ter os critérios de avaliação muito claros. Você tem que definir as métricas que você vai utilizar, os objetivos que você quer como retorno, você precisa ter isso muito claro, senão é fácil ir a se perder e gerar tokens gigantes, consumir tokens de uma forma descontrolada, porque você já viu que ele vai ter um consumo maior de tokens.

**[18:02]** Você precisa ter também um limite de ramos, um limite do que você quer quebrar. Bota ali três, máximo cinco opções para você ter uma eficiência melhor no retorno e no processamento que o modelo vai fazer. Você pode colocar também para cada análise, para cada classificação que você vai definir, pontos. Você pode botar pesos ali. Por exemplo, blocking, Putz, não é tão importante, você pode botar um peso 1. Agora, facilidade de gestão, facilidade de operação, você pode botar um peso 2. E aí, baseado nesses critérios que você colocou e o peso de cada um, ele vai ter maior assertividade. Então, sempre que você definir um tópico ou um critério, coloca um peso nele, porque vai ajudar no processo de decisão.

**[18:54]** Certo? Documenta esse raciocínio. É importante também você, junto com o prompt, você colocar uma documentação, um readme ou algo assim. Como você chegou nesse critério? Como você chegou nessa avaliação? E é claro, vai sempre validando, vai sempre aprimorando o seu prompt para você analisar o resultado. Porque o Tree of Thoughts é extremamente rico mas você pode acabar tendo um descontrole por conta dessa extrema flexibilidade que ele tem. E você tem que sempre pensar também nas limitações. Ele vai ter um alto consumo de token, ele é complexo, você montar esse prompt é complexo, tem a complexidade de análise também, então vai gerar um alto processamento do modelo, vai ter uma demora maior, você não vai ter um tempo de processamento curto, porque ele requer esse tempo, Você pode ter ali também uma paralisia da análise e pode travar a análise e não tomar a decisão correta ou a decisão esperada que você quer por conta da falta de insumo e dos critérios. Então você precisa tomar cuidado com isso e ele requer muito contexto. Aqui eu coloquei, deixa eu botar aqui.

**[20:10]** Aqui eu coloquei muito pouco contexto. Eu coloquei aqui só esses itens de restrição. Seria legal você quebrar aqui cada um deles. Equipe de DevOps com experiência em Docker básica e pouco Kubernetes. De repente colocar aqui a experiência deles em AWS e também em outras tecnologias. O Tree of Thoughts e o Chain of Thoughts são estratégias de prompt, técnicas de prompt que exigem muito contexto. Então, coloque aqui bastante contexto no seu prompt. Vai ter um consumo maior de input, mas você vai ter uma assertividade muito melhor. Certo? Então agora, vamos para a próxima técnica.

---

← [Chain-of-Thought Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a04-chain-of-thought-prompting.md) · [Self-Consistency](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a06-self-consistency.md) →
