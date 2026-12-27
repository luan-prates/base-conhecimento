---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 8
titulo: "Implementando fase 01 do projeto"
duracao: "10:08"
status: transcrita
conteudo_id: 17704
video_id: "445f5370-edf2-424b-ba56-c679ac85e28b"
temas: []
---

# Implementando fase 01 do projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Gerando plano de implementação da fase 01](../m08-projeto-pratico-workflow-base/fc08-m08-a07-gerando-plano-de-implementacao-da-fase-01.md) · [Refatoração e ajustes na fase 01](../m08-projeto-pratico-workflow-base/fc08-m08-a09-refatoracao-e-ajustes-na-fase-01.md) →

## Resumo da plataforma

### Escolha do modelo para implementação
A implementação de uma fase simples pede um modelo forte em codificação, mas não necessariamente o mais poderoso em raciocínio. O Opus continua adequado para cenários com inferência mais complexa e decisões difíceis, porém aqui ele adicionaria custo e capacidade acima do necessário. Para esse tipo de execução, o Sonnet entrega melhor relação entre qualidade, velocidade e preço. O Raico, embora rápido, tende a deixar lacunas em tarefas que exigem consistência técnica durante a geração de código.

### Janela de contexto e reuso de sessão
Retomando o uso de contexto já discutido no workflow, a sessão anterior não deve ser reutilizada automaticamente só porque ainda existe. Se a execução anterior já consumiu muitos tokens, mesmo após compactação, parte relevante da janela fica ocupada sem necessidade. Quando o planejamento já está pronto, abrir uma sessão nova com `new` ou `clear` reduz ruído, preserva contexto útil e evita carregar histórico irrelevante. Se o reuso for inevitável, a compactação é o mínimo, mas a ocupação da janela precisa ser verificada explicitamente.

### Prompt mínimo quando o plano já existe
Quando a fase já foi planejada em detalhe, o comando de implementação pode ser extremamente curto. Um prompt como `implemente a fase 01, configuração base` funciona porque o agente já encontra as skills, as rules do projeto e o plano previamente estruturado. Isso desloca o esforço da escrita do prompt para a qualidade do planejamento anterior. O ganho é operacional: menos instrução manual e mais execução guiada por artefatos do próprio projeto.

### Ativação automática de skills e uso de subagentes
A arquitetura de reforço de ativação faz o agente carregar imediatamente as skills relevantes para a tarefa. Em vez de depender só do contexto principal, ele também pode abrir subagentes para inspecionar a estrutura do repositório e consultar documentação externa, como o Context7 para TypeORM com NestJS. Esse trabalho fica fora da janela principal e retorna apenas o necessário para a execução corrente. O efeito prático é ampliar a coleta de contexto sem saturar a memória útil da sessão.

### Execução do Step Implementation de configuração base
A primeira Step Implementation desta fase concentra instalação e configuração inicial, o que combina bem com uma unidade de trabalho curta e objetiva. O agente executa `npm install`, atualiza `package.json`, adiciona comandos de migração e cria o módulo que integra o TypeORM ao projeto. Como a etapa está próxima do código e tem escopo pequeno, a revisão humana fica mais simples do que em um bloco maior e mais difuso. Essa granularidade ajuda a detectar desvios cedo, antes que eles contaminem etapas seguintes.

### Integração do TypeORM e ponto de atenção com Docker
A configuração gerada conecta a aplicação ao banco e cria a base para migrações e acesso a dados. Um erro típico nessa etapa é assumir `localhost` como host do banco, o que falha quando a aplicação roda dentro de container Docker, porque o endereço correto costuma ser o nome do serviço na rede do Compose. Esse tipo de detalhe não invalida a automação, mas exige inspeção humana logo após a geração. A regra prática é revisar qualquer configuração de infraestrutura que dependa do ambiente de execução.

### Data source separado e arquivo de seed
O `data source` separado permite executar comandos de migração e operações do TypeORM sem subir toda a aplicação Nest. Isso desacopla tarefas operacionais do bootstrap completo e simplifica scripts de manutenção, CI e inicialização local. Já o arquivo de seed centraliza a carga de dados iniciais, que pode servir tanto para desenvolvimento quanto para testes. Retomando a divisão da fase em duas Step Implementations, essa parte corresponde à preparação do mecanismo de seeding previsto no plano.

