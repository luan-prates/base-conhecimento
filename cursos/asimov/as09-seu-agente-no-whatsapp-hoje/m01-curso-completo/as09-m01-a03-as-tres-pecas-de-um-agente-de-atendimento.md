---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente no WhatsApp Hoje"
modulo: "Curso Completo"
aula: 3
titulo: "As três peças de um agente de atendimento"
duracao: "05:26"
status: transcrita
conteudo_id: 91918
video_id: "09453e80-392d-4860-aba0-0e4f0d65061f"
temas: []
---

# As três peças de um agente de atendimento

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente no WhatsApp Hoje](../as09-seu-agente-no-whatsapp-hoje.md) › [Curso Completo](as09-m01-curso-completo.md)

← [Diferenças do agente humanizado](../m01-curso-completo/as09-m01-a02-diferencas-do-agente-humanizado.md) · [O esqueleto do projeto e o PydanticAI](../m01-curso-completo/as09-m01-a04-o-esqueleto-do-projeto-e-o-pydanticai.md) →

Material: <https://drive.google.com/file/d/1qsXBNCRZ8S8O9101OFvLf-2tkBkkPg9J/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal! Bem-vindos, então, à aula 3 desse curso. Na aula passada, tu viu a diferença entre o robô, um agente, e um agente humanizado, que é o que a gente vai aprender. Agora, a gente vai entender o agente por dentro, o que são essas três peças do conceito do agente humanizado. Olha essa notificação aqui, por exemplo. Opa, Pedro, tudo certo, corte tá 50. Parece simples, mas pra essa mensagem chegar no celular do Pedro, três peças trabalham juntas. E nessa aula, tu vai conhecer quais são essas três peças que trabalham juntos pra funcionar dentro do WhatsApp. Tu vai ver o caminho que a mensagem chegada faz de ida e tanto a resposta da LLM na volta. Então, repara que isso aqui é o que o cliente vê. Ele pergunta quanto tá o corte, aparece o digitando, e chega a resposta pro Pedro.

**[00:48]** Pra ele, pro teu cliente, ou pro cliente do teu cliente, é só uma conversa de WhatsApp. Mas por trás dessa tela tem muita coisa acontecendo. Todo agente de atendimento, primeiramente, é formado pelo canal, pelo código e pela LLM. Então, o teu cliente pode estar no WhatsApp, pode estar no Telegram, no Instagram ou no Facebook. E aí, tu vai ter esse código e também o modelo que tu vai escolher pra utilizar. Então, aqui a gente tem o Gemini, o Cloud ou a própria OpenAI, o ChatGPT. Então, a primeira peça é o canal. É o canal onde o cliente tá, que no nosso caso vai ser o WhatsApp. Só que o teu código, o teu agente de IA, ele não consegue entrar no WhatsApp de maneira própria. Tu tem que fazer essa conexão, basicamente, tu tem que fazer essa ponte pra ele tá ali dentro.

**[01:34]** E a ponte que a gente vai utilizar nesse curso é a Wahá. O que é a Wahá? A Wahá é uma API de WhatsApp, mas ela é uma API não oficial de WhatsApp. E, basicamente, tu escaneia o QR Code com o teu celular e tu consegue fazer essa ponte de ligação entre a IA e o WhatsApp. Basicamente, ele é como se fosse um WhatsApp Web, só que ele é uma API por trás que vai fazer essa conexão. Então, percebe que a peça número 2 é o código. Ela tá aqui, que é o que a gente vai aprender a desenvolver também aqui dentro desse curso. E isso vai ser muito importante daqui a pouco, tá? O que o código faz? Ele recebe a mensagem que chegou pelo Wahá, que é essa API. O código, ele junta essa mensagem com o System Prompt, com o Store e a mensagem que chegou.

**[02:20]** Manda tudo para a LLM, que é a inteligência artificial que a gente vai utilizar para a construção desse agente. E devolve a resposta pelo Wahá para esse teu cliente. E aí, a gente tem a terceira peça dessa orquestração toda, que é a LLM. A LLM, ela é o cérebro da coisa. Ela gera o texto, entende o que o cliente quis dizer, responde com naturalidade. Mas, olha o que tu fala com ela quando ela está sozinha dentro dessa peça inteira. Então, ela fala ali como está o corte. Não tenho como saber o preço do corte. Lembro o meu nome também. Não sei o teu nome. Cada pergunta chega para ela do zero. Por quê? A gente não construiu o ecossistema por trás dessas três peças. A LLM sozinha, ela não sabe nada do teu negócio ou do negócio do teu cliente. E quem decide isso é o código, é a peça número dois desse ecossistema.

**[03:09]** Então, quem decide aqui é o código. E dentro desse código está os seis pilares que a gente aprendeu na aula anterior. Dentro do código tem o ritmo, o formato, o tom, memória, conhecimento e o handoff, mais conhecido como passáveis. Bora seguir agora, então, uma mensagem do começo ao fim para te entender como funciona todo o ecossistema. Então, chega aqui a mensagem do cliente, manda para o AHA. O AHA vai mandar para o código. O código junta o System Prompt, histórico e a mensagem, que manda para a LLM. A LLM devolve para o código o texto da resposta. O código envia a resposta para o AHA. E o AHA devolve para o teu cliente. Corte, tá? 50 reais. Mas o que vale salientar, pessoal, é que essas três peças, elas não são inventadas nesse curso. Elas estão em qualquer agente de atendimento no WhatsApp.

**[03:56]** Uma plataforma pronta, por exemplo, o GPT Maker, ela tem tudo isso por trás. Tu conecta o WhatsApp, configura o fluxo e escolhe o modelo de inteligência artificial. Só que o código todo é deles. E tu só mexe até onde eles deixam e não tem, às vezes, possibilidade de personalização. Fora que também é cobrado muito caro pela utilização. E aí, o segundo caso que a gente tem no mercado é o N8n. Então, o N8n, ele geralmente usa o ecossistema de Evolution API, N8n e o OpenAI, ali o ChartGPT como ecossistema. Só que qual é o problema desse segundo ecossistema que a gente tem hoje no mercado? Esse ecossistema, tu acaba arrastando bloquinho, tu vai criar uma funcionalidade, tu tem que criar bloquinhos por bloquinhos e tu não tem uma liberdade total no código para fazer aquilo que tu precisa para o teu negócio.

**[04:46]** E a diferença desse curso é que a humanização fica toda na tua mão. É tu que vai escrever esse código e desenvolver as tuas peças e colocar os seis pilares que a gente aprendeu na aula passada. Então, vamos fazer um review aqui, pessoal. O canal, ele leva a mensagem para o código, o código decide o que vai fazer, a LLM pensa, devolve para o código e o código leva de volta para o canal. Basicamente, é isso. E agora que tu já entendeu quais são essas peças e quais são esses pilares, está na hora da gente começar a montar o teu agente. E para isso, a gente vai, na próxima aula, já botar a mão na massa. Então, eu te espero aí na próxima aula e até lá.

---

← [Diferenças do agente humanizado](../m01-curso-completo/as09-m01-a02-diferencas-do-agente-humanizado.md) · [O esqueleto do projeto e o PydanticAI](../m01-curso-completo/as09-m01-a04-o-esqueleto-do-projeto-e-o-pydanticai.md) →
