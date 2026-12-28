---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 5
titulo: "Fases de desenvolvimento do projeto pratico"
duracao: "07:18"
status: transcrita
conteudo_id: 17769
video_id: "134fd999-a3b9-467f-ab61-61a7cb3ea556"
temas: []
---

# Fases de desenvolvimento do projeto pratico

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Limites de SDD com Harness](../m02-sdd-fundamentos/fc09-m02-a04-limites-de-sdd-com-harness.md) · [Entendimento da estrutura da Skill de PRD](../m02-sdd-fundamentos/fc09-m02-a06-entendimento-da-estrutura-da-skill-de-prd.md) →

## Resumo da plataforma

### Estrutura incremental do projeto prático
O projeto é organizado em fases incrementais nas quais o software evolui junto com seus artefatos de especificação. Em vez de depender de uma geração única e fechada, cada etapa adiciona documentos que orientam o agente de forma progressiva. Isso permite observar como o comportamento de desenvolvimento muda quando a base documental amadurece. A lógica central é tratar a especificação como parte ativa do processo, não como anexo.

### Ambiente com zero guidance e sem custom harness
Retomando boundaries, harness e mecanismos de controle já estabelecidos, aqui a escolha é operar com zero guidance e sem custom harness. Isso significa fornecer o mínimo de instruções operacionais extras ao agente, evitando scripts, automações periféricas e apoios artificiais que facilitem a execução. O objetivo é isolar o efeito dos documentos e da skill de boas práticas sobre a geração do software. Com isso, fica mais claro o quanto a especificação, sozinha, consegue sustentar o desenvolvimento.

### Uso mínimo de skills como apoio de processo
A única camada adicional mantida é o uso de skills para orientar a produção dos artefatos. Uma skill atua como PRD Writer e outra como Spec Writer, cada uma especializada em gerar documentos para a feature em questão. Essa separação reduz ambiguidade na autoria dos artefatos e ajuda a manter consistência entre requisito, especificação técnica e plano de execução. Mesmo que no futuro essas responsabilidades possam ser consolidadas, a divisão atual explicita o papel de cada tipo de documento.

### Fase 1: PRD, especificação técnica e plano por fase
A primeira fase produz três saídas por etapa de implementação: um PRD, uma especificação técnica e um plano de desenvolvimento. O PRD organiza o que precisa ser construído em termos de produto, enquanto a especificação técnica traduz isso para decisões implementáveis; o plano, por sua vez, ordena a execução. Em SDD, esses artefatos funcionam melhor quando são gerados por feature ou por fase, porque preservam contexto local e reduzem contradições. O ganho não está apenas em documentar, mas em criar uma base reutilizável para orientar novas interações com o agente.

### Racional da skill em vez de execução cega
Gerar um PRD com um único comando é possível, mas ensina pouco sobre o mecanismo que sustenta a qualidade do resultado. O ponto relevante é entender o racional da skill: como o prompt é estruturado e como partes da especificação são conectadas às features que surgem ao longo do desenvolvimento. Esse entendimento permite adaptar skills de terceiros, criar skills próprias e diagnosticar por que um artefato ficou bom ou ruim. Sem esse nível de leitura, o processo vira apenas consumo de automação.

### Fase 2: documento de estado do desenvolvimento
A segunda fase adiciona um documento voltado ao controle de estado do processo. Ele pode se parecer com uma lista de tarefas, mas sua função principal não é microgerenciar a implementação; sua função é registrar onde o fluxo parou, o que já foi feito, o que ainda falta e o que está ou não funcionando. Esse tipo de artefato é valioso porque preserva continuidade entre sessões e reduz perda de contexto operacional. Em projetos conduzidos por agente, estado explícito costuma ser mais importante do que detalhamento excessivo.

### Granularidade de tarefas e capacidade do modelo
Listas extremamente granulares eram mais necessárias quando os modelos erravam com facilidade sem instruções passo a passo. Com modelos mais fortes, detalhar demais pode reduzir a autonomia útil do agente e limitar soluções melhores que ele encontraria sozinho. Por isso, a granularidade ideal tende a diminuir conforme a capacidade do modelo aumenta. Ainda assim, essa decisão continua dependente do modelo usado: agentes menos capazes exigem mais decomposição e mais guia explícito.

