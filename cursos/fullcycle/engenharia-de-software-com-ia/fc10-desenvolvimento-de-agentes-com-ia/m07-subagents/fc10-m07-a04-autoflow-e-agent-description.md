---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 4
titulo: "Autoflow e Agent Description"
duracao: "11:04"
status: transcrita
conteudo_id: 18259
video_id: "5d848d57-6fa3-4076-a86d-a6914fd90f3f"
temas: []
---

# Autoflow e Agent Description

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Tool Transfer To Agent e Autoflow](../m07-subagents/fc10-m07-a03-tool-transfer-to-agent-e-autoflow.md) · [Bloqueio Transfer To Agent para Coordenador e Subagents](../m07-subagents/fc10-m07-a05-bloqueio-transfer-to-agent-para-coordenador-e.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre a descrição dos subagentes e o autoflow, que nós definimos no finalzinho da última aula, mas nós vimos o comportamento durante toda a última aula. Nós vimos que uma vez definido um agente coordenador com seus subagentes, o próprio ADK com seu System Prompt faz com que o roteamento aconteça de forma natural, sem que a gente... tenha que ficar demandando como que vai ser, apesar de que nós conseguimos fazer isso também. Então, para que esse roteamento aconteça, nessa primeira chamada que acontece para a LVM, ou em toda chamada, vai ser passada a lista dos outros agentes, que ele nem vai colocar como subagente, nós vimos isso.

**[00:46]** Ele coloca o agent name e a descrição desse agente. Nós trabalhamos de uma forma arriscada, porque não definimos... A descrição dele. A descrição é ainda mais importante do que o agent name, porque ela vai ser uma frase que vai bater com o que o usuário está pedindo. E isso vai ser de extrema relevância para a LLM decidir para quem ela vai transferir. Ela conseguiu transferir para o consultor de faturas porque eu tenho um consultor de faturas batendo com o list minhas faturas. Mas imaginando num cenário... eu poderia ter um agente de faturas, mas um agente de assinaturas que poderia lidar com faturas também.

**[01:39]** Então, como eu não tenho uma descrição, claro, pode ser uma descrição ambígua, ou não tenho descrição, ou a descrição está muito ruim, pode fazer com que a LLM decida rotear para um agente que não devia e causar um estrago, ou não atender o usuário, ficar confuso. Então, nós temos que fazer a definição da descrição. Isso, apesar de não constar com um parâmetro obrigatório, isso vai ser essencial para a qualidade do nosso projeto. Então, voltando aqui para o código, vamos definir essa descrição, colocando debaixo do name. E o que colocar aqui? Nós temos que tomar cuidado.

**[02:27]** Description não é System Prompt, diferente de System Prompt. Porque no System Prompt nós vamos definir a persona, vamos definir quem ele é, o passo a passo, o que ele tem que fazer. Na descrição nós não vamos definir isso. A descrição tem a ver mais com as capacidades, tem a ver com o casamento de de acordo com o que o usuário está pedindo. Então não é recomendado que a gente coloque você, um consultor de faturas da Acme, não precisa colocar. Nada disso. Não preciso ficar listando tools. É uma descrição que não deve passar de uma linha.

**[03:14]** Então nós podemos colocar assim, especialista em faturas. Não preciso colocar da Acme. Responsável por listar as faturas de um cliente específico. Isso aqui está bom. A LLM até que foi bem. Eu poderia colocar algo também como especialista em gerenciar faturas, mas como nós temos apenas o listar faturas como tool, quanto mais preciso, isso aqui vai casar o tempo inteiro. Mas se isso começar a aumentar o consultor de faturas, ele vai analisar, vai fazer outras coisas, aí eu posso colocar um gerenciamento de faturas. Então, isso aqui é uma boa descrição.

**[04:02]** Vamos acrescentar aqui também. Especialista em assinaturas, responsável por informar o cliente sobre a sua assinatura. Aí eu não preciso colocar esses detalhes aqui. Eles não vão ser relevantes. Tem mais em como casar com o que o usuário está mandando para ativar a delegação para esse agente. Imagina se eu coloco aqui, seja cordial e direto. Isso é o passo a passo, o que ele é. Tem a ver com as capacidades. Mas um erro muito comum é não definir também a descrição do coordenador. Por quê? O controle pode voltar para ele. Então, nós podemos colocar coordenador responsável por intermediar a comunicação, ou melhor, responsável por intermediar a comunicação. Isso aqui já é meio que implícito. Responsável por ajudar o cliente a gerenciar a conta, incluindo faturas e assinaturas.

**[05:20]** Isso aqui está dizendo que ele ajuda a gerenciar. Ele não faz exatamente algo específico. Poderia se criar outras frases também, mas a ideia é justamente não passar do ponto aqui de falar que ele vai fazer alguma coisa ou deixar uma descrição que às vezes, numa execução de um subagente, volte para ele, porque aqui não tem nenhum motivo para voltar para ele. Ele vai passar a bola para o de assinaturas ou de faturas e eles vão continuar. Então vamos fazer um teste diante disso aqui no ADK Web novamente. Então, liste minhas faturas. Então agora selecionando esse carinha daqui, nós vamos ver que a descrição está lá.

**[06:18]** Obviamente nós estamos colocando aqui tudo em português, mas poderia ser tudo em inglês até mesmo para ser mais efetivo. Então vemos aqui que ele está no consultor de faturas. Agora, criando uma nova sessão, quero cancelar minha assinatura. Ele já transferiu para o consultor de assinaturas. E aqui já é um problema, porque ele está pedindo o número do cliente ou e-mail cadastrado. E nós tínhamos feito uma mudança de pedir o ID do cliente dentro do subagente de faturas. Então, deveria estar aqui também.

**[07:13]** A gente já viu ali que abre... brecha para a interpretação. E obviamente abre brecha para a interpretação dado o modelo que nós temos. Você pode usar outro modelo e ele já inferir por conta da documentação da tool, porque ele vai acabar vendo que tem ali o ID do cliente. Tem a documentação, ele já poderia não falar ali de e-mail. Então, quero cancelar minha assinatura. Pronto. Então, agora sim ele pediu correto. Ele está pedindo a ID do cliente e a senha de autenticação.

**[08:01]** Aquilo que nós tínhamos criado. Então, senha secreta. Vai pedir a confirmação. Pronto. Então, aqui nós temos esse subagente, mas agora vamos fazer um outro experimento. Porque, e se eu falar que eu quero listar as minhas faturas? Veja só. Vou listar as minhas faturas. Vê que ele faz o transfer para o consultor de faturas. Isso aqui é interessante, porque marcando e verificando a request, veja que eu sou o consultor de assinaturas. Então, ele passa o operador da conta e passa o consultor de faturas entre os dois.

**[09:03]** Um é o coordenador responsável por ajudar o cliente a gerenciar sua conta, incluindo faturas e assinaturas. E dado também o histórico que já foi feito, porque nós vamos ter dentro de Contents muitas mensagens, começa desde lá do quero cancelar, mas tudo isso é passado para a LLM. Se a gente for olhar em Tracing, quando faz aqui a chamada, tudo está sendo juntado. Então ele passa... O operador da conta é o consultor de faturas, então ele decidiu, olha, faz aí o transfer to agent já para o consultor de faturas. Não precisaria acionar o operador da conta. Nós conseguimos fazer um controle mais específico de obrigar os subagentes a não transferirem para os seus irmãos.

**[10:04]** Ou até podemos proibir dele transferir para o coordenador. Existem essas configurações. Mas da forma que está aqui, o AutoFlow vai tomar a decisão mais eficiente. Porque passando o System Prompt da forma que foi, a tendência, como não é determinístico, nós não sabemos, mas a tendência é que ele dê preferência para esse cara, porque a gente falou que é especialista em faturas. Isso aqui vai ter um peso tremendo. Então, essa definição que nós estamos aqui no momento... É a definição mais básica recomendada para que nós trabalhemos com os subagentes.

**[10:49]** Uma descrição numa frase que demonstre as capacidades e não o que tem que ser feito. Ela não briga com o System Prompt. Ela é usada apenas para delegação.

---

← [Tool Transfer To Agent e Autoflow](../m07-subagents/fc10-m07-a03-tool-transfer-to-agent-e-autoflow.md) · [Bloqueio Transfer To Agent para Coordenador e Subagents](../m07-subagents/fc10-m07-a05-bloqueio-transfer-to-agent-para-coordenador-e.md) →
