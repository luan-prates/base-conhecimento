---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 12
titulo: "O que é Ragas e onde ele entra"
duracao: "05:26"
status: transcrita
conteudo_id: 18791
video_id: "835826de-4476-41bc-a135-178e70e1347c"
temas: []
---

# O que é Ragas e onde ele entra

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Avaliando resposta final](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a11-avaliando-resposta-final.md) · [Métricas de RAG com Ragas](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a13-metricas-de-rag-com-ragas.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre avaliação da resposta final e a gente viu em sistema de A que a gente não basta comparar o texto com o texto, a resposta precisa ser relevante, completa, fundamentada no contexto, clara, quando for o caso, também precisar usar fontes que realmente sustentam o que foi dito. Agora, antes de a gente ir para a prática, a gente precisa entender onde entra uma ferramenta chamada RAGAS. RAGAS é um framework de avaliação para aplicações com IA, com foco muito forte em RAG. A ideia dele é ajudar a transformar algumas dimensões de qualidade em métricas mais executáveis. Em vez de a gente ficar apenas lendo resposta por resposta e dizendo essa ficou boa ou essa ficou ruim, a ferramenta ajuda a gente a medir os aspectos como qualidade do contexto recuperado, fidelidade da resposta ao contexto e relevância da resposta para a pergunta.

**[00:57]** A documentação, inclusive, atual do RAGAS posiciona as suas métricas como uma forma de medir objetivamente aplicações LLM, incluindo... um RAG e workflows de agentes, tá? Mas é importante entender o papel dele no nosso módulo. RAGAS não substitui teste determinístico. A gente já falou disso. Se eu quero validar se a API retorna hasAnswer, sources, debug, status code, esquema correto, eu não preciso de RAGAS, tá? Isso é contrato de software. Eu testo com PyTest, fake pipelines, test client e acertos objetivos. O RAGAS, ele entra em outra camada. Ele ajuda... Quando a pergunta passa a ser a resposta está bem fundamentada, o contexto recuperado foi útil, a resposta está alinhada com a pergunta, o sistema usou o contexto corretamente, essas perguntas são mais difíceis de validar com um simples acerto.

**[01:50]** Por exemplo, imagina um usuário que pergunta sobre SLA de P1 no Enterprise. O sistema recupera alguns chunks, monta o contexto, gera a resposta. A gente pode perguntar... Os chunks recuperados realmente eram úteis para responder? A resposta ficou fiel ao contexto? Ela respondeu a pergunta ou só falou genericamente sobre suporte? É esse tipo de avaliação que começa a fazer sentido com o RAGAS. Só que também tem um cuidado. Nem toda métrica serve para todo o dataset. Algumas métricas precisam de uma resposta de referência. Outras conseguem trabalhar usando pergunta, resposta gerada e também contexto recuperado. A documentação do RAGAS, por exemplo, diferenciava... métricas que dependem de referência de métricas que usam resposta gerada e os contextos recuperados.

**[02:38]** Context Precision pode comparar contexto com uma resposta de referência. Enquanto context e utilization avalia a utilidade do contexto usando a resposta gerada quando não há referência. E isso é muito importante para a nossa prática. No nosso dataset, nós temos perguntas, termos obrigatórios, fontes aceitas, tags e expectativa como should answer e should clarify. Mas a gente ainda não criou uma resposta de referência completa. Para cada caso. Então, não faz sentido inventar uma resposta longa só para encaixar numa métrica. A métrica precisa servir ao objetivo da avaliação e não ao contrário. No nosso caso, a gente vai utilizar a RAGAS para avaliar os casos respondíveis onde o Knowledge Chat realmente produziu a resposta e teve contexto selecionado.

**[03:33]** Casos negativos, onde o sistema deveria recusar, e casos ambíguos, eles deveriam pedir, no caso, esclarecimento. Então, eles não entram nessa avaliação com RAGAS agora. Eles continuam sendo avaliados por outros mecanismos. Então, repara como as camadas se complementam. Teste de contrato garante que a API se comporta corretamente. Evaluation por componente mostra se o Planner Retrieval e o Reranking estão fazendo a parte deles. RAGAS ajuda a olhar pela qualidade da resposta final em relação ao contexto usado. E mais pra frente, o LLMS Judge vai nos permitir criar uma rubrica própria para critérios que talvez não estejam cobertos diretamente pelas métricas prontas.

**[04:19]** Uma outra coisa importante é... RAGAS não é observabilidade. O LangFuse ajuda a organizar datasets, experiments, traces e scores. Agora, o RAGAS calcula métricas. Essas duas coisas podem trabalhar juntas, mas elas não têm o mesmo papel. Então, a pergunta arquitetural aqui é, qual ferramenta responde qual pergunta? Se eu quero ver o trace de uma execução, eu olho para ferramentas de observabilidade. Se eu quero experimentos e scores, eu posso usar um LangFuse. Se eu quero medir dimensões específicas de RAG, eu posso usar o RAGAS. Se eu quero validar contrato, eu posso usar teste determinístico. Se eu quero usar uma avaliação semântica customizada, eu posso criar um judge com rubrica. No próximo vídeo, a gente vai colocar isso na prática, a gente vai rodar o nosso Knowledge Chat contra os casos respondíveis, vamos dizer assim, do dataset, coletar pergunta, resposta e também o contexto usado. Então, aplicar métricas do RAGAS para começar a medir a qualidade da resposta final.

---

← [Avaliando resposta final](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a11-avaliando-resposta-final.md) · [Métricas de RAG com Ragas](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a13-metricas-de-rag-com-ragas.md) →
