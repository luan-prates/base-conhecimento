---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 5
titulo: "Testes determinísticos em aplicações com IA"
duracao: "06:37"
status: transcrita
conteudo_id: 18784
video_id: "fb69a537-2e2a-4d27-8c0d-28790aa4d994"
temas: []
---

# Testes determinísticos em aplicações com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Sincronizando e visualizando dataset no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a04-sincronizando-e-visualizando-dataset-no-langfuse.md) · [Testes de contrato](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a06-testes-de-contrato.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente criou o primeiro dataset de avaliação no nosso Knowledge Chat. A ideia ali foi organizar casos representativos. Perguntas que o sistema deve responder, perguntas que ele deve recusar e perguntas ambíguas onde o melhor comportamento é pedir esclarecimento. Agora, antes de sair usando... Judge, Ragas, Score Semântico ou qualquer avaliação mais sofisticada, a gente precisa voltar para uma base que continha... que continua sendo fundamental na realidade, que são os nossos testes determinísticos. E aqui é importante separar bem as coisas. Quando a gente fala de sistemas com IA, muita gente já pensa direto em avaliação subjetiva.

**[00:52]** Será que a resposta ficou boa? Será que o modelo foi relevante? Será que o texto ficou claro? Será que o judge deu uma nota alta? Tudo isso é de fato importante, mas existe uma camada anterior que não deveria depender do julgamento semântico. A aplicação continua tendo, no final das contas, um contrato. Então, se a API diz que retorna answer, has answer, needs clarification, sources e debug, esses campos precisam existir. Se a sua pergunta não tem a resposta na base, o sistema precisa retornar uma recusa controlada. Se o hasAnswer é falso, não deveria ter fonte. Se o hasAnswer é verdadeiro, a resposta precisa ter pelo menos uma fonte.

**[01:42]** Se o debug for igual a falso, a API não deveria retornar debug. Se o debug é igual a true, o debug precisa aparecer como uma estrutura válida. Nada disso precisa de um LLM as judge. Isso aí, no final das contas, é teste determinístico. É o tipo de avaliação que a gente consegue fazer com um acerto normal, com um PyTest, com um teste de API, com esquema, com contrato e etc. Ela é extremamente importante, porque antes de discutir se a resposta está boa, a aplicação precisa estar se comportando de forma previsível. E pensa no nosso Knowledge Chat. A resposta pode variar um pouco no texto. O modelo pode responder.

**[02:29]** O plano Enterprise tem a resposta até uma hora para P1. Ou, para incidentes P1 no Enterprise, o tempo de resposta é de até uma hora com atendimento 24 por 7. As duas respostas podem estar corretas, mas o contrato não pode variar do mesmo jeito. Se a aplicação respondeu com hasAnswer .true, ela precisa sustentar isso com fonte. Se o sistema pediu esclarecimento, ele não deveria fingir que respondeu. Se a pergunta está fora da base, ele não deveria devolver fonte aleatória só para preencher o campo. E esse tipo de teste pega problemas que uma avaliação semântica poderia deixar passar. Por exemplo, imagina que uma resposta textual está boa, mas o campo sources veio vazio. Para o usuário final, talvez o texto pareça correto, mas arquiteturalmente o sistema quebrou uma regra importante.

**[03:23]** Resposta com regra precisa ser rastreável. Outro exemplo, o modelo gera uma resposta perfeita, mas o output estruturado falha e a API devolve erro. Nesse caso, o problema não é a qualidade da resposta, é o contrato de integração. Outro exemplo, o sistema responde, não encontrei informação suficiente, mas o resensor veio como true. Então, isso quebra qualquer métrica posterior, porque os evaluators vão interpretar aquele caso como resposta válida. Então, testes determinísticos continuam sendo a primeira linha de defesa. Eles não testam de forma geral só o RAG. Em uma chamada simples, o modelo, eles podem validar se a saída está em gestão válida, se os campos obrigatórios existem, se os limites de tokens foram respeitados.

**[04:13]** Em tool calling, eles podem variar se a ferramenta chamada existe, se o argumento respeita os esquemas, se uma ação perigosa exige confirmação ou se uma falha de ferramenta gera um erro controlado. Em agentes, eles podem validar número máximo de passos, se uma ferramenta proibida não foi chamada, se o agente parou quando ele deveria e se o resultado final, por exemplo, tem uma estrutura esperada. Ou seja, antes de avaliar a inteligência, a gente avalia o contrato. E isso é uma ideia muito importante, porque a pior coisa é transformar avaliação em uma camada nebulosa, onde tudo depende de interpretação. Sistemas com IA ainda são sistemas de software. Eles têm API, contrato, tipo, esquema, política, erro, status, limite, fonte, permissão e observabilidade. Então, a ordem saudável é... Primeiro, garanta o contrato, depois avalie a qualidade. No nosso projeto, a próxima prática vai ser exatamente isso.

**[05:13]** A gente vai usar o dataset que a gente criou. Mas ainda a gente não vai julgar se o texto da resposta está perfeito. A gente vai validar coisas objetivas. A pergunta deveria gerar resposta, então esperemos, por exemplo, um resensor igual a true. A pergunta devia pedir esclarecimento, então a gente espera que o needs clarification seja igual a true. A pergunta deveria ser recusada, a gente espera resensor igual a false. Então, se existe resposta, a gente quer fonte. Se não existe, a gente não quer fonte. Então, esses testes, eles parecem super simples, mas eles criam uma base muito importante para o restante do módulo, tá? Porque quando a gente chega, por exemplo, em RAGAs ou LLMS Judge, Langfields Experiment e comparação de versões, a gente não vai estar testando e tentando avaliar apenas o sistema que nem respeita o próprio contrato, na realidade, né? Então, guarda essa ideia.

**[06:10]** Evaluation não substitui teste determinístico, ele complementa. Teste determinístico responde. O sistema cumpriu o contrato? Evaluation responde. O comportamento foi bom? Em sistemas com IA, a gente precisa das duas coisas trabalhando junto. E no próximo vídeo, a gente vai colocar isso em prática e criar testes de Contrato para o Knowledge Chat usando os casos do nosso dataset. Fechou? Então, vamos nessa.

---

← [Sincronizando e visualizando dataset no Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a04-sincronizando-e-visualizando-dataset-no-langfuse.md) · [Testes de contrato](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a06-testes-de-contrato.md) →
