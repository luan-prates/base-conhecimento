---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 4
titulo: "Entendendo AI Gateway"
duracao: "03:29"
status: transcrita
conteudo_id: 18288
video_id: "fcee22a0-48ce-478a-8559-30ccfa035e20"
temas: []
---

# Entendendo AI Gateway

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Adicionando Anthropic como opção](../m03-ai-gateways/fc11-m03-a03-adicionando-anthropic-como-opcao.md) · [Compatibilidade - a primeira capacidade de uma AI Gateway](../m03-ai-gateways/fc11-m03-a05-compatibilidade-a-primeira-capacidade-de-uma-ai.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou que a nossa aplicação ao longo do tempo pode ficar fragilizada conforme a gente vai crescendo a utilização de recursos de IA dentro da nossa aplicação. E por conta disso, muitas vezes é interessante nós termos uma camada intermediária dentro da nossa aplicação e essa camada a gente chama de AI Gateway. Então uma AI Gateway é uma fronteira arquitetural para centralizar, padronizar e controlar o acesso aos modelos de IA. Ela não é simplesmente um helper, também não é só uma função que encapsula uma chamada HTTP. A ideia é ter um ponto controlado por onde essas chamadas já passam para que a aplicação não precise conhecer todos os detalhes de cada provider. Em vez de uma feature chamar diretamente um modelo específico, ela passa a pedir uma capacidade.

**[00:48]** Por exemplo, resumir um texto, classificar uma mensagem, gerar uma resposta, analisar uma intenção ou até mesmo enriquecer uma informação. A partir daí, essa camada pode decidir como executar essa chamada. Ela pode escolher um modelo, pode aplicar timeout, fazer políticas de retry, fallback, ou até mesmo utilizar um outro provider. No final das contas, ela pode também entregar respostas mais simples, quando a resposta mais completa ali não for possível, pode trabalhar ali com processamento assíncrono e também pode inclusive bloquear ali operações. E uma das coisas importantes também é registrar custo, latência, utilização. Ou seja, a gente consegue aplicar políticas totalmente diferentes dependendo do tipo de operação. E isso muda bastante o desenho do sistema, porque agora a IA, ela deixa de ser chamada de qualquer lugar, de qualquer jeito, e passa a ser consumida por meio de uma fronteira ali mais clara.

**[01:43]** Claro que existem níveis diferentes de maturidade aqui. Em alguns casos, você só precisa sair do SDK direto e usar uma camada de compatibilidade para acessar múltiplos providers de forma mais padronizada. Em outros casos, você precisa construir uma gateway manual dentro da sua própria arquitetura, porque as regras são muito específicas do seu produto. E em outros cenários, pode fazer sentido usar uma solução pronta de mercado que já traz recursos de roteamento, métricas, fallback, controle de uso e padronização operacional. Então, ao longo desse módulo, a gente vai passar por essa evolução. Nós vamos começar pelo SDK direto como um ponto de partida, só para entender onde normalmente tudo começa. Depois, vamos olhar... para as ferramentas como Lite e LLM, que ajudam nessa ideia de compatibilidade e padronização entre providers. Em seguida, a gente vai discutir o que muda quando você constrói uma gateway manual, colocando dentro delas políticas com timeout, retry, fallback, degradação, resposta parcial, revisão humana e processamento assíncrono.

**[02:46]** E depois, vamos falar também de gateways prontos de mercado. Por exemplo, a gente tem a Verso AI Gateway, a gente tem a Cloudflare Gateway. Existem diversas alternativas. A ideia aqui não é decorar ferramenta, a ideia é entender a progressão arquitetural. Porque a IA entra de verdade em uma aplicação, Agora o grande ponto é, a pergunta no final das contas é, A pergunta deixa de ser apenas, Como que eu chamo o modelo? Na realidade, A pergunta passa a ser, como a minha arquitetura controla, padroniza, Protege e evolui o uso de IA dentro do sistema? Então é isso que a gente vai trabalhar nesse módulo.

---

← [Adicionando Anthropic como opção](../m03-ai-gateways/fc11-m03-a03-adicionando-anthropic-como-opcao.md) · [Compatibilidade - a primeira capacidade de uma AI Gateway](../m03-ai-gateways/fc11-m03-a05-compatibilidade-a-primeira-capacidade-de-uma-ai.md) →
