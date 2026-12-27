---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 5
titulo: "Analisador sem cache"
duracao: "07:11"
status: transcrita
conteudo_id: 18339
video_id: "ebe36114-1374-489a-b4bd-1b0ce7250938"
temas: []
---

# Analisador sem cache

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [TTL, resposta stale e invalidação](../m05-cache/fc11-m05-a04-ttl-resposta-stale-e-invalidacao.md) · [Cache de resposta em chamadas de IA](../m05-cache/fc11-m05-a06-cache-de-resposta-em-chamadas-de-ia.md) →

## Transcrição

**[00:00]** Bom, pessoal, vamos começar a colocar essas coisas aqui na prática, tá? E para não ficar muito complexo tudo que a gente vai desenvolver aqui, eu vou fazer da forma mais simples possível e eu vou utilizar aqui o Langchain para fazer isso, para facilitar a nossa vida, para fazer chamadas de modelo de IA e coisas desse tipo, tá? Então, somente para a gente entender o nosso problema central, vamos dizer, né? Nós temos o seguinte, a gente quer fazer análise de ticket de suporte. Ou seja, quando cai um novo ticket, a gente tem que, por exemplo, categorizar esse ticket, a gente tem que colocar o nível de confiança, o nível de confiança que a gente tem que aquela categoria é a correta e também o motivo pelo qual a gente acha isso. Então, somente para você entender aqui nesse caso, o que eu tenho aqui? Eu tenho...

**[00:53]** uma análise de ticket, que é um modelo base aqui do Pai Dente, que isso aqui é detalhe, mas basicamente eu tenho as minhas categorias, o meu nível de confiança e a minha razão. Aqui eu tenho o request, ou seja, a gente tem uma API, ou seja, eu tenho o request onde eu recebo uma mensagem e eu tenho o response, que eu vou retornar o quê? O source, ou seja, de onde que veio essa resposta, a quantidade de chamadas para IA que foram feitas, o tempo que demorou e... o resultado da análise, né? Que é essa nossa análise de ticket que vai trazer a categoria, a confiança, a confiança e a razão aqui pra gente, tá? Aqui também nós temos o nosso prompt, tá? Ou seja... o nosso prompt principal que vai ser colocado para que essa categorização aconteça. Então, aqui eu tenho um system prompt que fala, você é um classificador de tickets de suporte, classifique a mensagem em uma das categorias: Billing, Technical Support, Account Cancellation e Other.

**[01:51]** Retorne uma confiança entre 0 e 1 e um motivo curto. Não invente categorias fora da lista. E aqui eu tenho a mensagem que estou passando pela minha request. E agora... Aqui, trabalhando com o Langchain, as coisas ficam bem simples. Eu estou inicializando aqui um chat com um modelo, então eu estou passando o nome do modelo, que nesse caso está o GPT-4.1, poderia ser o GPT-5.4, etc. Não interessa, eu coloquei um que é bem rápido aqui. O provedor eu falo que é o OpenAI, a temperatura zero para ele ser realmente bem exato. Lembrando, se eu estou usando o Langchain aqui, eu poderia mudar o provedor que eu quisesse e colocar a chave daquele provedor que iria funcionar. E agora, aqui eu tenho o meu chain, ou seja, o meu encadeamento de chamadas.

**[02:37]** Então, eu tenho o chain, que é o meu prompt que vai entrar, o meu prompt vai jogar como input a chamada para esse LLM, que vai trazer para a gente como output o resultado. Preenchendo essa análise de ticket, ou seja, preenchendo o resultado dessa nossa classe, ou seja, esse modelo vai ser preenchido. Então, eu pego o meu prompt, Injeto o meu prompt na chamada do LLM e Falo para o meu LLM fazer essa saída estruturada aqui. Aqui eu tenho uma variável global que é AI count, que vai mostrar para mim quantas chamadas eu fiz para a IA. E aqui eu estou chamando o FastAPI, que é para a gente poder trabalhar com o servidor web aqui no Python.