### Fase 3: dependências e desenvolvimento paralelo
A terceira fase introduz trabalho paralelo entre fases de desenvolvimento que já possuem dependências suficientemente claras. Retomando a evolução sequencial das features, o próximo passo é abrir múltiplas worktrees e desenvolver partes distintas do sistema ao mesmo tempo. Isso aumenta throughput, mas exige que a especificação deixe explícito o que cada frente pode assumir sobre as demais. Sem esse alinhamento, o paralelismo só desloca o problema para o merge.

### Git worktrees, merge e resolução de conflitos
Git worktrees permitem manter múltiplos diretórios de trabalho ligados ao mesmo repositório, cada um associado a uma branch ou contexto de implementação. Esse arranjo viabiliza que features avancem em paralelo até serem integradas na main por merge. Conflitos continuam existindo, mas passam a ser tratados como parte normal da integração, inclusive com apoio da IA para resolução. O requisito para isso funcionar não é ausência de conflito, e sim especificações suficientemente consistentes para que as mudanças conversem entre si.

### Especificação versus harness no controle do agente
Quando a granularidade do documento aumenta para guiar demais o agente, a especificação começa a se aproximar do papel de harness. Essa fronteira importa porque nem toda instrução documental é requisito do sistema; parte dela pode ser apenas mecanismo de controle de execução. A decisão correta depende do equilíbrio entre autonomia do modelo, previsibilidade desejada e maturidade do ambiente. Em SDD, distinguir essas camadas evita confundir documentação do produto com infraestrutura de condução do agente.

## Transcrição

**[00:01]** Bom pessoal, então para que a gente consiga entender o que nós vamos fazer, porque a gente não vai ficar aqui só na teoria, a gente vai desenvolver as coisas, mas para que a gente consiga entender o que a gente vai fazer vai ser o seguinte, a gente vai fazer alguns exemplos práticos de um projeto, e esse exemplo vai ter algumas fases incrementais onde a gente vai adicionar alguns documentos, algumas especificações. para que nós possamos fazer com que o agente ali desenvolva o software. Porém, vai ter um detalhe aqui nesses nossos exemplos. Nós vamos ter aqui zero guidance. A gente não vai ter custom harness. Ou seja, eu vou colocar o mínimo do mínimo de instrução, sei lá, no Cloud MD, no Agents MD. Eu não vou...

**[00:53]** ficar colocando detalhes de como subir servidor, de como descer servidor, a não ser que realmente o ambiente não esteja funcionando ou com algum problema muito grande. Mas, basicamente, eu vou dar para ferramentas zero ali. Ou seja, eu não vou criar em volta do nosso sistema, em volta do agente, recursos para facilitar a vida dele, para ele criar o software da forma como ele quer. A única coisa que eu vou fazer, eu vou pedir para ele utilizar uma skill, pelo menos para ele ter uma guideline de boas práticas para desenvolver o projeto. Apenas isso que a gente vai fazer. E para isso, nós vamos separar isso em algumas fases aqui. A primeira fase vai ser o quê? A gente vai fazer a geração de um PRD, que é um Product Requirement Document.

**[01:43]** E esse PRD vai ter diversas fases de implementação. Certo? Também, o que a gente vai fazer? A gente vai gerar uma especificação técnica para cada fase. E a gente vai gerar um plano de desenvolvimento para cada fase. Então, para isso, eu tenho aqui duas skills. Provavelmente, ali no futuro, eu vou consolidar para uma skill só que faz todas as coisas, mas, de qualquer forma, eu tenho uma skill que é um PRD Writer e eu tenho uma outra skill aqui com um Spec Writer para a gente fazer a geração do PRD. e a geração da especificação, tá? Por feature que a gente vai trabalhar. Então, esse aqui é o grande ponto. Agora, o que eu não quero aqui nesse capítulo é que eu simplesmente dê um comando e a gente vai gerar o PRD, tá?

