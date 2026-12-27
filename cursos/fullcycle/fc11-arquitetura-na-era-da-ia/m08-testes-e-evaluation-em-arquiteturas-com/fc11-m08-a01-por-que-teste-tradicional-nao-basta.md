---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 1
titulo: "Por que teste tradicional não basta"
duracao: "06:21"
status: transcrita
conteudo_id: 18780
video_id: "57fad817-e440-4ebc-b978-2badd4a8f6de"
temas: []
---

# Por que teste tradicional não basta

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Checklist de produção para observabilidade com IA](../m07-observabilidade/fc11-m07-a16-checklist-de-producao-para-observabilidade-com-ia.md) · [A arquitetura de uma evaluation](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a02-a-arquitetura-de-uma-evaluation.md) →

## Transcrição

**[00:02]** Olá pessoal, tudo bem? Agora a gente vai começar um novo módulo dentro dessa nossa disciplina, tá? E o grande ponto aqui é que eu quero começar com uma ideia bem importante. Teste tradicional continua sendo necessário. Ele não morreu. Ele não ficou ultrapassado, ele não deixou de ser importante, só porque agora a gente tem modelos de linguagem dentro das nossas aplicações. Na verdade, em muitos casos, ele ficou até mais importante, só que ele não é mais suficiente sozinho. Quando a gente trabalha com software tradicional, normalmente a gente tem uma expectativa muito clara. Eu passo uma entrada, executo uma função, recebo uma saída e valido se aquela saída bate com o esperado.

**[00:48]** Se eu estou testando uma regra de desconto, eu sei exatamente qual o valor que deveria voltar. Se eu estou testando uma API, eu sei o status code, eu sei o esquema do JSON, os campos obrigatórios, os cenários de erro. Se eu estou testando uma função pura, eu espero sempre o mesmo resultado para a mesma entrada. E esse tipo de teste é fundamental. Só que quando a gente coloca IA no meio... principalmente LLMs, a natureza do problema muda. A mesma pergunta pode gerar respostas diferentes. Uma resposta pode estar correta, mesmo usando palavras diferentes. A outra pode estar muito bem escrita, mas errada. Uma resposta pode seguir o formato esperado, mas usar uma fonte ruim. Uma outra pode responder parcialmente.

**[01:35]** A outra pode inventar um detalhe que parece plausível. E a outra pode se recusar. corretamente a responder porque não havia contexto suficiente. Então o problema deixa de ser apenas a saída é exatamente igual ao que eu estou esperando e passa a ser também a resposta faz sentido? Está baseada no contexto correto? Ela cumpre a intenção do usuário? Ela respeita o contrato da aplicação? Ela usa as fontes certas? Ela deveria ter respondido ou deveria ter recusado? Ela chamou a ferramenta correta? Ela seguiu para o caminho esperado? Então é aqui que entra o conceito de evaluation ou evals. Quando a gente fala de evaluation em sistemas de IA, a gente está falando de uma forma mais ampla de medir comportamento.

**[02:22]** Não é só verificar se uma função retorna true ou false. É criar um processo para avaliar se o sistema está se comportando do jeito esperado em diferentes cenários. E isso pode envolver várias camadas. Em uma aplicação simples com IA, talvez a gente queira avaliar se o modelo classificou uma mensagem corretamente, se ele retornou um... são válidos, se ele respeitou o formato combinado e se não saiu do escopo. Num sistema com RAG, como um Knowledge Chat, por exemplo, que a gente construiu, a gente precisa avaliar se o sistema recuperou os documentos certos, se ele selecionou os chunks corretos, se ele respondeu com base no contexto e se citou as fontes adequadas. Num sistema com Tool Calling, a gente precisa avaliar se o modelo escolheu a ferramenta certa, Se ele passou os argumentos corretos e se ele lidou bem com o retorno da ferramenta.

**[03:12]** E em um agente, no caso, a gente precisa olhar também para a trajetória. Quais são os passos que ele tomou? Quais são as ferramentas que ele chamou? Se ele entrou num loop, se ele parou no momento certo, se ele cumpriu a tarefa sem sair dos limites. Então percebe que agora a qualidade não é só na resposta final. Ele está... no caminho, no final das contas. Isso é uma mudança grande para quem vem de, vamos dizer assim, de uma forma de um teste tradicional, porque no mundo da IA, muitas vezes a gente não consegue validar a qualidade apenas com um acerto exato ali do texto. A gente precisa validar contrato, comportamento e resultado. Por isso, nesse módulo, a gente vai separar bem as coisas. Primeiro, a gente vai continuar valorizando os testes determinísticos.

**[04:04]** Eles ainda validam esquema, status, campos obrigatórios, fontes, flags, como, por exemplo, has answer, erros controlados, limites e contratos da API. Isso é a base. Antes de perguntar se a resposta é boa, a aplicação precisa, pelo menos, devolver uma resposta no formato correto. Depois, a gente vai entrar em avaliação. Aí a gente começa a falar de dataset, casos de teste, métricas, scores, baselines, comparação entre inversões, regressão e também LLM como juiz. Também a gente vai utilizar já o projeto que a gente já construiu, o nosso Knowledge Chat. Ele vai virar um primeiro alvo de avaliação.

**[04:50]** A gente vai criar casos para avaliar. Perguntas conhecidas, perguntas ambíguas, perguntas sem resposta na base, perguntas com termos exatos e cenários onde a fonte correta importa. E mais para frente, a gente também vai criar um agente simples de triagem de suporte, não para ensinar agentes de profundidade agora, mas para mostrar algo que RAG sozinho não mostra bem, que é avaliação de ferramentas, argumentos e trajetória. Então, a mensagem principal dessa aula é, em sistemas com IA, testar continua sendo necessário, mas avaliar... passa a ser ali indispensável. O teste tradicional valida os contratos de forma objetiva. A avaliação, ela mede comportamento. E a qualidade nasce da combinação dos dois.

**[05:42]** Então, se você só testa o contrato, pode deixar uma resposta ruim passar. Se você só faz avaliação subjetiva, pode deixar a aplicação quebrar com coisas básicas. Então, a arquitetura... Nesse caso, ela precisa estar dos dois lados. Então, no próximo vídeo, a gente vai entender a arquitetura de uma, vamos dizer assim, uma avaliação e a gente vai organizar os principais conceitos. Dataset, Target, Evaluator, Score, Threshold, Baseline e Experiment. Isso vai dar uma base bacana para a gente começar a construir as nossas avaliações aí na prática. Vamos nessa!

---

← [Checklist de produção para observabilidade com IA](../m07-observabilidade/fc11-m07-a16-checklist-de-producao-para-observabilidade-com-ia.md) · [A arquitetura de uma evaluation](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a02-a-arquitetura-de-uma-evaluation.md) →
