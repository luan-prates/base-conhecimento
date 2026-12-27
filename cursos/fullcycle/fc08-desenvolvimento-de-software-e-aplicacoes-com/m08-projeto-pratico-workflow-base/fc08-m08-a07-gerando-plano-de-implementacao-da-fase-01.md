---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 7
titulo: "Gerando plano de implementação da fase 01"
duracao: "12:52"
status: transcrita
conteudo_id: 17703
video_id: "bf3dbc44-d766-4d99-b8f2-498bb03e1e5f"
temas: []
---

# Gerando plano de implementação da fase 01

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Entendendo o conteúdo da skill de planejamento da implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a06-entendendo-o-conteudo-da-skill-de-planejamento-da.md) · [Implementando fase 01 do projeto](../m08-projeto-pratico-workflow-base/fc08-m08-a08-implementando-fase-01-do-projeto.md) →

## Resumo da plataforma

### Delimitação da fase 1
A fase 1 concentra a infraestrutura base do projeto, não os fluxos de negócio da autenticação. Isso exige separar o que já existe do que ainda precisa ser planejado: monorepo e Docker Compose já estão prontos, enquanto a estrutura inicial do banco ainda precisa ser definida. O front-end em Next.js fica explicitamente fora desse momento para evitar misturar entregas de naturezas diferentes. Essa delimitação reduz ambiguidade e impede que o plano absorva tarefas prematuras, como upload de arquivos ou processamento em segundo plano, quando ainda não são necessárias.

### Escopo mínimo da configuração base
A entrega central dessa fase é um ambiente de desenvolvimento funcional com banco configurado e ORM preparado para evoluir. Aqui, a estrutura inicial do banco inclui schema, migrations e seeds, mas ainda sem tabelas de domínio, porque a fase trata da fundação técnica e não da modelagem de negócio. Esse recorte é importante: seeds e migrations entram porque sustentam testes e inicialização do ambiente, enquanto serviços como armazenamento de arquivos podem ser adiados para fases em que o upload realmente entra em cena. O plano fica mais útil quando descreve apenas o que precisa existir agora para destravar as próximas implementações.

### Uso do `plan mode` com `plan phase`
Retomando a skill de planejamento já definida anteriormente, o comando `plan phase` recebe a fase como entrada e monta um plano a partir do contexto do projeto. O `plan mode` pode ser usado junto quando vale a pena aproveitar exploração adicional com subagentes e aliviar a janela de contexto principal. Essa combinação não é obrigatória: em alguns casos, ela ajuda a investigar melhor o repositório; em outros, pode introduzir comportamento excessivo e atrapalhar o controle fino da saída. A escolha depende do equilíbrio entre autonomia do agente e previsibilidade do resultado.

### Exploração automática do contexto do projeto
Para planejar corretamente, o agente precisa ler fases, decisões técnicas, skills e arquivos de configuração do repositório. A exploração com subagentes distribui essa leitura entre áreas como projeto e root, o que acelera a coleta de contexto sem concentrar tudo no agente principal. Isso é especialmente útil quando o plano depende de artefatos já existentes, como documentos em `CloudMD`, regras operacionais e decisões de fases anteriores. O objetivo não é gerar código ainda, mas reunir evidências suficientes para decidir o que falta implementar.

### Research pontual para decisões de infraestrutura
A etapa de `Research`, já introduzida antes, continua opcional e deve ser acionada quando a fase exige decisões técnicas que não estão suficientemente claras. Na configuração base, isso aparece na integração entre NestJS e TypeORM, na escolha das bibliotecas e na configuração do CLI para migrations. Quando o `package.json` ainda contém apenas o básico do NestJS, o agente precisa consultar documentação atualizada para evitar comandos, APIs ou padrões obsoletos. Em projetos com stack recente, pular essa verificação aumenta a chance de o plano nascer desatualizado.

### Planejamento orientado por documentação atualizada
A consulta paralela à documentação do TypeORM e da integração com NestJS permite que o plano já traga comandos operacionais corretos, como `migration:generate`, `migration:run` e `migration:revert`. Esse nível de detalhe muda a qualidade do plano porque transforma uma intenção genérica em uma sequência executável de ações técnicas. O plano continua sem código, mas passa a especificar bibliotecas, versões e responsabilidades de configuração, como `DataSource`, módulo do ORM e suporte a seeds. Em infraestrutura, esse detalhamento é mais valioso do que descrições abstratas.

