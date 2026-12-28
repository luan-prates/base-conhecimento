---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Architecture Decision Record"
aula: 2
titulo: "Estrutura clássica"
duracao: "07:43"
status: transcrita
conteudo_id: 17119
video_id: "47c327b6-633f-4b62-ad46-49f355aac4b8"
temas: []
---

# Estrutura clássica

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Architecture Decision Record](fc07-m06-architecture-decision-record.md)

← [Introdução a ADRs](../m06-architecture-decision-record/fc07-m06-a01-introducao-a-adrs.md) · [MADRs](../m06-architecture-decision-record/fc07-m06-a03-madrs.md) →

## Resumo da plataforma

### ADR no ecossistema documental
Architecture Decision Record é o documento que registra por que uma decisão técnica relevante foi tomada. Ele não substitui PRD, HLD ou low-level design; cada um responde a uma pergunta diferente. PRD e HLD descrevem o que a solução é e como será estruturada em nível mais amplo, enquanto o ADR preserva a justificativa da escolha arquitetural. O low-level design, por sua vez, detalha como a decisão será implementada no código.

### Quando criar um ADR
Um ADR se justifica quando a decisão foi debatida, envolveu trade-offs e afeta o design ou a arquitetura do sistema. Esse critério evita registrar escolhas triviais e concentra o esforço nas decisões cujo motivo tende a se perder com o tempo. Como o formato é curto e simples, o custo de manutenção costuma ser baixo em comparação com o valor histórico gerado. Retomando a ideia de timeline arquitetural já vista, cada ADR adiciona um ponto explícito nessa evolução.

### Template clássico de Michael Nygard
O template clássico associado a Michael Nygard organiza o ADR em campos simples e suficientes para preservar o raciocínio arquitetural. A estrutura começa com um identificador numérico e um título descritivo, como “ADR-001 — Usar Redis como cache distribuído”. Esse padrão facilita referência cruzada, ordenação histórica e leitura rápida em repositórios com muitos registros. Ele funciona como baseline conceitual para entender templates posteriores mais elaborados.

### Identificador numérico e título
O número do ADR cria uma identidade estável para o documento, independentemente de mudanças futuras no texto. O título precisa nomear a decisão de forma específica, porque ele será usado como ponto de entrada para buscas, links e discussões. “Usar Redis como cache distribuído” é melhor do que títulos vagos como “Decisão de cache”, pois já informa o objeto da escolha. Essa combinação de número e título transforma o ADR em uma unidade documental fácil de citar e relacionar.

### Contexto
O contexto descreve o problema, a motivação, as restrições e as forças em jogo no momento da decisão. Aqui entram limitações técnicas, conhecimento do time, custos, infraestrutura e condições do negócio que pressionam a escolha arquitetural. O objetivo não é defender uma tecnologia abstratamente, mas mostrar em que cenário concreto aquela decisão fazia sentido. Sem esse campo, a decisão vira apenas uma conclusão solta, sem as condições que a justificaram.

### Decisão
A seção de decisão registra qual caminho foi adotado a partir do contexto apresentado. Ela deve ser direta, porque o valor explicativo do ADR não está em esconder a escolha, mas em conectá-la às condições que a tornaram aceitável. Uma boa formulação evita ambiguidade e deixa claro o compromisso técnico assumido pelo time. Esse campo é o núcleo do documento, mas só faz sentido completo quando lido junto com contexto, alternativas e consequências.

### Alternativas e trade-offs
Alternativas registram quais opções foram consideradas e por que não foram escolhidas. Esse campo é essencial porque arquitetura quase nunca envolve solução perfeita; envolve troca entre benefícios, custos, risco, prazo e capacidade operacional. Retomando o cenário comparativo entre RabbitMQ e Kafka, a escolha por RabbitMQ pode ser inferior em algum aspecto técnico isolado, mas ainda ser a melhor decisão sob restrições reais de custo, infraestrutura e conhecimento interno. O ADR torna esses trade-offs explícitos para que o futuro do sistema seja interpretado com justiça técnica.

