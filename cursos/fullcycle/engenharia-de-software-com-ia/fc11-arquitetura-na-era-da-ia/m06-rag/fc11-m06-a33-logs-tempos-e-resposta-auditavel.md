---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 33
titulo: "Logs, tempos e resposta auditável"
duracao: "07:53"
status: transcrita
conteudo_id: 18453
video_id: "7ae17519-c929-4ff2-9a07-61f014c3d457"
temas: []
---

# Logs, tempos e resposta auditável

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Expondo o Knowledge Chat como API](../m06-rag/fc11-m06-a32-expondo-o-knowledge-chat-como-api.md) · [Soluções prontas de providers e decisão build vs buy](../m06-rag/fc11-m06-a34-solucoes-prontas-de-providers-e-decisao-build-vs.md) →

## Transcrição

**[00:01]** Bom, pessoal, e agora a gente vem aqui e fala um pouco sobre observabilidade. Mas o que eu estou querendo trazer aqui em relação à observabilidade é em relação ao conceito. E o que isso significa? Significa que eu quero mostrar para vocês que você precisa, de uma forma ou de outra, ter uma forma de conseguir entender como cada etapa do seu pipeline está agindo. Quanto tempo ela demora? Eventualmente, quanto ela custa? Então, esses tipos de coisa ajudam demais, inclusive, para você entender onde está o problema, onde estão os gargalos e etc. Existem muitas ferramentas de mercado que podem te ajudar, inclusive, com chamadas de modelo, fazer essas integrações como um Langsmith da vida e etc.

**[00:47]** Da forma como a gente está fazendo aqui, a gente está, na realidade, pegando os dados que eu considero importantes, específicos nesse pipeline de uma forma simples, mas eu acho que você vai conseguir entender bem a ideia, tá? Porque eu estou juntando dados da aplicação, como tempo de resposta e etc, mas ao mesmo tempo dados que a gente recebe via a chamada do modelo, porque o Langchain ele traz também algumas informações quando a chamada é realizada, quando o modelo é chamado. Então eu consegui juntar aqui essas informações. Então eu vou executar aqui para o nosso chat aqui. E eu vou colocar uma pergunta assim, por exemplo, qual o preço do plano Pro? E o que que acontece agora aqui? Você vai perceber o seguinte, tá?

**[01:41]** Vamos voltar lá em cima porque ele tá em meio ao debug e vem coisa pra caramba, né? Então vamos lá. Qual o preço do plano Pro? Se você olhar aqui, ó, eu tenho um JSON, tá? E esse JSON aqui, ele vai ter um request ID. Primeira coisa, para observabilidade, você tem que ter um ID daquela request para você conseguir recuperar depois. Tem resposta? Sim. Precisa de clarificação? Não. Está usando o re-rank? Está. Retrieve counts. O quanto que ele trouxe de documentos? Oito. Quantos chunks foram selecionados? Quais foram os arquivos? Quanto foram os tempos? Tipo, o query planning foi 121,2 segundos. O retrieval demorou esse tempo. O re-rank demorou esse tempo. A geração da resposta em milissegundos, quanto que ele demorou aqui, qual foi o modelo que foi utilizado, quanto que foi de input token, quanto que veio de output token, quanto que foi o total gasto de token aqui nessa resposta.

**[02:40]** Com output token, input token, e se eu tiver uma tabela de preços atualizada, eu consigo saber, inclusive, estimar o custo que essa requisição e esse processo gastou ali no total. Então, se você perceber aqui, eu tenho esse request ID, que normalmente é o que acontece quando a gente tem qualquer coisa em relação à parte de observabilidade. Então, se eu olhar aqui, o debug do meu pipeline é request ID, os tempos para fazer o planejamento, para a gente fazer o retrieval, para pegar a informação no banco de dados, para a gente fazer o re-rank, que é o cara que também demora, Porque a gente chamou o banco de dados, o tempo de geração da resposta e o total. Que a gente demorou para fazer tudo aqui, que é um tempo alto, 4 segundos. Então, A gente tem que sempre trabalhar e entender onde está um grande gargalo, Como que eu consigo melhorar, Ajustar prompt e tudo mais. Então, Isso aqui são coisas extremamente importantes que a gente precisa ter Em qualquer tipo de aplicação que você vai trabalhar com a IA.

