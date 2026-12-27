---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 2
titulo: "Primeiro Exemplo de Subagents"
duracao: "07:19"
status: transcrita
conteudo_id: 18257
video_id: "38a12982-cb31-4534-8ecd-437e92a181e2"
temas: []
---

# Primeiro Exemplo de Subagents

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Introdução aos Subagents](../m07-subagents/fc10-m07-a01-introducao-aos-subagents.md) · [Tool Transfer To Agent e Autoflow](../m07-subagents/fc10-m07-a03-tool-transfer-to-agent-e-autoflow.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ter o primeiro exemplo com subagentes. Eu dupliquei o operador conta acrescentando essa pasta de subagent, operador conta subagent, e nós vamos trabalhar aqui para preservar o exemplo anterior. Então, nós temos o agente que pode listar faturas, cancelar assinatura. Nós não estamos nos preocupando aqui em... fazer uma boa divisão sobre o que nós conversamos na última aula, de pensar se caberia subagente ou não. Nesse caso aqui não caberia subagente porque nós temos um agente muito simples, então é importante falar isso. Mas vamos pegar essas duas tarefas, essas duas responsabilidades do agente, que é tirar dúvidas da fatura e cancelar a assinatura e transformar isso...

**[00:56]** em subagentes. Eu vou criar os subagentes dentro desse arquivo, mas eu poderia criar um outro arquivo separado, com qualquer nome, e colocar esses agentes lá. O que importa no padrão, na convenção do ADK, é que você tenha uma pasta com o agent.py. Agora, se você tem os subagentes e onde que eles vão estar, pode estar até em outra pasta, não tem problema nenhum. Então, eu vou começar pelo consultor de faturas. Vou adicionar um subagent na variável para ficar fácil de lidar. Um subagent nada mais é do que um próprio agent. No caso do ADK não tem nenhuma classe separada. Então colocamos um nome para ele que pode ser o próprio consultor de faturas. Não preciso colocar subagent aqui.

**[01:42]** A variável serve para que fique fácil. E vamos deixar com que... A IA preencha, o restante vamos avaliar. Obviamente, nós não vamos listar faturas mais aqui, não é competência mais do agente coordenador. O modelo podemos deixar o mesmo, mas aí nós ganhamos aquela liberdade de definir o modelo mais adequado, que vai trazer mais custo ou menos custo, dependendo do que nós queremos. No System Prompt, vamos ver o que está sendo colocado aqui. Você é um consultor de faturas da Acme, ok. Nós colocamos justamente isso aqui.

**[02:28]** Você é responsável por listar faturas de um cliente específico. O usuário precisa fornecer o ID. Isso aqui não é necessário porque nós já podemos colocar isso no agente principal. Isso vai satisfazer tanto a esse subagente de listar faturas quanto o de assinatura. Então, isso aqui já é mais do que suficiente. Na verdade, seja cordial direto, eu vou tirar também. Ele vai ser responsável, apenas por fazer a listagem de faturas e obviamente aqui nós poderíamos colocar quaisquer outras informações. Se ele é um consultor de faturas, poderia ter somatórias ou uma análise mais distinta sobre aquilo que foi pesquisado. Então, esse tirar dúvidas sobre fatura do cliente, eu poderia remover daqui sim ou não. Não temos a resposta porque...

**[03:26]** Isso aqui pode ser bom para ele entender o contexto que ele tem, mas uma vez que eu tenho subagente, Esse contexto vai acabar sendo agregado. Nós vamos verificar isso depois, mas por enquanto nós vamos tirar essa informação daqui. Então agora eu tenho subagentes em que eu encaixo todos os meus agentes que eu quero. Aqui tem um underscore. Pronto. Então agora vamos criar... O consultor de assinatura, que acho que a IA vai nos ajudar, ela pegou aqui consultor de assinaturas, você é responsável por, tem o modelo e agora tem a tool. Então, nesse caso, o nosso agente coordenador não tem mais nenhuma tool. Ele pode ter ou pode não ter.

**[04:27]** Ele pode fazer outras coisas que não estão no subagente. Aqui só não está alinhado e a ideia também não está. Aliando de forma default. Então, a princípio, não mudou nada. Então, por isso que nós temos que tomar cuidado. Isso aqui também vai acabar saindo. E você é responsável por restou a questão das informações sobre assinatura. Nós não temos isso. Nós colocamos isso apenas de praxe. Nós precisamos adicionar o outro consultor de assinaturas. Então, pronto. Temos um agente coordenador com dois subagentes. E não temos nenhuma informação sobre o que ele tem que fazer. Ele só vai receber o ID do cliente e ser cordial e direto. Então, vamos rodar esse agente. Primeiro, quero listar minhas ações.

**[05:24]** Vou pedir o ID. Está correto. 2024 e tudo mais. Quero cancelar minha assinatura. Então, ele está pedindo aqui o ID do cliente. E também a minha senha secreta. É assim. Pronto. Vou dar a confirmação. Sua assinatura foi cancelada com sucesso. Então veja que nós conseguimos fazer as duas coisas com o mínimo de prompt.

**[06:12]** Mesmo utilizando um modelo muito barato e que não tem tanta qualidade assim, ele conseguiu desempenhar tudo o que foi necessário. Obviamente temos muitas coisas acontecendo aqui, nós não vamos ver exatamente nessa aula, mas aqui fica como lição. Isso serve também para qualquer framework. Todos esses não-dizeres ou delimitação eficiente que nós fizemos no System Prompt vai ser aquele centavos agregado a milhares de solicitações. que vai ser uma economia expressiva a médio e longo prazo. Com isso aqui feito, nós já tivemos esse primeiro contato, como que é fácil criar os subagentes com o ADK, nós vamos entender como essa comunicação está acontecendo na próxima aula.

**[07:12]** Nós vamos fazer um debug com o ADK Web e ver várias outras coisas aprofundando um pouco mais nesse conceito.

---

← [Introdução aos Subagents](../m07-subagents/fc10-m07-a01-introducao-aos-subagents.md) · [Tool Transfer To Agent e Autoflow](../m07-subagents/fc10-m07-a03-tool-transfer-to-agent-e-autoflow.md) →
