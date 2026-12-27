---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 18
titulo: "Porque deveríamos ter uma SKILL de implementação"
duracao: "06:15"
status: transcrita
conteudo_id: 17721
video_id: "67be3179-c902-48b1-be1a-009f34fccfaf"
temas: []
---

# Porque deveríamos ter uma SKILL de implementação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Gestão da janela de contexto](../m08-projeto-pratico-workflow-base/fc08-m08-a17-gestao-da-janela-de-contexto.md) · [Criando skill de implementação da fase](../m08-projeto-pratico-workflow-base/fc08-m08-a19-criando-skill-de-implementacao-da-fase.md) →

## Resumo da plataforma

### Skill de implementação como definição explícita de workflow
Uma skill de implementação existe para transformar um plano em um processo operacional explícito. O plano já define Step Implementations e Technical Actions, mas isso não garante que o agente vá executar cada etapa com o mesmo critério, na mesma ordem e com as mesmas validações. Sem essa definição, o modelo infere sozinho como implementar, quando testar e quando consolidar mudanças. O problema não é falta de capacidade, e sim falta de contrato de execução.

### O risco de depender da interpretação implícita do modelo
Retomando o uso de Step Implementations já planejados, o agente pode até executar um step, aplicar as ações técnicas e rodar testes logo em seguida. Esse comportamento parece correto, mas pode ser apenas uma consequência da redação usada no plano, não uma regra garantida do workflow. Em outra execução, ou com outro modelo, ele pode implementar vários steps primeiro e deixar todos os testes para o final. Quando isso acontece, os erros se acumulam, o diagnóstico fica mais difuso e o consumo de tokens tende a crescer.

### Padronização entre steps, testes e validações finais
A skill resolve essa ambiguidade ao declarar o que deve acontecer entre os SIs e ao final da fase. Isso inclui, por exemplo, implementar as Technical Actions do step atual, executar os testes pertinentes, verificar se containers necessários estão ativos e só então avançar. No fechamento, a execução pode exigir checagem de tipos em TypeScript, build do NestJS, build de outros projetos e execução completa da suíte de testes. Esse encadeamento reduz retrabalho porque detecta falhas no ponto em que elas são introduzidas.

### Workflow de implementação também cobre operações de engenharia
Implementar uma fase não é apenas editar código. Há decisões operacionais que precisam ser repetíveis, como abrir uma branch com `git checkout -b`, manter convenções de nome e consolidar verificações antes de considerar a fase concluída. Se isso não estiver definido, o agente pode ignorar práticas importantes por não fazerem parte explícita do plano funcional. A skill passa a incluir essas ações como parte do workflow, e não como lembranças ocasionais.

### Terminologia ajuda, mas não substitui instrução formal
O uso da palavra `step` induz o modelo a pensar em execução por etapas, o que ajuda bastante. Ainda assim, essa pista semântica não é suficiente para garantir comportamento estável, porque outro nome ou outra formulação pode levar a uma interpretação diferente. Em sistemas baseados em IA, depender de convenções implícitas é frágil. A skill formaliza a intenção e reduz a variabilidade entre execuções.

### Captura de observações e aprendizado do processo
Uma execução de implementação produz mais do que código: ela gera observações, exceções, correções adicionais e decisões tomadas durante falhas de teste. Sem um workflow que peça esse registro, esse conhecimento se perde entre sessões ou fica dependente de documentação manual. A skill pode exigir um report com resultados, problemas encontrados e inferências úteis para revisão posterior. Isso transforma a execução em insumo para atualizar documentos, regras e o próprio processo de desenvolvimento assistido por IA.

### Incrementalidade e melhoria contínua da execução
Quando o workflow é padronizado, cada execução vira uma oportunidade de refinamento do processo. Se um step exigiu iteração extra, se testes falharam por uma causa recorrente ou se faltou um comando intermediário, isso pode ser incorporado à skill e reaproveitado nas próximas fases. O ganho não está apenas em terminar uma implementação específica, mas em melhorar continuamente a forma como a IA implementa no projeto. A skill, portanto, funciona como um mecanismo de memória operacional versionável.

## Transcrição

**[00:00]** Nesta aula, nós vamos discutir uma skill para fazer a implementação da fase. Mas por que, Luiz, que nós precisamos de mais uma skill para fazer isso? Nós podemos pegar o exemplo da última aula, em que eu mandei executar os step implementations um após o outro. Nós vamos ver que a Yá fez um bom trabalho inicialmente, quando ela começa a fazer... a execução, essa parte que já está aqui, a instalação das dependências, é o step 1, que ele vai instalar libd.jwt, libd.email e etc. Aí nós vamos ver alguns arquivos criados e depois que ele faz a atualização desses arquivos, vamos achar um trecho que ele vai executar os testes. Aqui ele vê que o...

