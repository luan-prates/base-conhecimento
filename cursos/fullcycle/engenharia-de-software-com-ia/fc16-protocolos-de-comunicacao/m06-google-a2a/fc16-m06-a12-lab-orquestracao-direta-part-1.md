---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 12
titulo: "LAB Orquestração Direta part 1"
duracao: "04:09"
status: transcrita
conteudo_id: 18926
video_id: "1238edc6-fa6c-4c22-a878-ae3d10ffbef9"
temas: []
---

# LAB Orquestração Direta part 1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [Multi-Turno e Input Required](../m06-google-a2a/fc16-m06-a11-multi-turno-e-input-required.md) · [LAB Orquestração Direta part 2](../m06-google-a2a/fc16-m06-a13-lab-orquestracao-direta-part-2.md) →

## Resumo da plataforma

### Orquestração central versus orquestração direta
Orquestração central concentra a decisão de coordenação em um nó único, como ocorre em topologias com um maestro que escolhe qual agente chamar, em que ordem e com qual contexto. Esse desenho simplifica o controle inicial, mas cria gargalo de conhecimento e ponto único de falha, porque toda a inteligência de composição fica presa no coordenador. Orquestração direta remove esse intermediário: um agente especializado pode chamar outro agente por conta própria quando identifica que depende de uma capacidade externa para concluir seu trabalho.

### O que caracteriza a orquestração direta entre agentes
Orquestração direta acontece quando um agente deixa de ser apenas executor de uma requisição recebida e passa a atuar também como consumidor de outro agente durante o mesmo fluxo. O ponto central não é só haver múltiplos agentes, mas haver colaboração descentralizada entre eles. Isso muda a arquitetura porque a composição do workflow deixa de estar toda fora dos especialistas e passa a emergir dentro do processamento de cada agente.

### Papel duplo do agente de estoque
O agente de estoque ocupa dois papéis no mesmo fluxo: primeiro, recebe a solicitação do GenUI como servidor A2A; depois, ao detectar necessidade de dados logísticos ou alfandegários, assume o papel de cliente A2A para consultar o agente de logística. Esse comportamento é a peça nova da arquitetura, porque o estoque não apenas responde ao usuário: ele coordena uma subtarefa externa para completar sua própria resposta. Um agente com papel duplo continua sendo um especialista de domínio, mas agora também participa ativamente do encadeamento multiagente.

### Topologia GenUI → estoque → logística
Retomando o cenário de e-commerce já conhecido, a topologia agora forma uma cascata: o GenUI fala com estoque, e estoque fala com logística. O GenUI continua sendo a interface de entrada, mas deixa de carregar a responsabilidade de coordenar todos os especialistas. A consequência é que a lógica de composição fica mais próxima do domínio que realmente sabe quando precisa escalar a consulta para outro agente.

### Agente cliente e agente servidor no mesmo ecossistema
Agente servidor é o que expõe capacidade para ser invocado; agente cliente é o que consome a capacidade publicada por outro agente. Na orquestração direta, essas funções não são identidades fixas do processo inteiro, mas papéis assumidos em momentos diferentes do workflow. O mesmo serviço pode começar atendendo uma requisição e, no meio da execução, emitir outra requisição A2A para completar a tarefa corrente.

### Workflow multiagente descentralizado
Um workflow multiagente descentralizado distribui a coordenação entre os próprios especialistas, em vez de concentrá-la em um orquestrador externo. Isso reduz acoplamento arquitetural, porque cada agente decide quando precisa delegar parte do trabalho com base no seu próprio contexto de negócio. Também melhora evolução incremental: novos agentes podem ser conectados ao ecossistema sem reescrever um coordenador central para cada combinação possível.

### Uso de A2A e Agent Card neste cenário
A2A continua sendo a base de interoperabilidade entre os agentes, e o Agent Card segue como contrato público de descoberta e invocação já estabelecido anteriormente. O avanço aqui não está em redefinir esses elementos, mas em aplicá-los a uma colaboração lateral entre especialistas. Em vez de apenas um cliente externo consumir agentes, um agente passa a descobrir e consumir outro dentro do próprio processamento.

### Preparação prática para a implementação
A implementação gira em torno de um ponto crítico: o método `chamar_agente`, acionado pelo estoque quando ele conclui que não consegue finalizar a resposta sozinho. Esse método materializa a transição de papel do estoque, que sai da posição de servidor e passa a emitir uma chamada A2A para logística. O agente logístico já está preparado, então o foco prático fica em codificar a decisão, disparar a chamada e consolidar a resposta recebida na saída final do estoque.

