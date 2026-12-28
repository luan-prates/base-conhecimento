---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Conceitos importantes"
aula: 1
titulo: "Revisitando conceitos"
duracao: "01:36"
status: transcrita
conteudo_id: 16596
video_id: "8483f4f7-9ba6-4a7c-b4c2-2391e13717a1"
temas: []
---

# Revisitando conceitos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Conceitos importantes](fc06-m03-conceitos-importantes.md)

← [Conclusões](../m02-iniciando-com-prompt-engineering/fc06-m02-a18-conclusoes.md) · [Context Window para Prompt Engineering](../m03-conceitos-importantes/fc06-m03-a02-context-window-para-prompt-engineering.md) →

## Resumo da plataforma

### Prompt Engineering como decisão de engenharia
Prompt Engineering não se limita a escrever instruções para um modelo; ele influencia o comportamento operacional de aplicações que usam LLMs em produção. Entender minimamente como o modelo funciona muda decisões de implementação, porque o desenho do prompt afeta velocidade, custo e utilidade da resposta. Isso vale tanto para ferramentas internas que aumentam produtividade quanto para sistemas mais complexos, como agentes de IA. Um prompt bem projetado deixa de ser tentativa e erro e passa a ser parte do design do sistema.

### Impacto em aplicações reais
Quando uma aplicação envia prompts a um modelo, cada escolha de contexto e formato tem consequência prática. Um prompt maior ou mal estruturado pode aumentar o tempo de resposta e elevar o custo de operação, enquanto um prompt mais enxuto e orientado ao objetivo tende a melhorar eficiência. Por isso, qualidade de resposta não pode ser analisada isoladamente: ela precisa ser equilibrada com latência e custo. Em produção, esse equilíbrio é uma restrição de engenharia, não um detalhe secundário.

### Janela de contexto e limite de tokens
Janela de contexto é o espaço disponível para o modelo processar instruções, histórico e dados de entrada em uma única chamada. Esse espaço é limitado por tokens, então cada palavra, trecho de histórico ou documento incluído consome parte de um orçamento finito. Quando esse limite é mal administrado, a aplicação perde eficiência e pode degradar a resposta ou exigir chamadas mais caras. Por isso, compreender contexto e tokens é base para qualquer estratégia séria de Prompt Engineering.

### Caching e batch prompting como alavancas de eficiência
Caching e batch prompting aparecem como técnicas importantes para reduzir desperdício operacional em sistemas baseados em LLM. Caching evita recomputar respostas ou partes de contexto que já foram processadas, enquanto batch prompting busca aproveitar melhor chamadas agrupando trabalho de forma eficiente. Essas técnicas não substituem um bom desenho de prompt, mas ampliam a capacidade de escalar com menor custo e melhor desempenho. Elas se tornam especialmente relevantes quando a aplicação faz muitas chamadas repetidas ou em alto volume.

### Base conceitual para os próximos tópicos
Janela de contexto, limite de tokens, caching e batch prompting formam um conjunto de conceitos que orienta decisões posteriores de implementação. Eles servem como base para discutir técnicas mais específicas de gerenciamento e otimização de contexto ao longo do capítulo. Sem esse enquadramento, Prompt Engineering vira apenas ajuste textual; com ele, passa a ser uma prática orientada por restrições reais de operação.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, agora eu quero revisitar com você alguns pontos que vão se encaixar quando a gente está falando em Prompt Engineering. Então, somente para a gente alinhar as expectativas aqui, eu não quero me aprofundar muito nesse aspecto que eu quero trazer aqui para vocês, principalmente porque numa disciplina, por exemplo, como arquitetura, na era da IA, a gente pode ver todos esses aspectos de uma forma muito mais fundamentada. Por outro lado, quando a gente está falando em Prompt Engineering, nós temos que entender alguns aspectos básicos de como o modelo funciona, porque uma vez que a gente entende isso, independente se a gente vai trabalhar desenvolvendo aplicações no dia a dia para ajudar a nossa velocidade e produtividade, ou se a gente for criar agentes de A, entender isso vai mudar completamente, porque isso vai fazer com que a sua aplicação fique mais rápida ou fique mais lenta, que tudo fique muito mais custoso, menos custoso. Então, é importantíssimo a gente voltar e revisitar de forma geral, esses tipos de assuntos. E agora, eu quero tratar com você assuntos que vão focar tanto em janelas de contexto, limite de tokens, a gente vai falar sobre caching, a gente vai falar sobre batch prompting e diversos aspectos que vão realmente fazer diferença na hora que você for montar o seu prompt de forma geral. Fechou? Então, vamos nessa. Até o nosso próximo vídeo para a gente começar e entrar nesse assunto.

---

← [Conclusões](../m02-iniciando-com-prompt-engineering/fc06-m02-a18-conclusoes.md) · [Context Window para Prompt Engineering](../m03-conceitos-importantes/fc06-m03-a02-context-window-para-prompt-engineering.md) →