**[03:28]** Então, eu tenho aqui no final das contas um endpoint que é /tickets /analyze, onde no final das contas o response dele vai ser o nosso ticket response que nós já temos aqui, que é o source, AI call number, o tempo e etc. Então, o que acontece? Ele recebe uma request. E vai retornar a response. Então ele vai ter aqui a nossa contagem global. Da nossa quantidade de chamadas para a IA. E aqui tudo que eu estou fazendo. Eu estou colocando bastante log. Então, às vezes a gente vai ver mais log do que código. Aqui de forma geral. Então aqui eu inicio a contagem de tempo. E aqui eu faço o invoke. Toda vez que você vê o invoke aqui em relação ao LangChain. Significa que aqui eu estou fazendo uma chamada para o modelo.

**[04:13]** E ele vai fazer o invoke no que? Nessa mensagem. A mensagem que ele recebeu, que é no meu request. Então, esse message aqui é o message que está substituindo aqui o prompt. Então, é esse prompt que vai ser a chamada aqui para o nosso modelo. Feita essa chamada, ele vê quanto tempo ele demorou. A gente soma que houve uma chamada para a IA e a gente coloca aqui no log. IA, o call number, o tempo que demorou e a categoria que ele conseguiu categorizar. E retorna para a gente, então, a nossa response com AI model, falando que a gente chamou o modelo de A, AI call count, o tempo e o resultado que a gente queria. Embaixo aqui, como é um arquivo main.py, eu estou simplesmente subindo o servidor web na porta 8000 e com hot reload aqui nesse caso. Então, vamos botar esse cara aqui para rodar somente para a gente ter uma ideia, porque tudo vai variar agora a partir desse programa. Então, eu vou dar um.

**[05:15]** um python main.py, então aqui o servidor web subiu, para evitar eu ficar dando um curl, trabalhando com código manual de forma geral, eu tenho aqui o meu client.http com uma extensão, então aqui eu já tenho os meus posts prontos, então o primeiro aqui, ele vai aparecer com a mensagem, tenho dúvida sobre cobrança, pode me ajudar? Então, eu vou dar um send request, pum. E agora ele está chamando a IA aqui para mim. Então, teve AI model, uma chamada, o tempo que ele demorou. O resultado é billing, o número de confiança 0.95. E a mensagem menciona dúvidas sobre cobrança que se enquadram na categoria billing. E aqui aparecem os logs que a gente acabou colocando aqui.

**[06:02]** Beleza? Então, esse vídeo eu só queria mostrar de forma geral. O setup básico para a gente fazer uma chamada para uma IA e perceba que aqui a gente não fez nada de cache. Chamadas totalmente normais. Tanto que se eu rodar de novo a minha segunda chamada exatamente igual, O que vai acontecer? A gente vai, de forma geral, ter uma nova chamada, vai ser exatamente a mesma coisa. Ou seja, não tem nada de cache, nada que vai nos ajudar aqui para a gente. Se eu colocar outra pergunta também... ele vai também processar sem nenhum problema, mas ele muda a categoria agora aqui para cancellation, por exemplo. Então, tem mensagem para o suporte técnico. A gente vai pegar aqui, technical support, então consigo mostrar que ele está conseguindo realmente fazer a categorização. Mensagem de conta, não consigo acessar a minha conta. Então, aqui ele está trazendo que a categoria é account, usuário relata problema para acessar a conta relacionada.

**[07:02]** Beleza? Então, aqui começa a nossa história para a gente começar a navegar nesse mundo do cache com o IA. Vamos nessa.

---

← [TTL, resposta stale e invalidação](../m05-cache/fc11-m05-a04-ttl-resposta-stale-e-invalidacao.md) · [Cache de resposta em chamadas de IA](../m05-cache/fc11-m05-a06-cache-de-resposta-em-chamadas-de-ia.md) →
