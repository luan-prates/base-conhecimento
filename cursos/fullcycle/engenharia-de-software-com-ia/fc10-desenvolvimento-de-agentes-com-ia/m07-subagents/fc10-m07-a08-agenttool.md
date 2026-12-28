---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 8
titulo: "Agenttool"
duracao: "07:14"
status: transcrita
conteudo_id: 18263
video_id: "fd3bd8c7-828a-4bb7-b6ba-436bfd177a53"
temas: []
---

# Agenttool

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Agente Mode Single Turn](../m07-subagents/fc10-m07-a07-agente-mode-single-turn.md) · [Agente Mode Task](../m07-subagents/fc10-m07-a09-agente-mode-task.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar do Agent Tool, que é uma outra abordagem, uma outra alternativa ao Single Churn. Nós vimos que o agente acaba se tornando uma tool, ele é invocado sem a transferência de controle para ele, ele executa alguma coisa e retorna um resultado. A questão é que, quando nós utilizamos o Single Churn, tudo o que está acontecendo é transparente na mesma sessão. Que nós estamos trabalhando. Nós não chegamos ainda nesse conceito de sessão, vamos aprender daqui a pouco. Mas aqui em cima nós podemos criar uma sessão, você já fez isso nessas ferramentas como ChatGPT, Cloud AI, você sempre cria uma nova sessão e vai interagindo até que você Resolva o seu problema ou até que não faça mais sentido.

**[00:52]** Então, com o SQL Churn, tudo fica registrado, fica presente, fica auditável, fica transparente. Mas às vezes nós queremos utilizar o agente só para poder executar alguma coisa e retornar, não queremos que ele tenha contato com o usuário, mas queremos deixá-lo de forma isolada. Aí que entra esse Agent Tool. Então aqui eu criei um novo exemplo copiando o que nós já tínhamos feito. Então, nós temos aqui embaixo o Acme Status Subagent, que está declarado com o Single Churn, nós vamos remover essa opção e nós vamos englobar o Agent Tool em volta dele.

**[01:41]** Porém, veja só, isso aqui transforma o agente numa tool no mais puro do conceito. Então, nós declaramos isso em tools e não em agents. Aí vamos importar aqui em cima. O Agent Tool. Ok. Então, nós vamos fazer o ADK Web, depois que ele fizer o source do env. Então, aqui vai ser o Agent Tool. Pronto.

**[02:32]** Então, agora vamos recarregar essa página. Nós já temos uma memória fotográfica de como ficou a execução da aula anterior. Ótimo, então vamos colocar o List Minhas Faturas. Ele vai acabar dando um erro, vai cair aqui no Acme Status. Nós já vimos logo de cara que o Acme Status não transparece a tool que ele vai usar. Nós estamos transformando o agente em uma tool, mas ele também tem uma tool interna, que é a verificação do status. Então, isso já não aparece. Ele até mostra o Acme Status, como se fosse, na verdade, ele é uma tool agora do agente coordenador.

**[03:23]** Ele é a mesma coisa que um Cancelar Assinatura, Listar Faturas. Aqui nós podemos ver nessa transferência como está sendo a chamada. Então, você é o atendente, aí estamos, aqui até poderia, seria correto mudar para ele usar a tool de Acme Status, mas nós podemos fazer um teste também. Então, na lista de subagents, ele não está aparecendo, e antes também não aparecia, quando é Single Churn. Então, nós temos o Transfer to Agent e o Acme Status. A forma como ele é abordado não muda, é só a forma como ele vai ser executado. Então, vamos dar continuidade.

**[04:18]** Colocando o cliente 123. Pronto, então nós vemos aqui que ele fez a execução. E quem mantém o controle da conversa é o operador da conta. Nós não vemos que há um novo agente. Então há essa privação. Quando esse agente que vai ser executado como um ator invocado, ele cria uma sessão separada para ele. Diferente da sessão que nós estamos. Então isso faz com que ele meio que rode numa caixa preta.

**[05:04]** Então numa situação em que eu quero executar, só pegar o resultado, não me interessa o que está acontecendo lá dentro, eu não quero que essa execução faça parte da minha sessão, vamos supor que eu esteja trabalhando com dados sensíveis, nós podemos utilizar o agent tool. Aqui ele vai ser... literalmente descartado, não vai fazer, se eu recarregar de novo essa sessão, nós não temos detalhes do que aconteceu dentro do agente que é um agent tool. Então nós teríamos que corrigir aqui, quando algum subagente retornar um erro do sistema, use a tool AcmeStatus. O modelo obviamente vai improvisar, mas não devemos deixar chance para... Ambiguidade.

**[06:02]** Então nós podemos fazer essa mistura, não tem problema nenhum de ter modelo modeChat, single churn, coagent2. A questão é a escolha. Nesse caso do status, não tem necessidade, a princípio, eu vejo que não tem necessidade de mantermos detalhes sobre essa execução, eu só quero verificar o status dado o problema que aconteceu. Então é algo muito simples. Isso vai até economizar mais contexto. Economizando mais contexto, estamos economizando dinheiro. Então ele não é um mode, mas ele entra sempre em confronto com o single churn.

**[06:51]** Nós já entendemos essa diferença. Aqui nós vamos ter a mesma sessão, rastreabilidade, transparência, enfim. Às vezes nós podemos querer isso, às vezes não. Você vai decidir de acordo com o contexto do que vai ser executado no seu agente.

---

← [Agente Mode Single Turn](../m07-subagents/fc10-m07-a07-agente-mode-single-turn.md) · [Agente Mode Task](../m07-subagents/fc10-m07-a09-agente-mode-task.md) →
