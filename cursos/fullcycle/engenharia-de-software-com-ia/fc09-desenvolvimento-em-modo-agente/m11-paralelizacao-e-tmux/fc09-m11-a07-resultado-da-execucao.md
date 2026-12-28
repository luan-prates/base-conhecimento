---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Paralelização e tmux"
aula: 7
titulo: "Resultado da execução"
duracao: "04:26"
status: transcrita
conteudo_id: 18052
video_id: "6d638588-5f39-4bb4-b454-5061732d0528"
temas: []
---

# Resultado da execução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Paralelização e tmux](fc09-m11-paralelizacao-e-tmux.md)

← [Trabalhano com multi-sessão na prática](../m11-paralelizacao-e-tmux/fc09-m11-a06-trabalhano-com-multi-sessao-na-pratica.md) · [Considerações finais](../m11-paralelizacao-e-tmux/fc09-m11-a08-consideracoes-finais.md) →

## Resumo da plataforma

### Leitura do resultado consolidado da wave
O resultado final de uma wave mostra quais features foram executadas, quantos ciclos cada uma precisou e qual foi o desfecho operacional da execução. Quando uma feature aparece com apenas um ciclo, a leitura natural é que ela passou por implementação e avaliação sem exigir novas tentativas. Esse resumo reduz a necessidade de inspecionar cada sessão individualmente e concentra a decisão no nível da wave, como já foi estabelecido anteriormente.

### PR criada e limpeza automática do ambiente local
Quando a execução termina com sucesso e uma PR é criada, a skill pode remover automaticamente worktrees e branches locais associados àquela wave. O campo `WorkTree Preserves` vazio indica exatamente esse comportamento: nada precisou ser preservado para inspeção posterior. Essa limpeza existe porque, com o resultado já publicado no GitHub, manter artefatos locais deixa de ser necessário na maioria dos fluxos.

### Preservação de worktrees em caso de falha
Se a execução falha, trava ou não conclui corretamente, a tendência é preservar worktrees para análise posterior, em vez de apagá-las. Isso mantém o estado do ambiente onde o problema ocorreu, o que facilita depuração, revisão de arquivos e retomada manual. Retomando a lógica de consolidação já vista, o valor operacional não está apenas em saber que houve falha, mas em manter evidência suficiente para investigar a causa.

### Overrides, timeout e status operacional
Campos como `overrides applied` e `team timeout` registram ajustes e condições de execução que influenciam o comportamento dos times paralelos. Eles não são o foco principal do resultado, mas ajudam a contextualizar por que uma wave terminou de determinada forma. O dado realmente crítico continua sendo o status consolidado da wave, porque é ele que informa se o fluxo avançou com sucesso, exigiu intervenção ou deixou resíduos para análise.

### Soft fail com `idle stuck cloud TUI`
Um `soft fail` indica uma anomalia operacional que não impediu o sucesso funcional da wave. No caso de `idle stuck cloud TUI`, os times concluíram o trabalho e a PR foi aberta, mas a interface interativa do Cloud não encerrou sozinha ao final do `Implement and Evaluate`. Isso mostra que sucesso de entrega e encerramento limpo de sessão são preocupações relacionadas, porém distintas.

### Encerramento forçado das sessões pelo dispatcher
Quando processos interativos permanecem abertos após a conclusão, o dispatcher pode enviar `/exit` para encerrar cada painel finalizado. Esse mecanismo evita sessões zumbis consumindo terminal, confundindo status ou permanecendo indefinidamente em execução aparente. A coordenação central, já introduzida nas aulas anteriores, aparece aqui como controle de ciclo de vida dos processos, não apenas como disparo inicial da execução.

### Arquivos auxiliares e diretórios temporários da wave
A skill gera arquivos auxiliares para sustentar o dashboard, rastrear status e parametrizar a execução de uma wave específica. O diretório com prefixo como `.wave-<nome>` dentro de `WorkTrees` não representa uma feature de negócio, mas infraestrutura operacional do fluxo. Esses artefatos existem para conectar scripts, estado de execução, portas, serviços e observabilidade em uma estrutura única.

### Papel dos scripts no `Implement Evaluate Tmux`
Dentro do `Implement Evaluate Tmux`, os scripts dão suporte ao dashboard, à inspeção de portas, à visualização de serviços e ao gerenciamento dos times em paralelo. Retomando o uso do tmux já conhecido, a diferença aqui é enxergar que a interface visível depende de uma camada de automação que organiza status e processos por trás dos painéis. O valor da skill não está só em abrir janelas, mas em manter coordenação operacional consistente durante toda a wave.

### Quando paralelizar múltiplas features
Paralelizar várias features não é uma regra universal; é uma escolha que depende da qualidade do planejamento e do grau de independência entre as tarefas. Em projetos com boa decomposição — por exemplo, sob SDD ou outra metodologia que separe bem responsabilidades — executar tudo ao mesmo tempo pode reduzir tempo total e deslocar o esforço humano para revisão posterior. Quando a incerteza é alta ou a feature exige acompanhamento fino, uma execução isolada pode ser mais adequada.

