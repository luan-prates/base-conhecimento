---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 7
titulo: "Skill de implementação"
duracao: "08:12"
status: transcrita
conteudo_id: 17796
video_id: "95a881cb-39cb-4de9-881b-962b6a9eb99e"
temas: []
---

# Skill de implementação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Guidance mínima no CLAUDE.md](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a06-guidance-minima-no-claude-md.md) · [Entendendo o prompt da Skill](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a08-entendendo-o-prompt-da-skill.md) →

## Resumo da plataforma

### Padronização da skill de implementação
Trabalhar com agentes em paralelo exige uma forma estável de pedir execução. A skill `implement` cria esse mínimo de padronização ao definir entradas obrigatórias e uma sequência operacional previsível. Isso reduz prompts improvisados, evita variações desnecessárias entre execuções e torna o comportamento do agente mais auditável. A flexibilidade continua existindo, mas dentro de um formato controlado.

### Entradas obrigatórias e overrides opcionais
A skill precisa, no mínimo, do ID da feature e do folder onde ela será executada. Esses dados conectam a execução ao escopo correto e evitam que o agente implemente algo fora do contexto esperado. Os overrides opcionais servem para sobrescrever o comportamento padrão em casos específicos, como pedir uma credencial durante a execução ou alterar a forma de testar uma feature. Isso evita que o comando fique engessado sem abrir mão de consistência.

### Leitura de contexto antes de implementar
Antes de gerar código, o agente precisa localizar `spec.md`, `plan.md` e `prd`, além de interpretar o contexto do sistema e aplicar os overrides recebidos. Retomando o fluxo de features e dependências já estabelecido, essa etapa transforma a especificação em instrução operacional. O objetivo não é apenas “ler arquivos”, mas alinhar a implementação ao plano real daquela feature. Sem essa preparação, o agente tende a agir com contexto incompleto.

### Preflight dependency check
O preflight dependency check verifica as dependências da feature em relação ao que já existe no projeto e às demais features ao redor. Lembra do grafo de dependências e das waves de implementação? Aqui esse conhecimento vira uma checagem prática antes de codificar. Essa validação aumenta a awareness do agente sobre o ambiente e reduz o risco de implementar algo incompatível com o estado atual do sistema.

### Loop de implementação e validação
A execução ocorre em ciclo: implementar, validar e repetir se necessário. A validação inclui os mecanismos disponíveis no ambiente, como linter, type check e testes, sem acoplar a skill a uma stack específica. Essa escolha mantém a skill reutilizável em projetos diferentes, desde que o ambiente exponha formas objetivas de verificação. O loop só avança quando a etapa atual produz um resultado validado.

### Commits por grupo de fases
Cada grupo de fases concluído no plano deve gerar um commit. Retomando o stage breakdown já definido no planejamento, o commit deixa de ser apenas versionamento e passa a funcionar como checkpoint operacional. Isso preserva progresso bom quando uma etapa posterior degrada a implementação e melhora a capacidade de rollback. Em fluxos com agentes, granularidade lógica de commit é mecanismo de segurança, não detalhe de higiene.

### Git como estado operacional do agente
Neste ponto do workflow, o estado explícito da execução ainda não está sendo mantido fora do repositório. Por isso, o Git se torna a principal fonte de estado disponível para o agente: histórico, descrição dos commits e diffs mostram o que já foi feito e o que mudou por último. Como os modelos conseguem inspecionar essas alterações, commits frequentes também ajudam o próprio agente a retomar contexto entre iterações. O repositório deixa de ser só armazenamento de código e passa a ser memória operacional.

### Verificação final e critérios de aceitação
Depois de concluir a implementação, a execução precisa rodar a suíte inteira de testes e revalidar os critérios de aceitação. Essa etapa impede que uma feature “aparentemente pronta” seja entregue sem confirmação global de integridade. Retomando a lógica de cross-feature validation já discutida, a implementação só fecha quando o comportamento esperado continua verdadeiro no sistema como um todo. Validar apenas a etapa local não é suficiente.

### Relatório final e registro de desvios
O relatório final deve listar o que foi concluído, o que não foi concluído e quais desvios ocorreram em relação à especificação. Desvio é a diferença entre o que foi pedido e a forma como a solução acabou sendo implementada, mesmo quando a feature funciona. Registrar isso é essencial porque pequenas divergências acumuladas degradam a arquitetura ao longo do tempo. Sem esse registro, a erosão arquitetural acontece de forma silenciosa.

