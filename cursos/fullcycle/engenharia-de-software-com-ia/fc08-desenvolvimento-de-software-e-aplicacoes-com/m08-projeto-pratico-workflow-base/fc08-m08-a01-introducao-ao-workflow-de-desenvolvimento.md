---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 1
titulo: "Introdução ao workflow de desenvolvimento"
duracao: "08:26"
status: transcrita
conteudo_id: 17697
video_id: "fbb629f5-f2ca-4ccf-bba5-74d33e390220"
temas: []
---

# Introdução ao workflow de desenvolvimento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Configurando MCP do PostgreSQL](../m07-projeto-pratico-workflow-base/fc08-m07-a20-configurando-mcp-do-postgresql.md) · [Introdução ao RPI (Research, Plan e Implement)](../m08-projeto-pratico-workflow-base/fc08-m08-a02-introducao-ao-rpi-research-plan-e-implement.md) →

## Resumo da plataforma

### Limitação do uso direto do modo plan
Usar apenas o modo `plan` da ferramenta não é suficiente para fases mais complexas de um projeto. Esse uso básico até pode funcionar em tarefas simples, mas não garante que a IA capture nuances do domínio, trade-offs técnicos e decisões relevantes para o contexto atual. O problema não é a ferramenta em si, e sim tratar o planejamento como uma etapa genérica e não como um artefato adaptado ao projeto. Quando isso acontece, a velocidade da IA pode mascarar um processo fraco e induzir a sensação de que o resultado está bom só porque foi produzido rapidamente.

### Escala de tempo e percepção de qualidade
A comparação entre dias de implementação manual e minutos de execução com IA muda a percepção do desenvolvedor sobre produtividade. Mesmo quando a IA entrega algo em 25 minutos, a espera pode parecer longa porque o processo fica visível em tempo real e gera ansiedade. Essa sensação não deve ser usada como critério de qualidade, porque a referência correta é a escala anterior sem automação. O ganho de tempo é real, mas ele só se converte em ganho de engenharia quando o processo também melhora.

### Workflow RPI
O workflow proposto se apoia em três pilares: `research`, planejamento e `implement`. A etapa de busca existe para levantar informações e apoiar tomadas de decisão antes de pedir código, reduzindo improviso e respostas superficiais. Em seguida, o planejamento organiza essas decisões em uma estrutura que a IA consiga executar com mais fidelidade. Só depois disso a implementação entra em cena, já orientada por um plano mais consistente.

### Research e tomada de decisão técnica
A pesquisa não é obrigatória em todos os casos, mas se torna valiosa quando a fase a ser implementada envolve escolhas técnicas relevantes. Ela serve para levantar contexto, comparar alternativas e explicitar critérios que normalmente ficariam implícitos em um prompt curto. Isso evita delegar à IA decisões importantes sem enquadramento suficiente. Em projetos reais, essa etapa melhora a aderência da solução ao cenário específico da aplicação.

### Planejamento estruturado para a IA
Planejar a implementação significa transformar intenções vagas em um plano com estrutura, etapas e questões cruciais já definidas. Sem isso, cada execução do modo `plan` tende a gerar um formato diferente, o que dificulta padronização e reaproveitamento dentro do projeto. Um plano estruturado incorpora nuances do sistema e funciona como um esqueleto estável para orientar a geração. Essa padronização é um mecanismo de controle, não apenas de organização.

### Uso de skills no workflow
Duas skills entram como suporte direto ao processo: uma para pesquisa e tomada de decisões, outra para o planejamento da implementação. Elas encapsulam comportamentos recorrentes e ajudam a manter consistência entre execuções. Em vez de depender de instruções improvisadas a cada fase, o workflow passa a operar com componentes especializados. Isso reduz variação desnecessária e aumenta previsibilidade.

### Implementação e primeira versão do código
Retomando a fase planejada, o Cloud Code recebe um insumo mais maduro e produz a primeira versão do que foi implementado. Essa primeira entrega não deve ser tratada como resultado final, mas como uma base inicial gerada a partir de um contexto melhor preparado. A qualidade dessa saída depende diretamente da qualidade das etapas anteriores. Quanto mais explícitas forem as decisões e a estrutura do plano, maior tende a ser a fidelidade da implementação.

