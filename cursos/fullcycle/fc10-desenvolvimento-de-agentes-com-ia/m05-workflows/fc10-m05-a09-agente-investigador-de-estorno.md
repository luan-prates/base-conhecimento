---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 9
titulo: "Agente investigador de estorno"
duracao: "09:54"
status: transcrita
conteudo_id: 18573
video_id: "d7bac9f6-8026-490d-90f4-c3975fd6b8b8"
temas: []
---

# Agente investigador de estorno

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Reflexão sobre determinismo e não-determinismo](../m05-workflows/fc10-m05-a08-reflexao-sobre-determinismo-e-nao-determinismo.md) · [Estorno automatizado](../m05-workflows/fc10-m05-a10-estorno-automatizado.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o Investigador do Estorno, que vai ser o nosso agente no meio do workflow, que vai fazer a investigação e vai dar o veredito se tem algo indevido para ser estornado. Ele não vai executar nada que mude o estado do sistema. Então, vamos brincar com esse agente. Eu já fiz a criação dele. Ele tem a parte de Dev, como nós já tínhamos aprendido, nós vamos testar ele de forma separada no ADK Web. E aqui está o código-fonte dele. Então, tem o nome, a descrição, ele vai ser o especialista em julgar a política de Refund. Tem a sua instrução, ele tem um retorno, uma saída estruturada com a sua key, e tem acesso a uma tool de Find Invoices, porque no meio do processo ele vai...

**[00:59]** usar o Customer ID para buscar as invoices do cliente. E aí ele recupera isso, traz para o meio do contexto e faz a investigação. Então, antes, na verdade, de ver o código-fonte, nós vamos ver que essa tool está presente aqui na parte de Tools, é o Billing Tools. Recebe o Customer ID, nós já temos no State. Também sabemos que... Pode ser pego com o toContext. Podemos passar ali toContext .state para poder fazer a captura. Então, diretamente já fazemos o listInvoices. Então, esse billing que está aqui é um mock. Vamos supor que a gente tivesse uma API de billing. Então, como no Platform Status nós temos uma API fake, temos também para o billing.

**[01:58]** Então, temos aqui o endereço fake, as invoices que... É um dicionário e a chave desse dicionário é um valor composto entre o ID do cliente e o mês. Nós vamos sempre lidar com o mês para poder identificar os problemas. Então, por exemplo, tem essa aqui que foi cobrada duas vezes e vai ficar na faixa que nós podemos fazer o estorno automático, que nós vamos fazer depois. Então, tem essa linha duplicada, está dentro dos 50 dólares, 50 reais. E tem até um mais abaixo aqui, que é o duplicado acima de 50 reais, que nós podemos testar outra lógica também. Enfim. Então, mais aqui abaixo, nós vamos ter a configuração do servidor e as operações. Então, veja. Eu tenho listInvoices.

**[02:55]** Tem o mock da chamada, ele vai devolver as invoices. Se eu quiser pegar apenas uma, ele vai buscar apenas uma invoice. E o issue Refund. que vai ser a operação que nós vamos fazer esse re-estorno. Passa o Customer ID, o Amount e o Reason, ele vai fazer o estorno para o usuário de alguma forma. Isso aqui não importa no nosso projeto. Se ele está fazendo devolução de cartão de crédito ou qualquer coisa assim, é só para simbolizar essa operação. Então, são três operações que nós temos no nosso servidor. Listar as faturas, pegar invoice e fazer o refund. Então a nossa tool, onde está a tool, ela chama o billing direto e ela tem acesso aos métodos.

**[03:48]** Tudo que não está com underscore antes são métodos acessíveis. Enfim, então o nosso agente acessa, vamos pegar novamente o nosso agente, ele vai acessar essa tool. Em termos de saída estruturada, esse nosso agente tem que emitir uma decisão, que vai ser o veredito, ou é para fazer o refund, que é para estornar, nós vamos fazer o estorno automático, ou é para escalar. A ideia aqui do escalar um ser humano é fazer um registro em algum lugar em que um ser humano vai analisar aquele ticket e ele pode tomar ações lá, ou até mesmo voltar para esse workflow e tomar alguma providência.

**[04:38]** Mas nós estamos falando aqui do human in the loop, então de qualquer forma vai ter o ser humano no meio do processo. Tem o mês que identificou a fatura que é para ser estornada, os itens envolvidos, que vai ser uma lista das linhas indevidas, e o reasoning, o raciocínio, que é justificar essa decisão para... Vou fazer um handoff humano, se nós vamos escalar ou estamos fazendo o estorno por tal motivo. Isso é importante porque fundamenta o que nós estamos fazendo. No System Prompt, nós vamos falar a persona do agente, que ele é o investigador de Founder Alchemy Cloud, seu único trabalho é julgar a política.

**[05:27]** Aí ele tem acesso à mensagem do ticket e ao Customer ID. A primeira coisa que vai ser feita, nós temos três passos. A primeira coisa, usar a tool de find invoices, ele vai buscar as faturas uma vez e aí vai identificar as informações. Caso contrário, se o cliente não tiver nada, então o veredito é escalar, porque às vezes pode ser que tenha alguma questão, então o escalar significa que um ser humano vai olhar. No passo dois, vai ser julgada a política. É aí que vai brilhar esse não determinismo com a gente de A. Porque nós pegamos a fatura, temos o que é legítimo não estornar, o que é indevido, por exemplo, a questão de duplicidade.

**[06:19]** Imagina que dependendo do contexto da empresa, nós poderíamos colocar aqui várias regras que poderiam ser analisadas, que demoraria um pouco de tempo para um ser humano poder fazer toda essa análise. Imagina em grande escala ao longo dos dias e semanas. Então essa política, aqui, ganharia em produtividade. E aí eu ponto, porque aqui como eu não estou tomando nenhuma decisão, essa decisão depois fica para um function code em um nó, então nós ainda vamos ter a validação disso. Então, no veredito final, se há linhas indevidas, ele vai colocar um decision refund, vai colocar o mês, os itens. Nunca informe o valor apenas dos IDs, Se não há linhas indevidas, a fatura é legítima, Ou a mensagem não permite escolher o mês com segurança, Então vai para o escalate, decisão igual escalate.

**[07:17]** E o reason é apenas uma justificativa curta e objetiva, Vira contexto do handoff se escalar. E aí tem aqui o formato oficial da saída. Então o nosso agente não tem... nenhuma complexidade em si, Mas ele carrega essa regra importante de análise, Essa inteligência de como que vai ser feita essa análise dos estornos. Então vamos fazer aqui um ADK passando todo o caminho do ReFound Investigator, Agora apontando para o Dev, que nós possamos brincar. Então agora, se Eu só recarregar ele Aqui, nós precisamos de duas informações.

**[08:08]** Que são TicketMessage e o CustomerID, ambos no Station. E a gente envia qualquer coisa aqui na mensagem. Então vamos preencher O TicketMessage, falando Assim, estorno da fatura de junho de 2026. E o CustomerID, que É o C203, que eu sei que tem um duplicado, para que nós possamos analisar. Vamos dar o Enter, então veja só, Tem o Find Invoices, ele retorna as invoices, então tem a decisão.

**[08:57]** Decisão Refund, o Mês de junho, o item que é somente o item devido, Porque o outro foi cobrado de forma devida, e a Reasoning, É identificada a cobrança de duplicidade do plano PRO no mês de junho de 2026, O item de ID, É a cópia excedente e será estornado. Então, imagina acrescentando uma lógica mais complexa, Nós podemos fazer uma análise muito legal E permitir que esse processo seja totalmente automatizado, Que ganharemos uma produtividade incrível. Enfim, então, Esse a gente vai emitir esse parecer e aqui que nós vamos fazer a junção, Ganhar as vantagens do determinismo.

**[09:48]** Pegamos esse parecer e aí nós vamos executar num nó com o function code.

---

← [Reflexão sobre determinismo e não-determinismo](../m05-workflows/fc10-m05-a08-reflexao-sobre-determinismo-e-nao-determinismo.md) · [Estorno automatizado](../m05-workflows/fc10-m05-a10-estorno-automatizado.md) →
