---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 6
titulo: "Agente Mode Chat"
duracao: "03:26"
status: transcrita
conteudo_id: 18261
video_id: "3560e2ba-d0cd-4587-b79a-6df7dfbf930b"
temas: []
---

# Agente Mode Chat

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Bloqueio Transfer To Agent para Coordenador e Subagents](../m07-subagents/fc10-m07-a05-bloqueio-transfer-to-agent-para-coordenador-e.md) · [Agente Mode Single Turn](../m07-subagents/fc10-m07-a07-agente-mode-single-turn.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos entender o tipo de agente chat, que significa isso. Todo agente que é criado no ADK tem uma propriedade chamada de mode. Aqui nós vemos as três opções, chat, task e single churn. Quando nós não passamos nada, como os três foram criados até o momento no curso, todos os três são chat. Quando... Um agente é chat, pode ser transferido o controle para ele. Então, estamos olhando o alvo e não quem está transferindo.

**[00:46]** Então, o agente alvo detém o controle. Ele pode... Vamos colocar o controle da conversa. Ele pode conversar com o usuário. Ele assume o protagonismo. Então, um agente... deve ser criado com o mode chat, quando ele vai fazer uma série de perguntas, quando tem tool confirmation, como é o caso do consultor de assinaturas, do consultor de faturas. Ambos, apesar dessa mensagem que está aqui declarar que precisa do ID do cliente, a gente pode até fazer um teste. Vamos deixar essa mensagem aqui em cima aumentada.

**[01:51]** Nós podemos usar o modelo 3.5 Flash, que é um pouquinho melhor. A gente já vai ver que vai ter o efeito dele entender que ele precisa do ID do cliente. Então, eu vou tirar essa parte aqui também. Então, vamos dar mais uma vez o ADK. Agora, com uma nova seção, liste minhas faturas. Vamos ver. Veja só, ele já identificou que precisa do ID do cliente. Então, vou digitar o ID do cliente. Nós conseguimos listar.

**[02:41]** Então, de qualquer forma, independente se tem essa instrução ou se não tem, vão ser agentes que vão acabar tendo muitas interações. Ele vai conversar, o cliente vai poder mandar mais solicitações. Por exemplo, aqui no caso de faturas, pode pedir para somar as faturas que foram consultadas, fazer uma análise, seria um especialista. A questão de assinaturas também é a mesma coisa. Mas nós vamos ver que outros modos já vão fazer uma limitação maior. Elas vão permitir que o agente coordenador tenha mais controle, porque no caso do chat nós acabamos transferindo e pode voltar para ele, dependendo do que for, conforme nós já vimos aqui no curso.

---

← [Bloqueio Transfer To Agent para Coordenador e Subagents](../m07-subagents/fc10-m07-a05-bloqueio-transfer-to-agent-para-coordenador-e.md) · [Agente Mode Single Turn](../m07-subagents/fc10-m07-a07-agente-mode-single-turn.md) →