### Estrutura do plano para uma fase só de infraestrutura
Como a fase não contém entidades, endpoints, ACL ou catálogo de erros, o plano fica naturalmente mais enxuto. Os `implementation steps` se concentram em instalar TypeORM e driver do Postgres, configurar `DataSource`, registrar o `TypeORMModule` e preparar seeds. Isso mostra que a estrutura do plano deve refletir a natureza da fase: quando não há regras de negócio, não faz sentido forçar seções de API ou modelagem que ainda não existem. Um bom plano é completo para o escopo atual, não inflado artificialmente.

### Testes e critérios de aceitação da configuração base
Mesmo em uma fase de infraestrutura, o plano precisa definir como validar que a base técnica está funcional. Retomando o `AppModule` já existente no projeto, o teste E2E inicial já cobre o carregamento do módulo, e um teste unitário adicional pode reforçar essa verificação. Os critérios de aceitação devem ser objetivos: a aplicação inicia sem erro, conecta ao Postgres, a rota `/` responde `200`, e `migration:run` executa corretamente. Seeds entram nesse contexto porque ajudam a preparar o ambiente para testes e evolução posterior.

### Separação entre gerar plano e implementar
Um risco prático do `plan mode` é o agente ultrapassar o objetivo e começar a implementar quando a intenção era apenas salvar o plano. Por isso, a saída esperada precisa estar explícita: gerar o arquivo de planejamento, sem executar alterações no projeto. Essa distinção é crítica em workflows controlados, porque planejamento e implementação são etapas diferentes e produzem artefatos diferentes. Quando o agente ignora essa fronteira, o operador precisa interromper e redirecionar para preservar o processo.

### Janela de contexto e custo operacional
O consumo de contexto precisa ser monitorado continuamente, mesmo quando a exploração parece confortável. Um uso de 8% em uma janela de um milhão de tokens indica folga operacional, e mesmo em modelos menores ainda haveria espaço para várias interações. Esse acompanhamento serve para validar se as skills estão enxutas ou se estão carregando contexto desnecessário. Quando o consumo cresce demais, a correção não é apenas trocar de modelo, mas revisar prompts, reduzir carga inútil e quebrar o trabalho em etapas menores.

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o planejamento da implementação da primeira fase do projeto. Nós vamos começar por essa configuração base, porque ainda não terminamos todos os pontos, porque tem coisas aqui que vão estar dizendo para instalar bibliotecas, configurar questões de banco de dados, exatamente para o NestJS, que não estão sendo ditas na fase 2, que cuida da autenticação, do cadastro da conta. Então, na configuração do projeto, temos o repositório com a estrutura de monorepo, isso nós já criamos, o front-end não está criado ainda. O projeto Next.js, eu vou dizer aqui que será criado depois, não agora.

**[00:50]** A estrutura de desenvolvimento com todos os arquivos via Docker Compose, isso já está feito. Isso aqui precisa ser feito, que é a estrutura inicial do banco. com schema, migrations, seeds, na verdade só a estrutura, sem tabelas ainda, é bom que a IA já conseguiu captar, mas essa questão aqui de serviço de armazenamento de arquivos, isso aqui pode ficar numa fase posterior, aqui no upload, se eu estou fazendo upload, vem para cá, não precisa ficar agora, podemos decidir depois. A parte de processamento em segundo plano, eu acredito que também aqui deva, Temos categorias de vídeo disponíveis, edição, ela fica aqui também. Então, vai ser exatamente aqui.

**[01:48]** E o serviço de e-mail fica aqui, para enviar a confirmação do usuário e tal. A fundação de IA nós já fizemos, então restou exatamente esse ponto ou algum outro que a IA ainda nos ajude a pensar. Nós vamos entregar o ambiente de desenvolvimento funcional, banco de dados configurado, serviço de armazenamento e filas. Isso aqui não. Então, aqui, fluxo completo do cadastro, recuperação de senha. Acho que não precisamos colocar essa questão do e-mail.

