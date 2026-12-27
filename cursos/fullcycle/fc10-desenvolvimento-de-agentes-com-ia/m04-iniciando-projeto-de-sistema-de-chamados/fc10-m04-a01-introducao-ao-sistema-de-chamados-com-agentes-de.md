---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Iniciando projeto de sistema de chamados"
aula: 1
titulo: "Introdução ao sistema de chamados com agentes de IA"
duracao: "06:16"
status: transcrita
conteudo_id: 18556
video_id: "e7db3887-45a0-4375-b8c1-5e666bfabaa3"
temas: []
---

# Introdução ao sistema de chamados com agentes de IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Iniciando projeto de sistema de chamados](fc10-m04-iniciando-projeto-de-sistema-de-chamados.md)

← [Aprovando Execução de Tools](../m03-tools/fc10-m03-a05-aprovando-execucao-de-tools.md) · [Criando base do agente de recepção dos tickets](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a02-criando-base-do-agente-de-recepcao-dos-tickets.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos iniciar um novo projetinho de sistema de chamados utilizando agentes de IA. Um sistema de chamados é algo muito fácil de entender. Nós vamos continuar nessa dobradinha de teoria e prática ao mesmo tempo, mas focados ali no código. Mas este projetinho vai permitir explorar outros fundamentos muito importantes do ADK. Além de responder dúvidas pontuais, que eu tenho certeza que talvez você já tenha, ou você vai ter na hora de criar os seus agentes, como se eu estivesse criando um agente, eu preciso salvar aqui um resultado. Poderia usar uma tool, poderia explorar de outra forma. Ou se eu preciso fazer uma chamada HTTP, eu usaria uma tool, ou usaria uma outra forma. Coisas desse tipo.

**[00:49]** Nós vamos construir agora um agente muito mais robusto, abordando esses conceitos. Então, no sistema de chamadas, o usuário vai abrir tickets por qualquer situação. Ele quer cancelar, ele quer tirar uma dúvida, ele quer fazer N coisas. Então, com o que nós já aprendemos aqui através das aulas, nós já entendemos que esse usuário interage diretamente com a gente de IA e vai gerenciar os tickets. Poder listar os tickets, abrir novos, já solucionar o que o usuário precisa. Poderia ser dúvidas, cancelamento, até um reembolso, enfim, N coisas.

**[01:38]** Esse agente já poderia ser totalmente autossuficiente, não precisaria de nenhuma intervenção de fora, de ninguém da empresa, ele já poderia resolver tudo. Mas nós sabemos que em várias situações, este agente poderia existir, mas ele não vai conseguir fazer, às vezes, um reembolso que envolve um valor maior ou uma situação específica. A mesma coisa vale para um cancelamento. Enfim, qualquer tarefa, quaisquer tarefas que vão necessitar a intervenção de alguém de dentro da empresa. E aí a questão é, alguém de dentro da empresa vai continuar interagindo com a mesma sessão, agora que nós já sabemos?

**[02:26]** Sair da sessão, vai continuar interagindo com essa mesma sessão do usuário, isso não seria nada bom, porque o usuário já teve o histórico de interação com a gente para abrir esse ticket, e se existir um funcionário que vai interagir com essa mesma sessão, vamos ter todo o histórico dos eventos que vão poder ser acessíveis pelo usuário. Então, nós podemos ter uma situação em que... Temos um agente de IA que gerencia os tickets para o usuário, abre tickets, lista, tira dúvidas, poderia até resolver algumas situações mais pontuais. Mas nós podemos ter um agente de IA que vai ser a resolução dos tickets. Ele pode agir sozinho, não é necessário ter um funcionário, inclusive vou jogar esse funcionário.

**[03:35]** Aqui em segundo plano, porque quando acontecer uma situação que precisa de aprovação, nós já vimos lá que tem a tal da tool confirmation, ou qualquer coisa que necessite o human in the loop, um funcionário vai ter que fazer a sua interação direta ou através de alguma ferramenta. Isso é para que você entenda que existem várias formas de interagir com esse agente de IA. Não é necessariamente que... ele vai abrir um chat e vai dar um comando autorizando. Às vezes o agente de IA tem integração, você pode integrá-lo com um Gira, com Linha ou com qualquer outra ferramenta que tem esse outro ticket em algum lugar, você move, faz alguma coisa lá, bate no agente de IA aqui.

**[04:23]** Tudo através de HTTP, nós vimos como fazer isso. Então nós vamos trabalhar com esse cenário em que nós teremos este agente dos tickets e um agente de resolução interna. Assim, nós vamos ter duas sessões distintas para a resolução do problema. Essa sessão vai ficar gravada só internamente. Ela vai ser acessível somente pela empresa. Já a sessão do usuário vai ficar somente o que está... Qual o histórico de interação dele. Ele consegue ver o resultado dessa interação exatamente porque nós vamos gravar o que acontecer aqui no banco de dados.

**[05:12]** E aí ele pode receber lá a notificação dele, vir aqui depois, fazer as suas devidas perguntas, enfim. Então nós vamos ter um sistema de chamados que tem dois agentes. Mas não vai ser tão simples assim, porque esse agente de resolução vai demandar mais complexidade. E o que nós já aprendemos até o momento em relação ao agente, subagentes, não vai ser suficiente. para que atenda a essas necessidades. E aí nós vamos aprender alguns conceitos novos, que aí vai fechar todo esse arco para que você possa ter uma base sólida com a ADK e tomar as decisões de como você vai orquestrar os seus agentes.

**[06:01]** Estou colocando aqui no plural. Não significa que é referência só desses agentes aqui. Nós teremos mais agentes nesse contexto. Vamos começar a nossa nova saga aqui na disciplina.

---

← [Aprovando Execução de Tools](../m03-tools/fc10-m03-a05-aprovando-execucao-de-tools.md) · [Criando base do agente de recepção dos tickets](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a02-criando-base-do-agente-de-recepcao-dos-tickets.md) →