### Consequências
Consequências documentam os efeitos e implicações da decisão adotada. Elas incluem ganhos esperados, limitações aceitas, impactos operacionais e possíveis custos futuros decorrentes da escolha. Esse campo impede que a decisão pareça gratuita, porque mostra o que o time aceitou em troca do benefício principal. Também ajuda revisões futuras, já que mudanças arquiteturais costumam surgir justamente quando essas consequências deixam de ser aceitáveis.

### Referências entre documentos
Referências conectam o ADR a outros artefatos, como outras ADRs, documentos de produto, HLDs e RFCs. Essa linkagem transforma documentos isolados em uma rede navegável de raciocínio técnico e histórico. Quando uma decisão depende de outra ou altera uma escolha anterior, o vínculo explícito reduz ambiguidade e acelera investigação. Em sistemas que evoluem por anos, essas conexões são tão importantes quanto o texto do ADR em si.

### Exemplo aplicado da estrutura
Retomando o cenário de escolha entre RabbitMQ e Kafka, o template clássico organiza a decisão em camadas claras. No contexto, entram restrições de custo, infraestrutura disponível e conhecimento do time; na decisão, registra-se a adoção de RabbitMQ; nas alternativas, Kafka aparece como opção considerada e descartada; nas consequências, ficam explícitos os benefícios operacionais e as limitações aceitas. O resultado é um documento curto, mas suficiente para explicar por que a arquitetura seguiu esse caminho e como essa escolha se conecta à evolução do sistema.

## Transcrição

**[00:00]** Bom, pessoal, como eu falei no vídeo anterior, Architecture Decision Record é um documento extremamente relevante. Ele começou a surgir não faz muito tempo, de forma geral, se a gente comparar com outros tipos de documento que a gente acabou falando por aqui, tá? Mas vamos lá, vamos a algumas definições e alguns pontos para ficar um pouco mais fácil de você entender, tá? Então vamos lá, um Architecture Decision Record é um documento curto e objetivo que registra uma decisão arquitetural significativa tomada em um projeto. Ele normalmente possui a seguinte estrutura. Normalmente ele vai trazer aqui para a gente o contexto, que é o problema, a motivação e as restrições pela qual aquela decisão arquitetural está sendo realizada. Qual foi a decisão adotada, baseada nesse contexto?

**[00:50]** Quais eram as alternativas que a gente poderia ter naquele momento e o porquê essas alternativas foram descartadas e uma determinada foi acatada. E, obviamente, os efeitos e implicações dessa decisão. A gente sabe, no mundo da tecnologia, que tudo tem o seu pró e contra. A gente sempre tem que lidar com os trade-offs e a parte de ADR a gente acaba Nossa, mas por que você não usou isso? Opa, tá ali as alternativas e tal, porque eu acabei indo por esse caminho, tá? Mesmo que eventualmente você não concorde com o caminho que o desenvolvedor, o arquiteto, naquele momento acabou tomando, pelo menos você entendeu a linha de raciocínio e sabe que aquilo não surgiu absolutamente ali do nada, tá?

**[01:44]** Agora, qual é a função da ADR no meio de toda essa história? Porque a ADR é apenas um documento, um tipo de documento, dentro de um ecossistema gigante de documentos que a gente pode ter num projeto. Agora, o ponto interessante aqui da ADR é que ele é um complemento vivo, entre aspas, de documentos como um PRD, um HLD, um FDD, etc. Por quê? Porque um Product Requirement Document, um High-Level Document, eles dizem pra gente o que é e como a solução vai ser estruturada. Um ADR vai explicar o porquê uma decisão técnica foi tomada. Um low-level design mostra como ela será materializada no código. Então, a ADR, no final das contas, ela explica, deixa eu colocar aqui, explica o porquê uma decisão técnica foi tomada. Independente se você gostou da decisão ou não, pelo menos essa decisão vai estar muito clara ali na ADR.