### Build, testes e ajuste no ciclo de teste
Durante a implementação, é normal o projeto passar por um estado intermediário quebrado enquanto arquivos e dependências ainda estão sendo ajustados. Depois da estabilização, o agente executa build e testes, inclusive com ajuste no teste end-to-end para usar `beforeAll` na criação do módulo de testes, evitando recriação desnecessária por caso de teste. Isso reduz custo de setup e deixa a suíte mais coerente quando o ambiente precisa ser inicializado uma única vez. A presença da pasta `dist` confirma que o build foi concluído.

### Inspeção do resultado e lacunas de ambiente
Executar testes com sucesso não significa que toda a configuração de ambiente foi concluída corretamente. Se o comando rodou dentro do container e não chegou a estabelecer conexão real com o banco, variáveis como `DB_PASSWORD` podem continuar ausentes sem falhar imediatamente. Por isso, a inspeção final precisa comparar o que foi implementado com o que o ambiente realmente exige, especialmente em Docker Compose. Quando essa lacuna aparece, ela sinaliza uma melhoria no próprio plano: explicitar a criação das variáveis de ambiente como ação essencial da fase.

## Transcrição

**[00:00]** Nesta aula, nós vamos executar o planejamento de implementação da fase 1, que é um planejamento muito simples, dividido em duas Step Implementations, que é a primeira que vai fazer a instalação e configuração de algumas coisas, e na segunda parte da Seeding, que vai envolver criar o arquivo, fazer uma execução, e com o parâmetro que nós colocamos de 5 Technical Actions, ele acabou considerando que... iria extrapolar. Por isso que esse limite vai de acordo com o seu projeto. Nesse caso, ele poderia ser totalmente feito nesse SI. Mas isso aqui é ótimo também porque na hora que nós vamos fazer a nossa revisão, e aqui eu não tenho nada a revisar, fica muito mais fácil de entender quando nós temos questões mais granulares, mais perto do código. Então, vamos abrir o Cloud Code.

**[01:01]** e fazer a implementação. Mas a questão é, qual modelo que nós vamos utilizar? O Opus, o Sonnet ou o Raico? O Opus, mesmo que fosse para as outras fases, eu considero que é um modelo que é mais muita areia para o caminhão do que nós precisamos, porque o Opus é para soluções complexas. Então, nesses planejamentos que vão ter inferências, ver coisas que os outros modelos não vão ver, ele é excelente. Agora, O Sonnet já é ótimo para codificação. Podemos usar tanto o modelo esse que está selecionado aqui como de 200 mil tokens, ou o de 1 milhão que fica melhor ainda, mas cuidado, você não deve usar 1 milhão de tokens, você deve usar bem menos do que isso. Nós já estamos discutindo, inclusive ele está falando aqui que tem o custo de 3 a 15 dólares por milhão de tokens.

**[02:03]** Se eu utilizar esse modelo, ele já é bom, vai ser muito mais barato, e eu até consigo otimizar essa janela de execução, porque toda vez nós ficamos executando, vou até fazer aqui a execução, ver como que eu estou usando as coisas nessa semana. Então, eu tenho uma janela somente para o Sonnet, e essa janela, ela é para esse carinha aqui. E não precisamos, está vendo ali Forte? O Forte Medium é o padrão, o default. Ele já é ótimo, nós já temos um plano tim-tim por tim-tim com detalhes. Então isso aqui vai fazer ele ficar mais rápido e não precisa de todo esse aparato.

**[02:49]** Nós estamos usando apenas o que é necessário. O Raico eu não tenho utilizado para fazer esse desenvolvimento porque ele não tem uma boa inferência. Ele vai ser muito rápido. Vai deixar algumas pontas soltas. Até mesmo a recomendação da Anthropiq é que você use para codificação o Sonnet. Então, vai ser isso que nós vamos fazer. Agora, nós temos aqui a última execução que foi feita, que é essa que tem ali 75 mil tokens, depois fizemos o compact e reduziu para 24. Cuidado quando você vai reusar a sessão. Veja quantos tokens tem. Já disponível. Então, eu tenho esse 24, mas agora eu vou com um Sonnet de 200 mil.

**[03:41]** Então, nós já temos 10% ocupado. Eu já tenho o planejamento escrito, não preciso continuar reutilizando. Então, não tenha medo de fazer um new, ou clear, tanto faz, para que você tenha uma nova janela limpa. Não tem necessidade de continuar. Agora, se você continua, tenta pelo menos fazer a compactação, mas sempre veja... o quanto da janela de contexto que está sendo ocupada. Então, vamos colocar aqui, implemente a fase, fase 01, configuração base. É isso aí. Não precisamos de mais nada. Ele já carregou de cara as três skills, que têm aquela arquitetura de reforço de ativação que nós fizemos.

