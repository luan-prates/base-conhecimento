---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 17
titulo: "Gestão da janela de contexto"
duracao: "06:45"
status: transcrita
conteudo_id: 17720
video_id: "fcd0a979-6664-45ca-b16c-7ce6c1faea24"
temas: []
---

# Gestão da janela de contexto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Revisão do planejamento de implementação da fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a16-revisao-do-planejamento-de-implementacao-da-fase.md) · [Porque deveríamos ter uma SKILL de implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a18-porque-deveriamos-ter-uma-skill-de-implementacao.md) →

## Resumo da plataforma

### Janela de contexto como restrição operacional
A janela de contexto deixa de ser um detalhe técnico e passa a ser uma restrição de execução quando a implementação é longa, envolve testes e acumula muitos arquivos e decisões intermediárias. Retomando o planejamento da fase 2, o problema não está só no número de `Step Implementations`, mas no volume combinado de instruções, código gerado, correções e tentativas de teste. Quando esse acúmulo cresce demais, a IA continua respondendo, mas com perda progressiva de qualidade. Por isso, decidir quanto executar por sessão é parte da implementação, não apenas da operação da ferramenta.

### Não subestimar o plano de implementação
Um plano aparentemente simples, como cadastro com confirmação de e-mail, pode esconder muitas ações técnicas, dependências e validações. Isso já tinha aparecido no planejamento otimizado; o ponto novo aqui é o efeito direto dessa complexidade sobre o consumo de contexto durante a execução. Um arquivo longo com várias `Technical Actions` e testes tende a expandir rapidamente a sessão, porque cada tentativa, erro e ajuste também ocupa tokens. A consequência prática é que “implementar tudo” vira uma estratégia ruim mesmo quando o escopo parece controlado.

### Degradação antes do limite máximo
O limite nominal de tokens não representa a faixa segura de trabalho. A eficiência do modelo começa a cair bem antes do esgotamento total da janela, e um sinal de alerta razoável aparece quando o uso ultrapassa algo em torno de 40%, embora isso varie por modelo. Em percentuais mais altos, como 68%, a sessão já pode estar degradada o suficiente para comprometer decisões, testes e correções. O erro comum é assumir que ainda há espaço porque ainda restam tokens; o que importa é a qualidade residual da janela, não apenas a capacidade bruta restante.

### Compactação exige espaço e não corrige sessão degradada
A compactação não acontece sem custo: o modelo precisa de espaço livre para gerar o resumo que substituirá parte do histórico. Isso significa que deixar a sessão encher demais reduz justamente a margem necessária para compactar com qualidade. Quando a autocompactação acontece tarde, ela pode produzir um resumo fraco, omitindo contexto relevante ou reorganizando mal o histórico. Nessa condição, continuar na mesma sessão pode ser pior do que abrir uma nova.

### Implementar uma unidade por vez
A estratégia mais segura é executar uma tarefa por vez, mesmo que o plano permita agrupar mais de uma `Step Implementation`. Essa granularidade reduz o volume de contexto ativo, facilita a revisão humana e melhora o uso de etapas posteriores como `Simplify`, porque há menos arquivos e menos mudanças concorrendo por atenção. Se o consumo estiver baixo, é possível ampliar um pouco o lote, mas isso deve ser decidido observando a janela real, não por conveniência. O critério é preservar qualidade de implementação e capacidade de revisão.

### Reaproveitar sessão, compactar ou abrir `new`
Gerenciar sessões significa escolher entre continuar a conversa atual, compactá-la ou iniciar uma nova. A compactação é útil quando o histórico ainda está saudável e pode ser resumido sem perda relevante; abrir `new` faz mais sentido quando a sessão já acumulou ruído, correções demais ou degradação perceptível. Uma instrução curta e bem formulada também ajuda a orientar o resumo e reduzir a janela de contexto de forma mais útil. A decisão correta depende menos de preferência pessoal e mais do estado atual da sessão.

### Uso de `fork` como bifurcação controlada
`Fork` cria uma bifurcação da sessão atual, preservando a mesma base de contexto para explorar caminhos diferentes sem destruir o original. A lógica é semelhante à de um repositório Git: várias derivações podem partir do mesmo ponto e seguir estratégias distintas. Neste cenário específico, não há necessidade imediata de usar `fork`, mas entender esse recurso é importante para experimentos paralelos, comparações de abordagem ou validação de alternativas. Ele é uma ferramenta de controle de contexto, não apenas de conveniência.

### Monitoramento contínuo com `/context`
O comando `/context`, já introduzido anteriormente, vira aqui um instrumento de governança da execução. Ele não serve apenas para curiosidade sobre consumo de tokens; serve para detectar antecipadamente a aproximação da faixa de risco. O momento de agir não é quando a IA já começou a errar de forma evidente, mas quando a janela mostra sinais de saturação. Monitorar continuamente evita entrar no estado em que a sessão ainda funciona, porém com baixa confiabilidade.

### Sinais de alerta vêm da janela, não só do output
A pior decisão é esperar erros visíveis no código ou nos testes para só então reagir. A janela de contexto já fornece um indicador anterior ao colapso: quando entra na faixa de alerta, a sessão pode estar perdendo eficiência mesmo antes de produzir falhas óbvias. Isso muda a forma de operar a implementação com IA, porque a prevenção passa a ser baseada em telemetria da sessão. Em vez de corrigir o caos depois, o objetivo é evitar que a sessão chegue a esse ponto.

## Transcrição

