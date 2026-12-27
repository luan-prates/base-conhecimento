---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 3
titulo: "Criando skill de research"
duracao: "12:02"
status: transcrita
conteudo_id: 17699
video_id: "6a650a1d-4fa5-44d3-a5a5-0da2e65a5af5"
temas: []
---

# Criando skill de research

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Introdução ao RPI (Research, Plan e Implement)](../m08-projeto-pratico-workflow-base/fc08-m08-a02-introducao-ao-rpi-research-plan-e-implement.md) · [Testando skill de pesquisa](../m08-projeto-pratico-workflow-base/fc08-m08-a04-testando-skill-de-pesquisa.md) →

## Resumo da plataforma

### Skill `/research` como comando explícito
A skill de research é um `user command` acionado manualmente com `/research`, e não uma automação disparada de forma implícita. Essa escolha reduz execuções desnecessárias e mantém o uso da pesquisa restrito aos pontos em que realmente existe incerteza técnica. O objetivo dela é investigar alternativas, explicitar trade-offs e produzir recomendações antes do planejamento detalhado da fase.

### Entrada orientada por contexto do projeto
A execução depende de três fontes principais: o planejamento geral do projeto, as decisões técnicas anteriores e os registros das fases já implementadas. Esse conjunto evita que a pesquisa trate cada fase como um problema isolado, porque decisões novas precisam respeitar o histórico arquitetural do sistema. Retomando o workflow já definido, a pesquisa só é útil quando a IA recebe contexto suficiente para decidir dentro das restrições reais do projeto.

### Identificação de decisões técnicas na fase
A skill não deve assumir que toda fase exige research. O critério é simples: para cada capacidade prevista no planejamento, verificar se existe mais de uma forma plausível de implementar aquilo. Quando há alternativas de biblioteca, serviço, padrão, storage, política ou estratégia, existe uma decisão técnica a ser analisada; quando a implementação é trivial, rodar research só consome tempo e tokens.

### Uso de Chain of Thought para comparar alternativas
Como a tarefa exige avaliação de trade-offs, o modo de raciocínio central é o `Chain of Thought`. Ele organiza a comparação entre opções, permitindo que a recomendação final seja derivada de critérios explícitos, e não de uma escolha arbitrária. Isso é especialmente importante em cenários como autenticação com `JWT`, nos quais a mesma funcionalidade pode ser implementada com abordagens stateful, cache, banco de dados e políticas de revogação diferentes.

### Pesquisa guiada pela stack e pelas versões reais
A análise precisa considerar o estado concreto do repositório, incluindo arquivos como `package.json` e `package-lock.json`, além da organização em monorepo com Node e NPM. Essa leitura impede recomendações incompatíveis com a stack já adotada e evita sugerir soluções baseadas em versões que o projeto não usa. Em projetos legados, esse cuidado é decisivo, porque pesquisar apenas “a versão mais recente” frequentemente produz decisões tecnicamente corretas, mas inviáveis naquele contexto.

### Fontes de consulta: Context7, web e documentação primária
A pesquisa combina o MCP do Context7 com busca na web para levantar documentação, alternativas e informações atualizadas. A prioridade deve recair sobre documentação oficial e RFCs, porque fontes primárias reduzem ruído e melhoram a confiabilidade da recomendação. Blogs e conteúdos secundários podem complementar a análise, mas não devem substituir a base documental principal.

### Checklist para decidir quando pesquisar
A skill deve ser usada quando houver escolhas com impacto técnico relevante, como `bcrypt` versus `Argon`, `JWT` versus sessão, `Refresh Token Rotation`, blacklist ou outras variações de implementação. O mesmo vale para requisitos não funcionais que mudam a arquitetura da solução, como upload de arquivos muito grandes, que pode exigir chunking, streaming ou outra estratégia. A presença de dúvida real sobre o caminho técnico é o sinal de que a pesquisa agrega valor.

### Estrutura do arquivo de decisões
O resultado da skill é um arquivo Markdown de decisões técnicas da fase, com identificação da fase, status, lista de decisões e opções comparadas. Cada decisão deve registrar contexto, opções A/B/C, funcionamento, prós, contras e uma recomendação final. Esse formato transforma análise dispersa em artefato consultável, reutilizável nas próximas fases e fácil de revisar manualmente.

### Sumário e leitura incremental de decisões antigas
Além do detalhamento completo, o arquivo inclui um sumário das decisões para leitura rápida. Esse resumo facilita localizar temas relevantes sem exigir releitura integral de arquivos longos, o que ajuda tanto a IA quanto o desenvolvedor a recuperar contexto histórico. Quando uma decisão antiga se mostra relevante, o detalhamento completo pode ser acessado depois com busca direcionada.

### Recomendação não substitui decisão humana
A saída da skill é uma recomendação justificada, não uma decisão definitiva. A responsabilidade final continua com quem revisa o documento, valida os trade-offs e confirma se a sugestão faz sentido para o projeto. Essa separação mantém o processo assistido por IA sob controle humano e evita tratar inferências da ferramenta como autoridade automática.

