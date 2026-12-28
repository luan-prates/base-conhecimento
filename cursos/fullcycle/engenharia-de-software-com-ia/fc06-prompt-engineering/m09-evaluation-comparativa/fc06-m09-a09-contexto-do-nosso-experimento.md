---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Evaluation Comparativa"
aula: 9
titulo: "Contexto do nosso experimento"
duracao: "05:21"
status: transcrita
conteudo_id: 16937
video_id: "bcad75ca-ed42-44f9-a72d-dcb4efe936ce"
temas: []
---

# Contexto do nosso experimento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Evaluation Comparativa](fc06-m09-evaluation-comparativa.md)

← [Entendendo Pairwise Evaluator vs Evaluation](../m09-evaluation-comparativa/fc06-m09-a08-entendendo-pairwise-evaluator-vs-evaluation.md) · [Executando Pairwise](../m09-evaluation-comparativa/fc06-m09-a10-executando-pairwise.md) →

## Resumo da plataforma

### Estrutura do experimento
Retomando a comparação pairwise já estabelecida, o experimento agora ganha uma forma concreta: o mesmo código é avaliado por dois prompts concorrentes e uma terceira entidade decide qual resposta é melhor. O objetivo não é medir acerto contra ground truth absoluto, mas comparar duas perspectivas de análise sobre a mesma entrada. Isso permite testar hipóteses de melhoria mesmo quando a qualidade depende de julgamento relativo. O LangSmith entra como ambiente para registrar prompts, dataset, execuções e decisões do juiz.

### Prompt A e Prompt B não são teste A/B de produção
Prompt A e prompt B são apenas rótulos das duas variantes comparadas dentro do experimento controlado. Isso não equivale a teste A/B de produção, porque aqui não há tráfego real de usuários nem métrica de negócio observada em ambiente produtivo. A evidência produzida é comparativa e técnica: qual saída parece melhor segundo um critério explícito. Essa distinção evita interpretar um experimento de avaliação offline como validação de impacto em produto.

### Dois prompts com objetivos diferentes
Os dois prompts não competem por estilo, mas por política de revisão. Um deles prioriza performance e procura sinais como N+1, memory leak, blocking e missing timeouts; o outro prioriza segurança e valida findings sob a ótica de vulnerabilidades. Como ambos recebem o mesmo código, a diferença observada vem da instrução embutida no prompt, não da entrada. O experimento isola exatamente esse efeito: como perspectivas distintas mudam o code review produzido.

### LLM as a Judge
LLM as a judge é o uso de um modelo adicional como árbitro da comparação entre duas saídas. Em vez de pedir ao mesmo prompt que se autoavalie, o experimento define um juiz separado, com papel explícito de técnico imparcial. Esse juiz recebe o código-fonte original, a resposta A e a resposta B, e decide qual revisão é superior segundo as regras fornecidas. A qualidade do experimento depende de o juiz ter instruções claras, auditáveis e alinhadas ao objetivo da comparação.

### Critérios explícitos e papel do juiz
O juiz não deve escolher com base em preferência vaga; ele precisa operar com critérios explícitos. Neste cenário, ele compara dois code reviews olhando o código real, o impacto dos problemas apontados e a natureza dos findings. Se identificar vulnerabilidades críticas reais, escolhe A; se identificar problemas críticos reais de performance, escolhe B. Quando os dois lados encontram problemas de peso equivalente, o resultado correto não é forçar um vencedor, mas registrar empate.

### Tie como resultado válido
`Tie` é um resultado legítimo da avaliação pairwise, não um erro do processo. Ele representa a situação em que as duas respostas têm mérito equivalente segundo o critério adotado, ou em que nenhuma supera claramente a outra. Permitir empate evita introduzir ruído ao obrigar o juiz a escolher artificialmente entre alternativas indistinguíveis. Em experimentos iterativos, a frequência de `tie` também informa se as mudanças de prompt estão realmente produzindo diferença perceptível.

### UpdatePrompt como hipótese experimental
`updatePrompt` não é apenas uma nova versão textual do prompt; ele representa uma hipótese de melhoria. Primeiro compara-se A contra B na configuração atual; depois altera-se um dos prompts e executa-se novamente o mesmo desenho experimental. Se a distribuição de vitórias mudar a favor da versão atualizada, há evidência de que a modificação deslocou a qualidade relativa da saída. Esse ciclo transforma edição de prompt em iteração controlada, e não em tentativa aleatória.

