---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 11
titulo: "Avaliando resposta final"
duracao: "06:24"
status: transcrita
conteudo_id: 18790
video_id: "7468b827-aed0-43d0-87a8-339f56b8592a"
temas: []
---

# Avaliando resposta final

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Realizando experimento no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a10-realizando-experimento-no-langfuse.md) · [O que é Ragas e onde ele entra](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a12-o-que-e-ragas-e-onde-ele-entra.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente olhou para avaliação por componente, a ideia foi separar o pipeline em partes para a gente entender onde que uma falha nasce, no planner, no retrieval, no re-ranking ou em alguma etapa anterior à geração. Agora a gente vai olhar para o outro lado, a resposta final que chega para o usuário. Esse ponto é importante porque no final das contas o usuário não vê o planner, ele não vê o score, do retrieval ele não vê nada. Ele nem quer saber quantos chunks foram recuperados. O usuário vê a resposta. Então, mesmo com componentes internos estejam funcionando bem, a resposta final ainda precisa ser avaliada. Só que avaliar a resposta final em sistemas com IA é mais difícil do que parece. Numa aplicação tradicional, muitas vezes eu consigo fazer um acerto direto.

**[00:46]** A saída deveria ser exatamente essa. Mas em uma resposta gerada por um LLM, duas respostas diferentes podem estar corretas. Uma pode ser mais curta, a outra pode ser mais explicativa, uma pode usar palavras diferentes e ainda responder exatamente o que o usuário perguntou. Então a pergunta não é apenas, a resposta é igual à esperada? E a pergunta passa a ser, a resposta cumpre o papel dela? E para responder isso, a gente precisa olhar para algumas dimensões. A primeira é relevância. A resposta realmente responde à pergunta do usuário? Parece óbvio, mas é um dos erros mais comuns. Às vezes o modelo responde algo relacionado ao tema, mas não responde exatamente à pergunta. O usuário pergunta sobre o tempo de resposta para a P1 no Enterprise e a resposta fala de gerenciamento sobre suporte, canais de atendimento e SLA.

**[01:46]** Então, está no assunto, mas não resolveu a dúvida. Agora a gente tem a segunda dimensão, que é a completude. A resposta traz o suficiente para o usuário entender o ponto principal? Ela não precisa explicar o documento inteiro, mas ela precisa cobrir o que a pergunta exige. Se a pergunta envolve P1 no Enterprise, talvez não basta dizer SLA, sei lá, reduzido. A resposta precisa trazer o tempo da resposta e talvez mencionar 24 por 7, se isso for parte relevante ali da regra. E aí a gente tem também a terceira dimensão, que é o groundedness, ou a fundamentação. A pergunta aqui é... A resposta está sustentada pelo contexto que o sistema recebeu? Em reg, isso é essencial. A resposta pode estar bem escrita, pode parecer correta, mas se ela trouxe uma informação que não estava no contexto, a gente tem um problema. Ela pode estar usando o conhecimento geral do modelo, suposição ou preenchendo lacuna com algo ali plausível.

**[02:52]** E isso é exatamente o tipo de erro que avaliação precisa pegar. A quarta dimensão é a atribuição de fonte. Não basta ter uma lista de fontes no final. A fonte precisa sustentar aquilo que foi dito. Se a resposta fala sobre crédito de SLA, a fonte precisa ter um trecho que realmente trate de créditos de SLA. Se a fonte é apenas um documento genericamente relacionado a suporte, isso pode ser que isso não seja o suficiente. Então, uma boa avaliação não olha só se existe fonte. Ela pergunta se a fonte é adequada. A quinta dimensão é a recusa correta. Um sistema com IA não deve responder tudo. Se a informação não está na base, se a pergunta depende de um dado transacional que o RAG não possui, ou se faltam detalhes importantes, o sistema precisa saber que não tem informação suficiente ou pedir esclarecimento.

**[03:48]** Então, isso também é qualidade. Então, às vezes, a melhor resposta... é não responder ainda. Então isso é muito difícil para alguns times aceitarem, porque a tendência é medir qualidade apenas como o sistema respondeu. Em sistemas com IA, uma recusa correta pode ser muito melhor do que uma resposta confiante e errada. E aí a gente tem a sexta dimensão, que é... Clareza, tá? Mesmo quando a resposta está correta e fundamentada, ela precisa ser compreensível, ou seja, uma resposta pode ser tecnicamente certa, mas confusa, longa demais, cheia de termos desnecessários ou com uma estrutura ruim. Então, em algumas aplicações isso importa muito. Por exemplo, um assistente de suporte precisa responder com objetividade.

**[04:38]** Um assistente interno de analista, sei lá, talvez ele possa trazer mais detalhes. O critério depende sempre do quê? Do produto. Então, quando avaliamos a resposta final, a gente não está avaliando apenas o texto bonito. A gente está avaliando se a resposta é relevante, completa, que ela é fundamentada, rastreável, segura dentro do escopo e clara para o usuário também. E isso é um ponto importante para a gente não misturar as coisas. Na aula de componentes, a gente queria saber se o pipeline encontrou e selecionou o contexto certo. Agora, a pergunta é outra. Dado o contexto selecionado, o sistema gerou uma boa resposta? Essas duas avaliações se complementam. Se a resposta final falha, mas o contexto estava errado, o problema provavelmente não está no modelo final e está antes.

**[05:28]** Se o contexto estava certo e a resposta final falhou, aí talvez o problema esteja ali no prompt, no modelo, na rubrica de resposta ou no formato aí esperado. Então essa separação evita ali muito chute. E no nosso projeto, a nossa próxima etapa, a prática, vai começar a medir essas dimensões usando ferramentas específicas. A gente vai sair dos checks simples, né? Tem fonte ou não tem fonte? E começar a olhar para as métricas mais ligadas à Qualidade das respostas e o uso correto do contexto. Então, guarda essa ideia. Avaliar a resposta final não é comparar texto com texto. É verificar se a resposta cumpre a intenção do usuário e se permanece fiel às evidências que a aplicação entregou ao modelo.

**[06:15]** E aí, nos próximos vídeos, a gente vai ver essas métricas com RAG e etc. Então, vamos nessa!

---

← [Realizando experimento no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a10-realizando-experimento-no-langfuse.md) · [O que é Ragas e onde ele entra](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a12-o-que-e-ragas-e-onde-ele-entra.md) →
