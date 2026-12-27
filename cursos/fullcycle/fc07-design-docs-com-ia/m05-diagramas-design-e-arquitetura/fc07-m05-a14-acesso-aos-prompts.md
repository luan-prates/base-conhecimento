---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Diagramas - Design e Arquitetura"
aula: 14
titulo: "Acesso aos prompts"
duracao: "03:52"
status: transcrita
conteudo_id: 17083
video_id: "03e6efac-12b0-4010-b99a-30e792c5f873"
temas: []
---

# Acesso aos prompts

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Diagramas - Design e Arquitetura](fc07-m05-diagramas-design-e-arquitetura.md)

← [Gerando diagramas Mermaid com IA](../m05-diagramas-design-e-arquitetura/fc07-m05-a13-gerando-diagramas-mermaid-com-ia.md) · [Introdução a ADRs](../m06-architecture-decision-record/fc07-m06-a01-introducao-a-adrs.md) →

## Resumo da plataforma

### Disponibilização dos artefatos no Notion
Centralizar os artefatos em um workspace como o Notion reduz o custo de acesso e reuso do processo de documentação. A organização útil não reúne apenas os diagramas finais, mas também os documentos-fonte e os prompts que levaram até eles, como High-Level Document, Feature Design Doc, research e instruções de geração. Isso transforma o exemplo do Rate Limiter em um pacote reaproveitável, no qual o time consegue inspecionar tanto o resultado quanto o processo. Quando os insumos e os prompts ficam lado a lado, adaptar o fluxo para outro projeto se torna muito mais rápido.

### Organização dos artefatos do Rate Limiter
No Rate Limiter, os artefatos foram organizados por tipo de documento e por finalidade de geração. Há os documentos de definição, como HLD e FDD, os artefatos de apoio, como research, e os outputs de diagramas, como C4 e Mermaid, cada um acompanhado de seus respectivos prompts. Essa estrutura importa porque o diagrama não nasce isolado: ele depende de uma cadeia documental anterior. Reusar apenas o prompt final, sem considerar os documentos que o alimentam, tende a produzir saídas fracas ou desalinhadas.

### Acesso aos prompts de C4 e Mermaid
Os prompts de C4 e Mermaid devem ser tratados como artefatos operacionais do processo, não como detalhes descartáveis. No caso do C4, o prompt acompanha o diagrama gerado e pode estar associado a um subagente e a um comando base; no caso do Mermaid, o pacote inclui tanto o subagente quanto o comando de execução. Isso permite copiar, colar e adaptar rapidamente o fluxo em Markdown, preservando o formato textual que já vinha sendo usado. O valor prático está em reduzir o trabalho de começar do zero sem prender o processo a um único modelo ou fornecedor.

### Prompts em Markdown como ponto de partida reutilizável
Manter prompts em Markdown facilita versionamento, edição e reaproveitamento em diferentes ambientes. Como o conteúdo fica em texto puro, o desenvolvedor consegue ajustar instruções, trocar contexto e registrar variações por projeto com o mesmo cuidado aplicado a código e documentação. Retomando o uso de Mermaid já estabelecido, esse formato combina bem com fluxos em que o diagrama também é textual. O resultado é um processo mais portátil, auditável e simples de iterar.

### Prompts não são bala de prata
Um prompt bem testado acelera a geração, mas não substitui definição de produto nem elimina ambiguidades do problema. Isso fica ainda mais evidente em documentos como HLD e FDD, porque eles dependem de decisões reais sobre escopo, comportamento e restrições do sistema. Se o projeto ainda não está definido, a IA não tem como inventar uma definição confiável apenas porque recebeu uma instrução sofisticada. O prompt ajuda a estruturar e acelerar, mas não resolve ausência de clareza.

### Ajustes por projeto
Prompts reutilizáveis funcionam melhor como baseline do que como receita fixa. Mesmo quando foram testados em vários cenários e produzem bons resultados de forma geral, projetos diferentes exigem ajustes de contexto, nomenclatura, restrições e nível de detalhe. Esses refinamentos podem inclusive ser feitos com apoio da própria IA, mas continuam sendo refinamentos guiados por julgamento técnico. Reuso eficiente não significa copiar sem pensar; significa partir de uma base madura e adaptá-la ao domínio atual.

### Responsabilidade humana sobre a saída da IA
A revisão e validação continuam obrigatórias: a IA pode errar mesmo quando o resultado parece convincente e bem formatado. Essa responsabilidade cobre documentação, código, diagramas e qualquer outro artefato produzido com assistência automatizada. Em termos práticos, o profissional precisa conferir se a saída representa corretamente o sistema, se não omite restrições importantes e se não introduz suposições indevidas. A utilidade da IA aumenta a produtividade, mas não transfere a responsabilidade final de decisão e aprovação.