### Fluxo prático da execução
A execução segue uma ordem simples: subir o dataset, criar os prompts, rodar as duas variantes sobre as mesmas entradas e enviar as saídas ao juiz. O dataset continua sendo a base comum da comparação, como já visto anteriormente, mas agora ele alimenta duas gerações concorrentes em vez de uma comparação contra ground truth. O juiz recebe três entradas por caso: código-fonte, resposta A e resposta B. O resultado de cada item é uma decisão entre A, B ou `tie`, que depois pode ser agregada para orientar a próxima iteração de prompt.

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior a gente acabou falando isso de pairwise evaluator e evaluation. Então vamos que nós temos um exemplo aqui bem tranquilo para conseguir mostrar aqui para vocês. Então eu vou aqui nesse meu terceiro exemplo que é chamado de pairwise e esse exemplo basicamente é o seguinte. eu vou criar dois prompts. Eu poderia rodar os prompts na minha máquina, mas aqui eu vou mostrar para vocês que você também é capaz de criar prompts lá no Langsmith. E nós temos um dataset também, eu tenho alguns helpers, que são algumas funções que me ajudam com o script, depois você pode olhar com calma. Eu tenho um arquivo run, que vai executar o processo, mas uma coisa interessante que você vai ver é que eu tenho um update prompt versão 2.

**[00:49]** Por que eu estou dizendo isso? Porque a nossa ideia vai ser o seguinte, eu vou carregar dois prompts no Langsmith, vou rodar o nosso evaluation, aí a gente vai fazer a comparação desses dois prompts, ou quem ganhou basicamente isso, qual opção que ganhou, A ou B, beleza? Depois disso, a gente vai fazer uma atualização, em um dos prompts, e daí a gente vai ver quem ganhou com essa mudança. Então, a ideia é fazer um A, B, depois que a gente fez isso, a gente altera o prompt, roda novamente, e daí a gente consegue perceber se a mudança de prompt teve melhora ali pra gente, tá? E quando eu tô falando em A, B, é prompt A, prompt B. Eu não estou falando que é um teste A, B. Normalmente, teste A, B são testes que a gente faz em produção.

**[01:39]** Beleza? Então, a primeira coisa que eu vou fazer aqui é eu tenho que fazer o upload do nosso dataset. Vamos ver se tudo vai funcionar. Então, aqui tem o pairwise upload dataset. Ele vai subir aqui o nosso dataset. Subi 10 datasets aqui de exemplo. Agora eu vou executar para a gente criar os nossos prompts. Então, aqui, Python 3 createPrompt. Vou criar os meus dois prompts que eu estou querendo. Então, se você olhar aqui o nosso e eu quero trazer o contexto aqui pra vocês é o seguinte eu tenho um data set e esse prompt que eu tenho ele funciona da seguinte forma tá um prompt ele é focado em performance então ele vai receber o código e ele vai analisar esse código de forma geral, focado muito mais identificando pontos de performance. Então, ele vai olhar problemas de N mais 1, problema de memory leak, blocking, missing timeouts, etc. Então, se você olhar a análise desse camarada, ele é muito mais focado em performance.

**[03:06]** eu tenho meu segundo prompt, que foca um pouco mais em segurança. Então, se você olhar, esse prompt vai começar a fazer validações nos findings dele, baseado na perspectiva de segurança. Então, se você perceber, são dois prompts diferentes, que têm foco em coisas diferentes, para a gente fazer a execução. Mas quem vai verificar essa... essa execução? O nosso juiz. A gente está usando LLM as a judge. Então, se você olhar aqui, eu tenho um pairwise judge. E o que eu estou falando aqui nesse nosso caso, nesse nosso prompt? Que eu tenho três entradas aqui. Eu tenho o código fonte, que eu vou passar para ele no meu dataset, eu tenho a resposta A, eu tenho a resposta B aqui para mim.

**[04:00]** E aqui, olha só como é que está o meu prompt. Eu estou falando, olha, você é um técnico imparcial que vai fazer a verificação de dois CodeReviews. E eu vou passar o CodeReview, o código que vai ser analisado. O CodeReview do Security Expert, que é a nossa resposta 1. E a gente tem o do Performance Expert, que é a resposta B, e aqui eu tenho a tarefa. Você vai fazer a verificação objetiva, você vai olhar o código real, vai verificar o impacto, você tem regras, etc. Depois você olhar. E se você perceber, se você achar pontos críticos realmente de vulnerabilidade, escolho A. Se você achar pontos críticos reais de performance, escolho B. Se os dois forem encontrados igualmente, você vai fazer um tie, ou seja, você vai dar um empate para esses dois caras, e aí a resposta vai poder ser A, B ou empate, aqui nesse nosso caso, porque pode empatar eventualmente.

**[04:59]** Então, esse é o juiz que vai executar isso, tá? Então, esse aí que é o nosso ponto agora mais importante. Então, a gente vai passar um código, vai ter code review, e aí a gente vai ver quem vai ganhar aqui nesse nosso ponto. Beleza? Então, próximo vídeo, só pra esse vídeo não ficar muito grande, eu vou executar esses caras e daí a gente faz essa discussão. Vamos nessa!

---

← [Entendendo Pairwise Evaluator vs Evaluation](../m09-evaluation-comparativa/fc06-m09-a08-entendendo-pairwise-evaluator-vs-evaluation.md) · [Executando Pairwise](../m09-evaluation-comparativa/fc06-m09-a10-executando-pairwise.md) →
