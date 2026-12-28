---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 23
titulo: "Como OpenAI, Anthropic e Gemini tratam prompt caching"
duracao: "07:33"
status: transcrita
conteudo_id: 18358
video_id: "7f36e904-8696-43d1-b5a2-af545455987e"
temas: []
---

# Como OpenAI, Anthropic e Gemini tratam prompt caching

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Cache da aplicação não é cache do provider](../m05-cache/fc11-m05-a22-cache-da-aplicacao-nao-e-cache-do-provider.md) · [Prompt Caching na prática](../m05-cache/fc11-m05-a24-prompt-caching-na-pratica.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente separou cache de aplicação e cache de provedor. Agora a gente vai olhar para como isso aparece em alguns provedores, porque aqui existe uma diferença importante. A ideia é parecida, mas a forma de utilizar ela não é igual. Então quando a gente fala de prompt caching no provedor, não estamos falando de reaproveitar a resposta final da aplicação. A gente está falando em reaproveitar partes repetidas do prompt que continuam sendo enviadas para o modelo. Normalmente isso faz mais sentido quando existe um prefixo grande e estável como instruções, regras, exemplos, esquemas, ferramentas ou um contexto mais fixo. E depois sim a gente tem a parte variável ali no final.

**[00:49]** Na OpenAI, o funcionamento é mais automático. A documentação atual diz que o prompt caching é habilitado automaticamente para prompts com pelo menos 1024 tokens ali ou mais. E que o cache hit depende de match exato de prefixo. Por isso, a recomendação prática é colocar o conteúdo estático no começo do prompt e o conteúdo variável no final. A resposta também pode trazer tokens cacheados dentro do uso, o que permite observar quando parte da entrada foi reaproveitada. Então, no caso da OpenAI, o raciocínio arquitetural é eu não preciso criar um recurso explícito de cache para começar a reaproveitar isso, mas eu preciso organizar o meu prompt para que eu tenha ali no início dele tudo que é fixo. Por quê? Se eu fico mudando o começo do prompt toda hora, se eu coloco informação variável antes dessas instruções fixas, ou se eu altero pequenas partes do prefixo, eu reduzo a chance de cache hit.

**[02:02]** Já na Anthropic, o controle é mais explícito. O Cloud permite usar o... cache-control para indicar pontos do prompt que podem ser cacheados com TTL padrão de 5 minutos e uma opção de 1 hora. A documentação também fala sobre a possibilidade de misturar TTLs desde que entradas com TTL maior apareçam antes das de TTL menor. Isso muda o estilo de uso, porque ao invés de você apenas... depender do provedor reconhecer automaticamente o seu prefixo repetido, você consegue marcar blocos específicos como cacheáveis. E isso pode ser muito útil quando você tem um system prompt grande, documentos estáticos, exemplos longos ou instruções compartilhadas por várias chamadas.

**[02:55]** Mas também exige cuidado de implementação, porque agora você precisa pensar... onde estão os blocos estáveis e onde começa a parte variável. Já no Gemini, existem duas ideias importantes. A documentação fala de caching implícito, habilitado por padrão em modelos como Gemini 2.5 ou os mais novos, com caches mínimos de tokens por modelo. E também existem os cachings explícitos, por conteúdo cacheado, onde você cria um conteúdo cacheado com um modelo, um conteúdo e TTL. Se o TTL não for informado, a documentação indica que o padrão é de uma hora. Então, o Gemini acaba tendo um desenho interessante.

**[03:41]** Em alguns casos, você pode se beneficiar do caching implícito, sem fazer nada de especial, além de estruturar bem a entrada. Em outros, você pode fazer sentido criar explicitamente um conteúdo cacheado. Principalmente quando existe um contexto grande que será reutilizado em várias chamadas. Agora, o ponto principal dessa aula não é decorar a API de cada provider. Isso muda e você sempre precisa conferir a documentação atual. O ponto principal é entender o padrão arquitetural. OpenAI... tende a ser mais automático. Anthropic dá mais controle com breakpoints e cache control. E o Gemini combina caching implícito e caching explícito com cached contents. Mas, em todos os casos, existe uma ideia comum. Quanto mais estável for o começo do prompt, maior a chance de reuso.

**[04:33]** Isso influencia a forma de como a gente monta os prompts em aplicações reais. Se você tem instruções fixas, regras de formato, exemplos, esquemas, fortes e ferramentas, faz sentido manter essas partes muito estáveis no começo. A parte variável, como mensagem do usuário, os dados específicos daquela requisição, ou qualquer coisa que muda da chamada, você tenta deixar o máximo possível depois. Não porque isso deixa o prompt mais bonito, inclusive, mas porque isso pode afetar o custo e a latência. Tome cuidado com uma conclusão errada. Provider caching não remove a necessidade de caching na aplicação. Se a resposta já foi calculada e continua válida, melhor caminho pode ser nem chamar o provider. Foi isso que a gente fez, inclusive, anteriormente. Então, na prática, a pergunta aí é dupla, né? Primeiro, se eu consigo evitar a chamada inteira usando o cache da aplicação?

**[05:27]** E se eu não consigo? A segunda pergunta é, eu consigo estruturar essa chamada de um jeito que o provider reaproveite a parte estática do prompt? Essa é a visão que eu queria que você levasse para você. Não é escolher entre um cache da aplicação e um cache de provider. É conseguir entender que eles estão nas camadas diferentes. E um ponto muito importante que eu queria trazer e que não é necessariamente técnico, é a parte de economia. Toda vez que você trabalha com cache de provider, o desconto que você tem na utilização desse cache é muito grande. Muito grande mesmo. Muitas vezes você tem ali um desconto de 90% somente pelo fato de você ter cacheado essas informações, tá? Eventualmente no Gemini eu falo, eu quero que esse documento, esse dado, ele fique cacheado.

**[06:19]** Então, ele gera uma referência ali pra você e toda vez que você precisar usar aquele dado, Você passa por referência e ele sabe de qual conteúdo cacheado você Tá falando e aí você consegue também ter essa economia, Velocidade e tudo mais. Então, lembre... galera, a arquitetura nesse caso, Em relação a essas camadas de provider, elas vão muito além, Mas muito além apenas de simplesmente dizer que eu cachei isso aí, fecha muito, Muito, muito faz com que uma, Como que eu posso dizer, uma conta feche ou não na utilização da IA aí na sua empresa, porque pode ficar muito caro utilizar a IA, Então, se você conseguir combinar o cache da sua aplicação, o cache semântico, O cache exato e também Conseguir organizar muito bem os seus prompts e tudo mais, o que vai acontecer?

**[07:08]** Vai fazer com que você entre num mundo onde você vai gastar o menor possível, Tá? E também, ao mesmo tempo, vai tentar fazer, Chamar ao menor possível também o modelo. O ponto é que trabalhar com o cache no provider de Forma correta vai gerar uma economia muito grande para a sua aplicação. Então, fique de olho nisso. A sua empresa agradece.

---

← [Cache da aplicação não é cache do provider](../m05-cache/fc11-m05-a22-cache-da-aplicacao-nao-e-cache-do-provider.md) · [Prompt Caching na prática](../m05-cache/fc11-m05-a24-prompt-caching-na-pratica.md) →