**[02:38]** E aqui ele está se concentrando mais nas questões de negócio. Eu vou deixar assim, mas poderíamos acrescentar um pouco mais de detalhes. Então, pronto. Vou abrir o Cloud Code. E aí nós poderíamos usar o plan mode de duas formas. Eu poderia usá-lo assim diretamente, ou colocando ainda o modo plan, então ele vai grudar aquele prompt juntamente com o nosso, e isso pode ser benéfico porque ele pode lançar subagents para poder fazer exploração, para poder não encher a nossa janela de contexto. Aí vai exatamente da forma como você entende que é melhor, porque algumas pessoas...

**[03:31]** entendem que nesse caso um plan mode não seria necessário, ele poderia até atrapalhar a construção do plano. Mas o ponto central aqui é que quando eu estou planejando, ainda mais nesse caso, eu tenho que usar o melhor modelo que eu tenho. Então é o Opus, sem sombra de dúvidas. Vamos usar o plan phase passando a fase 01. Não precisamos fazer mais nada. Então Opus ativo, modo planejamento. Agora, ele vai montar o nosso plano de implementação. Vai ter aquela etapa de perguntar alguma coisa, se ele encontrar alguma discrepância. Ele vai ler as fases, vai ler as decisões, vai ler as skills pertinentes.

**[04:18]** Ele identificou que a fase 1 é de infraestrutura. Ele precisa entender o que já está pronto e o que não está. Então, vamos aguardar. o que ele vai fazer. Então, inclusive, ele já lançou dois subagentes, um para explorar o projeto e outro para explorar o root. Então, ele vai pegar ali os arquivos do CloudMD, as regras, enfim, para entender todo o procedimento. Então, na verdade, até já foi mais rápido. Essa fase não tem muita complexidade, apesar de já estar gastando bastante tokens, porque aí nós não estamos gastando os tokens do nosso agente root. Depois que ele fez a exploração, ele está lendo o documento de decisão da fase 2. Isso aqui é interessante porque nós não lançamos o Research para a fase 1, mas nós poderíamos. Ele iria pesquisar algumas questões de TypeRM, poderíamos definir mais algumas coisas.

**[05:15]** Por isso que o procedimento deve ser livre a princípio para que você defina quando lançar o Research e quando não lançar. Pode ser... Podia ser que uma decisão técnica aqui pudesse deixar mais claro, como poderia ser desnecessário. Agora, ele está lendo algumas questões de TypeORM, porque ele já identificou a questão do banco de dados. O ponto-chave vai ser justamente aquele, que não está criado ainda. Dentro aqui do package.json, não temos nada. Temos só o que é básico do Nest.js. Não veio com nada, então ele vai ter que tomar essas decisões, quais bibliotecas, TypeORM, como que ele vai fazer a configuração, porque tem a configuração também do ORM.

**[06:03]** Agora ele está pedindo para dar autorização em duas chamadas para ele consultar questões de integração do TypeORM com o NestJS e também sobre configuração do CLI dele, porque vai ter a parte de migração. É exatamente isso que nós precisamos. Se nós não consultarmos, com certeza ele vai colocar... alguma coisa desatualizada, ainda mais porque nós estamos criando o projeto com todas as tecnologias atualizadas. Então, vão ser dois enters, porque vai ser em paralelo, ele já estava com essas duas chamadas engatilhadas, e mais dois para o carry docs, que vai retornar o resultado da documentação. Ele pode lançar vários, pode lançar quatro, sete. Então, ele já agora tem esses conteúdos. Ele vai criar esse tipo de comando aqui, migration generate, migration run, migration revert, para fazer as reversões.

**[06:57]** Então tudo isso vai estar dentro das etapas. Como nós já havíamos dito, não tem nenhuma decisão ou invalidação, algo que ele tivesse que perguntar. Então no sumário ele já colocou que não tem nenhum problema, não tem... em uma decisão além, porque não tem entidade, endpoint, alpha e nem nada, só infraestrutura. E identificou também que a maioria das coisas já estavam implementadas, O monorepo, a AGS, A Docker Compose e a fundação de, obviamente. Então, agora, Ele vai começar a fazer a escrita de forma incremental. Então, temos o step implementation 1, o step implementation 2. Será que vamos ter apenas dois steps? Nós podemos ver...

