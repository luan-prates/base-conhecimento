---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Introdução a Engenharia de Prompt"
aula: 6
titulo: "Implementação"
duracao: "06:05"
status: transcrita
conteudo_id: 15945
video_id: "c78e12e1-7f59-40d3-86b6-eaf6bfcb42c3"
temas: []
---

# Implementação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Introdução a Engenharia de Prompt](f430-m02-introducao-a-engenharia-de-prompt.md)

← [Exemplo Pratico de um ADR Generator](../m02-introducao-a-engenharia-de-prompt/f430-m02-a05-exemplo-pratico-de-um-adr-generator.md) · [Gerador de contexto](../m02-introducao-a-engenharia-de-prompt/f430-m02-a07-gerador-de-contexto.md) →

## Resumo da plataforma

### Implementação como processo guiado por prompt
Implementação com IA produz resultados melhores quando deixa de ser um pedido solto e passa a seguir um processo de engenharia. Retomando o uso de documentação e contexto já estabelecido, a etapa de implementação exige decompor o trabalho em decisões operacionais explícitas. O ganho não está apenas em gerar código, mas em orientar como a IA deve raciocinar, executar e validar cada parte da solução.

### Exploração de problemas e ideias
Exploração é o uso da IA para investigar caminhos de solução antes de codificar. Perguntas rasas tendem a produzir respostas rasas; prompts específicos ampliam a capacidade de levantar alternativas, riscos e insights úteis para a implementação. Isso melhora a qualidade técnica da solução porque reduz a chance de seguir a primeira ideia aceitável sem examinar opções.

### Contextualização aplicada à implementação
Contextualizar o problema continua sendo um dos ativos mais fortes do desenvolvimento assistido por IA. Quando a feature, o projeto ou a restrição são descritos com precisão — inclusive por meio de documentos já produzidos — a IA passa a operar sobre o cenário real, e não sobre suposições genéricas. Essa camada prepara o terreno para transformar contexto amplo em execução controlada.

### Plano de ação e to-do list para IA
Uma IA implementa melhor quando recebe um plano de ação claro, com etapas explícitas e ordem de execução definida. A to-do list funciona como mecanismo de memória operacional: ela reduz perda de foco, evita que correções locais destruam partes anteriores e mantém consistência ao longo da implementação. Sem esse plano, a interação tende a virar um ciclo de remendos, regressões e esquecimento do objetivo original.

### Tarefas e subtarefas com especificação própria
Um contexto grande precisa ser quebrado em tarefas, e cada tarefa pode exigir subtarefas menores com instruções próprias. Essa decomposição importa porque a IA não lida bem com objetivos amplos demais sem estrutura intermediária. Quando cada unidade de trabalho tem sua própria especificação, a execução fica mais previsível, auditável e aderente ao que realmente precisa ser construído.

### Workflow de desenvolvimento com IA
Workflow é a sequência operacional que define como a IA participa do desenvolvimento junto com o programador. Essa sequência pode incluir gerar testes, implementar código, rodar testes novamente, atualizar documentação, solicitar validação humana, fazer commit e abrir pull request. O prompt deixa de dizer apenas “o que fazer” e passa a definir “em que ordem fazer”, o que transforma a IA em parte de um fluxo repetível.

### Rules em IDEs
Rules são regras explícitas que a IA deve seguir durante a implementação. Em algumas IDEs, essas regras podem ser mantidas em arquivos ou pastas específicas para orientar estilo, restrições técnicas, convenções e comportamento esperado. Isso padroniza a atuação da IA e reduz respostas incompatíveis com o processo ou com os padrões da equipe.

### Testing orientado por instruções
Testing com IA fica mais efetivo quando a instrução define como testar, e não apenas que testes devem existir. Na implementação assistida, a IA pode ser orientada a gerar testes antes, executar novamente após mudanças e usar o resultado como critério de continuidade do fluxo. O valor está em integrar teste ao processo de construção, em vez de tratá-lo como etapa opcional ou superficial.

### Debugging guiado por instruções
Debugging com IA melhora quando o desenvolvedor define um procedimento de investigação. Em vez de pedir genericamente para “achar o erro”, a instrução pode exigir verificação de alternativas, raciocínio passo a passo e continuidade da análise até encontrar a causa do problema. Isso reduz interrupções desnecessárias e força a IA a seguir uma estratégia de depuração mais disciplinada.

### Refactoring, performance e benchmarks
A mesma lógica de prompts estruturados se estende a refactoring, análise de performance e benchmarks. Benchmarks entram como caso de uso porque permitem orientar a IA a medir, comparar e validar impacto técnico, em vez de apenas sugerir otimizações abstratas. Commit e pull request também podem fazer parte desse fluxo, consolidando a implementação como processo completo e não apenas geração de código.

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, eu mostrei para vocês um pouco como que a gente consegue, por exemplo, gerar uma ADR utilizando IA, mas o grande foco ali basicamente é mostrar o quão um prompt pode ser poderoso para que a gente consiga gerar uma ADR e conseguir ter esse tipo de resultado. Então, a gente vai para um outro capítulo, uma outra utilização aqui de A, que é a parte de implementação. Pessoal, toda vez que eu estou passando por esses pontos, onde eu falo documentação e design docs, implementação, isso, na minha opinião, é uma espécie de um framework que eu utilizo para desenvolver software, do início ao fim, pensando em engenharia de software de forma geral.

