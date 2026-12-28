---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Sistemas Agenticos com Langchain"
modulo: "Módulo 1"
aula: 6
titulo: "O System Prompt"
duracao: "04:02"
status: transcrita
conteudo_id: 81615
video_id: "1df24f68-e614-4530-b6f9-6a439554652d"
temas: []
---

# O System Prompt

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Sistemas Agenticos com Langchain](../as16-criando-sistemas-agenticos-com-langchain.md) › [Módulo 1](as16-m01-modulo-1.md)

← [Como fazer a LLM usar ferramentas](../m01-modulo-1/as16-m01-a05-como-fazer-a-llm-usar-ferramentas.md) · [Usar ou não frameworks de AI? Porque Langchain?](../m01-modulo-1/as16-m01-a07-usar-ou-nao-frameworks-de-ai-porque-langchain.md) →

## Transcrição

**[00:00]** Então, pessoal, aqui do nosso harness a gente já compreendeu ali a lógica da memória, de ferramentas e tem um terceiro grande componente que vocês precisam entender antes da gente avançar para construir coisas mais complexas, que é aqui o nosso system prompt. Eu já expliquei ele de maneira intuitiva lá no curso de fundamentos da AI generativa, comentei muitas vezes, talvez vocês saibam, até já tenha ouvido falar bastante sobre isso, que o system prompt nada mais é do que uma instrução que vai em todas as mensagens que a gente manda para o modelo. Isso aqui é super importante, porque a gente consegue setar a personalidade desse cara, escrever para ele qual é o objetivo dele dentro do aplicativo que a gente está construindo, regras de trabalho, além das ferramentas, as ferramentas vão no system prompt, só que de uma forma que a gente não está vendo aqui. Então é bem simples, é um conceito bem mais fácil de compreender, porque é esse trechinho que a gente manda que presseta, que coloca um caminho direto no nosso agente.

**[00:52]** Como é que a gente faz isso aqui? Então, o nosso agente aqui já tem, por enquanto, desde a última implementação, uma função, ele sabe chamar funções, aqui a função daquele jeito sujo que eu comentei com vocês, com um monte de texto, um monte de coisas, é o jeito que a OpenAI pede esse dado, como eu comentei, graças a Deus a gente não precisa mais implementar isso aqui na mão, a IA faz para a gente, e fiquem tranquilos se vocês estão até um pouco assustados com esse código aqui, porque, cara, entendendo a intuição da coisa, vocês vão conseguir se guiar aqui na inteligência artificial, na IA, para que ela amplie e vá construindo o código cada vez maior com vocês. E qual que é a ideia do system prompt? Bom, a gente tem aqui uma função de temperatura e a gente tem aqui um ciclo de conversa. Será que a gente poderia, de repente, transformar esse nosso aplicativo aqui em um agente que faz recomendações de roupas para a gente, baseado na temperatura do dia?

**[01:41]** Se o dia está frio, ele sugere que eu vestisse, se o dia está quente, ele sugere outra coisa? E é isso que eu vou montar, a partir do que nós já temos, simplesmente adicionando um system prompt, tá? Como que eu faço isso? A gente abre aqui a IA, vamos colocar um prompt mais ou menos como esse, adicione um system prompt ao nosso agente para que ele se comporte como um aconselhador de roupas baseados na temperatura do dia, e a gente vai executar. E vocês vão ver que isso aqui é muito simples, porque o system prompt nada mais é do que um conjunto de texto, é só isso. É um texto que vai em todas as mensagens. Como vocês sabem, a gente sempre vai crescendo essa lista de mensagens aqui, e o system prompt é um começo, ele é a primeira mensagem que vai lá em cima para o agente, que a OpenAI aqui pede, que vá desta forma, com um dicionário contendo o role system e o conteúdo dessa mensagem aqui embaixo.

**[02:29]** Mas nesse caso do nosso, ele diz aqui, system, você é um aconselhador de roupas, use a ferramenta verificar temperatura para descobrir a temperatura da cidade, sugiro que a pessoa deve vestir com base nisso. Simples assim, isso aqui já pré-setou o nosso agente para ele ter outro comportamento. Eu vou rodar o nosso app, dessa vez eu vou rodar aqui embaixo para vocês verem de uma outra perspectiva, e aqui ele tem você, vamos dar um olá para ele, e ele me diz, olá, me diga qual cidade para eu verificar a temperatura e te sugerir uma roupa ideal. Então, repara que ele não saiu aqui chamando a função ainda, ele simplesmente me deu ali a ideia baseado no system prompt. Se eu perguntar outra coisa para ele aleatória, 2 mais 2, por exemplo, ele também não vai usar a função, ele vai usar a função quando ele perceber que foi solicitado para atingir o objetivo dele de nos ajudar a aconselhar roupa.

**[03:16]** E aí eu posso dizer para ele assim, cara, estou em Porto Alegre, o que devo vestir? E aí, lá vem ele, ele vai chamar a função, pegar a temperatura e me devolver aqui a resposta. Em Porto Alegre está fazendo 28 graus, o ideal é usar roupas leves e frescas, sugestão camisa, regata, shorts e assim por diante. Se quiser, posso sugerir um look para trabalho ou passeio. Então é isso, o system prompt guia o nosso agente atrás do objetivo dele, com algum comportamento, poderei modificar a personalidade, fale inglês, seja mais sério, fale menos, fale mais, e posso passar algumas regras de trabalho para ele seguir, algumas guidelines. É isso, a gente tem agora os três principais blocos, pelo menos compreendidos de um nível maior, para poder começar a construir coisa mais complexa.

---

← [Como fazer a LLM usar ferramentas](../m01-modulo-1/as16-m01-a05-como-fazer-a-llm-usar-ferramentas.md) · [Usar ou não frameworks de AI? Porque Langchain?](../m01-modulo-1/as16-m01-a07-usar-ou-nao-frameworks-de-ai-porque-langchain.md) →
