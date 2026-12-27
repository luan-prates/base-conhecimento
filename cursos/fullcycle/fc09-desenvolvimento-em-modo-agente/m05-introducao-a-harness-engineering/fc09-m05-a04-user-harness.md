---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Introdução a Harness Engineering"
aula: 4
titulo: "User Harness"
duracao: "05:03"
status: transcrita
conteudo_id: 17880
video_id: "e3e1e21a-98fa-44b7-be8f-2eed2dd19360"
temas: []
---

# User Harness

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Introdução a Harness Engineering](fc09-m05-introducao-a-harness-engineering.md)

← [General-purpose harness](../m05-introducao-a-harness-engineering/fc09-m05-a03-general-purpose-harness.md) · [Harness vs Context vs Prompt Engineering](../m05-introducao-a-harness-engineering/fc09-m05-a05-harness-vs-context-vs-prompt-engineering.md) →

## Resumo da plataforma

### User Harness como camada criada pelo usuário
User harness é a camada de ambiente construída pelo usuário sobre as capacidades já expostas pelo coding agent e pelos harness de propósito geral. Essa camada inclui artefatos como `agents.md`, `cloud.md`, custom hooks, skills, linters e MCP servers, desde que estejam sendo usados para moldar o comportamento do agente no contexto real de desenvolvimento. A ideia central não é redefinir harness, já tratado antes, mas mostrar que parte relevante dele nasce da customização feita por quem usa o sistema. O valor dessa camada está em transformar capacidades genéricas em um ambiente operacional ajustado ao modo de trabalho do time ou do projeto.

### Harness genérico reutilizável
Nem todo user harness precisa nascer específico para um único repositório. É comum manter instruções recorrentes no `agents.md`, scripts reutilizáveis em uma linguagem específica e padrões internos da empresa que aparecem em vários projetos. Esse conjunto forma um harness genérico do usuário: não é o harness universal do agente, mas um kit pessoal ou organizacional de convenções reaproveitáveis. Ele acelera o setup inicial porque reduz a necessidade de reconstruir o ambiente do zero a cada novo contexto.

### Evolução do genérico para o específico
Com o avanço do projeto, o harness genérico tende a sofrer especializações locais. Retomando o uso de arquivos como `cloud.md`, uma regra ampla de estrutura de pastas pode deixar de servir quando um módulo exige organização ou comportamento diferente do restante do sistema. Nesse ponto, o harness sofre um fork conceitual: a base continua existindo, mas passa a receber instruções específicas para partes particulares do código. O resultado é um ambiente progressivamente mais aderente ao projeto real do que ao template inicial.

### Harness como estrutura mutável
Harness não deve ser tratado como configuração estática congelada no início do trabalho. Como ele contém e controla o ambiente em que o agente opera, qualquer mudança relevante no ambiente pode exigir ajuste correspondente no harness. Isso inclui mudanças na organização do código, nas restrições do projeto e nas formas desejadas de interação com o agente. Um harness útil acompanha a evolução do sistema em vez de tentar impor para sempre a mesma estrutura inicial.

### Troca de modelo exige revalidação do harness
Trocar o modelo sem revisar o harness não é necessariamente um erro, mas introduz risco operacional. Um modelo novo pode interpretar instruções de outra forma, respeitar menos certos limites ou agir com mais iniciativa do que o fluxo anterior tolerava. Como o comportamento do agente emerge da combinação entre modelo e harness, mudar o modelo altera o sistema efetivo, mesmo que os arquivos de configuração permaneçam iguais. Por isso, compatibilidade prática precisa ser validada, não presumida.

### Estratégia segura para adoção de novos modelos
Quando o projeto já está estável e há pressão de entrega, a troca imediata para um modelo novo tende a custar produtividade. A abordagem mais segura é manter o fluxo atual no caminho principal e executar testes em paralelo com o novo modelo, observando regressões, desvios de comportamento e mudanças de iniciativa indesejada. Esse cuidado é especialmente importante quando o agente começa a executar ações antes da confirmação esperada ou passa a responder de forma mais ousada. A decisão de migração deve ser guiada por estabilidade operacional, não apenas por novidade tecnológica.

## Transcrição

