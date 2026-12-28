---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 16
titulo: "Checklist de produção para observabilidade com IA"
duracao: "07:27"
status: transcrita
conteudo_id: 18763
video_id: "897961cb-336f-4428-91cb-1a54697001ad"
temas: []
---

# Checklist de produção para observabilidade com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Operação de agentes e tool calling](../m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) · [Por que teste tradicional não basta](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a01-por-que-teste-tradicional-nao-basta.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre a operação de agentes e tool calling. A ideia principal foi entender que quanto mais autonomia de IA ganha dentro da aplicação, mais importante fica observar e governar cada etapa do fluxo. Agora, para a gente fechar esse módulo, eu queria transformar tudo isso que eu acabei falando numa checklist mental para você pensar em softwares que você pode vir a colocar em produção. Então é o seguinte... Quando uma feature com IA está pronta para ir para a produção, a pergunta não deve ser apenas, funcionou no meu ambiente? Essa é só a primeira parte. A pergunta mais importante é, se isso der problema em produção, eu consigo entender o que aconteceu? Então esse aí é o ponto de partida.

**[00:47]** A primeira coisa que eu preciso ter é rastreabilidade. Toda execução importante precisa ter um request ID, um trace ou alguma forma de correlação. Sem isso, quando o usuário disser que recebeu uma resposta estranha, você não consegue reconstruir o caminho e você fica aí tentando adivinhar, olhando ali para um monte de log solto. Depois, eu preciso saber qual fluxo foi executado. Foi uma chamada direta ao modelo? Foi um reg, foi uma tool calling, foi um agente, teve cache, teve fallback, teve re-ranking. A aplicação pediu esclarecimento, ela recusou uma resposta. Então, esses sinais ajudam a entender não só o resultado, mas o caminho que levou até aquele resultado. E a próxima pergunta é, eu sei qual modelo respondeu? Isso parece bem básico, mas é fundamental. Se você troca de modelo, muda o custo, o latência, o formato da resposta e até o comportamento. Então, o modelo usado, o provider, a versão de prompt e a configuração principal da chamada, ali elas precisam estar observáveis. Não necessariamente com o prompt ali completo, mas com os metadados suficientes para você conseguir investigar. E depois vem...

**[01:57]** Tokens e custo. Se você não sabe quantos tokens entraram, quantos tokens saíram e quanto foi o custo aproximado daquela execução, você não tem controle real sobre a operação. Em sistemas com IA, custo não é só uma métrica financeira. O custo mostra a arquitetura. Contexto grande demais, agente com muitos passos, tool calling repetidos e resposta longa demais aparecem primeiro ali no consumo. E a próxima parte é... Latência por etapa. Não basta saber que a requisição demorou 5 segundos. Onde ela demorou? No retrieval? No re-ranking? Na ferramenta externa? Na chamada ao modelo? No banco? No agente repetindo um monte de passos sem quebrar o fluxo em etapas? Você não enxerga e você tem apenas o tempo total, mas você não entende na realidade o gargalo, tá?

**[02:49]** E agora vem uma pergunta crítica. Eu estou capturando os dados demais? Observabilidade não pode virar vazamento. Em desenvolvimento, talvez faça sentido capturar a pergunta, a resposta com um evento de debug, se isso estiver explicitamente habilitado. Mas em produção, A regra precisa ser mais restrita. Prompt completo, Contexto completo, chunkings, documentos internos, Resposta inteira e dados sensíveis não devem ir para a Ferramenta de observabilidade sem uma política muito clara. Outro ponto. Os dados enviados têm cardinalidade controlada? Atributos como feature, modelo, tenant e status são úteis. Já pergunta inteira, e-mail, resposta completa, O conteúdo de um chunk ou um atributo que pode explodir a cardinalidade pode, No final das contas, aumentar o custo e dificultar, No final das contas, a análise também.

**[03:44]** Então, o ideal é manter IDs, contagens, flags, Nomes controlados, tempos, hashes, quando fizer sentido. E depois disso vem governança. A aplicação tem a low list de modelos, Ela tem limite de output tokens, Ela tem budget por tenant ou por feature, tem limite de passos por agentes, Tem timeout para ferramentas, tem regra para fallback, Tem degraded mode. Se uma feature passar do orçamento, Ela bloqueia, reduz o modelo, Pede confirmação ou continua gastando demais sem controle? Então, esse ponto separa observabilidade de governança. Observabilidade mostra o que aconteceu, Governança define o que pode acontecer. E também eu preciso pensar em... Retenção e acesso. Quem pode ver os traces? Por quanto tempo eles ficam guardados?

**[04:32]** O ambiente de desenvolvimento pode ter mais detalhes que produção? Staging precisa simular a produção? Traces com erros ficam por mais tempo? Chamadas normais podem ser amostradas? Esses detalhes, eles parecem operacionais, mas impactam no custo, Na segurança e inclusive nessa parte de auditoria. E por fim, Eu preciso conseguir responder uma pergunta simples. Por que que essa resposta... Foi gerada. Não no sentido de expor o raciocínio interno do modelo, Mas no sentido operacional. Qual foi a pergunta? Qual fluxo rodou? Qual modelo respondeu? Qual contexto foi usado? Quais ferramentas foram chamadas? Quais fontes sustentaram a resposta? Quais limites foram aplicados? O sistema recusou ou respondeu? Quanto custou? Quanto demorou? Então, se eu não consigo responder isso, A feature ainda está muito frágil para ir para a produção.

**[05:24]** Então, fechando esse módulo, A ideia principal é que a observabilidade em sistemas com IA não é só log, Métrica ou trace. É a capacidade de investigar comportamento, Custo, latência, contexto, decisões e limites operacionais. A IA traz novas possibilidades para dentro das aplicações, Mas também traz novas formas de falha. E quanto mais importante for a feature, Mais importante é que ela seja observável, auditável e governável desde o início. Essa pegada, espero que você tenha tido essa ideia geral sobre observabilidade e, obviamente, Quando você estiver nos seus sistemas com integrações ou Com seus agentes ou com seus regs, Etc., pense nesses pontos.

**[06:11]** Esse módulo não veio para tentar ensinar uma montanha de ferramentas, Mas veio para tentar abrir a sua mente na quantidade de coisas que vão poder seguir na sua... no seu meio profissional, nos seus projetos, nas arquiteturas dos sistemas que você projetar, como uma espécie de uma checklist realmente para que você não deixe passar essas informações. Porque o que mais acontece é realmente problemas acontecendo em produção e você não consegue entender o que aconteceu. E às vezes, dependendo da empresa, dependendo do tipo de sistema que você rodou, isso pode ser muito tarde. tarde em questões financeiras, em relações a dados, a sensíveis e tudo mais. Então, tome muito cuidado e saiba que observabilidade é super importante e governança, apesar de parecer um nome burocrático e tudo mais, saiba que cada vez está sendo mais importante porque errar, qualquer um erra. Agora, se você conseguir trabalhar intencionalmente, para evitar que esse erro aconteça por uma trava sua do sistema, aí a coisa começa a ir para um outro nível. Fechou? Um grande abraço e é isso aí.

---

← [Operação de agentes e tool calling](../m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) · [Por que teste tradicional não basta](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a01-por-que-teste-tradicional-nao-basta.md) →
