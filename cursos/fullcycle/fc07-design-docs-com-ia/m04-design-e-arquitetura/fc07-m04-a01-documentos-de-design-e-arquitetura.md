---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Design e Arquitetura"
aula: 1
titulo: "Documentos de Design e Arquitetura"
duracao: "02:44"
status: transcrita
conteudo_id: 17052
video_id: "a16db62b-3bb3-4ba8-a0e2-2d61d1d0c6d3"
temas: []
---

# Documentos de Design e Arquitetura

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Design e Arquitetura](fc07-m04-design-e-arquitetura.md)

← [Prompt para geração de PRD](../m03-documentacao-na-era-da-ia/fc07-m03-a10-prompt-para-geracao-de-prd.md) · [Documentos comuns](../m04-design-e-arquitetura/fc07-m04-a02-documentos-comuns.md) →

## Resumo da plataforma

### Design docs como orientação de implementação
Design docs são documentos usados para transformar uma necessidade ainda difusa em uma direção técnica compartilhada. Eles importam porque reduzem ambiguidade quando alguém precisa iniciar um projeto, implementar uma feature ou evoluir um produto já existente. Em vez de cada pessoa assumir um entendimento diferente do problema, o documento explicita o que deve ser feito e em qual nível de detalhe. Esse papel é especialmente relevante em arquitetura, onde decisões mal alinhadas geram retrabalho e inconsistência entre times.

### Quando documentar e quando evitar excesso
Documentação útil não significa documentar tudo o tempo todo. Em alguns contextos, poucos documentos já concentram as informações necessárias; em outros, criar artefatos demais só adiciona redundância e custo de manutenção. A decisão depende do contexto organizacional, do tipo de mudança e da quantidade de pessoas e áreas envolvidas. Documentar faz sentido quando o ganho de alinhamento supera o esforço de produzir e manter o documento.

### Níveis de abstração e adequação ao público
Documentos de design e arquitetura existem em níveis diferentes de abstração porque públicos diferentes precisam de respostas diferentes. Áreas mais estratégicas tendem a precisar de visão de alto nível, enquanto quem implementa precisa de decisões mais concretas e operacionais. Em empresas maiores, esse desdobramento aparece com mais força porque há mais pontos de decisão, mais camadas organizacionais e mais necessidade de coordenação entre áreas. A qualidade do documento depende menos do formato em si e mais da adequação entre profundidade, audiência e objetivo.

### Documentação como ponte entre negócio e técnica
Uma necessidade de negócio raramente nasce pronta para implementação; ela costuma chegar fragmentada, implícita e distribuída entre pessoas diferentes. O design doc funciona como a ponte que converte esse contexto em uma decisão técnica compartilhável, permitindo que produto, engenharia e liderança operem sobre a mesma interpretação. Retomando esse cenário de necessidade dispersa, o valor do documento não está apenas em registrar uma solução, mas em consolidar premissas, restrições e direção. Isso evita que a arquitetura seja definida por suposições isoladas de cada participante.

### IA depende de contexto confiável
IA não inventa corretamente o contexto específico da empresa, do domínio e da feature que precisa ser construída. Mesmo quando ajuda a estruturar texto, organizar raciocínio ou acelerar a redação, ela continua dependente de insumos reais sobre necessidades do negócio e decisões já tomadas. Por isso, a limitação principal não é a capacidade de escrever um documento, mas a ausência de contexto confiável para orientar o conteúdo. Sem esse contexto, o resultado pode parecer plausível e ainda assim estar desalinhado com o problema real.

### Estrutura, prompts e entrevistas como apoio
Templates, prompts e entrevistas existem para reduzir o esforço de sair da página em branco e para organizar a coleta de informação relevante. Eles não substituem o entendimento do domínio, mas ajudam a transformar conhecimento implícito em perguntas, seções e decisões registráveis. Quando bem usados, esses recursos orientam a conversa com stakeholders e tornam a documentação mais consistente entre projetos. O ganho está na estruturação do processo, não na promessa de geração automática perfeita.

### Documentação como ativo cumulativo reutilizável
Depois de produzidos, esses documentos deixam de servir apenas ao momento inicial da decisão e passam a compor o contexto reutilizável do ciclo de desenvolvimento. Eles ajudam novas pessoas a entender o que está sendo construído, sustentam decisões futuras e fornecem base para revisões, extensões e refinamentos arquiteturais. A própria IA se beneficia disso: com documentos anteriores como contexto, ela consegue responder e apoiar melhor tarefas posteriores. Documentação, nesse sentido, é um ativo cumulativo que preserva raciocínio e reduz perda de contexto ao longo do tempo.

## Transcrição

**[00:01]** Bom, pessoal, e agora que a gente entendeu um pouco mais sobre PRDs, eu quero iniciar aqui esse capítulo com você falando sobre alguns design docs que são extremamente importantes, principalmente quando você está desenhando o seu software e trabalhando na arquitetura do seu software, porque ele vai, de forma geral, mostrar o que você tem que fazer. É uma das coisas mais importantes na hora que você vai pegar um novo projeto, implementar uma feature ou trabalhar com produtos que a sua empresa está trazendo. Esses documentos, de forma geral, são importantes, mas não necessariamente você vai precisar utilizá-los em todo momento, em todos os casos. Muitas vezes, alguns desses documentos já vão te ajudar e trazer as informações que você precisa.

**[00:49]** Por outro lado, dependendo do tamanho da sua empresa, eles podem ficar até um pouco redundantes, tá? Então, normalmente, quanto maior é o tamanho da sua empresa, mais desses documentos nós vamos ter, principalmente porque tem diversas áreas e diversos pontos de decisão e diversos layers da sua empresa que vão querer ver documentos mais baixo e mais alto nível. De qualquer forma, eu conto aí com o seu próprio julgamento, o julgamento dos seus líderes, do seu julgamento, para quando você deve utilizar cada um. Por outro lado, uma vez que você entende esses caras, eu acho que vai ser mais fácil de você ter esse discernimento, beleza? Então, no próximo vídeo, a gente vai falar desses documentos mais comuns e depois nós vamos olhar aqui a cada um deles e também eu quero trazer de uma forma mais clara e eventualmente mais prática de como que você gera esses caras, né?

**[01:43]** porque a grande dificuldade na geração desses documentos, mesmo que você utilize inteligência artificial, é que, no final das contas, normalmente são informações extremamente personalizadas dentro do escopo da empresa, dentro do domínio da empresa, e que há nenhuma vai conseguir gerar, porque são features e necessidades do negócio, tá? Por outro lado, existe estrutura, existem prompts, existem entrevistas que você pode utilizar com a IA para ela te auxiliar nesse processo de desenvolvimento. Mas, galera, não tem jeito. não existe uma fórmula mágica ou um prompt mágico que vai inventar uma feature para a empresa exatamente da forma como você está precisando. Mas vamos usar a IA como nossa aliada e lembrando, uma vez que a gente tem esses documentos, a IA também vai poder utilizar esses documentos como contexto para ela entender melhor o que a gente está desenvolvendo. Fechou? Então, vamos nessa!

---

← [Prompt para geração de PRD](../m03-documentacao-na-era-da-ia/fc07-m03-a10-prompt-para-geracao-de-prd.md) · [Documentos comuns](../m04-design-e-arquitetura/fc07-m04-a02-documentos-comuns.md) →