## Transcrição

**[00:00]** Nesta aula, nós vamos criar a skill de research, de pesquisa, a Primeira parte do RPI. Essa skill será user command, ou seja, ela não vai ser invocada de forma aleatória. Você vai colocar no terminal barra research o contexto e ela vai pesquisar. As questões relativas a essa fase, as questões obscuras, Entender as possibilidades e tomar as decisões. E claro, Você depois vai fazer a revisão para ver se cada decisão que ela tomou está correta. E aqui nós já podemos relacionar com a disciplina de Prompt Engineer, que se ela precisa analisar Esses trade-offs e tomar uma decisão, nós temos o Chain of Thoughts.

**[00:59]** Que é a cadeia de pensamento. Então, esse tipo de prompt é o ideal aqui. E não é o único, poderíamos combinar com outros também. Aqui nós temos o diagrama da skill de pesquisa e tomada de decisões. Então, dando uma visão mais zoom out, essa skill aqui não é complexa, Mas ela é focada exatamente no contexto do nosso projeto. De entrada, para ela começar a trabalhar, Nós vamos entregar para ela, falar, na verdade, A referência do planejamento do projeto. E também das decisões anteriores, Porque essa skill vai criar decisões técnicas. Nós vamos colocá-las todas na pasta de decisions.

**[01:47]** Então, ela pode usar decisões anteriores, Porque isso pode ser extremamente relevante para as próximas decisões do projeto. Então, dado essa entrada, Ela vai identificar as decisões técnicas. Então, Ela pegou aqui as decisões técnicas, entendeu o Escopo do projeto, Mas nós vamos falar para ela também qual é a fase envolvida. Então, Nós vamos chegar para ela e falar assim, ah, Eu quero fazer a fase 2 de autenticação. Ela vai ler isso, obviamente, aqui do projeto, Do planejamento do projeto. Então, ela vai pesquisar usando... Tanto a ToolWeb quanto o MCP do Context7, Para avaliar decisões críticas, decisões importantes.

**[02:39]** Então, ela vai explorar as possibilidades, ela vai avaliar os trade-offs. Então, para o caso do JWT, Nós podemos trabalhar de modo stateful, no caso do stateful, Usando banco de dados, cache, fazendo revogação desses tokens em família, enfim. Aí ela vai tomar a decisão, então ela tem a cadeia de pensamento. Nós vamos ter esse Chain of Thoughts ali no meio e ela faz as recomendações. Ok, Então eu tenho o meu arquivo de decisão técnica gerado. Ela vai gerar um markdown com o Technical Decisions Face, Número tal, com todos os Technical Decisions dentro desse arquivo. Aqui está a skill de research, Também eu já coloquei a skill da fase que nós vamos ver depois, Então só tem o skill .md, Não precisa fazer nenhuma subdivisão porque ela tem poucas linhas E também o que tem demais linhas acaba sendo o template, Que poderia ser até separado, mas com 100 linhas não vale nem a pena.

**[03:47]** Então é uma skill pequena, mas que vai ser poderosa para o nosso contexto. Tem o nome dela, a descrição que ela vai ser uma skill de pesquisa técnica para explorar as opções e gerar o documento de decisões para a fase do projeto. Use ela toda vez que você precisa explorar alternativas, entender trade-offs ou definir caminhos técnicos antes de planejar a fase. Exatamente o que ela precisa. Mas como ela não vai ser invocada diretamente, tem aqui o DisableModeInvocation. Mas essa descrição é muito importante. Então, o que nós temos aqui para baixo é uma descrição agora no Markdown, em vez do Front Matter, que ela vai gerar essas opções e os caminhos estruturados do que foi decidido para a fase.

**[04:38]** Quase uma repetição daqui de cima, mas o que importa é logo esse primeiro trecho, que dá o contexto para ela. Ela precisa ler antes de gerar qualquer coisa. Então, ela sabe que tem o planejamento do projeto, que é o planejamento geral, contém a descrição e tudo o que é necessário. As decisões técnicas, eu não tenho ainda nada aqui na pastinha docs. Nós vamos ter as decisões anteriores, ela precisa ler, porque isso vai ser relevante para tomar as próximas decisões. E também a pasta das fases. Porque quando nós formos implementar com a skill de fase, ela vai criar essas fases também em arquivos Markdown. Então, ela precisa entender o que foi implementado na fase para amplificar toda a pesquisa. Então, usamos todo o material disponível para começar a fazer as coisas. Então, começamos falando. Quando essa skill é necessária, eu já coloco logo de cara.

**[05:36]** Nem sempre toda fase precisa de research. E esse é o ponto. E aqui eu estou colocando... que nem sempre você precisa de pesquisa para tudo. O que você vai fazer, às vezes, é trivial. Então, é perda de tempo e também perda de tokens. Então, ele tem que usar uma checklist. Tem alguma escolha de biblioteca, de serviço ou de alternativas, como Bcrypt versus Argon, JWT versus Sessão? Vai ter alguma implementação de padrão concorrente, vantagens e desvantagens, como Refresh Token Rotation, Blacklist? Colocando aqui como... Poderíamos até amplificar um pouco mais esses exemplos, mas aqui é só mesmo exemplos para entender que pode ter alternativas.

