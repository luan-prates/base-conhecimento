---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Tools"
aula: 3
titulo: "Fluxo de Invocação da Tool"
duracao: "04:57"
status: transcrita
conteudo_id: 18100
video_id: "0554ea4c-e7a5-4d9d-aeae-87ed44153d6a"
temas: []
---

# Fluxo de Invocação da Tool

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Tools](fc10-m03-tools.md)

← [Como Criar Uma Boa Tool](../m03-tools/fc10-m03-a02-como-criar-uma-boa-tool.md) · [Rodando Agentes com Adk Web](../m03-tools/fc10-m03-a04-rodando-agentes-com-adk-web.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos entender como essa tool é invocada. Esse conhecimento também é crucial para que você evolua. Porque uma vez que o agente é executado, e eu mandei um listar faturas como usuário para ele, listar minhas faturas, o que acontece? Ele já vai e executa logo de cara, ou pede autorização para a LLM, como que ele comunica as coisas com a LLM. Eu tenho um diagrama de sequência que ilustra isso. Então, o usuário vai mandar a mensagem dele. Bate primeiro no agente. A gente nem tem ainda nada da LLM. O agente já está rodando, nós estamos acessando, no caso, via CLI. Então, o agente vai carregar, ele carrega ali todo o ambiente dele e vai enviar esse prompt para a LLM, listar minhas faturas.

**[01:05]** Então, a LLM vai ver, poxa, tem ali as instruções que é para atender em relação a essa questão financeira. Está óbvio que eu preciso do ID do cliente, mesmo antes de colocar uma instrução como essa. Se a gente tirasse, ele iria pedir, ele iria inferir isso. Então, ele volta com uma resposta para o agente falando, olha, você precisa pedir o client ID. Essa resposta já está prontinha. Então, a gente pega e manda essa resposta para o usuário. Então, fica lá o terminal esperando. Logo em seguida, o usuário envia o cliente 123.

**[01:57]** Então, lembre-se que nós temos nessa seção que está sendo executada, tudo vai sendo juntado. O contexto vai crescendo com o input e o output. Ele pega... isso que foi enviado, mais o histórico. E aí, a LLM volta uma resposta para o agente, falando, olha, chama o listar faturas. Mas como que a LLM sabia disso? Logo aqui nesse primeiro prompt que foi enviado, eu tenho, vou colocar aqui, eu tenho o system prompt, mais outras informações, como as tools.

**[02:51]** Eu tenho, na verdade, o system prompt, mais a mensagem do usuário, mais as tools. E, obviamente, aqui nós recebemos essa informação de novo. Então, são muitas coisas passadas para a LLM. Então, ela sabe desse conceito também. Então, ela vê que existe essa tool que tem a docstring, que tem os parâmetros, que tem o seu próprio nome. Então, ela infere que... precisa chamar ou listar faturas. Então, o agente recebe esse comando, ele executa a tool, a tool vai devolver as faturas, aí o agente envia o resultado para a LLM, mas envia o resultado com todo o histórico antes já feito, com a mensagem inicial, etc., com tudo.

**[03:55]** Então, o agente... Decide se às vezes ele vai formatar ou fazer qualquer outra questão. Então, ele devolve a resposta final para o agente, o agente devolve a resposta mostrando todas as faturas de forma formatada ou de qualquer outra forma que seja. Então, isso aqui deixa claro que o agente é como se fosse um subordinado da LLM. Ele faz as operações... Uma vez que a LLM está orientando ele a fazer. Sempre funciona dessa forma. Porque pode parecer que o listar faturas está sendo executado dentro da LLM. Lembre-se, a LLM é um cérebro que não faz nada.

**[04:44]** Você só manda as coisas para ela e ela pensa no que precisa ser feito. Mas o chão de fábrica, quem faz mesmo é o próprio agente.

---

← [Como Criar Uma Boa Tool](../m03-tools/fc10-m03-a02-como-criar-uma-boa-tool.md) · [Rodando Agentes com Adk Web](../m03-tools/fc10-m03-a04-rodando-agentes-com-adk-web.md) →