### Ganho de velocidade com revisão consciente e harness
Execução paralela não elimina erro de IA, apenas muda o ponto onde o trabalho humano se concentra. Em vez de microgerenciar cada implementação durante a execução, o fluxo favorece revisar resultados, identificar onde a IA falhou e ajustar o processo iterativamente. Harness forte continua sendo a base dessa estratégia, porque consistência operacional só aparece quando validação, automação e observabilidade sustentam o paralelismo.

## Transcrição

**[00:00]** Bom, pessoal, e aqui está um dos nossos resultados finais. Então, eu pedi para rodar a nossa feature que a gente fez no vídeo anterior. E aqui está o resultado que ele trouxe para a gente. Feature 04, 07, a feature 12. E nós temos aqui quantos ciclos foram executados. Então, aqui mostra um ciclo só, ou seja, provavelmente ele rodou, fez a avaliação e passou de primeira. E aí, em seguida... ele mostra para a gente a PR que foi criada ali para a gente. Aqui está falando Work Tree Preserves, não está falando nenhuma, ou seja, como... funcionou, vamos dizer assim, né? E a gente acabou gerando uma PR, ele já matou ali a nossa WorkTree, os branches, etc. Simplesmente porque a gente já tem uma PR no GitHub. Basicamente é isso aí.

**[00:51]** Eu posso mudar esse comportamento caso eu queira ali na skill. Mas basicamente a ideia é se ele consegue terminar tudo com sucesso, a gente pode subir uma PR e deletar tudo local. Caso ele desse algum problema, não rodasse e etc. provavelmente ele ia trazer aqui para a gente as work trees que não estão trabalhando. E aqui, basicamente, ele mostra aqui overrides applied, o team timeout. Então, basicamente, é uma das coisas mais comuns aqui, mas o importante é a gente conseguir ter o status dessa wave. E aqui, em relação a soft fails, ele falou que teve um idle stuck cloud TUI. Basicamente, ele falou que os três times finalizaram, ou seja, a gente teve um sucesso no final, a PR abrindo e tudo mais, mas o cloud não saiu automaticamente do terminal depois que acabou implementando Evaluate, com o comando que a gente rodou.

**[01:52]** Mas a gente tem ali o teamdriver.sh, ele manteve os status bloqueados ali daqueles arquivos como se estivessem rodando, né? Mas aí o cara principal, né? O nosso dispatcher mandou um barra exit para cada um dos caras que terminaram, né? Do painel. E daí... a gente, basicamente, ele forçou meio que o encerramento dessas sessões para elas não ficarem rodando para sempre ali para a gente. Então, basicamente, isso que ele acabou fazendo. Somente para você não estranhar, aqui são os arquivos que são gerados pela skill para ela acompanhar, porque ele acaba criando um dashboard e os arquivos ali meio que customizados para rodar aquela wave específica. Por isso que dentro de WorkTrees ele criou um .wav, traço o nome da wave aqui para a gente. Mas, basicamente, são... os auxiliares que fazem toda essa mágica acontecer.

**[02:45]** Se a gente for olhar depois dentro da skill com mais calma, você vai perceber que a gente tem aqui o Implement Evaluate Tmux, onde eu tenho as referências, onde a gente tem o status, mas ao mesmo tempo eu tenho os scripts. Esses scripts que vão dar a base para eu ter o dashboard, para eu trabalhar com as portas. Para eu conseguir ver os serviços, os processos que estão rodando, e o camarada que vai organizar, rodar os times, etc. Então, essa que é a ideia principal dessa skill. E eu acho que o ponto mais importante de tudo isso é o quê? É você entender a ideia de paralisação. De múltiplas features ali ao mesmo tempo.

**[03:33]** Você vai querer fazer sempre isso? Não necessariamente. Dependendo do projeto, eu posso dar uma única feature, revisar, fazer as coisas com calma. Mas se você teve um planejamento muito bom... organizando ali, trabalhando com SDD, por exemplo, ou alguma outra metodologia, e você tem várias features para rodar ao mesmo tempo, por que não executar todas ao mesmo tempo e depois sair revisando? A gente sabe que nada vai sair sempre 100% perfeito. Por isso que é importante a gente entender onde que a IA errou, como que a gente pode melhorar e coisas desse tipo. Por outro lado... a gente vai ganhando tempo, a gente vai aprendendo durante as sessões e a gente vai evoluindo o projeto. Novamente, a parte de harness é muito importante para conseguir garantir esse nível de consistência.

---

← [Trabalhano com multi-sessão na prática](../m11-paralelizacao-e-tmux/fc09-m11-a06-trabalhano-com-multi-sessao-na-pratica.md) · [Considerações finais](../m11-paralelizacao-e-tmux/fc09-m11-a08-consideracoes-finais.md) →