### Aplicação prática de reuso
O fluxo prático é simples: acessar o workspace, localizar os artefatos do Rate Limiter, copiar o prompt de C4 ou Mermaid em Markdown, executar com o documento-fonte equivalente e então revisar o resultado gerado. Se o projeto tiver diferenças relevantes, o ajuste deve acontecer antes e depois da geração: antes, refinando o prompt e o contexto; depois, validando fidelidade técnica e clareza do diagrama. Esse processo conecta a teoria ao uso real dos artefatos, porque mostra que o ganho está no reaproveitamento estruturado, não na automação cega. O pacote pronto acelera a execução, mas a qualidade continua dependendo da adaptação e da revisão humana.

## Transcrição

**[00:01]** Bom, pessoal, somente para que você possa ver e olhar aqui, eu estou deixando disponível aqui o link do Notion para vocês. E aqui, de forma geral, está a organização de High-Level Document aqui do nosso... a Rate Limiter, o Prompt que eu utilizei, o Feature Design Doc, o Prompt também para gerar o FDD. Lembrando que esses dois caras aqui, eles são muito mais complexos para a gente gerar, porque ele fala do produto, é definição de produto. Então os Prompts, eles vão te ajudar a facilitar essa geração. mas lembrando sempre que não existe mágica quando você está criando um produto que não tem definição, você precisa definir e esses caras não tem muito para onde fugir. Aqui também tem o documento de research, o prompt que a gente fez para documento de research, mas referente ao que a gente está falando hoje nesse capítulo são os diagramas C4, certo? Então tem o diagrama C4 do Rate Limiter, onde eu coloquei as imagens dele somente para você ter uma visão melhor, e também o prompt para a geração desse diagrama C4, que eu coloquei do cloud sub-agent base comando, mas, como eu disse para vocês, eu não quero enviesar ninguém a utilizar o cloud, tanto que eu gerei esses diagramas hoje aqui com você, utilizando um outro modelo, beleza? E aqui eu tenho os diagramas mermaid, que eu mostro como é que ficaram os do rate limiter, e também o prompt, tanto o sub-agente quanto o comando aqui para vocês. Então, se vocês entrarem, Está prontinho aqui para você copiar e colar em Markdown. Aqui está o agente. É grande, né, galera? E aqui está o comando que você pode utilizar para trabalhar.

**[01:50]** Maravilha? Então, galera, espero que vocês tenham curtido esse capítulo para diagramas. Diagramas são muito importantes, principalmente quando a gente está arquitetando qualquer coisa, e sempre dão muito trabalho, e cada vez mais as pessoas pararam de utilizar. Agora, com o IA, eu acredito que você e muitas outras pessoas vão começar a reconsiderar em utilizar, ou se você já usava, você vai poder reconsiderar se não dá pra gente fazer isso usando com o IA. Legal? E um ponto que eu queria sempre deixar claro aí pra vocês, pessoal, é que esses prompts aqui, Estão baseados em experiências minhas, em projetos meus. Eu testei demais isso em diversos tipos de projetos e, de forma geral, eu tive diversos resultados legais. Em determinados projetos, eu tive que fazer alguns ajustes ou outros, usando o IA mesmo, mas eu tive que fazer ajustes. Por que eu estou dizendo isso? Porque esses prompts que você tem acesso, eles não são uma bala de prata.

**[03:00]** Mas, de forma geral, ele já é um baita começo pra você não começar do zero, né, e investir um super tempo pra conseguir fazer a geração desses diagramas, tá? Então, eu acho que eles já vão te ajudar bastante e, novamente, eu gostaria de ressaltar, seja responsável com qualquer coisa que a IA gera pra você. Inteligência artificial erra. você é a pessoa que tem responsabilidade em revisar tudo, desde a documentação, desde o seu código, desde os seus diagramas, desde tudo. Beleza? É por isso que você é contratado de forma geral, inclusive, principalmente daqui pra frente, com a entrada da inteligência artificial. Fechou? Um grande abraço pra vocês, espero que vocês tenham curtido esse capítulo e vamos pro próximo.

---

← [Gerando diagramas Mermaid com IA](../m05-diagramas-design-e-arquitetura/fc07-m05-a13-gerando-diagramas-mermaid-com-ia.md) · [Introdução a ADRs](../m06-architecture-decision-record/fc07-m06-a01-introducao-a-adrs.md) →