**[02:37]** Por quê? Porque seria muito fácil, né? E eu acho que seria muito raso simplesmente trazer isso pra vocês no curso. Então, eu vou mostrar pra você... qual foi o racional que eu utilizei para fazer essa skill, para que quando você for utilizá-la, utilizar uma skill de terceiro, ou fazer a sua própria skill e etc., o que acontece? Você consegue entender alguns conceitos básicos, porque isso envolve prompt, mas principalmente a forma de como você integra Partes da sua especificação com as features que... Vão sendo geradas. A segunda fase aqui que a gente vai fazer é que, Além de eu ter esses documentos, Eu também vou ter um documento para o controle do Estado do processo de desenvolvimento de forma mais granular.

**[03:34]** Ou seja, eu vou gerar como se fosse uma lista de tarefas, Mas essa lista de tarefas tem um objetivo bem importante, Que é realmente a gente saber aonde... que o processo parou. E por que eu estou dizendo isso? Porque antigamente nós tínhamos que Fazer listas de tarefas muito granulares, Com detalhe por detalhe do que o agente tem que fazer, Porque senão ele não ia fazer certo. Porém, agora, os modelos mais modernos, eles estão muito bons. E muitas vezes, Colocar uma granularidade muito grande de Tarefas vai limitar o potencial do agente Fazer coisas melhores e não ficarem limitadas somente com um monte de checkbox. Então, Cada dia a mais, eu acredito que lista de tarefas do que a IA vai ter que fazer, Elas vão ser cada vez menores, porque os modelos estão ficando ali cada vez...

**[04:38]** Ali mais inteligentes, vamos dizer assim. Mas de qualquer forma, essa parte de tarefas, Ela vai servir muito mais como um documento de estado, tá? Da onde parou, O que foi feito e o que ainda não feito, O que tá funcionando e o que não tá funcionando, Tá? Então essa vai ser a nossa fase 2. E a nossa fase 3, Que na minha opinião é uma das fases mais legais e é o Que vai mais mudar o seu jogo no dia a dia, tá? Que é conseguir trabalhar com dependência entre As fases de desenvolvimento em paralelo. O que significa? Que após eu desenvolver determinadas fases, A gente vai ter a possibilidade de trabalhar em fases de forma simultânea. Ou seja, a gente vai criar e trabalhar com diversas work trees, Git work trees, e a gente consegue desenvolver features em paralelo.

**[05:30]** Quando a gente fizer um merge ali na main, por exemplo, o que que... Isso vai acontecer no final das contas, Nós vamos poder jogar isso na main, eventualmente, claro, A gente vai encontrar conflitos, a Yala vai ser capaz de resolver esses conflitos, Mas as nossas features vão estar falando ali e funcionando. Então, essa aqui é a nossa ideia. Então, A ideia aqui desse nosso capítulo, dessa parte do nosso curso, É que a gente consiga desenvolver um sistema... Esse sistema vai ter as especificações, A gente vai desenvolver algumas features de forma mais sequencial e ao longo Do tempo nós vamos ter também o processo de desenvolvimento trabalhando em paralelo. Esse documento aqui onde a gente gera para trabalhar com estado, ele é interessante, Mas novamente o que eu queria deixar aqui para você muito claro é, Ele vai servir muito mais aqui para a gente guardar O estado de como que as coisas estão.

**[06:30]** Do que necessariamente ficar com um checkbox de muitos itens por item. Eu não quero trabalhar tanto assim. Cada dia mais que eu vejo os modelos evoluindo, mais eu vejo que a granularidade tem que ser menor. Por outro lado, dependendo do modelo que você for utilizar, sim, você vai precisar ter mais granularidade para conseguir guiar melhor o agente. E aí a gente vai entrar, a gente entra naquele ponto. Até que ponto a especificação... muda o comportamento do agente, ou seja, acaba entrando um pouco na parte de harness. Beleza? Então, essa aqui é a nossa ideia principal e vamos nessa porque a gente vai falar sobre o PRD Writer aqui para vocês.

---

← [Limites de SDD com Harness](../m02-sdd-fundamentos/fc09-m02-a04-limites-de-sdd-com-harness.md) · [Entendimento da estrutura da Skill de PRD](../m02-sdd-fundamentos/fc09-m02-a06-entendimento-da-estrutura-da-skill-de-prd.md) →
