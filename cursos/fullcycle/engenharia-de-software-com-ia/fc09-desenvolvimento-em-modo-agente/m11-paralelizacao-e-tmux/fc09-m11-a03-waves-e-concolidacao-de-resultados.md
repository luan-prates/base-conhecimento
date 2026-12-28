---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Paralelização e tmux"
aula: 3
titulo: "Waves e concolidação de resultados"
duracao: "08:06"
status: transcrita
conteudo_id: 18048
video_id: "f610076a-864d-41c6-97f5-83425d531403"
temas: []
---

# Waves e concolidação de resultados

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Paralelização e tmux](fc09-m11-paralelizacao-e-tmux.md)

← [Wrapper em cima do implement-and-evaluate](../m11-paralelizacao-e-tmux/fc09-m11-a02-wrapper-em-cima-do-implement-and-evaluate.md) · [Entendendo tmux](../m11-paralelizacao-e-tmux/fc09-m11-a04-entendendo-tmux.md) →

## Resumo da plataforma

### Limite de paralelismo como decisão operacional
O paralelismo por wave não significa disparar todas as features ao mesmo tempo. O parâmetro `max-parallel` define quantas execuções podem avançar simultaneamente, enquanto o restante fica em fila. Esse limite existe porque CPU, memória, processos, portas, containers, banco e testes são recursos finitos, e porque a capacidade de revisão humana também é um gargalo real. Ajustar `max-parallel` é uma decisão operacional: valores menores priorizam estabilidade e controle; valores maiores aumentam throughput até o ponto em que a infraestrutura e o time suportam.

### Fila controlada mesmo em execução serial
Quando `max-parallel=1`, a execução deixa de ser paralela, mas não volta ao modo manual. As features continuam sendo tratadas como uma fila automatizada, em que cada item começa assim que o anterior termina. Isso preserva a orquestração da wave mesmo sem concorrência, eliminando a necessidade de disparar cada execução individualmente. A diferença prática é que serialização aqui ainda é automação coordenada, não trabalho manual repetitivo.

### Falhas localizadas por feature
Retomando o isolamento por feature já estabelecido, uma falha em uma execução não derruba as demais da mesma wave. Se uma feature abre PR com sucesso, ela não precisa esperar outra que entrou em timeout ou falhou. Quando há problema, a worktree pode ser preservada para inspeção e retomada manual ou para novo disparo do agente. Esse comportamento impede que uma feature problemática paralise todo o lote e torna o paralelismo operacionalmente seguro.

### `wave-status.md` como artefato consolidado
A execução da wave gera um arquivo `wave-status.md` com a visão consolidada do lote. Esse artefato reúne estados como sucesso, falha, bloqueio, timeout, retry esgotado, PR aberto e itens deixados para inspeção. O valor desse arquivo está em substituir a busca manual por múltiplas janelas, logs e worktrees por um único ponto de leitura. A wave deixa de ser apenas um conjunto de execuções paralelas e passa a ter um resumo operacional verificável.

### Mudança de unidade de trabalho: de feature para wave
No fluxo anterior, a unidade de trabalho era a feature isolada; aqui, a unidade passa a ser a wave. Essa mudança altera o planejamento porque obriga a agrupar features que realmente podem avançar em paralelo, com dependências mais bem organizadas. O dispatcher e a execução isolada continuam existindo como base, mas agora são subordinados a uma coordenação em nível de lote. Pensar em wave como unidade muda a forma de preparar o trabalho antes da execução, não apenas a forma de executá-lo.

### Planejamento de waves e redução de microgerenciamento
Quando as waves são bem definidas, o agente pode operar por mais tempo sem supervisão constante. O PRD, já usado como base nas aulas anteriores, ajuda a organizar dependências e a compor grupos de features que podem caminhar juntas. Isso desloca o esforço humano de microgerenciar cada passo para revisar resultados e resolver exceções. O ganho não vem apenas da execução paralela, mas da capacidade de preparar lotes coerentes que exigem menos intervenção durante o processamento.

### O novo gargalo: revisão e merge de PRs
A automação pode aumentar a produção de features e PRs em um ritmo maior do que a revisão humana consegue absorver. Nesse cenário, o gargalo deixa de ser implementação e passa a ser revisão, merge e verificação de conflitos. O problema não é a existência de muitas PRs em si, mas a assimetria entre velocidade de geração e velocidade de validação. Em ambientes com IA, escalar execução sem escalar o processo de revisão apenas desloca a fila para a etapa seguinte.

