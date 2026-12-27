---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 18
titulo: "Fallback com modelo fraco"
duracao: "05:38"
status: transcrita
conteudo_id: 18329
video_id: "99ae0250-8ca9-49c3-b986-8e9303be3551"
temas: []
---

# Fallback com modelo fraco

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Fallback técnico](../m03-ai-gateways/fc11-m03-a17-fallback-tecnico.md) · [O problema de execução em aplicações com IA](../m04-fluxos-de-chamada/fc11-m04-a01-o-problema-de-execucao-em-aplicacoes-com-ia.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai para esse último caso que eu estava querendo dizer para vocês. O lance é o seguinte, não adianta eu ter um modelo de fallback, sendo que esse modelo de fallback não é adequado para que ele resolva o problema que eu estou querendo. Então, aqui eu criei um exemplo que é o seguinte. No meu arquivo principal eu tenho algumas categorias. de produtos, de um agente de suporte, de ticket, ou seja, cai tickets, ele analisa os tickets, né? E aqui tem uma mensagem padrão, que ele foi cobrado duas vezes na minha assinatura e quer resolver isso. E aqui tem um prompt falando, ó, você é um classificador, responde estritamente em JSON válido, sem texto fora do JSON, sem blocos de código Markdown, sem crases, responde apenas com o objetivo com JSON puro, exatamente nesse formato. E eu trouxe o formato aqui do JSON.

**[00:53]** E aqui eu tenho uma função que eu verifico o resultado que veio para saber, inclusive, se aquele JSON é válido ou não. E a grande questão é que a gente vai tentar testar com um modelo e depois a gente vai deixar esse modelo com problema para que o fallback seja ativado e a gente vai verificar se o fallback, apesar de ter funcionado, se ele teve a mesma... Então, essa aqui é a ideia principal. Então, só para você saber, no meu .env aqui, eu coloquei o meu modelo primário GPT 4 .1 Mini e o backup do Raico 4 .5. E para você olhar a configuração, basicamente é o nome do modelo, Ticket Classifier Backup, que está chamando o Raico, e o outro modelo que está chamando o da OpenAI, que é o principal. Então, a gente tem o modelo de backup, que vai ser o nosso fallback aqui para a gente. Então, o que eu vou fazer? Eu vou botar esse cara aqui para rodar.

**[01:56]** Então, eu vou colocar Python main .py. E aqui, a gente está rodando com o GPT 4 .1 mini. E aqui, o modelo retornou isso aqui para a gente, a resposta crua. Billing, Reason, cobrança duplicada da assinatura. Então, aqui eu tive uma resposta válida para o fluxo, categoria e o motivo, que é a cobrança duplicada. Beleza? Agora, o que eu vou fazer? Eu vou no meu .env aqui e vou colocar um modelo inexistente para garantir que o primary model dê problema na realidade. Eu não vou nem mexer com .env ou qualquer coisa desse tipo. Vou dar um down aqui no meu container. Vou dar um up novamente no meu container para ele pegar as variáveis de ambiente. Eu acho que só dando um restart ele não atualiza as variáveis de ambiente, se eu não me engano.

**[02:43]** E agora, vamos esperar só um pouquinho. e eu vou rodar o mesmo cara, o PythonMan .py, e agora ele vai ter que chamar o fallback, porque o modelo principal deu problema. E olha só a diferença. Foi cobrado exatamente como resolver isso, resposta crua do modelo. Nesse caso, olha só o que ele trouxe. Ele trouxe as três tracinhos de aspas aqui, JSON, né? E etc. Então, Ele quebrou porque não é o Jason Puro como eu pedi. Ou seja, veio embrulhado no Markdown com o Krazy da forma como eu queria. Então, o fallback respondeu 200, mas o modelo de backup é fraco. Então, ele teve um fallback, mas não adianta se a resposta não serve para esse fluxo. Então, essa que era a ideia que eu queria trazer. Hoje em dia, a gente pode ter redundância, mas essa redundância de modelos tem que ser equivalente.

**[03:34]** E aí, quando eu falo equivalente, não é só equivalente ao quanto ela responde bem, mas equivalente em relação à quantidade de custo que ela vai trazer e em relação à latência. Com certeza, se eu colocar um modelo mais inteligente por trás com uma latência maior, ele vai resolver esse problema. O ponto aí é que eu vou gastar mais, vai demorar mais e etc. Então, é esse trade-off que a gente tem que trabalhar, e na hora que a gente desenvolve as aplicações, e arquitetar as aplicações, na hora de configurar um gateway ou qualquer coisa, a gente tem que ter isso em mente. Mas, novamente, aqui era só uma demonstração, e trazendo aqui para vocês, de uma forma simples, inclusive para alinhar a expectativa, que nós temos proxies. E esses proxies funcionam como um AI Gateway, mas ao mesmo tempo nós temos aí AI Gateways de mercado com diversos recursos.

**[04:25]** O Light LLM, por padrão, ele tem um monte de outros recursos, muito além do que fazer fallback, ele tem um monte de recursos, você consegue agrupar, você consegue criar categorias de usuários, dar permissões diferentes para grupos de usuários e coisas desse tipo, né? Usuários podem ter keys diferentes e tudo mais. Mas o nosso objetivo aqui não é um curso de Light LLM, é você entender arquiteturalmente falando que agora a gente tem um componente no meio que normalmente quando a gente falava em arquitetura de software de solução, antigamente a gente não tinha. E aí está mais alguma coisa que a gente tem que aprender e aí vai depender de qual provider, qual solução você vai escolher ou a sua empresa vai escolher, dependendo do tipo de empresa que você vai trabalhar, porque às vezes o provider...

**[05:13]** vai depender do contrato que a sua empresa tem. Então, hoje em dia tem empresas que trabalham com AWS, com Azure, com GCP, e da mesma forma que todas as empresas têm um API Gateway, e que normalmente é utilizado nos serviços, essas empresas, de forma geral, agora a gente tem AI Gateways. E é importante você entender que esse componente agora existe. Beleza? Então é isso aí.

---

← [Fallback técnico](../m03-ai-gateways/fc11-m03-a17-fallback-tecnico.md) · [O problema de execução em aplicações com IA](../m04-fluxos-de-chamada/fc11-m04-a01-o-problema-de-execucao-em-aplicacoes-com-ia.md) →