**[07:48]** O Planned Phasing, ele ainda não fez a escrita. Então aqui na fase 1 ele vai fazer a instalação do TypeORM, Tem a biblioteca também do Postgres, configurar o DataSource, Adicionar o TypeORM module no módulo padrão, E depois fazer a configuração de SID, Que isso aqui acaba sendo importante para os testes. Então não temos... em uma especificação técnica, Porque só temos infraestrutura, não temos erros, Não temos nada. Então foi um plano muito tranquilo de ser gerado. Então temos aqui a descrição da fase 1, que é a instalação e migração do TypeScript. Então temos os cinco pontos máximos que é para ser colocados.

**[08:36]** Então, isso aqui que é o detalhe que muda tudo, Porque ele vai colocar as bibliotecas, as versões, Exatamente o que tem que ser feito, Não colocamos código, mas colocamos o que precisa ser feito. Em termos de testes, o AppMod já está sendo testado no E2E, Porque já vem o AppMod E2E Spec, então já testaria o carregamento do módulo, mas poderíamos acrescentar, Seria até interessante acrescentar um teste de unidade nele. Então, em critérios de aceitação, A aplicação precisa iniciar sem erros e conectar no Postgres, Ótimo. Se eu acessar ali o barra, Precisa retornar um 200, não pode ter interferência nenhuma. Ao rodar o migration run, precisa executar As migrações, tem o comando aqui de criar as migrações e a parte das seeds. Então, pronto.

**[09:34]** Quando eu fizer aqui um enter, não é que ele vai implementar, Porque o nosso objetivo... É criar o arquivo. Acho que ele até não colocou aqui. Está vendo como o plano às vezes nem identifica isso? Até ele colocou aqui em cima, que ele tem que criar esse arquivo aqui. Então eu vou dar um Enter. Vamos ver se de fato ele vai criar o arquivo como nós colocamos ou Se nós vamos ter que pedir para ele. Então o plano está aprovado. Vamos começar a escrita do arquivo. Na verdade ele colocou para implementar, tá vendo? Eu não quero que ele faça isso. Então por isso que às vezes o modo plan pode ser Arriscado, porque ele deveria ter colocado um output e Aí eu poderia ter feito uma interseção, obviamente. Não, Eu quero só que você gere, deixando isso claro.

**[10:36]** Se a gente estivesse apenas no modo normal, isso não iria acontecer. Eu só Quero que você Salve o plan. Só isso, que É exatamente o que ele deveria ter feito, que ele especificou lá em cima, mas simplesmente desconsiderou. O plano está exatamente nesse arquivo que ele vai fazer uma cópia. Pronto, ele salvou aqui com fase configuração base, então vamos ver se ele até não gerou novas coisas aqui. Ele não chegou a executar nada, então ótimo, temos aqui o nosso plano, que é o mesmo que já tinha lá, com tudo...

**[11:27]** O plano não é grande, ele tem 68 linhas. Mas o que eu quero demonstrar aqui, antes da gente continuar, nós temos sempre que nos preocupar com a janela de contexto. Então, vamos pegar a última interação e fazer um /context. Você deve sempre se preocupar com isso. Veja só. De um milhão de tokens, nós gastamos apenas 8%. Mas considerando que você estivesse no modelo, poderia ser o Sonnet com 200 mil tokens, gastaria muito pouco. A gente ainda teria uma gordurinha para poder fazer várias interações ainda.

**[12:12]** Então, veja, mesmo com as skills, com tudo que nós temos, está bem baixo o consumo de tokens. Então, nós devemos sempre observar isso. E caso você tenha feito os seus... suas skills, como essa aqui de planejamento, do que você tem que fazer e ver que está ficando muito alto, então a questão é voltar ao modo planejamento, tentar otimizar, ver se você não está carregando coisas desnecessárias, quebrar as etapas mais. Então, pronto, agora na próxima aula nós vamos fazer a implementação da fase 1.

---

← [Entendendo o conteúdo da skill de planejamento da implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a06-entendendo-o-conteudo-da-skill-de-planejamento-da.md) · [Implementando fase 01 do projeto](../m08-projeto-pratico-workflow-base/fc08-m08-a08-implementando-fase-01-do-projeto.md) →
