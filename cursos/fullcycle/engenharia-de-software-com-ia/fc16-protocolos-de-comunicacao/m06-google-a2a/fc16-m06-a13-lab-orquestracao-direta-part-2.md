---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 13
titulo: "LAB Orquestração Direta part 2"
duracao: "08:01"
status: transcrita
conteudo_id: 18927
video_id: "79839a90-f4c4-4e15-9a45-cadbba12b89d"
temas: []
---

# LAB Orquestração Direta part 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [LAB Orquestração Direta part 1](../m06-google-a2a/fc16-m06-a12-lab-orquestracao-direta-part-1.md) · [LAB Orquestração Direta part 3](../m06-google-a2a/fc16-m06-a14-lab-orquestracao-direta-part-3.md) →

## Resumo da plataforma

### Grounding no agente de logística
O agente de logística recebe um `invoke_llm` com prompt ancorado em um `knowledge` explícito. Esse grounding restringe a geração a rotas verificadas, em vez de deixar o modelo responder com conhecimento genérico. No laboratório, a base aparece hardcoded, mas a função arquitetural é a mesma de um RAG simples: injetar fatos recuperados antes da geração. Isso importa porque a resposta da logística alimenta a consolidação feita pelo estoque, então uma saída alucinada contaminaria toda a cascata.

### O helper `chamar_agente` como cliente A2A encapsulado
Retomando a orquestração direta já estabelecida, a virada concreta acontece no import do helper `chamar_agente`. Essa função encapsula a burocracia do cliente A2A — discovery, envio de mensagem, polling e extração da resposta — para que o agente chamador não replique esse fluxo em cada integração. O efeito prático é separar a lógica de negócio da mecânica protocolar: o estoque decide quando consultar logística, mas não precisa reimplementar o ciclo completo da chamada. Uma alternativa seria instanciar o client A2A diretamente no executor, com mais controle e mais boilerplate.

### A linha em que o estoque deixa de ser apenas servidor
O ponto mais importante do código é a chamada ao agente de logística passando o fornecedor. É nessa linha que o `StockAgent`, que começou atendendo o GenUI como servidor A2A, assume temporariamente o papel de cliente A2A de outro agente. Cliente e servidor, portanto, não são tipos fixos do processo; são papéis operacionais exercidos em momentos diferentes da mesma Task. Essa mudança de papel é o núcleo da orquestração direta implementada no laboratório.

### Status updates antes e depois da chamada entre agentes
Os status updates ao redor da chamada existem para preservar observabilidade durante a delegação. Antes de consultar logística, o estoque publica progresso para indicar que entrou em uma etapa dependente de outro agente; depois, publica novo update para sinalizar retomada e continuidade da consolidação. Isso evita a percepção de travamento na interface e mantém o lifecycle da Task inteligível para quem acompanha a execução. Se esses updates forem omitidos, a chamada lateral continua funcionando, mas o consumidor perde contexto operacional sobre o que está acontecendo.

### Topologia de execução com três processos
A execução local do laboratório exige três processos separados: servidor do agente de logística, servidor do agente de estoque e aplicação de interface. Essa separação deixa visível a topologia real da cascata, porque cada papel roda de forma independente e pode ser inspecionado isoladamente em terminal próprio. Em troubleshooting, isso ajuda a distinguir falha de inicialização, erro na chamada A2A e problema de interface. Em produção, esses processos podem até ser distribuídos em hosts diferentes, mas a relação lógica entre eles permanece a mesma.

### GenUI conhece apenas o estoque
O GenUI enxerga somente o agente de estoque exposto na porta configurada. Isso significa que a logística não faz parte do contrato visível para a interface; ela é uma dependência interna resolvida pelo próprio estoque durante o processamento. Essa escolha reduz acoplamento no cliente e concentra a decisão de delegação no especialista que entende quando dados logísticos são necessários. Se amanhã a logística mudar de endpoint ou for substituída, o GenUI continua estável desde que o estoque preserve seu contrato.

### A2A client/server no mesmo fluxo
Um mesmo agente pode alternar entre A2A server e A2A client sem quebrar a semântica do protocolo, desde que mantenha corretamente o lifecycle da Task que está atendendo. No laboratório, o estoque recebe a solicitação, delega parte do trabalho e depois consolida a resposta final para o consumidor original. Essa composição é valiosa porque aproxima a decisão de chamar outro agente do contexto de negócio que realmente sabe quando a dependência externa faz sentido. O resultado é uma arquitetura menos centralizada e mais aderente ao domínio.

### Execução do teste e leitura do comportamento esperado
Ao subir os três processos e enviar um pedido como “verifique a reposição da LG”, o comportamento esperado é a interface falar apenas com o estoque, enquanto o estoque consulta logística nos bastidores. O usuário não precisa conhecer a existência do segundo agente para receber uma resposta consolidada. Quando algo falha nesse fluxo, a inspeção deve começar pela ordem de subida dos serviços, pelas portas configuradas e pelo ponto exato em que o helper `chamar_agente` é invocado. Esse tipo de teste valida não só a lógica de negócio, mas também a transição real de papéis entre server e client.

## Transcrição

**[00:00]** Olá pessoal, chegamos ao laboratório mais importante deste módulo. Até agora, nossos clientes conversavam com um único agente por vez. Mas no mundo real, se temos em produção, precisamos de agentes conversando entre si, de forma autônoma ou semi -autônoma. Tem um maestro, um coordenador central. Então, nós vamos construir aqui um agente que atua ao mesmo tempo, como servidor e cliente A2A. Então, pensem no e -commerce, o usuário digita, verifique a reposição de Samsung. Nosso front -end em Strelitz só conhece o agente de estoque. É aqui que entra o workflow 100 % agente. O próprio estoque entende que precisa de dados de transporte para fechar o relatório. De forma totalmente autônoma, ele dispara uma chamada gateway para o agente de logística, coleta as informações e monta a resposta final. Para o cliente, tudo é mágico e transparente. Então, vamos só dar uma olhada aqui no agente de logística.