**[03:42]** Independente se você vai usar uma plataforma... De algum outro provedor ou coisa desse tipo, Ou se você vai estar desenvolvendo o seu, Tá? Hoje em dia, Grandes ferramentas e plataformas de observabilidade ajudam muito Com integrações em relação à IA. Você pode trabalhar com OpenTelemetry, tem muita coisa interessante, tá? Nosso ponto aqui não é a fundo em... observabilidade especificamente, Mas é importante eu falar sobre observabilidade dentro desse Pipeline para você entender que, como o pipeline tem etapas, É importante você saber quanto tempo você gastou em cada etapa, Quanto que você gastou em relação a tokens em tudo, Aonde está o meu gargalo. Então, a gente fez de uma forma simples, Mas pelo menos você consegue entender a ideia.

**[04:28]** De como que tudo isso acaba funcionando. Então, isso aí ajuda bastante. Eu também coloquei esse cara no servidor web para que a gente consiga trabalhar. Então, você pode ver depois o JSON nele aqui. Deixa eu ver se eu consigo subir esse cara aqui. Cadê esse cara aqui? Eu vou aqui no meu teste .http. Nesse cara, e aqui provavelmente se eu chamar esse cara, Fazer uma chamada HTTP do chat que tem um debug, debug igual a true, Provavelmente eu vou ter uma resposta aqui mais completa em relação A essa parte dos tracings aqui que a gente vai ter.

**[05:15]** Aqui, tem resposta, precisa de clarificação, O sources ele trouxe aqui para a gente, o debug, request ID. O plano normalizado, os documentos, os termos exatos, precisa de clarificação, Os filtros, o plano, os chunks recebidos, Que ele trouxe ali no meio de toda essa história aqui para a gente, Que é bastante chunk que ele recebeu, Os chunks que foram selecionados e os tempos, que é para planejar, O retrieval, o re-ranking, A resposta de geração e o tempo que ele demorou com tudo. Qual o modelo, input tokens, Output tokens e total de tokens que a gente acabou utilizando. Então, Aqui a gente tem uma informação bem completa que A gente consegue debugar e coisas desse tipo. Então, é importante que você consiga se ligar disso.

**[06:02]** Por exemplo, se você vê quanto tempo eu demorei, Eu demorei, sei lá, quase 5 segundos para resolver esse problema. Se eu chegar agora aqui e pegar, Deixa eu ver se eu tenho uma opção onde eu estou com o re-ranking. Sem re-ranking, aqui use re-ranking, false aqui pra mim. E eu vou ver se eu consigo aqui colocar Debug true, deixa eu dar um send request, ó. A primeira demorou cinco e poucos segundos, olha quanto que demorou a segunda, dois Ou seja, caiu quase pela metade. Por quê? Porque eu pulei a etapa do re-ranking, por exemplo. Então, Olha só como que a gente já começa a ver gargalos Dentro da nossa aplicação e como que a gente pode Começar a trazer esses tipos de coisa no dia a dia Para a gente conseguir tomar o melhor tipo de decisão.

**[06:53]** Eu não estou aqui para falar em ferramentas, A gente está aqui para falar de arquitetura. Então, nesse ponto, Eu quero que você entenda o nível de importância que você tem que dar. Na hora que você vai criar qualquer tipo de aplicação. Observabilidade, em forma geral, já é algo muito discutido e maduro nos momentos, Nos pontos em relação à arquitetura. O que entra agora aqui em relação à IA normalmente é, em relação à observabilidade, Quais são etapas que eu preciso realmente observar. E quando a gente está falando em tokens, etc., Os modelos, os frameworks, Eles já trazem os tokens e essas informações ali para você. E você pode também ter integrações com plataformas Externas para trazer essas outras informações. Então, era essa que a ideia que eu queria trazer para vocês, Pelo menos mostrar e comentar em relação a essa parte de observabilidade, Porque muda muito a forma de como que você vai conseguir Depurar e entender os grandes gargalos dentro da sua aplicação. É isso aí.

---

← [Expondo o Knowledge Chat como API](../m06-rag/fc11-m06-a32-expondo-o-knowledge-chat-como-api.md) · [Soluções prontas de providers e decisão build vs buy](../m06-rag/fc11-m06-a34-solucoes-prontas-de-providers-e-decisao-build-vs.md) →