### Simplificação pós-implementação
Depois da geração inicial, o agente de codificação pode ser usado para simplificar o código produzido. Essa etapa busca deixar a solução mais direta, prática e limpa, além de identificar problemas que surgiram durante a implementação. O objetivo não é reimplementar tudo, mas refinar o que já existe. Esse passo é importante porque a primeira versão gerada por IA frequentemente funciona melhor como rascunho técnico do que como código pronto para integração.

### Revisão humana antes do commit
Mesmo com pesquisa, planejamento e simplificação, o código não chega automaticamente a 100% de qualidade. A revisão do desenvolvedor continua necessária para validar decisões, conferir aderência ao contexto e detectar problemas que a automação não capturou. Uma skill ou agente adicional de revisão pode complementar esse processo, mas não substitui o julgamento técnico humano. O commit só deve acontecer depois dessa validação.

### Limite do escopo e comparação com IA crua
Após o commit, o fluxo natural pode seguir para PR, `code review`, revisão assistida por IA e `merge`, mas esse trecho já entra em integração contínua e DevOps. O foco aqui termina no commit porque o ganho principal já aparece antes: a mudança na forma de produzir software com IA. Retomando o cenário da autenticação, a comparação entre esse workflow controlado e a implementação feita com IA crua evidencia a discrepância de granularidade e fidelidade. A ferramenta deixa de ser usada de forma passiva e passa a operar sob controle explícito do desenvolvedor.

## Transcrição

**[00:00]** Nesta aula, nós vamos dar o ponto de partida ao nosso workflow de desenvolvimento. Nós fizemos a fundação, e agora olhando para tudo isso aqui é bastante coisa, não é mesmo? Quantas coisas foram configuradas? Os arquivos das regras, as skills, e ainda vão ter duas skills, como eu já falei ali, de planejamento e de research. Tem a parte do MCP, e depois nós vamos configurar mais algumas coisas aqui. Tudo... para que nós possamos fazer a engenharia de contexto e mudar essa janela que está indo lá para a LLM. Então agora nós vamos entender qual vai ser a dinâmica para implementar cada fase que nós temos naquele planejamento do projeto.

**[00:47]** Aqui está o nosso workflow, essa aqui é uma visão de alto nível, nós estamos bem alto, mas eu vou passar cada ponto daqui para frente. Mas não vai ser simplesmente fazer um plan, implementar, fazer o commit e vai para a produção. Não é isso. É aqui que muitos desenvolvedores erram, que acabam caindo naquele cenário que você... Vamos imaginar que nessa fase de autenticação, se não tivesse IA, você gastaria sete dias. Vamos colocar, é um tempo totalmente aleatório. Mas agora com o IA, usando o IA, como a IA pode gastar alguns minutos fazendo essa implementação, então na hora de planejar você gasta 5 minutos, e quando vai fazer a implementação, gasta, vamos colocar 20, que a IA gasta um pouquinho mais, veja, a IA gastou 25 minutos.

**[01:58]** E talvez... por conta da ansiedade que a IA acaba gerando, a gente acha que isso aqui está ruim ainda. Porque você viu que ela ficou lá implementando, implementando, às vezes olhando para a tela, e a coisa não acabou rápido, pode gerar essa sensação. Mas compare essas escalas de tempo, 7 dias para 25 minutos, obviamente são números aleatórios. Mas o que eu quero demonstrar é que aqui está errado usar... o modo plane de qualquer ferramenta é importante, mas não significa que você tem que usar apenas a forma básica dele e que isso vá atender às necessidades do seu projeto.

**[02:46]** Será que fazer os pedidos apenas, mesmo que você tenha algumas documentações, é fazer com que a IA pegue todas as nuances e entenda os trade-offs? analise as decisões mais relevantes para o contexto do projeto atual, isso é óbvio que não. Esse planejamento comum, ele vai atender em algumas situações, você tem algo bem simples e aí você nem precisa fazer nada. Mas para desenvolver fases, funcionalidades, algo mais complexo para um projeto, é preciso metodologia. Então, tudo isso aqui... Está errado. Nós vamos trabalhar com esse fluxo.