**[00:01]** Bom, pessoal, o seguinte, No vídeo anterior a gente falou sobre harness de propósito geral E agora a gente vai falar de outer harness ou user harness. O que isso significa? Basicamente, é o ambiente o qual o usuário constrói Em cima, utilizando as features que o coding agent expõe. Ou seja, quando a gente pega as ferramentas ou aqueles harness de propósito geral, A gente consegue... Criar coisas em cima dela. Ou seja, eu posso ter o meu agents.md, o meu cloud.md, Eu posso ter custom hooks, eu posso ter skills, Eu posso ter linters, MCP servers. Ou seja, Todo aquele aparato que a gente pode ter em cima na hora Que a gente está criando o nosso ambiente para a gente programar, Isso aí a gente pode considerar como um user harness.

**[00:55]** Ou seja, é algo que nós criamos. Agora, Um ponto importante que a gente tem que se ligar É que nós podemos sim ter harness genéricos criados por nós, Pelo usuário. Como assim? Olha, Existem algumas coisas que são padrão que eu acabo utilizando em todo o projeto. Sei lá, Algumas instruções do meu agents.md normalmente eu Utilizo para quase todo o projeto. Alguns scripts em determinada linguagem eu utilizo para tudo quanto é projeto. Ah, eu tenho... um padrão que normalmente a empresa utiliza, Então eu vou trabalhar isso nesses meus projetos. Ou seja, São coisas que vão me ajudar de forma mais geral, Tá? E acabam sendo ferramentas, scripts, muitas vezes MCP servers, Hooks, skills e etc, tá? Agora, Uma coisa que é importante é que você vai Perceber que, conforme o tempo vai passando, Você vai pegar esse seu harness, Vamos dizer assim, mais genérico, E esse harness vai começar aos poucos a Se tornar algo mais específico para o projeto.

**[02:04]** Vou dar um exemplo para você. Vamos imaginar que eu tenho um harness e, sei lá, No meu cloud.md eu coloco como eu quero uma Determinada estrutura de pastas e organização de arquivos. Mas eu começo a perceber que, durante aquele projeto, existe um módulo Que ele vai ter que trabalhar de uma forma um pouco diferente. Então, eu vou sair daquele ponto genérico e eu Vou começar a chegar naquele aspecto de aqui. Agora, Para esse pedaço do programa, Eu quero que você se comporte dessa forma. Ponto. A partir dali, A gente começa a ter um fork no nosso harness mais genérico, Como se fosse o nosso scaffolding, E a gente começa a avançar e, conforme o projeto vai passando, A gente vai mudando.

**[02:52]** E quando você vai comparar algo que você começou, Sei lá, de uma forma mais genérica, E você vai comparar ao longo do projeto, Você vai perceber que tudo isso vai se modificando, Tudo isso vai se adaptando. E quando você vai ver, você vai ter um harness específico para o projeto. Agora, novamente, eu coloquei ali um importante, Harness não é algo fixo. Ele é todo o ambiente que contém e controla o ambiente. Se o ambiente muda, o harness também pode mudar. Esse aí é o grande ponto. E o que eu percebo é que muita gente tem um projeto, está desenvolvendo, está funcionando super maneiro, de repente muda o modelo. E o cara continua trabalhando exatamente com a mesma estrutura. Está errado? Não.

**[03:43]** Mas você vai perceber algumas coisas. Quando você pode trocar o modelo, pode ser que as coisas não funcionem. Da mesma forma, às vezes pode funcionar até pior por conta de limitações ou coisas que você está fazendo. Então, uma dica que eu dou para você é, se você está trabalhando, precisa de produtividade, você tem que ter uma tarefa que você tem que entregar para amanhã, você tem uma feature, você tem sprints e etc. Lançou um modelo novo? Poxa, super bacana você testar. Mas, se você tem um projeto que já está estável... que já está funcionando decentemente, o que eu super recomendo? Continue com o modelo da forma como você está trabalhando, faça os seus testes em paralelo, veja se não tem regressão, vê se o modelo não deixa de se comportar da forma como você estava querendo, para que isso não afete a sua produtividade e, principalmente, para que não gere um desvio muito grande ali no seu projeto, porque há uma grande chance de acontecer isso, já aconteceu isso comigo e eu acredito que muitas vezes quando troca o modelo você acha que aquele modelo ele fica mais ousado, ele sai fazendo coisa antes de você confirmar, e todos esses tipos de coisa podem mudar completamente a forma de programar. Então, você vai ter que fazer testes sempre em paralelo no meio dessas coisas, beleza? Então, vamos nessa.

---

← [General-purpose harness](../m05-introducao-a-harness-engineering/fc09-m05-a03-general-purpose-harness.md) · [Harness vs Context vs Prompt Engineering](../m05-introducao-a-harness-engineering/fc09-m05-a05-harness-vs-context-vs-prompt-engineering.md) →
