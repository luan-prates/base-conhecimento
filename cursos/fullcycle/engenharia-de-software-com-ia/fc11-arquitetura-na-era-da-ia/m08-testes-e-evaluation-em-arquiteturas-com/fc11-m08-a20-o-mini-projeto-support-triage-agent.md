---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 20
titulo: "O mini-projeto Support Triage Agent"
duracao: "04:12"
status: transcrita
conteudo_id: 18799
video_id: "3119ba03-b236-433a-a95d-18b44bcfba4c"
temas: []
---

# O mini-projeto Support Triage Agent

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Evaluation de tool calling e agentes simples](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a19-evaluation-de-tool-calling-e-agentes-simples.md) · [Criando as ferramentas do agente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a21-criando-as-ferramentas-do-agente.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente começou a falar sobre Avaliação de Tool Calling e Agente Simples. A gente viu que quando a IA deixa apenas de responder e começa a escolher ferramentas, a avaliação muda. Agora não basta olhar só para a resposta final, a gente precisa olhar também para a ferramenta escolhida e tudo mais. Agora eu quero apresentar o mini projeto que a gente vai usar para isso, tá? A gente não vai criar uma disciplina inteira de agentes aqui, a ideia é bem mais controlada. Construir um agente simples de triagem de suporte para o nosso FCAI, AI Cloud, né? E ele vai existir dentro do mesmo projeto que a gente já vem usando, porque o objetivo é reaproveitar o contexto, as configurações, o Langchain, o Langfuse, os datasets e tudo mais.

**[00:49]** Então não vamos criar um repositório do zero. A gente não vai abrir uma stack nova. A gente não vai subir um ambiente separado. Esse agente vai ter três ferramentas principais. A primeira será Search Knowledge Base, com underline entre o nome das funções, claramente. Ele representa a busca da base de conhecimento. Se o usuário perguntar algo como qual é a SLA para P1 no Enterprise, o agente deve entender que isso é uma pergunta de documentação e vai usar a base de conhecimento. A segunda ferramenta será o Get Current Usage. Ela representa uma consulta de uso atual do cliente. Aqui a diferença é importante. Se o usuário pergunta quanto de ingestão eu usei esse mês, isso não é conhecimento documental. Isso parece dado vivo do sistema.

**[01:40]** Então, em vez de responder com o reg, o agente deve chamar uma ferramenta que simula, por exemplo, uma API ou uma consulta de uso atual. A terceira ferramenta vai ser o Create Support Ticket. Ela representa uma ação. Se o usuário diz, abra um chamado P1, porque o painel está fora do ar para todos os usuários, o agente deveria criar um ticket de suporte com a severidade correta e um resumo ali coerente. Com essas três ferramentas, a gente consegue demonstrar o que realmente muda na avaliação. No reg, a gente avalia se o sistema recuperou os documentos certos e respondeu com base no contexto. Agora, no agente, a gente também vai avaliar se ele escolheu a ferramenta certa. Por exemplo, uma pergunta sobre SLA deveria usar o Search Knowledge Base. Uma pergunta sobre consumo atual deveria usar o Get Current Usage.

**[02:29]** Um pedido claro para abrir um chamado deveria usar o Create Support Ticket. E um pedido ambíguo sobre 'abra um chamado urgente aí...' Talvez não deveria criar nada imediatamente, o agente deveria pedir mais informação porque o urgente sozinho não define severidade, impacto, plano ou escopo. Então esse aí é um ponto importante, a ferramenta existe, Mas isso não significa que ela deve ser chamada sempre. Parte da qualidade do agente está em saber agir e quando pedir esclarecimento. O dataset desse mini projeto vai ser diferente do dataset do RAG. Ele não vai ter apenas perguntas, termos esperados e a fonte esperada. Ele vai ter campos como ferramentas esperadas, ferramentas proibidas, argumentos esperados, máximo de passos e se o agente deveria pedir esclarecimento.

**[03:18]** Por exemplo, no caso de uma abertura de um P1, o dataset pode dizer que a ferramenta esperada é o CreateSupportTicket, que o argumento Severity deve ser P1 e que o agente não deveria chamar o GetCurrentUsage. Então, essa aqui é uma ideia básica para vocês. A trajetória, somente para a gente lembrar, isso vai preparar, no final das contas, a gente para avaliar a nossa trajetória. A trajetória é o caminho que o agente tomou. Quais ferramentas ele chamou, em qual ordem, quais passos ele executou, chamou algo desnecessário, chamou a ferramenta certa e etc. Esse é o tipo de avaliação que não aparece quando a gente olha só para o texto final. Então, nesse mini projeto, o objetivo não é criar um agente mais poderoso possível.

**[04:04]** O objetivo é criar um agente pequeno, controlado e avaliável. Então, vamos nessa.

---

← [Evaluation de tool calling e agentes simples](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a19-evaluation-de-tool-calling-e-agentes-simples.md) · [Criando as ferramentas do agente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a21-criando-as-ferramentas-do-agente.md) →
