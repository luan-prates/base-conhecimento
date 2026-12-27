---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 17
titulo: "Experiments baseline e regression testing"
duracao: "05:45"
status: transcrita
conteudo_id: 18796
video_id: "b66e9483-216e-4850-a7d4-41c898ce37f8"
temas: []
---

# Experiments baseline e regression testing

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Criando um judge com structured output](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a16-criando-um-judge-com-structured-output.md) · [Comparando versões no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a18-comparando-versoes-no-langfuse.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior, a gente criou um juiz com uma saída estruturada para avaliar a resposta final do nosso Knowledge Chat. Com isso, além dos testes determinísticos de avaliação por componente e das métricas com ratas, a gente passou também a ter uma avaliação baseada em rubricas. Agora, a gente precisa dar um passo muito importante. Parar de olhar uma execução isolada e começar a comparar versões. Porque uma avaliação rodada uma vez responde uma pergunta limitada. Como o sistema está se comportando agora? Isso é útil, mas em arquitetura, normalmente a pergunta mais importante é outra. O sistema melhorou ou piorou depois da mudança? Essa é a ideia do experimento.

**[00:49]** Um experimento é uma execução organizada de avaliação contra uma versão específica do sistema. Pode ser uma versão de prompt, uma versão do modelo, uma versão do pipeline, uma configuração de re-ranking, outra sem re-ranking, um chunking diferente, ou com threshold diferente e assim por diante. Então, quando a gente roda o dataset contra uma versão do Knowledge Chat, a gente gera as respostas, calcula os scores e salva os resultados. Isso vira, no final das contas, um experimento. Mas esse experimento só ganha força quando a gente compara um com o outro. E é aqui que entra a baseline. O baseline é a versão de referência, é o comportamento atual que você considera como ponto de comparação.

**[01:35]** Não significa que ele é perfeito, significa apenas, a partir daqui eu quero saber se as próximas mudanças melhoram ou pioram. Por exemplo, imagina que hoje o pipeline está usando o query planner, retrieval, re-ranking e o prompt final. Esse é o baseline. Amanhã você altera o prompt do planner. Depois roda o mesmo dataset de novo. Se os discord melhorarem, ótimo. Se ele piorar, você detectou no final das contas uma regressão. E regressão é justamente isso. Uma mudança que piora o comportamento que antes estava melhor. Em sistemas tradicionais, a gente está acostumado a falar de regressão quando um teste que passava começa a falhar. Em sistemas com IA, isso continua existindo, mas fica mais sutil. Às vezes, nada quebra tecnicamente.

**[02:24]** A API continua respondendo, o JSON continua válido, o modelo continua gerando texto, mas a qualidade piora. A fonte correta aparece menos. A taxa de recuso aumenta. O juiz começa a dar nota menor para o groundedness. A resposta fica mais longa e mais cara. O retrieval passa a trazer mais ruído. Então, tudo isso é regressão. E se você não compara versões com o dataset estável, você não percebe. Um ponto importante, nem toda mudança melhora todas as métricas ao mesmo tempo. Você pode trocar... para um modelo mais barato e reduzir o custo, mas perder um pouco de completude. Você pode aumentar o top K e melhorar o recall, mas aumentar tokens e latência. Pode ligar o re-ranking e melhorar a fonte, mas aumentar custo. Então pode deixar um prompt mais restritivo, reduzir a alucinação, mas aumentar as recusas.

**[03:18]** Então o experimento não é só procurar uma nota mágica, tá? É entender trade-offs. Em arquitetura isso é fundamental, porque qualidade, custo, latência, quase sempre eles brigam ali entre si. A versão melhor não necessariamente é a que tem a melhor resposta ou maior score em uma única métrica. A versão melhor é a que atende ao objetivo da aplicação dentro das restrições definidas. Por isso, quando a gente compara experiments, a gente precisa olhar para várias dimensões. A taxa de contratos válidos continua alta. As fontes aceitas aparecem. A resposta está fundamentada. O custo por causa... o caso aumentou, a latência piorou, a recusa está correta, o comportamento em casos ambíguos melhorou, os casos negativos continuam sendo recusados e no caso de agentes, mais para frente a gente também vai olhar para ferramentas chamadas, argumentos e também trajetória.

**[04:20]** Outro ponto importante é manter o dataset estável. Se cada experimento você muda os casos, fica difícil saber se o sistema melhorou ou se você apenas mudou a prova. Claro que o dataset deve evoluir com o tempo, principalmente a partir de bugs reais e feedback de produção. Mas para comparar uma mudança específica, o ideal é rodar sempre contra o mesmo dataset, certo? Então isso dá muito mais confiança. A prática que vem depois de a gente seguir exatamente essa ideia. Vamos dizer que a gente vai comparar versões do nosso Knowledge Chat, por exemplo, uma execução com re-ranking e outra sem re-ranking. Uma versão com prompt atual e outra com prompt alterado. O ponto não é provar que uma é sempre melhor, o ponto é mostrar como que a gente mede a diferença. E daí, a partir daí, a avaliação começa a virar uma ferramenta de decisão arquitetural.

**[05:13]** Você deixa de falar, eu acho que ficou melhor, e começa a falhar. Falar, quer dizer. Nesse dataset, essa versão melhorou o source hit, piorou a latência e manteve o groundedness estável. Então, essa conversa aí, ela começa a ficar muito... Então a mensagem principal dessa aula é, avaliação não serve apenas para medir uma versão, ela serve para comparar versões, detectar regressões e tomar decisões com mais evidência. Fechou?

---

← [Criando um judge com structured output](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a16-criando-um-judge-com-structured-output.md) · [Comparando versões no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a18-comparando-versoes-no-langfuse.md) →
