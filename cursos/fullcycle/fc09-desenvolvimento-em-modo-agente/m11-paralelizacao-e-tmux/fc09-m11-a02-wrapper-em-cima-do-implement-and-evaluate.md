---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Paralelização e tmux"
aula: 2
titulo: "Wrapper em cima do implement-and-evaluate"
duracao: "04:08"
status: transcrita
conteudo_id: 18047
video_id: "be44ed20-d50a-48a7-9580-a74fdf7a147f"
temas: []
---

# Wrapper em cima do implement-and-evaluate

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Paralelização e tmux](fc09-m11-paralelizacao-e-tmux.md)

← [Skill para paralelização independente](../m11-paralelizacao-e-tmux/fc09-m11-a01-skill-para-paralelizacao-independente.md) · [Waves e concolidação de resultados](../m11-paralelizacao-e-tmux/fc09-m11-a03-waves-e-concolidacao-de-resultados.md) →

## Resumo da plataforma

### Isolamento como base do paralelismo
O paralelismo desse wrapper depende de isolamento operacional, não apenas de execução simultânea. Retomando a estrutura já estabelecida, cada feature recebe seu próprio worktree, sua própria branch e sua própria janela de tmux. Isso reduz o risco de interferência local entre agentes, porque cada fluxo trabalha em um checkout separado. O conflito pode continuar existindo no merge ou na PR, mas a implementação deixa de disputar o mesmo ambiente local.

### O problema que o wrapper resolve
Sem essa camada, o gerenciamento de múltiplas features paralelas exige coordenação manual de ambiente, branch, logs, banco de dados e status de execução. O custo operacional cresce rápido porque cada feature precisa ser acompanhada isoladamente, mesmo quando o mecanismo de implementação e avaliação já existe. O wrapper entra exatamente nesse ponto: ele transforma um conjunto de tarefas manuais repetitivas em uma orquestração previsível por feature. O ganho principal não é “mais inteligência” na implementação, e sim mais segurança e organização no workflow.

### Dispatcher de waves
Lembrando que waves já foram definidas como agrupamentos de features independentes, o wrapper usa essa estrutura como unidade de distribuição. Ele recebe a wave derivada da PRD e despacha cada item para times independentes de agentes. Esse despacho não executa a lógica de implementação por conta própria; ele apenas encaminha cada feature para sua sessão isolada. A consequência é uma coordenação central com execução descentralizada.

### Consolidação sem interferência
Depois de disparar as execuções, o wrapper acompanha o status de cada sessão e consolida os resultados em um relatório único. Essa consolidação existe para dar visibilidade global sem centralizar a execução real. O ponto importante é que a sessão principal não entra no ciclo interno de cada feature para decidir correções, reescrever artefatos intermediários ou abrir PR por conta própria. Ela coordena e observa; a implementação continua delegada.

### Relação com o Implement and Evaluate
A inteligência de implementação permanece no Implement and Evaluate já estabelecido anteriormente. O wrapper não substitui o fluxo interno de `implement`, `evaluate` e `fixer`; ele encapsula esse fluxo em uma camada de coordenação paralela. Em outras palavras, o comportamento especializado continua dentro de cada execução por feature, enquanto o wrapper organiza quando, onde e em qual sessão cada execução acontece. Isso preserva a autonomia dos agentes e evita acoplamento excessivo na camada central.

### Sessões com agentes e subagentes
Cada sessão criada pelo dispatcher pode conter a estrutura completa do Implement and Evaluate, incluindo sessão principal, agente de implementação, agente de avaliação e fixer. Isso significa que o paralelismo acontece em dois níveis: entre features diferentes e dentro do fluxo interno de cada feature. O dispatcher não elimina os subagentes; ele apenas os distribui em sessões independentes. Essa composição permite executar waves inteiras sem perder o comportamento já conhecido do pipeline individual.

## Transcrição