**[02:51]** Então, de forma geral, tá, galera? E eu vou tentar simplificar, e ao longo aqui desse nosso bate-papo, você vai perceber que eu vou trazer, entre aspas, regrinhas, e quando eu digo regrinhas, não é algo que tá escrito em pedra, mas pelo menos que você tenha... um baseline, um guideline para não partir do zero, basicamente é isso. Então, de regra geral, se algo foi debatido, teve trade-offs na hora da execução e teve impacto no design do sistema, na arquitetura do sistema, normalmente a gente vai... precisar gerar uma Architecture Decision Record. Agora, uma coisa que é interessante em relação a isso é que, diferente de muitos documentos, inclusive do que os documentos que eu acabei mostrando para vocês durante todo esse processo, o desenvolvimento e o documento de uma ADR acaba sendo extremamente simples. E é por isso que é algo que vale a pena a gente investir de forma geral.

**[03:57]** Uma coisa também que é interessante é que a DR vai acompanhar o projeto ao longo dos anos. Porque se cada momento você tomou uma decisão e essas decisões foram substituindo decisões que aconteceram antes, você consegue ver uma timeline das decisões do seu projeto. E isso realmente vale ouro. Agora, o lance é o seguinte. tem um cara que ele se chama Michael Nygaard, tá? Esse cara é um cara extremamente inteligente, vale a pena você acessar o blog dele, apesar de faz um tempinho que ele não tinha postado, mas ele também é muito também do mundo da Microsoft, mas de forma geral, ele, em 2011, ele veio, né? Eu não sei nem dizer necessariamente se ele é o criador do conceito da DR, Mas ele é muito famoso principalmente porque o template clássico de como que você trabalha com a Architecture Decision Record tem um padrão dele ali, tá? Então, galera, aqui tem uma estrutura bem clássica de uma ADR. Então, basicamente, a ADR tem um número, certo? E ali ela tem o título dela, que é Usar Reds como Cache Distribuído, por exemplo.

**[05:11]** E aí, tem o contexto. Ele vai descrever o problema, as restrições que estavam acontecendo e as forças em jogo. O que isso significa? O que é aquilo que eu estava querendo? Por que aquilo estava brigando? Essas restrições que estão acontecendo aqui comigo, o negócio de como as coisas acontecem. Porque, lembre-se pessoal, quando a gente está falando em desenvolvimento de software, a gente está falando em restrições. a gente está falando de tecnologias, a gente está falando de entendimento do time, que a gente está no momento da empresa, tá? Então, nesse momento, a gente é apertado de todos os lados, e nem sempre a decisão técnica maravilhosa vai ser tomada, mas ela vai ser tomada... Alguma decisão vai ser tomada baseada naquele contexto, tá? Então, ADR, apesar de ele ser um documento técnico também, ele vai explicar, e muitas vezes em...

**[06:10]** em relação ao negócio, o porquê que essa decisão foi tomada. Porquê que eu resolvi utilizar o RabbitMQ em relação a Kafka, já que o Kafka me atenderia um pouco melhor que o RabbitMQ? E ali pode estar escrito, por conta de custos, infraestrutura e mão de obra que a gente tinha na empresa, que não conheciam Kafka. Então, deu pra entender o porquê dessa decisão, entendeu? Alternativas, a que ele traz, as consequências de a gente colocar isso e também referências, ou seja, são outros links para outras ADRs ou para outros documentos de produto, high-level designs, RFCs, ou seja, tudo que tiver a ver com aquele assunto, eu posso fazer uma linkagem aqui. Beleza? Então, essa, vamos dizer assim, é o clássico do mundo da ADR.

**[07:04]** Essas coisas foram evoluindo ao longo do tempo, hoje a gente tem diversos templates e modelos de ADR, eu vou mostrar e a gente vai trabalhar em cima de um deles, de forma geral, mas entenda que a ideia da ADR é registrar mudanças ao longo dos anos, e você consegue ter uma timeline bem clara em relação aí, tá? Então, galera, vamos nessa, vamos seguir pra que a gente comece a andar a entender e depois eu vou mostrar bem na prática algumas coisas que eu trabalhei bastante nesses últimos tempos e eu acredito que você vai gostar bastante, tá? Vamos nessa!

---

← [Introdução a ADRs](../m06-architecture-decision-record/fc07-m06-a01-introducao-a-adrs.md) · [MADRs](../m06-architecture-decision-record/fc07-m06-a03-madrs.md) →
