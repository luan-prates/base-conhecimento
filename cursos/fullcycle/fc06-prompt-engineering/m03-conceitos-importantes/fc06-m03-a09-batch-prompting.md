---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Conceitos importantes"
aula: 9
titulo: "Batch Prompting"
duracao: "05:22"
status: transcrita
conteudo_id: 16604
video_id: "d164c2c7-2eb7-4ac4-a1da-ba958822f0b5"
temas: []
---

# Batch Prompting

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Conceitos importantes](fc06-m03-conceitos-importantes.md)

← [Prompt Caching](../m03-conceitos-importantes/fc06-m03-a08-prompt-caching.md) · [Demonstração prática para batch prompting](../m03-conceitos-importantes/fc06-m03-a10-demonstracao-pratica-para-batch-prompting.md) →

## Resumo da plataforma

### Batch Prompting como agrupamento de solicitações
Batch prompting é a estratégia de enviar várias solicitações semelhantes em uma única operação lógica, em vez de fazer uma chamada separada para cada item. O ganho principal não está só em “mandar mais coisas de uma vez”, mas em reduzir repetição estrutural no prompt e escalar melhor o processamento. Retomando o cenário da aplicação, várias entradas que antes seriam tratadas uma a uma passam a compartilhar o mesmo contexto de instrução. Isso é especialmente útil quando o sistema precisa processar muitos itens homogêneos em larga escala.

### Repetição do prompt de sistema
Quando cada item é enviado isoladamente, o prompt de sistema precisa ser repetido em todas as chamadas. Se a instrução fixa for algo como “você é um especialista em prompt engineering, formate esse texto em JSON”, esse mesmo prefixo consome tokens toda vez que um novo item é processado. Em batch, essa instrução aparece uma vez e o lote inteiro herda o mesmo enquadramento. A consequência prática é reduzir desperdício de tokens repetidos, além de complementar estratégias já conhecidas de caching.

### Velocidade e escala operacional
Processar dez itens em uma chamada tende a ser mais eficiente do que fazer dez chamadas independentes, porque o sistema reduz overhead de requisição e consolida o fluxo de processamento. Esse efeito se torna mais relevante quando o volume cresce para centenas de milhares ou milhões de itens. O valor do batch prompting aparece justamente nesse cenário: transformar repetição operacional em uma estrutura mais compacta e previsível. A técnica, portanto, é menos sobre conveniência e mais sobre desenho de arquitetura para escala.

### Consistência por contexto compartilhado
Itens processados no mesmo lote recebem as mesmas instruções, o mesmo enquadramento e as mesmas condições de execução. Isso tende a aumentar a consistência entre as respostas, porque o modelo não precisa recomeçar cada item sob pequenas variações acidentais de contexto. Em tarefas padronizadas, essa uniformidade é desejável: o sistema quer que todos os resultados sigam o mesmo formato e o mesmo objetivo. O batch funciona bem quando consistência entre saídas é uma exigência operacional, não apenas uma preferência.

### Similaridade entre tarefas do lote
Um lote só funciona bem quando os itens são suficientemente parecidos no que pedem e no formato esperado de resposta. Misturar tarefas muito diferentes — como pedir uma receita culinária e, no mesmo lote, gerar testes automatizados para uma função — força o modelo a operar com objetivos incompatíveis dentro da mesma estrutura. O resultado tende a ser ambiguidade de instrução, perda de qualidade ou dificuldade para padronizar a saída. A regra prática é simples: batch exige homogeneidade de intenção e de formato.

### Mapeamento entre respostas e itens
Agrupar entradas também cria uma responsabilidade adicional no lado da aplicação: cada resposta precisa ser associada corretamente ao item que a originou. Não basta receber várias saídas; é necessário manter um mecanismo claro de correspondência entre pergunta e resposta para que o processamento posterior seja confiável. Em sistemas reais, isso costuma exigir identificadores, ordem estável ou alguma estrutura explícita de indexação no payload. Sem esse mapeamento, o ganho de escala pode virar erro de integração.

### Critério de uso
Batch prompting é uma escolha forte quando há grande volume de solicitações semelhantes, necessidade de consistência e custo relevante de repetição do prompt fixo. Ele não substitui automaticamente chamadas individuais, porque perde adequação quando cada item exige instruções muito diferentes ou tratamento altamente específico. A decisão correta depende de verificar se o lote compartilha contexto suficiente para justificar o agrupamento. No fluxo seguinte, esse raciocínio aparece de forma mais concreta em um cenário com múltiplos itens processados em conjunto.