**[00:49]** Então, quando eu estou falando em documentação, é porque documentação é importante no processo de desenvolvimento de software. Quando eu estou falando em implementação, também é porque implementação faz parte do desenvolvimento de processos de software. E você vai perceber que para você trabalhar com o desenvolvimento de software, trabalhando com IA, você precisa entender cada um desses pontos. Desde a documentação à implementação. E a implementação, a gente entra em aspectos extremamente específicos. Por exemplo, exploração. Trabalhar com prompts específicos vai me ajudar a explorar problemas e ideias, me dar ideias ou insights, pra que eu consiga implementar melhor aquela solução. Afinal de contas, a gente não sabe de tudo, mas ficar fazendo perguntinhas de forma rasa, às vezes, pra um GPT da vida, não vai conseguir mudar o jogo pra você, numa solução que você precisa. Mas, se você souber explorar, ter prompts corret vida, não vai conseguir mudar o jogo pra você numa solução que você precisa. Mas, se você souber explorar, ter prompts corretos, você vai perceber o poder que você tem nisso no processo de desenvolvimento.

**[01:54]** Contextualização, pessoal. Um dos ativos mais fortes que você tem na hora que você tá desenvolvendo um projeto, uma feature, qualquer coisa desse tipo, é você contextualizar o problema que você tem, tanto para deixar mais claro para você o que você quer desenvolver, mas ao mesmo tempo, novamente, você tendo, por exemplo, um documento de contextualização, a IA pode ler esse documento e entender o contexto daquilo que você está falando. Novamente, a gente volta a falar de intenção. Então, com promptes corretos, você consegue gerar contextualização. Tarefas e plano de ação. Uma das coisas que mais fazem, mais faz desenvolvedor sofrer, passar raiva, ter crise de ansiedade com IA, é pelo fato de não entender que uma IA vai conseguir desenvolver bem o software se você criar tarefas e planos de ação claríssimos.

**[02:52]** Ela precisa de um to-do list. Se ela não tem um to-do list pra resolver determinado problema, ela vai começar a desenvolver, depois você fala pra ela corrigir aquele bug que ela deixou pra trás, daí ela corrige, daí para de funcionar ou quando ela corrige, ela já esqueceu o que ela tava fazendo antes e fica perdido então, a parte de plano de ação e tarefas é um dos pilares mais fortes que você tem pra você manter consistência no desenvolvimento, o grande ponto é como que eu pego um contexto gigante e consigo pegar esse contexto transformar num plano de ação e baseado nesse plano de ação ter tarefas e baseado nessas tarefas terem subtarefas e cada uma dessas tarefas e subtarefas tem a sua própria especificação pra que a IA entenda aquela tarefa e entenda a especificação daquela tarefa pra você desenvolver isso você também consegue fazer trabalhando com prompts.

**[03:45]** Workflow, como que a IA vai desenvolver junto com você. Ela primeiro vai desenvolver testes, depois ela vai programar, depois ela vai rodar teste de novo, depois disso ela vai atualizar a documentação, fazer um commit, depois criar uma pull request e subir lá no GitHub. Isso aí é um workflow, tá? Ou ela vai desenvolver o código, vai fazer os testes, vai pedir pra você conferir, você conferiu, deu um ok, ela faz o commit. Então, o workflow você vai definir, mas o prompt é exatamente a peça-chave pra ela trabalhar dessa forma. E a parte de rules, que são regras, é exatamente a peça-chave para ela trabalhar dessa forma. E a parte de rules, que são regras, é exatamente a mesma coisa, pessoal. Ou seja, eu quero que ela siga determinadas regras.

**[04:32]** Tem IDEs hoje em dia que você tem uma pastinha de rules que você coloca que eventualmente a IA vai ler e ela vai tentar seguir aquelas regras, tá? Testing, né? Como que eu posso pedir para uma IA testar a minha aplicação da forma mais efetiva possível. Debugging, né? Debugar, depurar código pedindo para uma IA também muda completamente a forma. Se eu falar, tente descobrir um erro ou da forma como eu consigo trabalhar, eu falo, olha, você vai ter que verificar essas alternativas, você vai ter que verificar essas alternativas, você vai ter que pensar passo a passo isso, você vai ter que trabalhar assim e assim assado pra você descobrir o problema. Enquanto você não descobrir, você ainda continua fazendo sem ficar me perguntando toda hora. Então, isso dá pra fazer.

**[05:18]** Refactoring, análise de performance, benchmarks, commit, requests, tudo que tem a ver com implementação, você consegue aumentar absurdamente seus resultados com IA. O grande ponto é você consegue apenas fazer isso se você estiver trabalhando com prompts. Galera, perceba que hoje em dia trabalhar com IA tem muito a ver obviamente com o seu lado técnico, a sua capacidade como desenvolvedor mas grande parte dessa capacidade técnica é exatamente a feita quando você trabalha com cocriação vamos dizer assim com IA através de prompts que vão mudar o comportamento da sua inteligência artificial

---

← [Exemplo Pratico de um ADR Generator](../m02-introducao-a-engenharia-de-prompt/f430-m02-a05-exemplo-pratico-de-um-adr-generator.md) · [Gerador de contexto](../m02-introducao-a-engenharia-de-prompt/f430-m02-a07-gerador-de-contexto.md) →
