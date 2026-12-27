---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 2
titulo: "A arquitetura de uma evaluation"
duracao: "06:49"
status: transcrita
conteudo_id: 18781
video_id: "586fa229-651a-4c41-8eca-97dc9ffb3f4a"
temas: []
---

# A arquitetura de uma evaluation

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Por que teste tradicional não basta](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a01-por-que-teste-tradicional-nao-basta.md) · [Validando dataset para sincronização com o Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a03-validando-dataset-para-sincronizacao-com-o.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre por que um teste tradicional continua sendo importante, mas não é mais suficiente para a gente colocar ali, quando a gente coloca uma IA dentro da aplicação. Agora a gente precisa organizar o vocabulário e entender a arquitetura de uma evaluation, vamos chamar assim, tá? Por que evaluation não é simplesmente perguntar para o modelo? Essa resposta está boa. Isso pode até fazer parte do processo, mas não é o processo inteiro. Então, uma evaluation bem pensada tem algumas peças principais. A principal é, a principal não, vamos dizer, a primeira é o dataset. O dataset é um conjunto de casos que você vai usar para avaliar o comportamento da aplicação. No nosso caso, por exemplo, podemos ter, por exemplo, perguntas que o nosso knowledge chat deveria responder, perguntas que ele deveria recusar.

**[00:54]** Perguntas ambíguas que devem gerar esclarecimentos e perguntas que exigem uma fonte específica. Então, o dataset não é só uma lista de perguntas. Ele carrega a intenção de teste. Para cada caso, eu posso dizer se o sistema deveria responder, se ele deveria pedir esclarecimento, quais arquivos deveriam aparecer como fonte, quais termos deveriam estar presentes na resposta e quais tags ajudam a classificar aquele caso. Por exemplo, Uma pergunta sobre o SLA P1 no nosso plano Enterprise, ele pode ter como expectativa que a resposta cite o documento de SLA e mencione 1 hora e 24 por 7. Já é uma pergunta sobre o contrato da empresa Acme, por exemplo, é bem comum a gente sempre usar esses nomes fakes, que não existe na base. Ele deveria ter uma expectativa de recusa.

**[01:51]** E aí a gente vem para a nossa segunda peça, que é o nosso target. Então o target é aquilo que está sendo avaliado. Pode ser, por exemplo, primeiro a API inteira, a pipeline do reg, o query planner, o retrieval, o re -ranking, uma chamada simples a um modelo, uma tool call ou um agente, por exemplo. Então, isso é importante porque nem toda evaluation precisa rodar o sistema de ponta a ponta. Às vezes eu quero avaliar só se o query planner identificou o doc type correto. Às vezes eu quero avaliar se o retrieval trouxe o documento esperado. Às vezes eu quero avaliar se a resposta final ficou boa. Cada target responde uma pergunta diferente. A terceira parte aqui, a terceira peça, vamos dizer assim, de um evaluation é o evaluator. O evaluator é quem avalia o resultado.

**[02:43]** E é aqui que a gente tem tipos diferentes. Então, um evaluator pode ser determinístico. Por exemplo, a resposta tem hasAnswer igual a true. E a lista de fontes contém product, suporte, sla .md. e o JSON tem todos os campos obrigatórios, o sistema recusou quando deveria recusar, Então esse tipo de avaliação é mais objetiva e deve ser usada sempre que possível. Mas também a gente pode ter evaluators mais subjetivos, principalmente quando a gente avalia a qualidade da resposta. Nesse caso, a gente pode utilizar um LLM como juiz, com uma rubrica bem definida. Então, ele pode avaliar se a resposta está fundamentada no contexto, se está completa e se ela é relevante e se ela não inventou, por exemplo, uma informação.

**[03:37]** Legal? E aí a gente tem a nossa quarta peça, que é o score. O score é o resultado da avaliação. Pode ser booleano, ele pode ser como passou, falhou, no final das contas. Pode ser numérico, como uma nota de 0 a 1. Pode ser categórico, como passou, falhou ou needs review. E o importante é que o score transforme a avaliação em algo comparável. E aí a gente tem a quinta peça, que é o threshold. O threshold é o limite mínimo aceitável. Por exemplo, eu posso dizer que a taxa de fontes corretas precisa ser pelo menos em 85%. Ou seja, a taxa de recusa correta precisa ser pelo menos 90%. Que o score médio do judge precise ficar acima de 0.8.

**[04:26]** Sem threshold, a avaliação vira apenas um relatório. Com threshold, ele começa a virar um mecanismo de qualidade, certo? E aí a gente tem a sexta peça, que é o baseline. O baseline é uma versão de referência. Ele pode ser um comportamento atual do sistema, uma versão anterior do prompt, um modelo anterior ou uma configuração anterior do pipeline. Isso é essencial porque em A, muitas vezes, a pergunta não é apenas ficou bom. A pergunta é, ficou melhor ou ficou pior do que antes? Então, se eu mudo o prompt, troco o modelo, altero o chunking, ou mesmo no re-raking, ou preciso comprar uma versão anterior, talvez uma métrica melhore e outra piore. Então, talvez a resposta ficou mais completa, mas ficou mais cara.

**[05:14]** Talvez o retrieval melhore para a SLA, mas piore para a parte de billing. Então, sem baseline, é difícil perceber regressão. E a última peça é o experimento. Um experimento é uma execução organizada da avaliação. Você pega um dataset, roda contra um target, aplica os evaluators, gera os scores, compara os thresholds ou os baselines. Então, a estrutura fica mais ou menos assim. Eu tenho um dataset com casos representativos. Eu escolho o que eu quero avaliar, rodo a aplicação, coletar os outputs, aplico evaluators e salvo ali os scores. Depois eu comparo o resultado com a versão anterior ou com os limites mínimos que eu defini. Então, esse é o fluxo que a gente vai construir aos poucos.

**[06:05]** No nosso projeto, a gente vai começar avaliando o nosso Knowledge Chat. Então, primeiro com os casos bem objetivos, depois olhando os componentes internos, depois a resposta final, e mais para frente, um agente simples para a gente fazer uma triagem. A mensagem principal dessa aula, vamos dizer assim, é... Avaliação precisa ter arquitetura. Não é uma opinião solta sobre uma resposta. É um processo com um dataset. Um target, um evaluator, um score, um threshold, Baseline e experiment. Beleza? Então, no próximo vídeo, A gente vai começar ali com a prática criando o Nosso dataset inicial no LangFuse para avaliar o nosso Knowledge Chat. Então, vamos nessa.

---

← [Por que teste tradicional não basta](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a01-por-que-teste-tradicional-nao-basta.md) · [Validando dataset para sincronização com o Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a03-validando-dataset-para-sincronizacao-com-o.md) →