### Grounding no agente especialista
O agente de logística é tratado como especialista e depende de grounding no prompt para reduzir alucinações e melhorar a confiabilidade dos dados retornados. Isso importa porque, em um fluxo encadeado, um erro do agente chamado contamina a resposta consolidada do agente chamador. Quando a especialização é bem ancorada, a colaboração direta entre agentes produz respostas mais previsíveis e mais úteis para produção.

## Transcrição

**[00:00]** Pessoal, chegamos ao laboratório mais importante deste módulo. Então, até agora, nossos clientes conversavam com um único agente por vez. No mundo real, sistemas de produção precisam de agentes conversando entre si, e muitas vezes de forma autônoma ou semautônoma. Sem uma E, só o coordenador central. Então, vamos construir um agente que atua ao mesmo tempo como servidor e cliente H -Way. Então assim, pessoal, quando as pessoas pensavam em múltiplos agentes trabalhando juntos, elas pensavam em orquestração central, ferramentas como o LingGraph, o CruEI, atuando como maestros. O problema? Esse maestro vira um gargalo de conhecimento e um ponto único de falha. A orquestração direta, baseada no protocolo 8 -way, muda totalmente essa topologia. Um agente chama o outro diretamente. No nosso e -commerce, o cliente GenUI, que é o cliente que faz a interface com o usuário, chama o estoque. O estoque percebe que precisa de transporte e chama a logística.

**[00:55]** A grande sacada técnica aqui é o papel duplo do estoque. Ele recebe a requisição atuando como servidor, mas no meio do processamento ele vira cliente para acionar outro agente. A frase que vocês devem levar para o time é exatamente essa. A orquestração direta é quando um agente vira cliente do outro. Vamos dar uma olhada melhor nisso. Então, aqui nós vemos a diferença estrutural no ICRUA. Do lado esquerdo, o padrão central, frameworks como o LengGraph, CRUA, enfim, neles você precisa de um nó coordenador. O coordenador é o único que decide o que vai fazer, quando fazer e que ordem. Os agentes A e B sequer sabem que o outro existe. Já do lado direito, temos o padrão E2A direto, que no caso é com sucesso workflow agêntico. que é exatamente o que nós vamos construir hoje.

**[01:40]** A gente tem um front -end, que eu chamei de GNY, que é de Generative User Interface, que atua como cliente, aciona o agente de estoque. O estoque, de forma autônoma e descentralizada, é a orquestra chamada para o logístico usando o protocolo E2E puro. Não existe coordenador no meio, o próprio agente toma rédea. E por que isso é poderoso? Porque o protocolo E2A com agent cards, zone RTC e pooling, ele foi desenhado desde o dia zero para suportar esse ecossistema sem ponto único de falha. Você pluga e despluga agentes como se fossem legos e o sistema continua fluido. Pessoal, essa é a topologia que vamos rodar hoje, tá? Pensem nisso como um efeito cascata. No nosso ponto à esquerda, temos o nosso Strelit app. Ele não é mais um protein de burro, ele é um GNY, um agente de interface. Quando ele...

**[02:30]** entende que precisa de dados e eles param sendo message para o agente de estoque. O agente de estoque, que vai estar na porta 9002, recebe essa chamada atuando como servidor H2A para o agente de NY. Mas aí entra a mágica. No meio do processamento, o estoque percebe que precisa de dados alfandegários. Ele invoca a função chamar agente e neste exato mês de segunda ele se transforma em um cliente A2A, disparando requisições para o agente de logística, que no caso virou um A2A server para o agente de estoque na porta 9001. Esse papel duplo, nascer como servidor e atuar como cliente no meio do ciclo, é o segredo que viabiliza a orquestração direta e redes centralizadas. A gente vai ver isso no código. Então, só para a gente ir para o lado, pessoal, algumas dicas aqui.

**[03:17]** A logística, ele é o agente especialista, tá? É importante vocês prestarem atenção na injeção de conhecimento no prompt, que é o grounding, tá? Para zerar alucinações de dados, tá? Nesse caso, o agente logístico já está pronto, tá, pessoal? Vocês não vão ter que mexer nada nele, só dá uma olhada. O orquestrador, que é o estoque, tá? e aí a, aí a pensando e analisando a intenção do usuário antes de parar, antes de disparar a linha mágica, tá? Eu chamei de linha mágica. Pessoal, o método chamar a gente tá dando uma olhada lá depois, aqui já é uma super dica, porque vocês precisam fazer, né? E por fim, gente, momento aqui: 3LM front-end estoque, logística, conversa e consolida os dados em cascata, tá bom? Então, agora vamos para o código, tá? A hora que você dá uma pausa, eu vou, vamos para o código.

---

← [Multi-Turno e Input Required](../m06-google-a2a/fc16-m06-a11-multi-turno-e-input-required.md) · [LAB Orquestração Direta part 2](../m06-google-a2a/fc16-m06-a13-lab-orquestracao-direta-part-2.md) →