### Harness customizado como condição de qualidade
Retomando os harnesses e workflows já citados, a orquestração por wave não depende de uma única ferramenta “mágica”. O resultado melhora quando contratos, especificações, planos, organização de portas e scripts de inicialização são amarrados ao processo local. Ferramentas como Cloud Code, Codex ou Gemini podem oferecer peças do fluxo, mas a consistência operacional depende do harness customizado que integra essas peças ao contexto do time. A skill funciona como cola arquitetural do processo, não como solução universal por comando único.

## Transcrição

**[00:01]** Bom, um outro ponto importante dessa skill é que faz com que ela coloque um limite de paralelismo. Como assim? Por padrão, ela vai rodar com três times ao mesmo tempo. Então, se a Wave, por exemplo, tem dez features, ela não necessariamente abre dez execuções de uma vez. Ela abre três e deixa o restante numa fila e vai puxando a próxima conforme algum time vai terminando. Isso aí é importante porque, na prática, a gente tem um limite da nossa máquina. Então, se eu tenho um limite de CPU, memória, processo, container, banco, porta, teste, etc., a gente vai, ali, de forma geral, bater, muitas vezes, em recursos computacionais e etc. Fora que a gente vai ter que revisar tudo. Então, às vezes, a gente não vai querer sair desenvolvendo, em paralelo, 10 mil features.

**[00:51]** Então, de qualquer forma... Quando eu tenho um parâmetro onde eu chamo de max-parallel, ou seja, max-parallel, é uma decisão, vamos dizer assim, operacional. Ou seja, se eu quero ser mais conservador, sei lá, eu posso colocar max-parallel 2, né? E ele vai usar, por exemplo, 2, né? 2 features sendo desenvolvidas em paralelo. Ou eu posso colocar 1. Então, ele vai rodar de forma serial. Apesar de não rodar de forma paralela, ou seja, várias features ao mesmo tempo, ele vai colocar numa fila que cada feature vai ser desenvolvida uma após a outra, tá? Que é diferente de eu ter que fazer manualmente isso aí, tá? Então, o grande ponto é o quanto que a nossa máquina aguenta e o quanto que é adequado. E a gente pode controlar, por exemplo, esse max-parallel para que você consiga, vamos dizer, ver quantas features a gente quer rodar ao mesmo tempo.

**[01:45]** Mas o ponto aí é que se tiver alguma falha, a skill também vai tratar essa falha como algo localizado. Então, por exemplo, imagina que eu estou rodando ali três features. Então, se eu tenho a feature 03... isso não vai derrubar o processo do desenvolvimento da feature 05. Se a feature 05 abre uma PR com sucesso, ela não precisa esperar F3 para resolver os problemas dela. Se a F7 dá um timeout e a work 3 fica, sei lá, fica preservado ali para inspeção, fica tudo muito mais simples. Vamos imaginar, uma falha não vai derrubar a outra. Se a outra abriu um PR, por exemplo, e deu tudo certo... Perfeito. Se uma deu um timeout ou qualquer coisa desse tipo, a worktree fica ali ainda, eu posso entrar manualmente e resolver os problemas ou botar ali o agente para rodar de novo.

**[02:36]** Então, a grande sacada é que eu tenho uma ideia de paralelismo, mas ao mesmo tempo eu consigo ter controle do que as coisas estão fazendo. E cada execução de uma wave, eu não quero que uma feature problemática pare todas. No final das contas, é isso aí que a gente está fazendo. E como que eu tenho essa ideia geral no final das contas? Eu posso ter alguns status, então eu posso ter sucesso, Falha, um bloqueio, um timeout, um retry esgotado, tanto faz, não interessa, porque cada time vai ver isso de um jeito. E para que a gente tenha essa visão geral, ele gera ali para a gente um arquivo chamado wave -status.md e basicamente é um artefato consolidado daquela wave. Ou seja, dentro daquela wave tem diversas features e ali eu vejo o status consolidado desses caras.