**[04:35]** E agora ele vai começar a explorar alguma coisa. Eu imagino que não deva ser... complicado, ele deve resolver isso aqui em pouco tempo, porque não tem nada demais aqui, apenas instalar e configurar algumas coisas. Ele lançou dois sub-agentes para ver a estrutura do projeto com 20 tools usadas, 25 mil tokens, e outro para poder ler lá no Context 7, documentação do TypeORM do NestJS, 17 mil tokens, então isso aqui fica fora da janela, ele só retorna o que é necessário. Ele começou a ler as rules do projeto. Ele tinha mostrado outras rules antes. Já carregou as skills. Então, é exatamente o comportamento completo que nós fizemos aqui.

**[05:25]** Está perfeito o que ele colocou. E ainda o Ted Brinde está mostrando o Step Implementation sendo executado. Então, ele vai fazer aqui a execução do npm install, vai fazer algumas configurações. Eu acredito que ele não deva gastar aqui nem 5 minutos. Eu não coloquei o modo Bypass Permissions, eu vou permitir todas as edições de uma vez, então ele vai criar um arquivo, vai atualizar algumas coisas, está lendo outras, pronto, ele já atualizou o package.json, tem aqui os comandos de migração, isso aqui vai ser muito importante, ele vai usar isso aqui o tempo inteiro. E o novo módulo que vai integrar esse TypeORM ao nosso projeto.

**[06:15]** Também criou o arquivo de seed, então aqui dentro, vamos dar uma olhada no código que ele está criando. Então, ele adicionou esse trecho, o decorator mod, então agora a aplicação se conecta com o banco de dados. Aqui, ele já está colocando algo errado, que é esse localhost, daqui a pouco ele deve titubear, porque não é localhost como nós estamos dentro de container Docker. Aí fez a criação também da parte de migração e das seeds. Então, tem o arquivo de data source, que isso aqui serve para a gente poder executar os comandos de forma separada. Não é carregada a aplicação do Nest. E aqui é a parte de seeds. Então tem a função em que aqui nós colocamos todos os dados para poder subir, pode ser usado tanto para os testes quanto para subir a aplicação em desenvolvimento. Ótimo.

**[07:08]** Ele está fazendo... Um build do projeto, e agora ficou tudo bugado, isso é normal. E agora estamos dando um teste end-to-end, para usar um before all em vez do it, então justamente para poder criar isso aqui uma vez só, que é o módulo de testes, e provavelmente ele deve executar os testes, aí executou. Então ótimo, pronto. Então está tudo feito, perfeito. O que ele fez gastou no total, não gastou nem 5 minutos. Então eu vou rodar um npm run test. Lembre-se que nós estamos usando o Sonnet menos poderoso, apenas com 200 mil tokens, 47 mil tokens. Então aqui nós temos aquela gordurinha para ele, se ele rateasse, na verdade, eu acho que ele colocou variável de ambiente aqui.

**[07:59]** Eu não especifiquei isso, seria até bom dele colocar variáveis de ambiente. Agora, se ele fez a execução de forma correta... Esse DB Password provavelmente ele deve ter colocado aqui no Docker Compose. Tem algum lugar que tinha que ter um DB Password por aqui. Estou dando uma adição para entender o que ele está fazendo. Porque os testes executados, aí agora vem essa parte de inspeção, ele executou o teste lá dentro. NPM, vou inspecionar aqui. NPM.

**[09:00]** run test executou dentro do container. Faz sentido não ter dado erro, porque quando ele carrega isso aqui, provavelmente ele não deve ter conectado com o banco. Mas veja só, nós temos aqui variáveis de ambiente que ainda não foram criadas. Poderíamos ter feito a revisão do plano para ele já fazer essa configuração. Seria essencial. Mas ele conseguiu executar com maestria, fez exatamente tudo o que foi pedido, ainda executou os testes, acabou executando o build aqui, porque nós temos a pasta dist que foi gerada, que é o que iria para a produção.

**[10:04]** Então, esse é o nosso resultado esperado.

---

← [Gerando plano de implementação da fase 01](../m08-projeto-pratico-workflow-base/fc08-m08-a07-gerando-plano-de-implementacao-da-fase-01.md) · [Refatoração e ajustes na fase 01](../m08-projeto-pratico-workflow-base/fc08-m08-a09-refatoracao-e-ajustes-na-fase-01.md) →
