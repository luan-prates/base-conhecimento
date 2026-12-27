---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 1
titulo: "Introdução aos workflows"
duracao: "11:18"
status: transcrita
conteudo_id: 18565
video_id: "4158ba84-9bc8-4ca9-8dea-84283404dcc9"
temas: []
---

# Introdução aos workflows

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [ADK Plugins](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a09-adk-plugins.md) · [O grafo do workflows](../m05-workflows/fc10-m05-a02-o-grafo-do-workflows.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos iniciar um novo capítulo dedicado a trabalhar com workflows, que é um recurso do ADK que permite criar agentes complexos, ou melhor, a forma mais avançada de criar agentes com ADK. Eu chamo a atenção nessa parte da documentação, que ele vai falar desse Graph-Based Agent Workflows. Ele mostra que nós temos suporte no momento à versão 2.0, porque esse recurso foi lançado na 2.0, para Python e para Go. Mas pode ser que já tenha suporte a outras linguagens que o ADK suporta, porque muitas vezes a documentação não tem sido atualizada, ou atualizada com certa frequência. Então, eu recomendo que você vá lá no GitHub do ADK, tem o...

**[00:53]** ODK central e de cada linguagem de programação e faça a verificação. GitHub é sempre um lugar mais certeiro, mais confiável, para que a gente possa verificar, na verdade, qualquer coisa que a documentação está dizendo. Aqui nós temos esse grafo, eu quero falar sobre ele. Veja que aqui é um processo, um fluxo de trabalho que foi determinado, que... Tem agentes, mas também tem processos determinísticos. Tem momentos que nós não vamos ter nenhum agente executando. Vai ser uma função que nós vamos programar, como se fosse uma tool. Então eu tenho um grafo dirigido.

**[01:45]** E justamente um grafo, é aquele conceito da matemática, que eu tenho os nós, cada lugar, aqui é um nó, eles estão interligados. E ele é dirigido porque ele tem uma direção, ele tem um começo e vai chegar até aqui no eixo upgrade ou no deny upgrade. E assim nós processamos esse fluxo de trabalho que nós queremos. Mas nós devemos entender por que esse workflow é importante e se a gente conseguiria criar a mesma coisa com o conceito de agentes que nós já aprendemos. Aprendemos durante as aulas a criar operador de conta, o ticket receptionist, e agora temos o ticket resolution, que é a resolução desse ticket. O que nós teremos nesse ticket resolution? A resolução de dúvidas, poderíamos ter uma base de conhecimento, um banco de dados, trabalhar com regex e outras coisas. A verificação do status dos serviços, então a gente aponta lá para os serviços ou tem...

**[02:58]** um ServiceJobTime, que verifica se as coisas estão ok. Estorno, obviamente, porque nós vamos ter estorno automático, quando o valor é menor que 50 dólares, e um estorno escalonado, porque se for um valor maior, tem que ter um humano no meio do processo. Então, maior que 50 dólares, aí tem o human in the loop, o humano no meio do processo. Ele vai fazer essa aprovação. Então, pensando nesse cenário, eu conseguiria até pegar o Ticket Receptionist e agregar tudo num lugar só? Eu consigo fazer isso. Consigo ter os meus subagentes, que até os seus subagentes podem ter os seus subagentes.

**[03:51]** Então pensa que aqui está o coordenador, aí chega uma chamada, vem para cá, aí ele volta para o coordenador, aí dependendo do que for, ele vem para cá, Volta para o coordenador de novo. E aí nós temos uma comunicação que pode se tornar bem complexa dentro desse agente. E o que nós temos que entender é que agentes de IA são bons em fazer tarefas específicas. E, obviamente, não só por conta disso, mas pense em manter algo assim, em testar, manter um agente de IA desse tamanho, em testar, em manter a qualidade, em otimizar o gasto com tokens. Tudo isso vai se tornando muito difícil.

**[04:40]** E até mesmo nós vamos ter problemas para ter consistência nas operações. Ou seja, fazer as operações conforme elas têm que ser. Eu tenho que fazer a operação completa, tem que acontecer isso. Mas se não acontecer, eu tenho que desfazer tudo. Tem que ter um processo de um rollback. Quando nós estamos falando de um software que é não determinístico, tudo isso é muito complicado. E na hora de fazer o estorno, a gente vai deixar que o estorno seja feito ou que ele tenha alguma chance de não acontecer por alguma coisa? Ou às vezes uma operação que envolve dinheiro que pode ter um valor errado?

**[05:26]** Então, em muitas situações, nós vamos preferir trabalhar de forma determinística e deixar o não determinismo para outros momentos. Então, fazer isso. Com essa forma tradicional ali com agentes, é muito difícil. Então, para isso que serve o workflow. Para quando nós precisamos ter múltiplos agentes se comunicando e nós não estamos falando apenas de subagentes, eu posso ter o agente de ticket receptionist e outro agente que é um agente independente, mas os dois podem se comunicar através de um processo.

**[06:13]** Então, nós conseguimos... criar essa orquestração, criar um fluxo mais complexo, fazendo o mix. A beleza do workflow é justamente esse mix do determinismo com o não determinismo. Então, nós conseguimos fazer functions, são códigos que nós criamos, conseguimos colocar tools como está aqui, nós vemos que essa função vai fazer uma checagem usando linguagem de programação convencional. Então, ela vai ver se Miles é menor que 5, ou entre 5 e 20, ou maior que 20. Então, se for menor que 5, vem para cá. Maior que 20, vem para cá. Mas o fluxo mais complexo é entre 5 e 20.

**[07:00]** Aí ela pega o input do ser humano, executa uma tool, e depois tem um processo de agente, e aí é aprovado. Então, veja que eu tenho duas formas de aprovar essa issue. E uma forma que vai rejeitar, que vai ser nesse caminho aqui, que vai chegar aqui na LLM, e nesse caso, na verdade, eu tenho duas formas, porque ele pode ir para cima também, tenho duas formas de rejeitar e de fazer a aprovação. Então, isso vai nos dar oportunidade de ter esse processo com esses nós, permitindo que ao longo do tempo... tenhamos mais ramificações.

**[07:45]** Sendo que isso se torna mais simples de adicionar, Ou se às vezes a ramificação não precisar Existir, nós podemos remover sem quebrar esse grafo, Algo que quando nós estamos em um agente, Vai acabar mudando ali os subagents e o system prompt. Mudar o system prompt, dependendo do que for feito, Pode ser que o seu agente quebre. Se você não está fazendo de forma correta. E mesmo assim, Ainda pode ter testes que não foram feitos, coisas que você só vai ver em produção. Então, o Workflows permite isso. Eu quero chamar a atenção também para alguns fluxos que nós podemos... Antes eu vou falar desses fluxos. Nós podemos implementar Fluxos sequenciais, como Esse que está aqui. Um chama o outro, chama o outro.

**[08:45]** Podemos ter... Fluxos paralelos, podia Ser que o function checkMiles poderia executar três nós ao mesmo tempo. Esses nós poderiam ser agentes. Então eles vão executar e aí vão devolver uma Resposta e o próximo nó processa toda essa resposta. Nós podemos ter um condicional, que é justamente o que já está presente aqui, Se eu tiver um condicional, eu venho para cá. Se eu tiver outro condicional, eu venho para cá. Cada vez fica mais bagunçado o meu desenho. Inclusive, não só nós conseguimos ir Para Um caminho no gráfico, como eu poderia chegar aqui e voltar para cá, Se for necessário.

**[09:37]** Eu consigo rotear para o nó anterior. E também nós temos o loop. Nós podemos ficar executando nós. Até satisfazer alguma condição, é aquela história do loop de agentes, Então eu tenho uma condição e aí vai ter um loop de agentes, De funções, Pode ter uma mistura de um monte de coisas, E aí no momento que satisfaz essa condição, Então tem o resultado, mas aquilo pode ficar executando minutos ou horas. É o recurso mais avançado, nós conseguimos implementar várias coisas, Mas tome cuidado na hora que você olhar na documentação, Por exemplo, ele fala aqui do Sequential Agents, aí Ele vai mostrar um Código que funciona, está vendo aqui esse Sequential Agent, É a forma que era usada na versão 1, que Não tinha suporte ao workflows. Então, todos esses fluxos de trabalho, Essas formas de implementar, tudo é suportado pelo workflows.

**[10:44]** Então cuidado na hora que você estiver vendo a documentação Ou pedindo alguma coisa para o seu agente De codificação, codificar o agente do ADK para que Ele não use essas formas que vão ser depreciadas, Que não vão ser recomendadas mais. Então você vai ver, você tem o agente paralelo, o Loop agent, tudo isso faz parte da versão 1. Então tudo foi colocado No workflows. Então nós vamos aprender como montar. Agentes com esses workflows nesse capítulo.

---

← [ADK Plugins](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a09-adk-plugins.md) · [O grafo do workflows](../m05-workflows/fc10-m05-a02-o-grafo-do-workflows.md) →