**[03:24]** Então daí eu consigo entender o que aconteceu na execução inteira. Quais features rodaram, quais tiveram sucesso, qual abriu PR, qual falhou, quais ficaram para inspeção. Soft fails e coisas desse tipo. Então, ao invés de eu sair caçando um resultado em várias janelas, logs e work trees, a gente acaba tendo um resumo final ali de toda a operação. Então, eu gosto de pensar nessa skill como uma mudança de unidade de trabalho. No Implement and Evaluate, a unidade de trabalho é a feature. No Implement and Evaluate, traço, né? A unidade de trabalho é a nossa wave. E essa diferença é pequena, mas ela muda tudo. Porque quando uma unidade vira uma wave, você começa a pensar diferente sobre o planejamento. Você organiza melhor as dependências, você pensa melhor para garantir que as features, nas mesmas waves, elas possam andar em paralelo e etc.

**[04:14]** Então, a ideia... é que você consiga sempre ter um planejamento muito bom das waves, até agora a gente consegue fazer isso por conta do PRD que a gente tem, e isso dá muito mais liberdade e deixar, fazer com que inclusive o agente fique rodando por mais tempo, sem a gente precisar ficar microgerenciando. O que eu gosto de pensar é que toda vez que eu fico olhando por muito tempo o que o agente está fazendo, eu posso estar entre astros perdendo tempo. Óbvio que chega um momento... onde eu vou revisar, onde as coisas vão acontecer. Mas antes, se eu fazia isso com uma feature e deixava a gente rodar, agora eu posso fazer isso com várias features simultâneas. E eu acho que o grande segredo de tudo isso aí, no final das contas, é a gente ter ciência de que a gente tem as tarefas corretas, organizadas corretas, no harness, tentando ao máximo fazer com que a IA não faça problema, não gere problemas.

**[05:08]** Para que a gente rode diversas tarefas e a gente economize no meio de tudo isso bastante tempo para conseguir fazer as outras coisas que não tenham necessariamente a ver com determinadas features. Lembrando que grande parte depois disso vai ter que ser revisado, os conflitos vão ter que ser verificados e inclusive isso acabou virando na realidade... Não digo um grande problema, mas um gargalo em empresas que trabalham hoje com IA e esses desenvolvimentos, porque às vezes a gente acaba tendo muito PR para os desenvolvedores acabarem... está tendo merge, revisando, porque a IA acaba produzindo num ritmo muito maior do que a gente consegue fazer a revisão. E isso é um dos pontos que, por exemplo, acabam caindo, sei lá, um pouco, não digo nem produtividade, mas não conseguindo alcançar o mesmo pace, o mesmo passo que a empresa tem.

**[06:04]** A própria OpenAI assumiu isso no meio de toda essa história, que fica muita PR para eles revisarem. Por outro lado, se você pensar, a gente só tem um monte de PR para revisar, porque agora a gente tem muita feature sendo feita em uma velocidade que a gente não estava acostumado dentro de tudo isso aí. Beleza? Lembrando que essa skill não é algo extremamente exclusivo. A gente tem diversas formas para fazer isso hoje. A gente tem... Os harness que já existem, por exemplo, no próprio cloud, a gente consegue fazer avaliação, a gente consegue desenvolver, a gente pode pedir para ele criar um workflow, mas esse workflow que a gente criou, e eu não estou dizendo que é o melhor, eu criei especificamente para esse curso e etc., a gente consegue consolidar conceitos de contrato, de especificação, de plano, que faz parte do nosso ambiente.

**[07:02]** De forma geral, organização das portas, scripts de inicialização, onde normalmente, se você for fazer com o seu harness padrão, do jeito que o Cloud Code, por exemplo, vem, da forma como o próprio Codex utiliza, o Gemini, etc., você não consegue ter esse resultado e essa qualidade se você não tiver a parte de harness, sua customizada em volta. Então, o que eu estou querendo dizer é, não é que as features que são criadas e que existem no Cloud Code, por exemplo, elas não são boas. Elas vão funcionar, ela tem workflow, ela tem sistemas que rodam subagentes e tudo mais, mas elas têm que estar amarradas dentro do seu processo e que garante com que ele vai codificar da melhor forma.

**[07:49]** Essa skill, de forma geral, ela não é a skill matadora. Não existe isso. Se você achar que tudo por um comando vai resolver seu problema, não vai. Mas ela consegue amarrar essa linha de raciocínio que a gente tem feito ao longo desse curso. Beleza?

---

← [Wrapper em cima do implement-and-evaluate](../m11-paralelizacao-e-tmux/fc09-m11-a02-wrapper-em-cima-do-implement-and-evaluate.md) · [Entendendo tmux](../m11-paralelizacao-e-tmux/fc09-m11-a04-entendendo-tmux.md) →