### Hard fail e soft fail
Hard fail ocorre quando a execução é bloqueada por ausência real de informação, acesso ou ferramenta, como falta de chave da OpenAI ou impossibilidade de conexão com um CRM. Nesses casos, o agente não falha por incapacidade técnica de implementação, mas por impossibilidade objetiva do ambiente. Soft fail é diferente: a implementação avança, mas alguma parte do processo, como um modo específico de teste, não pôde ser concluída. Essa distinção melhora o diagnóstico do resultado e evita tratar impedimento absoluto e limitação parcial como se fossem o mesmo problema.

## Transcrição

**[00:00]** Bom, pessoal, como eu falei para vocês, para a gente não começar agora a, não vamos dizer assim, avacalhar no nosso prompt, para pedir para o nosso agente fazer alguma coisa para a gente, principalmente para trabalhar em paralelo, eu preciso de pelo menos um mínimo de padronização da forma como eu vou pedir. E também um pouco de, como que eu posso dizer, organização e passos que são importantes na hora que ele vai desenvolver. É uma skill muito simples, mas ela tem alguns aspectos ali importantes para que você consiga ter em mente que a gente fez de forma intencional, baseado, vamos dizer, nesse, entre aspas, framework que nós temos. Então, ela é chamada de implement, ela vai ser rodada, a gente pode rodar ela como um slash command, dependendo da plataforma, ou você pode escrever em linguagem natural.

**[00:57]** O grande ponto que ela precisa é o seguinte, Ela precisa saber qual é o ID da feature que eu estou desenvolvendo, qual é o folder, obviamente, e alguns, como eu posso dizer, overrides opcionais. O que significa? Significa que eu quis deixar essa feature, essa skill, o mais livre possível. Por quê? Quando você cria um comando, mais que o nome que você queira chamar, um prompt que você vai pegar, copiar e colar, muitas vezes isso acaba sendo engessado. Então, quando eu coloco overrides opcionais, significa que eu posso dar instruções adicionais que podem sobrescrever o comportamento padrão. Por exemplo, na hora que ele for desenvolver, eu quero que ele pare e me pergunte a chave da OpenAI.

**[01:48]** Ah, eu quero que nessa feature, na hora que ele for implementar, ele faça os testes de uma outra forma. Então, eu posso pedir algo a mais. Então, o que acontece? Tem o passo 1 a passo 3, porque você vai ter acesso a esse prompt de qualquer forma, a essa skill, mas para a gente não ficar lendo muito aqui, depois a gente vai dar uma passada por ela. Mas, basicamente, do passo 1 ao 3, ele vai resolver o quê? Ele vai falar que... Você vai precisar procurar um arquivo spec.md, um pleno.md, ler o arquivo prd, entender o contexto do sistema ali e aplicar os overrides, ou seja, tudo aquilo que eu falei para ele substituir e poder mudar o comportamento na hora que eu queira. Aí, o que acontece?

**[02:35]** Tem o outro ponto aqui que é chamado de Preflight, Dependency Check. Ele vai olhar ali baseado em todas as dependências que essa feature tem em volta de tudo que já foi criado e de todas as outras features que existem e coisas desse tipo. Então, isso para ele é importante, ele ter um pouco mais de awareness do ambiente que ele está rodando. E aí, a gente entra na parte realmente de execução. Como é que vai funcionar essa fase de execução aqui? Vai ser um loop. Então, vai ser assim, ele vai implementar o código, aí ele vai cair para a parte de validação. Ou seja, ele vai rodar linter, type check, vai rodar os testes, ou seja, o que nesse caso o nosso ambiente tem para ele conseguir testar. Eu não fui um cara extremamente específico porque eu não fiquei focando apenas na stack. E daí, se der tudo certo, ele vai fazer o commit e vai voltar para uma nova fase aqui.

