---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 15
titulo: "LLM-as-a-judge rubricas e calibração"
duracao: "06:29"
status: transcrita
conteudo_id: 18794
video_id: "c9ce86be-9d89-4e05-bf1a-74aa7ae1a5fe"
temas: []
---

# LLM-as-a-judge rubricas e calibração

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Navegando pelo código em alto nível](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a14-navegando-pelo-codigo-em-alto-nivel.md) · [Criando um judge com structured output](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a16-criando-um-judge-com-structured-output.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente começou a avaliar a resposta final usando métricas de RAG, tá? A ideia foi sair de uma avaliação puramente manual e começar a medir coisas como relação entre resposta, pergunta, contexto usado e etc, tá? Agora a gente vai falar de uma técnica muito comum em sistemas com IA, que é usar um modelo para julgar a resposta de outro modelo. Isso normalmente aparece com o nome de LLMSA Judge. A ideia parece simples. Você tem uma pergunta, uma resposta gerada pela aplicação, talvez um contexto, talvez uma resposta de referência, e pede para o outro modelo avaliar se aquela resposta está boa. Só que aqui que mora um cuidado importante. Um judge não é a fonte absoluta da verdade.

**[00:48]** Ele é mais uma ferramenta dentro do processo de evaluation. Se você simplesmente manda o modelo essa resposta está boa, e aceita qualquer nota que ele der, você não criou uma avaliação confiável, você criou uma opinião automatizada. Para um LLM as a judge funcionar, ele precisa de uma rubrica. Rubrica é um conjunto de critérios que o juiz, o judge, deve usar para avaliar. Em vez de pedir uma nota genérica, a gente define dimensões mais claras. Por exemplo, relevância, completude, groundedness, clareza e o uso correto das fontes. Relevância responde. A resposta realmente trata a pergunta. Completude responde. A resposta cobre as partes importantes da pergunta.

**[01:35]** O groundedness, ele responde. A resposta está sendo sustentada pelo contexto fornecido. Clareza responde. A resposta está compreensível para o usuário. O uso de fontes responde. As fontes citadas realmente sustentam aquilo que foi dito. Percebe a diferença? A gente não está mais perguntando, ficou bom. A gente está dizendo para o judge. O que significa bom naquele contexto. E isso muda bastante. Também é importante pedir uma saída estruturada. Se o juiz devolve um texto livre, fica difícil comparar os resultados. O ideal é ele retornar algo como score, pass ou fail. A razão da nota e talvez notas separadas por critério. Por exemplo, um juiz pode retornar... O score geral, 0 .82. O groundedness, ele pode retornar 0 .9.

**[02:26]** A relevância, 0 .8. Completude, 0 .7. Passou? Sim. Motivo? A resposta está correta, baseada no contexto, mas deixou de mencionar uma condição importante. Então, isso transforma uma avaliação subjetiva em algo mais mensurável. Mas, ainda assim... Existem riscos, tá? Um juiz pode favorecer respostas mais longas, pode preferir um estilo específico de escrita, pode ser influenciado pela ordem das opções quando compara duas respostas, pode ser mais tolerante com o erro dependendo do prompt que foi escrito, ele pode dar notas diferentes se a rubrica não for clara e, em alguns casos, pode ser enganado por uma resposta bem escrita, mas errada. Então a gente precisa calibrar. Calibrar...

**[03:13]** Significa testar se o judge está se comportando de acordo com o que a gente espera. Uma forma simples de fazer isso é pegar alguns exemplos conhecidos. Caso em que você sabe que a resposta é boa, casos em que você sabe que a resposta é ruim, casos parcialmente corretos e casos que deveriam ser recusados. Aí você roda o judge e vê se ele dá notas coerentes. Se uma resposta claramente errada recebe nota alta, a rubrica precisa melhorar. Se uma resposta correta recebe nota baixa, porque foi curta, talvez o judge esteja confundindo completude com tamanho. Se o juiz sempre aprova respostas que citam qualquer fonte, talvez você precise deixar claro que a fonte precisa sustentar a conclusão, não apenas estar relacionada ao tema.

**[04:01]** Outra prática importante é combinar evaluators. Nem tudo precisa passar pelo judge. Se eu consigo validar com código que hasAnswer é igual a falso, eu não preciso ter sources e eu uso o código. Se eu consigo validar que a fonte veio de um arquivo aceito e eu uso só um evaluator determinístico, por exemplo. Se eu consigo validar que os termos obrigatórios apareceram, também eu posso usar código. Então, eu deixo o judge para aquilo que é mais... A resposta está fundamentada, ela está completa, ela está clara, ela está alinhada com a pergunta. Então, essa combinação é muito saudável. Também dá para usar a comparação par a par, o pairwise. Em vez de você pedir para o juiz dar uma nota absoluta, você mostra duas respostas e a pergunta qual é a melhor base na rubrica.

**[04:51]** Isso é útil quando você quer comparar duas versões do pipeline. O modelo A contra o modelo B. O prompt antigo contra o prompt novo, com re-ranking e contra sem re-ranking, por exemplo. Mas, mesmo assim, o resultado precisa ser tratado como sinal e não como verdade absoluta. Em sistemas críticos, a avaliação humana continua importante. O judge pode ajudar a priorizar casos, encontrar regressões, medir tendência e reduzir o trabalho anual. Mas dependendo do risco do domínio, ainda faz sentido ter revisão humana em amostras, casos de baixa confiança ou mudanças grandes no pipeline. No nosso projeto, a gente vai usar o LLMS Judge de forma controlada. A ideia não é substituir as avaliações que a gente já fez.

**[05:37]** A gente já tem testes de contrato e avaliação por componente e métricas de reg. Agora, a gente vai adicionar uma camada para avaliar a resposta final com uma rubrica clara e saída estruturada. O Judge vai receber a pergunta, a resposta, as fontes e o contexto usado. Ele não vai acessar a base inteira. Ele vai julgar apenas aquilo que foi produzido naquela execução. E isso é importante. O Judge avalia a evidência apresentada, não adivinha o que deveria existir ali no sistema. Então, guarda essa ideia. LLMS Judge é útil, mas precisa de rubrica, estrutura e calibração. Ele não substitui testes determinísticos, ele não substitui métricas específicas e não substitui revisão humana quando o risco é alto. E aí, no próximo vídeo, a gente vai implementar isso na prática. Então, vamos nessa!

---

← [Navegando pelo código em alto nível](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a14-navegando-pelo-codigo-em-alto-nivel.md) · [Criando um judge com structured output](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a16-criando-um-judge-com-structured-output.md) →
