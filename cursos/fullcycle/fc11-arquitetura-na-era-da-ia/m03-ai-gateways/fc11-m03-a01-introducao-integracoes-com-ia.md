---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 1
titulo: "Introdução - Integrações com IA"
duracao: "03:05"
status: transcrita
conteudo_id: 18285
video_id: "69f2bab4-60d7-4950-9551-5e53b578dd44"
temas: []
---

# Introdução - Integrações com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Considerações Finais](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a21-consideracoes-finais.md) · [Chando OpenIA com SDK](../m03-ai-gateways/fc11-m03-a02-chando-openia-com-sdk.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Quando a gente começa a colocar IA dentro de uma aplicação, normalmente o primeiro caminho é bem simples. A gente pega o SDK de um provedor, chama a OpenAI, o Gemini, o Cloud ou qualquer outro provedor e modelos, a gente manda um prompt e recebe uma resposta seguindo ali o fluxo da nossa aplicação. E para começar, isso faz todo sentido. Se você está validando uma feature, criando um MVP, testando uma automação interna ou colocando a IA dentro de um ponto bem específico do sistema, chamar um modelo direto pode ser realmente o caminho mais produtivo. O problema começa quando esse uso cresce. No começo, existe uma chamada, depois uma segunda feature que também precisa de AI, depois um time cria uma outra integração, depois alguém escolhe outro provedor, depois uma outra parte do sistema precisa de um modelo mais barato, outro precisa de um modelo mais rápido, outro precisa de um modelo mais forte.

**[00:55]** E aí, quando a gente precisa às vezes utilizar, a gente tem um erro e outra pessoa eventualmente vai precisar, por exemplo, ter uma regra de fallback. Ou seja... a gente precisa também, em algum momento, registrar o custo, a latência, o consumo. E quando a gente percebe a IA, ela deixou de ser apenas uma feature isolada e ela passou a estar espalhada pela arquitetura do nosso sistema. Só que ela não se espalha só como uma funcionalidade, ela se espalha como uma decisão técnica. Cada ponto do sistema começa a conhecer detalhes que talvez não deveriam estar ali. Ele conhece o SDK, o provedor, o modelo, o formato de request, o formato de response, os parâmetros específicos, tratamentos de erro, timeout, retry, custo, limite e até o comportamento esperado de cada modelo. E aí, aos poucos, aquilo que parecia simples começa a ficar difícil de manter.

**[01:50]** Trocar um provedor acaba virando uma mudança muito grande. Trocar um modelo exige mexer em vários lugares. Aplicar uma regra padrão fica complicado. Saber quando cada fluxo está funcionando, quanto está gastando, cada vez fica mais confuso. Então... Simplesmente, entender por que algo falhou quando a gente vai fazer uma chamada, a gente, por exemplo, precisa de logs, e às vezes esses logs, inclusive, estão ali espalhados. Então, o ponto aqui não é dizer que chamar IA... Diretamente é errado. O ponto é entender que chamar direto funciona muito bem no início, mas começa a ficar frágil quando a IA vira uma capacidade usada por várias partes do sistema. E quando isso acontece, normalmente a arquitetura precisa de uma camada no meio.

**[02:38]** Uma camada entre a aplicação e os modelos, entre os casos de uso e os provedores, entre a regra de negócio e a complexidade de executar as chamadas de IA em produção. Essa camada é o que a gente chama de AI Gateway. E no próximo vídeo eu vou falar um pouquinho mais sobre AI Gateway e a gente vai, então, se aprofundando um pouquinho mais. Fechou? Então, até o nosso próximo vídeo.

---

← [Considerações Finais](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a21-consideracoes-finais.md) · [Chando OpenIA com SDK](../m03-ai-gateways/fc11-m03-a02-chando-openia-com-sdk.md) →
