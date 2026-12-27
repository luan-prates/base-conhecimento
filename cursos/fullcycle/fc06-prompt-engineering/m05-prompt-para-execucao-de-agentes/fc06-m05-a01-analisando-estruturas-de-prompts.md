---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt para execução de agentes workflows"
aula: 1
titulo: "Analisando estruturas de prompts"
duracao: "01:48"
status: transcrita
conteudo_id: 16619
video_id: "21852e02-1167-47f1-9557-b511480e88a4"
temas: []
---

# Analisando estruturas de prompts

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt para execução de agentes workflows](fc06-m05-prompt-para-execucao-de-agentes.md)

← [Finalizando com regras de ouro](../m04-estrutura-basica-de-prompts/fc06-m04-a09-finalizando-com-regras-de-ouro.md) · [Dependency Auditor Agent Prompt](../m05-prompt-para-execucao-de-agentes/fc06-m05-a02-dependency-auditor-agent-prompt.md) →

## Resumo da plataforma

### Estrutura reutilizável de prompt
Uma estrutura reutilizável de prompt organiza a instrução em blocos previsíveis, em vez de depender de um pedido solto e genérico. Isso reduz variações desnecessárias na interpretação do modelo e facilita reaproveitar o mesmo formato em tarefas diferentes. O ganho principal não é “ter um template bonito”, mas transformar uma necessidade difusa em uma solicitação mais operacional e verificável.

### Exemplo de auditoria de dependências
Auditar dependências de bibliotecas significa verificar se um projeto usa versões atualizadas, componentes depreciados ou pacotes com falhas de segurança conhecidas. Esse é um problema real de engenharia porque afeta manutenção, risco operacional e exposição a vulnerabilidades. Um prompt estruturado ajuda porque delimita exatamente o que deve ser inspecionado e qual tipo de resposta é esperado da análise.

### Redução de ambiguidade em prompts operacionais
Ambiguidade em prompts operacionais surge quando a instrução permite múltiplas interpretações sobre tarefa, critério ou formato de resposta. Em um cenário como auditoria de dependências, um pedido genérico pode produzir uma resposta superficial, incompleta ou inconsistente entre execuções. Estruturar o prompt é uma forma de restringir liberdade onde a previsibilidade importa.

### Aplicação além do contexto de desenvolvimento
A mesma lógica de estruturação pode ser usada fora da análise de código, desde que exista uma tarefa com instruções, limites e resultado esperado bem definidos. Um agente corporativo que recebe orientações para executar uma atividade interna também depende de clareza sobre o que fazer e como responder. O valor da estrutura está menos no domínio e mais na capacidade de explicitar intenção, contexto e restrições.

### Limite de uma estrutura única
Nenhuma estrutura única de prompt resolve todos os problemas de uma empresa ou de um sistema baseado em agentes. Cada contexto impõe exigências próprias de entrada, saída, risco, autonomia e validação, então o formato precisa ser adaptado. A estrutura base funciona como ponto de partida confiável, não como receita universal.

### Blocos que tornam o prompt previsível
Persona, escopo, objetivo, entrada, saída, critérios, ambiguidade e instruções negativas formam os blocos que tornam o prompt mais controlável. Cada bloco reduz um tipo específico de incerteza: quem executa, o que está dentro do limite, qual resultado deve ser produzido, com quais dados e sob quais restrições. Esses elementos servem como gramática operacional para agentes que precisam agir de modo consistente.

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente entendeu uma estrutura básica para que a gente consiga criar um prompt de uma forma um pouco mais organizada, eu vou mostrar para você um prompt que eu uso para verificar dependências de bibliotecas no meu projeto. Muitas vezes eu quero saber se estou usando últimas versões, se estou usando bibliotecas depreciadas ou com falhas de segurança e etc. Então, eu utilizo essa mesma estrutura de prompt, mas para fazer essa varredura de dependências nos meus projetos. Agora, eu tenho um ponto bem importante que eu quero falar aqui para você, que é o seguinte, eu estou utilizando essa estrutura para esse tipo de prompt para verificar a vulnerabilidade, mas eu estou mostrando esse exemplo porque é algo mais mundo real, dia a dia, de nós desenvolvedores.

**[00:52]** Por outro lado, isso não impede que você use essa mesma estrutura em outro contexto que não seja o contexto de desenvolvimento. Por exemplo, imagina que você está integrando uma aplicação de inteligência artificial na sua empresa e você precisa passar instruções claras para o agente que você está desenvolvendo. Então, eventualmente, você pode utilizar essa estrutura. E por que eu digo eventualmente? Como eu disse, não é uma única estrutura de prompt que vai resolver todos os problemas da sua vida, da empresa que você trabalha e tudo mais. Mas isso aqui é um bom começo e agora eu vou começar a mostrar na prática para que a gente consiga fazer um depara ali em relação ao que eu criei, tá? Então, no próximo vídeo agora aqui, a gente vai começar analisar a persona, escopo, objetivo, entrada, saída, critério, ambiguidade, instruções negativas e etc. Vamos nessa!

---

← [Finalizando com regras de ouro](../m04-estrutura-basica-de-prompts/fc06-m04-a09-finalizando-com-regras-de-ouro.md) · [Dependency Auditor Agent Prompt](../m05-prompt-para-execucao-de-agentes/fc06-m05-a02-dependency-auditor-agent-prompt.md) →