**[01:00]** o container não está rodando, na verdade o do e-mail, ele acaba executando ele também, e depois build limpo, ele faz o build, aí ele roda os testes. Então eu quero mostrar isso aqui justamente porque o procedimento dele foi, ele vai lá e identifica o step implementation, faz a implementação dos technical actions, e roda os testes. Ótimo. E depois vai para a próxima. E assim vai. É esse comportamento que nós queremos que ele faça. Mas a questão é que esse comportamento, ele foi executado agora sim, mas eu posso executá-lo amanhã, e ele implementar as technical actions e querer rodar os testes depois.

**[01:54]** Não está escrito ali para ele, no plano, que nem deveria, que é para ele rodar os testes depois dele fazer a implementação. Por qualquer conveniência, ele pode rodar tudo no final. Então imagina, ele vai descobrir uma série de problemas e vai sair consertando uma série de arquivos, os testes e tudo mais. Então há uma chance grande dele simbolar e até mesmo ficar usando um monte de tokens de forma... O ponto é que nós não definimos como tem que ser feita a implementação. Ele não sabe. Nós estamos pré-julgando.

**[02:41]** Porque quando nós olhamos aqui para o planejamento, tudo tem Step Implementation, Technical Actions, esse aqui não tem testes, esse aqui já tem testes, então ele deveria fazer tudo passo a passo. Mas ele pode ter um entendimento totalmente diferente. Outro modelo pode ter outro entendimento. Nós não sabemos. Se nós não definimos, ele vai fazer da forma que ele quer. Além disso, quando eu comecei a fazer essa implementação, obviamente não era o escopo, mas eu não fiz um git checkout "-b", para fazer a implementação da fase.

**[03:29]** Poderia colocar ali um feature -alf, por exemplo. Isso não foi feito. Não está claro que depois que ele fizer tudo, ele tem que rodar todos os testes, seria bom ele fazer o build do NestJS, build dos outros projetos. Na verdade, até antes do build, fazer a verificação dos tipos do TypeScript para não ficar dando erro. Depois disso pode gerar problemas, bugs, etc. Então, o que eu quero demonstrar aqui é que... Apesar da IA estar executando as coisas de forma correta, foi exatamente por conta principalmente dos termos. Quando eu coloco step, ela sabe que é a etapa, que ela precisa concluir as coisas da etapa, mas às vezes você poderia colocar um outro nome aqui.

**[04:19]** E aí ela poderia ter um entendimento diferente. É assim que funciona. Então, o que eu quero demonstrar é que é muito importante ter uma skill. Porque nós podemos definir esse workflow e ainda ter resultados, observações e mais um monte de outras coisas de toda essa execução. Ela vai ficar padronizada e tudo isso vai servir depois para que nós possamos atualizar os nossos documentos, atualizar o nosso processo. Porque se eu não tiver também uma skill como essa, imagina que para cada... Aqui nós vamos tender a fazer um 'barra new' ou criar uma nova sessão para cada step implementation.

**[05:12]** Às vezes poderíamos executar três. Vamos pôr que seja, tanto faz. Às vezes aqui ele teve que ratear, os testes não passaram, teve algumas coisas que ele teve até que implementar mais. Ele vai ter... esse tipo de inferência e nós vamos armazenar esse conhecimento? Vamos ter esse report? Não, a não ser que nós façamos isso sempre de forma manual. Então, esse workflow aqui é para definir o passo a passo, definir comandos que nós queremos que rodem entre cada SI e também no final, e uma análise de forma geral. Então, podemos definir esse workflow para ter os melhores resultados e sempre ser uma coisa incremental que vai cada vez mais melhorar a execução de A no nosso projeto.

**[06:07]** Então, nós vamos criar essa skill, na verdade ela já está aqui presente numa pasta, eu vou mostrar ela na próxima aula para vocês.

---

← [Gestão da janela de contexto](../m08-projeto-pratico-workflow-base/fc08-m08-a17-gestao-da-janela-de-contexto.md) · [Criando skill de implementação da fase](../m08-projeto-pratico-workflow-base/fc08-m08-a19-criando-skill-de-implementacao-da-fase.md) →