**[06:25]** A fase vai ter requisitos não funcionais que vão impactar as decisões técnicas. Por exemplo, nós vamos fazer o upload de 10 gigas de vídeos. Poderíamos trabalhar com chunk, com streaming, com outras possibilidades. Isso aqui é crucial. Tenho que só tomar a decisão certa, eu preciso saber das outras decisões também. E até isso é importante porque a gente pode tomar uma decisão e depois ver as possibilidades existentes e mudar para essas outras possibilidades. Tudo é contexto. Tem alguma dúvida sobre o caminho que nós vamos tomar? Enfim, então essa parte é para poder deixar claro quais são os critérios que ele vai usar para de fato fazer essa pesquisa.

**[07:16]** Porque... Da forma que está aqui, se eu tentar forçar essa pesquisa, ele pode falar que não é relevante criar nenhuma decisão técnica, porque não tem nada a ser decidido. Então, como ele vai identificar as decisões? Cada capacidade da fase que está ali no planejamento geral, ele vai fazer a pergunta. Tem mais de uma forma de resolver, de implementar aquilo? Então, ele vai analisar. A estratégia, livros e serviços, padrões, storage, limites e políticas. Aí depois, vai checar o que tem dentro do projeto, vai ver ali o package JSON, package lock, nós estamos num projeto monorepo, porque vai ser apenas questões de Node, vai estar tudo com NPM, então podemos colocar exatamente frisado dessa forma, aí que você tem que entender o contexto do projeto, às vezes, tem outras questões relevantes que poderiam ser analisadas, mas nós precisamos analisar as versões.

**[08:24]** Então, nós vamos fazer uma pesquisa para cada contexto da stack. E aí eu pedi para ele usar o Context7 para poder acessar as documentações, mas ele também pode usar a web. Ele pode pesquisar... informações atualizadas ou alternativas, usando aqui a web ou o Contact7. Isso aqui é relevante porque aqui em cima está falando que nós temos que entender o contexto para fazer a pesquisa baseado nessas versões, porque se eu tiver um projeto legado, a ideia aqui é deixar isso genérico para que vocês possam se basear, aí eu não vou poder pesquisar com as últimas versões das tecnologias. Então, isso deixa isso claro.

**[09:10]** Então, nós vamos priorizar. Documentação oficial, RFCs, do que às vezes blogs genéricos, do que uma fonte primária, uma fonte que é confiável. Então, seja honesto com os trade-offs. Não force recomendação. Se duas opções não são equivalentes, deixe que eu tome a decisão. Ele vai perguntar, justamente aqui que ele vai falar sobre isso, ele vai criar um formulário de perguntas como é o que acontece de fato. Então aqui tem a estrutura do nosso arquivo, Decisions, para a fase tal, tem o nome da fase, se está pendente, ou seja, está decidido, vou deixar claro ali se nós já fizemos tudo, então tem o nome da decisão, o contexto dela, a opção A, B, C, e se quiser acrescentar mais, mas o padrão dele vai ser essas três opções, como... Funciona, prós e contras e a recomendação final.

**[10:22]** Nós já estávamos fazendo Chain of Thoughts, mas o Chain of Thoughts é o modo operante aqui dessa skill. Ok, então tem as decisões. Aí depois eu tenho o sumário das decisões para ficar fácil. Esse sumário serve mais para poder fazer uma leitura leve, porque se eu estou lendo decisões antigas... e os arquivos podem ser grandes, ele pode ver se tem alguma coisa relevante baseado no que ele lê aqui. Aí ele vai lá e lê a decisão específica, faz um grep ou qualquer coisa assim. Então, como ele vai escrever as recomendações? A recomendação é uma sugestão, não uma decisão. Quem toma a decisão somos nós. Então, ela precisa ser justificada, precisa considerar o que já foi decidido.

**[11:12]** Então, estamos especificando aqui exatamente como que ele vai fazer as coisas. Aí tem as regras e o output final que ele vai ter que fazer, que é justamente esse arquivo. Nós vamos fazer o teste na próxima aula, porque eu quero deixar isso aqui apenas para que a gente entenda todo esse contexto, tudo que foi implementado. Na prática, nós vamos ver todo esse funcionamento, o histórico do... de tudo que o Cloud Code vai fazer, as chamadas. Eu vou até deixar isso aqui também na pasta de Cloud Sessions, que é o que eu tenho feito com outras coisas relevantes, como foi daquela parte de contradições e rules.

---

← [Introdução ao RPI (Research, Plan e Implement)](../m08-projeto-pratico-workflow-base/fc08-m08-a02-introducao-ao-rpi-research-plan-e-implement.md) · [Testando skill de pesquisa](../m08-projeto-pratico-workflow-base/fc08-m08-a04-testando-skill-de-pesquisa.md) →