**[03:27]** Obviamente, se não der certo, ele vai implementar novamente. Eu não quis deixar esse... esse diagrama cheio de ramificações. Se não der certo, volta para essa fase. Se isso, se naquilo e etc. Eu não quis deixar isso dessa forma. Mas a ideia é o seguinte, que cada fase do desenvolvimento, lembra? A gente tem no nosso plano fase 1, o stage 1, que tem ali a parte 1, 2, 3, 4. Cada grupo de fases que ele terminar vai ser um commit. Isso é muito importante. Por quê? Porque muitas vezes ele consegue fazer com muito sucesso uma determinada fase e daí, quando ele vai para a próxima, aí ela pode fazer besteira. E aí você acaba perdendo o tracking do que foi feito e também perdendo aquilo que ela fez de bom.

**[04:19]** Uma das coisas que os modelos hoje em dia são cada vez melhores é que eles conseguem olhar o histórico do Git para entender o que foi feito. E não só olhar a descrição do que está no repositório do Git, ele consegue também olhar os diffs para entender o que já foi feito e do que ele precisa modificar baseado nas últimas alterações. Então, tem muita gente que tem aflição de pedir para o agente ficar comitando automaticamente, mas na realidade, essa é a maior parte de segurança que você tem. Na hora que você for trabalhar, porque quanto mais entre as suas commits lógicas, obviamente, que ele for fazer, isso vai ajudar tanto você, vai dar segurança de caso faça alguma besteira, você consegue voltar, mas vai ajudar o agente a entender o estado anterior na hora que ele for trabalhar, principalmente quando a gente for falar de estado do nosso projeto.

**[05:13]** Não sei se você percebeu, mas até agora a gente não mantém o estado, né? Ou seja, a gente fala para executar uma feature... mas a gente não está ali falando especificamente o que ele já fez, o que ele não fez. Então, lembre-se disso, que nesse momento a gente não está trabalhando com estado, o maior estado que ele tem nesse momento é o Git. Depois que ele terminar a implementação, eu forço ele a fazer uma verificação final. Qual é essa verificação final? Rodar a suíte inteira de testes e fazer uma rechecagem nos critérios de aceitação. E depois disso, ele vai trazer para mim um relatório final. Esse relatório final aqui, pra mim, ele é importante em alguns aspectos, tá? Nesse relatório final, eu vou pedir para ele trazer o que ele conseguiu fazer, o que ele não conseguiu fazer, os desvios que ele teve no meio do processo.

**[06:04]** Como assim desvio? Às vezes a especificação pedia pra ele fazer alguma coisa, e ele fez, mas ele fez de uma forma um pouco diferente. Então ele vai colocar o que ele fez de forma diferente. É importante a gente entender esses desvios, porque são esses tipos de desvio que ao longo do tempo vão fazendo com que a arquitetura do seu software vá se degradando pelo fato de que hoje desviou um pouquinho aqui, depois ali, e depois perto da arquitetura original, das suas instruções originais, de como você tinha organizado o sistema, você vai ver que o seu sistema cada vez está indo muito mais longe em relação a isso. Então, pedir para ele trazer essas informações é importante. Tem uma outra coisa aqui também que é interessante você entender. São conceitos de hard e soft fail, tá?

**[06:55]** Então eu vou colocar aqui pra você, ó. Hard fail, tá? E soft fail. Quais são esses conceitos aqui de soft e hard fail? O hard fail é quando ele realmente não consegue fazer algo pelo fato de ele não... ter a informação, ou ele não ter ferramenta, ou ele não conseguir realmente trabalhar com aquilo. Vou dar um exemplo. Imagina que eu estou pedindo para ele fazer os testes com a OpenAI e ele não tem a chave. Ou seja, isso pode ser um hard fail. Ah, eu preciso que ele se conecte com o meu CRM e ele não consegue se conectar. É um hard fail, porque não tem como ele conseguir fazer como se qualquer outro melhor desenvolvedor do mundo também não conseguisse. Então, é importante a gente saber esse hard fail. Agora, o soft fail, ele, na realidade, é eu não consegui fazer, mas existiu uma possibilidade.

**[07:54]** Eu tentei testar daquela forma e eu não consegui testar daquele jeito por algum impedimento. Mas a feature foi desenvolvida de alguma forma. Então, isso aí é importante. E no próximo vídeo, eu vou mostrar para vocês como que nós criamos e estruturamos esse prompt. Então, vamos nessa.

---

← [Guidance mínima no CLAUDE.md](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a06-guidance-minima-no-claude-md.md) · [Entendendo o prompt da Skill](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a08-entendendo-o-prompt-da-skill.md) →