**[00:00]** Nesta aula, nós vamos ver como a decisão do que executar na hora de implementar as coisas com IA vai ser crucial para que você tenha um bom resultado. Aqui nós precisamos tomar muita atenção. Nós temos esse plano de implementação da fase 2. Lembra do que eu falei que muitas vezes nós subestimamos os detalhes? Que quando nós olhamos para o planejamento do projeto, Poxa, é uma fase de cadastro. Tem confirmação de e-mail, mas nós temos 13 steps Implementations com arquivo de 687 linhas. Olhando para as Technical Actions, nós temos instalações, algumas criações, mas temos testes. Não podemos subestimar isso aqui.

**[00:50]** E por isso que eu fiz uma execução anterior exatamente com... Esta mensagem apenas. Implemente a fase 2 e crie uma lista de tarefas para que nós possamos acompanhar. Então, eu deixei que ele implementasse até a fase 6, até que ele começou a ratear bastante. Nós podemos ver aqui vários erros que estão acontecendo. Vamos subir aqui. Ele começou a executar os testes, não deu certo, foi mudando algumas coisas, enfim. Nós executamos metade. Quanto de contexto que isso consumiu? Por isso que eu estou reforçando sempre com o Sonnet de 200 mil tokens.

**[01:39]** Ele já consumiu 135 mil. Poxa, mas eu tenho ainda 70, na verdade 65 mil tokens para trabalhar. Isso aqui já é um cenário ruim. Aqui embaixo nós vemos que tem essa parte da... esses símbolos. que é o que ele precisa de tokens para fazer a compactação, porque aí ele vai gerar esse novo conteúdo e vai grudar aqui. Ele precisa desse espaço disponível. Então, nós podemos pensar que nós temos até aqui para que a IA consiga continuar trabalhando, mas a questão é que ela vai perdendo eficiência depois que ela passa ali dos 40%. Isso costuma variar através dos modelos. Você precisa ver...

**[02:30]** Se o modelo vai a partir dos 40, 50 ou 60, isso varia muito. Mas já é um consenso que depois que eu começo a passar dos 40% da janela de contexto, já temos que ligar o sinal de alerta. Então, nós temos que tomar muito cuidado nisso aqui, porque já 68%, nós já temos um Sonnet degradado. Então, implementar tudo de uma vez é um erro. Por quê? As primeiras Step Implementations foram bem implementadas, mas as próximas não vão ser. E aí vai gerar uma série de problemas que nós vamos ter que revisar, perder tempo e ficar rateando várias vezes, interagindo com o YAML várias vezes até fazer essas correções.

**[03:21]** Então, nós poderíamos implementar... três Step Implementations, mas a ideia é que nós possamos implementar uma tarefa por vez para que nós possamos fazer uma boa revisão, passar aquele Simplify e ele tenha um contexto menor para que a revisão não fique muito grande, não tenha muitos arquivos, a revisão que eu estou falando é a revisão humana. E assim nós vamos gerando compactações através... de uma mesma sessão, ou gerando várias sessões para fazer essas implementações. Então, a dinâmica é diferente. Você vai chegar em algum momento e vai fazer um new, ou vai reaproveitar fazendo uma compactação, fazendo compact dessa forma, ou colocando uma frase pertinente para que ele organize melhor esse resumo do que vai ser feito, reduzindo ali a janela de contexto. Temos até a parte do fork.

**[04:23]** Que pode ser utilizada para que você pegue a seção da forma que ela está e crie uma bifurcação dela. Porque você pode fazer forks infinitos. Se eu tenho ali uma base, aí eu faço um fork, a mesma coisa de um repositório do Git. Então, eu tenho fork 1, 2 e 3, todos vão estar baseados nessa base. Nesse cenário que nós estamos aqui, a princípio não temos motivo para usar... O fork, a princípio, mas a questão é entender essas variações. Por isso que eu fico o tempo inteiro rodando barra context, porque eu quero acompanhar o contexto que está sendo utilizado. Você precisa fazer isso sempre. Você cuida como se fosse um bebê. Você coloca a janela de contexto nos seus braços e você tem que cuidar muito bem dela. Quando o bebê chora, você coloca uma mamadeira. Então, aqui, quando ele começa...

**[05:22]** a dar sinais de baixa de desempenho, quando eu estou falando, esses sinais não são nem o que está sendo executado. Quando a gente já vê a janela de contexto que está chegando nessa faixa de alerta, nós não podemos esperar que ele chegue aqui. Se você esperar que ele vai chegar aqui para compactar, porque ele tem o que é chamado de autocompactação. Quando ele chega aqui... ele vai autocompactar, mas aqui já é o cenário do caos total, porque ela já perdeu grande parte da eficiência dela. Não é perder um pouco, ela perdeu grande parte. E às vezes a compactação que é feita é tão ruim que não vale a pena você continuar nessa sessão.

**[06:16]** Então nós temos que fazer esse gerenciamento das sessões de forma saudável. Para que nós possamos ter esses resultados. Então, mesmo nessa etapa de implementação, seria bom não implementar muitas. Recomendação, pelo menos, uma. Se a gente vê que não está gastando muitos tokens, eu posso implementar mais algumas, mas sempre olhando essa janela de contexto.

---

← [Revisão do planejamento de implementação da fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a16-revisao-do-planejamento-de-implementacao-da-fase.md) · [Porque deveríamos ter uma SKILL de implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a18-porque-deveriamos-ter-uma-skill-de-implementacao.md) →