## Transcrição

**[00:01]** Galera, e agora aqui por último e não menos importante, eu quero falar com vocês sobre Batch Prompting. Então, para que serve Batch Prompting e por que isso é importante? Batch Prompting, basicamente, é uma estratégia focada no envio de prompts em lote. A gente pode criar múltiplas perguntas e requisições na mesma chamada. Ou seja, o modelo vai processar tudo aquilo de uma vez e vai retornar uma resposta para cada item do nosso lote. Isso vai fazer com que a gente evite fazer inúmeras requisições ao modelo e tende a economizar muito dependendo do caso de uso. Então, basicamente, o que eu estou falando para você é que, ao invés de eu fazer pergunta 1, Responde e processa. Pergunta dois, processa e responde. Três, processa e responde. Eu mando todas as perguntas ao mesmo tempo.

**[01:02]** e aí o modelo vai retornar a respostas de todas ao mesmo tempo. Então, isso aí é um ponto fundamental para você trabalhar. E o porquê que isso é importante? Primeira coisa, velocidade. Processar dez itens numa chamada tem de ser muito mais rápido do que fazer dez chamadas. A gente tende também a manter consistência nas respostas, pois todas as perguntas estão dentro de um mesmo contexto e condições. E ele reduz também o custo por requisição. Por exemplo, Imagina que toda vez que você vai mandar... Quando eu digo pergunta, pessoal, é uma solicitação, uma pergunta, uma interação com a IA. Vamos imaginar que toda vez que eu vou mandar uma pergunta, o meu prompt do sistema começa em... Você é um especialista em prompt engineering, por favor, formaste esse texto em JSON.

**[02:05]** Beleza? E daí tem o texto embaixo. Agora perceba, se eu tenho 10 itens e se eu fizer item por item, esse prompt do sistema vai em todos os itens. Então, esse prompt, você é um especialista em prompt engineer, vai estar e vai contar tokens para a pergunta número 1. Depois, para a pergunta número 2, ele vai ter esse prompt do sistema de novo. O 3 vai ter o prompt do sistema, o 4, ou seja, somente a mensagem você é um especialista em X, se eu mandar para ele processar cada coisa, isso aqui vai ser multiplicado por 10. Legal? Agora, imagina se isso aqui foi 100 mil.

**[02:57]** ou se isso aqui for um milhão, sei lá quanto for, isso aqui você vai estar pagando basicamente à toa. Primeira coisa, você poderia cashar isso aqui. Segunda coisa, ao invés de você mandar isso toda hora, você faz, você é um especialista X, responda tais perguntas abaixo. E aí você tem todas essas perguntas e isso vai te ajudar bastante, tá? Agora, tem uma limitação muito importante que você tem que entender. É importante que essas tarefas, essas respostas que a IA vai processar, sejam bem similares, tanto no formato dela, ou seja, em como ela vai responder, tanto no objetivo dela. Por exemplo, eu não vou mandar ela falar assim, olha, traga para mim uma receita de uma torta de limão e também gere o teste automatizado dessa função. São coisas muito diferentes para eu mandar em uma requisição única.

**[03:54]** Então, eu vou ter problema. Mas, porém, contudo, todavia, entretanto, existem situações que isso cai muito bem. E esse tipo de coisa vai fazer muita, mas muita diferença para você. Então, novamente, toda vez que você vai carregar e processar, principalmente em larga escala, diversos prompts, diversas mensagens, sempre você vai considerar trabalhar em batch. Por quê? Porque isso vai te dar mais velocidade, mais economia e muito mais tranquilidade. Por outro lado, você também vai ter que ser capaz de pegar a resposta que foi gerada pela IA e conseguir elencar Qual resposta é de qual pergunta para você conseguir trabalhar aqui, para você conseguir entender, tá? No próximo vídeo, eu vou dar um exemplo um pouquinho mais claro de batch prompting, apenas para você entender essa ideia aqui principal para evitar com que você caia em algumas pegadinhas aqui pra você, tá? Então, vamos ver esse exemplo. Eu vou gravar ele num outro vídeo, somente pra esse vídeo aqui também, não ficar muito grande e coisas do tipo. Beleza? Então, vamos nessa!

---

← [Prompt Caching](../m03-conceitos-importantes/fc06-m03-a08-prompt-caching.md) · [Demonstração prática para batch prompting](../m03-conceitos-importantes/fc06-m03-a10-demonstracao-pratica-para-batch-prompting.md) →
