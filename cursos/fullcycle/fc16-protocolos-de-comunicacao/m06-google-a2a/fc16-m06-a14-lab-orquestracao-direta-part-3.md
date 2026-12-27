---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 14
titulo: "LAB Orquestração Direta part 3"
duracao: "02:13"
status: transcrita
conteudo_id: 18928
video_id: "dd052e38-671d-4546-9c01-f7cb0452ff54"
temas: []
---

# LAB Orquestração Direta part 3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [LAB Orquestração Direta part 2](../m06-google-a2a/fc16-m06-a13-lab-orquestracao-direta-part-2.md) · [Recap & Domínios (M6)](../m06-google-a2a/fc16-m06-a15-recap-dominios-m6.md) →

## Resumo da plataforma

### Transparência da colaboração para o usuário final
Retomando a topologia GenUI → estoque → logística, o ponto decisivo aqui é que o usuário conversa com uma única interface e não precisa conhecer a malha interna de agentes. O GenUI chama apenas o agente de estoque, e a dependência com logística permanece encapsulada dentro do domínio de estoque. Isso reduz acoplamento na experiência de uso e preserva uma fronteira clara: o cliente consome uma capacidade de negócio, não a estrutura interna que a implementa.

### Estoque como servidor externo e cliente interno
O fechamento do fluxo valida a aplicação concreta da orquestração direta já estabelecida: o estoque recebe a requisição como servidor A2A e, durante a mesma execução, assume o papel de cliente ao consultar logística. O valor arquitetural está em manter a decisão de delegação no agente que entende o domínio, em vez de empurrá-la para a interface. Quando o estoque consolida a resposta final, ele transforma colaboração lateral entre especialistas em uma resposta única e coerente para quem iniciou a solicitação.

### GenUI como interface com LLM próprio
GenUI, ou Generative User Interface, é uma camada de interface que não apenas coleta texto do usuário, mas interpreta intenção com uma LLM própria e decide qual capacidade do sistema deve ser acionada. Isso desloca parte da inteligência para o front-end, permitindo que a interface atue como ponto de entrada semântico em vez de mero formulário ou chat passivo. Nesse arranjo, a interface não executa a lógica de estoque nem de logística; ela decide para onde enviar a solicitação com base na intenção detectada.

### Decisão de chamada orientada por intenção
Quando a interface interpreta o pedido e conclui que a intenção é consultar reposição, ela aciona o estoque diretamente. Essa escolha é importante porque evita expor logística como opção de uso geral para o cliente final, mesmo quando a resposta depende dela internamente. O resultado é um fluxo mais robusto: a interface conhece menos detalhes operacionais, e o domínio de estoque controla quando a colaboração com logística é necessária.

### Evolução da interface para descoberta e composição
A próxima camada natural dessa arquitetura é fazer o GenUI consumir Agent Cards e lidar com múltiplos agentes e ferramentas como MCP. Isso amplia a capacidade de descoberta e seleção dinâmica sem alterar a base já construída, porque a fundação continua sendo a interoperabilidade A2A entre especialistas. A diferença é que a interface deixa de depender de integrações fixas e passa a operar como uma camada inteligente capaz de escolher capacidades disponíveis no ecossistema.

### Validação de prontidão para produção
Um sistema simples já pode sinalizar prontidão arquitetural quando a colaboração entre agentes acontece de forma invisível, rastreável e consistente para o usuário. Aqui, a robustez não vem de uma interface sofisticada isoladamente, mas da combinação entre entrada inteligente no GenUI e delegação interna controlada no estoque. Esse fechamento confirma que o padrão não serve apenas para demonstração local: ele já se comporta como uma solução plausível para cenários reais.

## Transcrição

**[00:01]** Pessoal, erro corrigido. Vamos voltar aqui. Verifique a reposição da LG. A posição dos produtos LG está refeita na alfândega. Olha que interessante, pessoal. Eu quero mostrar para vocês uma coisa que é muito interessante. Aqui, se vocês forem ver, tanto o... Olha, esse aqui é o agente de logística. O agente de logística foi acionado pelo agente de estoque. Então, nós fizemos aqui um workflow semelhante. Então, pessoal, para a gente fechar, hoje nós construímos o padrão básico de orquestração direta, que é um workflow semelhante.

**[00:51]** Um agente operando como servidor e cliente ao mesmo tempo. Ou seja, o estoque recebe a requisição, ele aciona o agente de logística via E2A e consolida o resultado. Na verdade, o agente cliente, que é o GenUI, ele aciona o agente de estoque, que não sabe da existência, o agente de cliente não sabe da existência do agente de logística, e o agente de estoque é que interage com a logística, tá? Ou seja, a frase que vocês devem levar para o time é o seguinte, orquestração direta é quando o agente vira cliente do outro, e fim de papo, sem intermediários. E vocês repararam um salto tecnológico, né? Nossa interface já nasceu semelhante. Então, como eu disse, eu até chamei de GenUI, mas eu não expliquei, que é o Generative User Interface, tá? É um conceito interessante, ó. Ele tem seu LLM próprio, ele interpreta a intenção do usuário e decide chamar o estoque. Nos próximos lives, vamos colocar cereja no bolo fazendo essa interface assumir agent cards, consumir agent cards múltiplos e até mesmo ferramentas MCP, tá? A inteligência finalmente subiu para o front-end, tá? Mas lembre-se, a fundação de tudo é que essa é a orquestração 8-way robusta que acabamos de fazer.

**[01:57]** Ou seja, é... Pessoal, um grande avanço significativo aqui nos nossos labs e vocês viram um sistema simples que remete a uma solução que poderia facilmente estar em produção. Obrigado.

---

← [LAB Orquestração Direta part 2](../m06-google-a2a/fc16-m06-a13-lab-orquestracao-direta-part-2.md) · [Recap & Domínios (M6)](../m06-google-a2a/fc16-m06-a15-recap-dominios-m6.md) →
