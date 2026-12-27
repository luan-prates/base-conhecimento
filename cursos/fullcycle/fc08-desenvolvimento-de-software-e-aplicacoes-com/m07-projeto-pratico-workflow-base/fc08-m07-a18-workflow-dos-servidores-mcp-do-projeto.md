---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 18
titulo: "Workflow dos servidores MCP do projeto"
duracao: "02:35"
status: transcrita
conteudo_id: 17694
video_id: "1bb9f808-bcc4-4271-987c-a56ed0aadad2"
temas: []
---

# Workflow dos servidores MCP do projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Introdução ao MCP](../m07-projeto-pratico-workflow-base/fc08-m07-a17-introducao-ao-mcp.md) · [Configurando MCP do Context7](../m07-projeto-pratico-workflow-base/fc08-m07-a19-configurando-mcp-do-context7.md) →

## Resumo da plataforma

### Workflow dos servidores MCP no projeto
Servidores MCP entram no fluxo quando o prompt feito no Claude Code precisa acessar uma capacidade externa especializada. Nesse arranjo, o modelo continua sendo o ponto central de interação, mas delega tarefas específicas a servidores que expõem tools. O ganho está em reduzir improvisação: em vez de responder só com conhecimento paramétrico, a IA consulta uma fonte operacional adequada ao tipo de tarefa. Os dois primeiros servidores escolhidos cobrem necessidades recorrentes de desenvolvimento: documentação atualizada e inspeção de banco de dados.

### Context7 como fonte de documentação atualizada
Retomando o uso de skills e rules como contexto do projeto, o Context7 resolve outro problema: a defasagem entre a versão aprendida pelo modelo e a versão real da stack em uso. Esse servidor, mantido pela Upstash, disponibiliza documentações em formato textual e expõe uma tool para identificar a biblioteca desejada e outra para consultar sua documentação específica. Isso melhora a geração de código porque a resposta passa a se apoiar na documentação correta de Nest, TypeORM, Next.js, Jest e outras bibliotecas, em vez de depender apenas do que o modelo lembra. Quando a equipe trabalha com versões recentes ou com uma versão exata de framework, esse passo deixa de ser conveniência e vira controle de precisão.

### Como o Context7 participa do fluxo de implementação
O Context7 é acionado principalmente durante planejamento e implementação de funcionalidades. O prompt parte do Claude Code, o servidor retorna o conteúdo documental relevante, e esse conteúdo passa a compor a base usada pela IA para responder ou gerar código. Na prática, isso aumenta a chance de receber APIs, convenções e exemplos compatíveis com a versão efetiva do projeto. O efeito esperado não é apenas “mais informação”, mas informação mais alinhada ao ambiente real.

### Servidor MCP de Postgres para consulta em linguagem natural
O servidor MCP de Postgres atende a uma necessidade diferente: inspecionar dados sem escrever SQL manualmente a cada pergunta. Como ele é read-only e provido pela Anthropic, seu papel é consultar o banco com segurança operacional maior, sem abrir caminho para mutações acidentais. Quando alguém pede para listar dados de usuários em linguagem natural, o servidor converte essa intenção em SQL e executa a leitura. Isso acelera tarefas de investigação, conferência e exploração do estado atual do banco.

### Separação de responsabilidades entre os dois servidores
Os dois servidores não competem entre si; cada um atende uma classe distinta de problema. O Context7 apoia decisões de implementação ao fornecer documentação externa atualizada, enquanto o servidor de Postgres responde perguntas pontuais sobre dados já existentes no sistema. Essa separação evita usar a mesma ferramenta para tudo e cria um workflow mais previsível. À medida que novas necessidades surgirem, outros servidores MCP podem ser adicionados para debug e finalidades específicas, mantendo a mesma lógica de especialização.

## Transcrição

**[00:00]** Nesta aula, nós vamos entender o workflow dos servidores MCPs iniciais que nós vamos adicionar no nosso projeto. Então, você desenvolvedor vai fazer os seus prompts para o Cloud Code. Em determinadas situações, elas vão bater no servidor MCP. O primeiro que nós vamos configurar vai ser o do Contact7, que é... O GitHub das documentações é um servidor criado pela Upstash, então você pode acrescentar documentações, qualquer pessoa pode acrescentar essas documentações. É muito melhor acessar as documentações aqui porque elas já estão totalmente em texto e faz com que o trabalho seja bem mais simples. Ela expõe duas tools.

**[00:48]** uma para resolver a biblioteca e outra para consultar aquela documentação específica. Então, ela é retornada para o Cloud Code, vai lá para IAR segundo o que nós vimos na última aula. Então, nós encontramos tudo lá, documentação do Nest, do TypeORM, do Next.js, do Jest, Spring, Laravel, qualquer coisa que a gente queira. E nós vamos adicionar também um servidor MCP para conectar ao Postgres. Esse servidor é provido pela Anthropic. É um servidor apenas de leitura, então se eu pedir em linguagem natural para listar os dados do usuário, ele vai lá e faz o SQL. Então, se torna bem mais agradável fazer inspeção ou qualquer coisa que a gente necessite, não é necessário ficar fazendo SQL.

**[01:34]** Então, esses vão ser os dois primeiros que nós vamos adicionar. Mas logo de cara, por estarmos usando o Contact7, já vamos ter um código muito mais atualizado gerado, porque a IA é treinada com versões mais antigas do seu framework e da sua biblioteca. Não tem garantia de que ela vai estar usando a última versão. Se você estiver usando a última versão, ou na verdade, se você estiver usando uma versão específica, você tem que garantir que a documentação usada seja adequada. Então, é interessante usar um serviço como esse. Isso vai ter total influência. no que vai ser gerado. Então, vai ser exatamente dessa forma. Aqui, nós vamos usar quando estivermos implementando ou planejando funcionalidades e aqui em situações esporádicas, quando quisermos fazer perguntas sobre o que está no nosso Postgres.

**[02:25]** Mas depois, nós vamos adicionar outros servidores MCPs conforme for necessário para fazer debug e outras coisas.

---

← [Introdução ao MCP](../m07-projeto-pratico-workflow-base/fc08-m07-a17-introducao-ao-mcp.md) · [Configurando MCP do Context7](../m07-projeto-pratico-workflow-base/fc08-m07-a19-configurando-mcp-do-context7.md) →