**[00:00]** Bom, pessoal, vamos um pouquinho mais nos detalhes de como que essa skill acaba funcionando e por que ela é importante em relação ao isolamento entre as nossas features, tá? Então, vamos lá. O paralelismo dessa skill é baseado em isolamento. Uma feature, um work tree, uma branch e uma janela de Tmux. Esse basicamente é o princípio, a ideia das coisas. Então, isso muda muito a segurança do nosso workflow, porque cada time de agentes, vamos dizer assim, cada sessão de agentes consegue trabalhar sem pisar diretamente no ambiente do outro. Claro que ainda pode existir um conflito depois lá no GitHub, quando você faz a sua PR, onde duas features podem mexer nos mesmos arquivos e etc. O que essa skill evita fazer é a bagunça local durante a implementação.

**[00:49]** Ela não deixa vários agentes mexendo no mesmo, sei lá, no mesmo checkout, por exemplo. E isso aí é um ponto mais do que fundamental, porque a gente tem que acabar organizando tudo isso normalmente, manualmente. Então, se a gente fosse trabalhar no ambiente, eu tenho que pensar, onde que esse agente vai rodar? Qual branch ela usa? Qual banco de dados ela vai usar? Onde que eu vejo os logs desse cara? Como que eu sei se a minha feature terminou completamente? Como eu sei que falhou? O Implement Evaluate tem isso, mas a gente tem que fazer isso de uma forma completamente manual para que a gente consiga ter esses resultados e ainda fazer isso por feature. Então, acaba sendo um pouco mais complicado quando você tem que gerenciar diversos agentes e diversas features ao mesmo tempo.

**[01:40]** E aqui que é a ideia que entra essa skill chamada Implement and Evaluate TMUX. Ela está ali para responder essas perguntas que a gente acabou de falar. Então, ela é uma camada como se fosse um dispatcher e um cara que consolida. Então, basicamente, esse dispatcher pega uma wave que a gente tem, onde vem ali da nossa PRD, e vai distribuir isso aí entre os times independentes. E depois, no final, ele vai fazer uma consolidação que junta o resultado de todo mundo num relatório único. Mas no meio do caminho, ela não tenta ser dona da implementação. Isso aí que é um ponto muito importante. A sessão principal, por exemplo, do cloud, ela não fica supervisionando cada ciclo de cada feature.

**[02:28]** Ela não fica ali decidindo se um time deve corrigir de um jeito ou de outro. Ela não vai reescrever, por exemplo, artefatos intermediários, etc. Então, ela não abre ali uma PR por conta própria. Ela simplesmente faz o disparo e acompanha o status para consolidar tudo ali. Então, se você pensar bem, a inteligência dessa feature, dessa skill... ela vai diretamente ali no Implement and Evaluate, que é o que a gente já viu. Então, o que essa skill faz é muito mais parecido com um coordenador de uma equipe do que a gente codar diretamente. Então, você não quer um gerente entrando, sei lá, a cada cinco minutos na mesa de cada desenvolvedor e perguntando... perguntando para ele o que cada um está fazendo e como as coisas estão funcionando.

**[03:14]** Na realidade, a gente distribui essas tarefas o mais bem definidas possíveis, onde cada cara, cada desenvolvedor, tem ali o seu ambiente para trabalhar. Então, essa é a ideia de como essa skill funciona com paralelismo. Lembrando que quando eu rodo o Implementing Evaluate, esse Implementing Evaluate vai... ter normalmente os seus sub-agentes, né? Por exemplo, ele tem a sessão principal, o implement é um agente de implementação, o evaluate é um outro agente que vai fazer a avaliação, a gente tem o cara do fixer. Então, se você perceber, a gente tem um dispatcher, mas os agentes e subagentes rodam dentro das sessões que esse dispatcher acaba gerando. Então eu consigo ter esses caras ao mesmo tempo. Então por isso que a ideia principal é que ele consiga trabalhar em cima dessas waves.

**[04:02]** E aí vamos lá para a gente entender um pouco melhor no detalhe como tudo isso funciona.

---

← [Skill para paralelização independente](../m11-paralelizacao-e-tmux/fc09-m11-a01-skill-para-paralelizacao-independente.md) · [Waves e concolidação de resultados](../m11-paralelizacao-e-tmux/fc09-m11-a03-waves-e-concolidacao-de-resultados.md) →