**[03:37]** Ele é baseado no RPI ou RPI. Vão ser três pilares para o nosso workflow. O pilar de busca, de research, de planejamento e de implementação, implement. Então, nessa fase aqui de planejamento da IA, não é fazer apenas, coloco o modo plane e coloco para ele fazer a fase lá do nosso arquivo Markdown. Não. Isso aqui não é obrigatório, mas nós podemos fazer uma pesquisa e tomadas de decisões técnicas, dado o contexto do que vai ser implementado. E aí nós vamos ter o planejamento da implementação, mas um planejamento mais estruturado, colocando...

**[04:27]** Questões cruciais que nós queremos para gerar esse plano que aí sim vai para IA. Então aqui nós podemos colocar nuances do projeto, a estrutura desse plano. Pense que toda vez que você coloca o modo plane na IA, ela vai gerar com uma estrutura sempre diferente. Isso é muito ruim porque você não tem algo padronizado, voltado para o seu projeto. com as etapas ou o esqueleto que seja necessário. Então, aqui também vão ser as duas skills. Nós vamos ter uma skill para tomada de decisões e pesquisa e para fazer esse planejamento também. Aí sim, depois que isso estiver feito, nós vamos chegar para o Cloud Code e implementar isso aqui.

**[05:26]** Ok. Então, ele vai lá, vai fazer tudo o necessário. Então, nós vamos ter... a primeira versão do que é implementado. Depois nós vamos ter a etapa de simplificação do código, nós vamos passar o agente de codificação para que ele analise tudo o que foi implementado e simplifique, deixe mais prático, mais direto, veja erros que aconteceram. Não significa que com tudo isso nós vamos ter 100% do código feito. Nós vamos precisar ainda de revisão. Então, você como dev, você vai revisar. E aqui eu nem acrescentei uma etapa que pode ser acrescentada, você pode criar também uma skill de revisão, pode criar um agente, teria várias coisas para fazer aqui.

**[06:18]** Então, depois que você faz a implementação, simplifica e revisa, aí que você vai fazer o commit disso. Daí para frente depende do que você vai fazer no seu projeto, depende de como a sua empresa trabalha. Mas se você quer um processo minimamente básico e assertivo, você vai criar a sua PR e ainda vai fazer uma revisão, um code review. Nós temos ferramentas de IA muito boas, o próprio Cloud Code faz isso, o Copilot também. é integrado com GitHub e faz, e tem integração com várias outras ferramentas, mas você vai passar aquela revisão e depois fazer a sua revisão ainda para aí sim fazer o merge.

**[07:06]** Essas etapas não são o foco dessa disciplina, porque aqui já vai entrar questões de integração contínua e de DevOps. Então, nós vamos até aqui, até o commit. Mas só essa forma de trabalhar vocês já vão entender que muda... totalmente a forma de produzir o resultado. Nós já sabemos que a fundação de IA já vai produzir um resultado totalmente diferente, mas nós vamos ver um nível de granularidade, de fidelidade com o que foi pedido, principalmente porque nós vamos ter esse planejamento da implementação da fase, não usando somente o que está ali na ferramenta. Então, o nosso desafio é implementar tudo isso e nós vamos...

**[07:57]** usar aquela fase 1 que foi usada lá na IA crua para realizar toda a implementação de autenticação e aí nós vamos comparar um com o outro. Está óbvio, mas nós vamos ver a discrepância. É importante que você deixe isso bem claro na sua cabeça. Você não mais use a ferramenta apenas da forma que ela é, que você faça todo esse controle, que é o que nós estamos fazendo aqui.

---

← [Configurando MCP do PostgreSQL](../m07-projeto-pratico-workflow-base/fc08-m07-a20-configurando-mcp-do-postgresql.md) · [Introdução ao RPI (Research, Plan e Implement)](../m08-projeto-pratico-workflow-base/fc08-m08-a02-introducao-ao-rpi-research-plan-e-implement.md) →