**[00:55]** Dá uma olhada no agente logístico. Ele roda na porta 9001. O código dele já está pronto, pessoal. Vocês não precisariam ter editado nesse laboratório. Mas vamos dar uma olhada aqui. Vamos dar uma olhada na classe logística agent. Logística agent. Olha só. Bem, aqui tem o invoke LLM. Tá bom? O invoco LLM, pessoal, ele tem até um prompt. Eu vou ser analista de logística, de e -commerce, usar apenas informações do contexto, tá? Então, neste caso aqui, pessoal, reparem que a gente está fazendo um ground, tá? O que é o ground?

**[01:46]** Nosso prompt injeta uma base de conhecimento com rotas verificadas. Neste caso aqui, eu fiz uma rota hardcoded, tá, pessoal? Mas, tipicamente, isso é uma pesquisa em banco, alguma coisa nesse sentido, tá? Então, o modelo fica estritamente amarrado a este contexto. Isso aqui é o equivalente ao que os sistemas de RAG fazem. Quando a gente vai implementar o sistema de RAG, basicamente, o RAG entrega para o agente informações que são fatos, que a gente está entregando factualidade. Então, se você perguntar de um fornecedor que não está lá, ele não vai dar uma resposta genérica. Isso é o que a gente chama de incontext learning. De longe, a técnica mais simples e eficaz para blindar seus agentes contra alucinações. E aqui está o Knowledge.

**[02:32]** Agora, vamos para o nosso agente de estoque, tá? Bem, aqui está a estrela da nossa aula, né, pessoal? Que é o agente de estoque, tá? Ele é o nosso orquestrador, beleza? Que é o Stock Agent. Ele é o nosso orquestrador. No Lab, esse arquivo tinha alguns chudos, né? Mas aqui, obviamente, aqui a ideia, eu já trouxe os gabaritos. Vamos ver exatamente o que vocês deveriam ter feito. o destaque vamos vamos primeiro aqui no importe vamos lá ó é que que que a gente fez cara a gente a gente fez o importe do equipe cliente tá bom é chamar a gente vamos ver aqui ó vamos colocar aqui vou pegar pera aí tinha esquecido pessoal de fazer eu falei isso aqui agora tá aqui então primeira coisa que a gente deveria ter feito cadê aqui Aqui, ó. É o A2A client chamar a gente, tá?

**[04:03]** Copiei o gabarito e colei aqui, tá? Então, o grande segredo da orquestração direta é esse import, que é o nosso helper A2A, tá bom? Esse cara aqui, ó. Toda a burocracia do protocolo, né? Vamos dar uma olhada nele? Toda a burocracia do protocolo, discovery, tá? Message, pull, extração, tudo, ela está escondida dentro dessa única função aqui, tá, pessoal? E... Depois, olha só, vamos dar uma olhada aqui na parte dos fatos, tá? Que é o chamar agente. Vamos colocar aqui, ó. Ó, chamar o agente de logística passando o fornecedor. Então, eu quero chamar o agente de logística, né? E eu vou passar o fornecedor, tá?

**[04:52]** Olha, até sugeri, olha que legal. Mas não era isso que eu queria, não. Era só para mostrar para vocês a ideia funcionando. Mas o ponto é o seguinte, ó. Aqui está a linha mágica. Com ela, o estoque que nasceu como servidor invoca um helper class, que é o chamar a gente. E no final, vira cliente do agente de logística. E note que antes e depois da chamada, nós enviamos atualizações de status. Então, olha só. Antes e depois, a gente envia atualizações de status. Beleza?

**[05:40]** E isso garante que a tela do usuário não fique congelada enquanto os agentes conversam nos bastidores. Então, o que nós vamos fazer agora? Nós vamos testar. Então, eu vou abrir um terminal aqui. Na verdade, três terminais. Vou abrir mais um terminal. Deixa eu colocar todos no mesmo. Beleza. Vou fazer a mesma coisa nos outros. Vou abrir mais um. Vou abrir mais um. O que eu fiz, pessoal? Eu abri três terminais.

**[06:30]** dentro da parte de Lab e ativei o Envy. Então, no primeiro eu quero fazer isso aqui. No primeiro eu quero inicializar o agente de logística. No segundo eu vou inicializar o agente de estoque. E no terceiro eu vou inicializar a nossa aplicação. Vocês não viram, mas ela abriu aqui em uma outra tela. Vou mostrar aqui para vocês. E ele falou que o servidor de estoque está online.

**[07:17]** Agora... Olha só a nossa interface, pessoal. O Steelit está rodando com o agente de GenUI. Depois eu explico melhor. Ele tem a própria LLM para interpretar seu pedido e decidir se aciona a ferramenta de estoque. Então, detalhe importante. Ele só enxerga estoque na porta 9002, tá? Tá aqui, ó. Então, para o GenUI, o agente de logística simplesmente não existe, tá? Então, vamos digitar aqui, ó. Verifique a reposição da LG. Deu um erro aqui, pessoal? Eu vou corrigir e eu volto, tá bom?

---

← [LAB Orquestração Direta part 1](../m06-google-a2a/fc16-m06-a12-lab-orquestracao-direta-part-1.md) · [LAB Orquestração Direta part 3](../m06-google-a2a/fc16-m06-a14-lab-orquestracao-direta-part-3.md) →
