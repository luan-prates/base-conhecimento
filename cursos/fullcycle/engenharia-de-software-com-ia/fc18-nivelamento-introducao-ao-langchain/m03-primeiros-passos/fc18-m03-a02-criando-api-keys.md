---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Primeiros passos"
aula: 2
titulo: "Criando API Keys"
duracao: "06:18"
status: transcrita
conteudo_id: 16525
video_id: "54bdf23f-09c4-41cb-8418-d2658ba949cd"
temas: []
---

# Criando API Keys

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Primeiros passos](fc18-m03-primeiros-passos.md)

← [Configurando ambiente de desenvolvimento](../m03-primeiros-passos/fc18-m03-a01-configurando-ambiente-de-desenvolvimento.md) · [Chamando LLM pela primeira vez](../m03-primeiros-passos/fc18-m03-a03-chamando-llm-pela-primeira-vez.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente instalou o nosso ambiente de desenvolvimento, a gente vai precisar de duas coisas, tá? Se você quiser realmente executar na sua máquina esses exemplos, tá? E o que são essas duas coisas? A gente vai precisar das API Keys, tanto da OpenAI, quanto da Google, do Gemini. Por quê? Porque a gente vai utilizar esses modelos como exemplo do que a gente está trabalhando aqui, tá? Então, somente para deixar bem claro isso aqui para vocês, essas keys, no final das contas, é a nossa identificação da nossa conta lá na OpenAI, e é a partir dela que ela vai utilizar para cobrar a gente se a gente usar muito e coisas desse tipo, tá? Então, eu vou mostrar rapidamente pra vocês aonde você consegue gerar essa aqui, mas, novamente, talvez no momento que eu esteja gravando isso aqui, eles estejam nesses endereços, nessas URLs, mas pode ser que eles tenham mudado, tá?

**[00:59]** Mas o importante é você entender o conceito, que você precisa da API Key. Isso aí, você dá uma busca no Google, você vai pegar essa URL e vai conseguir seguir a partir daí. Mas, de qualquer forma, eu vou mostrar aqui. Pelo menos, nesse momento, a interface vai ser essa e etc. Mas o conceito é o mesmo. Beleza? Então, o que acontece? a API Key do Google AI Studio. Então, o contexto é o seguinte, pessoal. O Google tem algo chamado Google AI Studio. O Google AI Studio é um local onde você consegue fazer testes, é um playground onde você consegue fazer chamadas na sua IA, você consegue medir temperatura, escolher qual modelo que você quer rodar, fazer um monte dessas coisas aqui.

**[01:48]** O grande ponto é que no Google AI Studio, você vai perceber que você tem aqui um Get API Key. Então, se eu clico em Get API Key, ele vai me trazer aqui para essa interface e você vai dar um Criar chave de API. Legal? Na hora que você dá um criar chave de API, o que ele vai fazer é ele vai trazer projetos que você tem, por exemplo, linkado do Google Cloud na sua conta, tá? Então, o que isso significa, pessoal? Que vocês vão criar uma conta na Google Cloud Platform, tá? É gratuito para você criar essa conta. Então, você vai lá no Google Cloud Platform, você pode logar com a sua conta do Gmail, tá? E a primeira das coisas que você faz quando você cria uma conta no Google Cloud Platform, deixa aqui, ó, Google Cloud Platform, tá? Toda vez que você entra no Google Cloud Platform, no console deles aqui, ó, Obrigatoriamente, deixa eu colocar aqui uma das minhas contas. Obrigatoriamente, deixa eu entrar a minha credencial.

**[03:03]** obrigatoriamente, você vai ter que criar um novo projeto, tá vendo? Aqui ó, Open Project Picker, tá vendo? E aqui eu posso criar diversos projetos no meu Google Cloud Platform. Então, pode ser, aí vai depender do comportamento, que na hora que você for criar a sua API Key, ele vai pedir pra você qual que é o seu projeto do seu Google Cloud. Então, você vai lá no Google Cloud Platform e você cria esse projeto, e na hora que você criar esse projeto, ele vai aparecer aqui na hora que você vai trabalhar com o Google API Key aí pra você, tá? Então, de forma geral, o objetivo aqui é que você entenda que você precisa pegar uma API Key, tá? O Google pode mudar esse processo a qualquer momento, tá?

**[03:52]** Mas, de forma geral, entre aqui direto, tenta criar a API Key. Eventualmente, ele vai falar. Se você não tem um projeto, eventualmente dá para você criar o projeto diretamente do AI Studio. Se não der, você tem que realmente entrar no Google Cloud Platform, fazer o login, entrar no dashboard e criar um novo projeto por lá. Fechou? O importante é que, no momento que você criar essa chave de API, Ele vai gerar ali pra você um texto, e você vai copiar esse texto e vai ser a sua API key. Maravilha? Então, esse aí é o nosso primeiro ponto com o Google. OpenAI, muito parecido também. Você vai ter uma conta da OpenAI, então você vai ter que criar uma conta na OpenAI, E na conta da OpenAI, quando você entrar, você vai ter partes específicas de API Keys aqui, tá? E você pode criar as suas API Keys. Então, você vai dar um Create New Secret Key, você coloca o nome da sua API Key, você coloca o projeto, normalmente ele trabalha com um projeto padrão, tá? Caso você não tenha criado. E você também pode criar uma conta de serviço que, basicamente, você consegue dá acesso a outros serviços que vão precisar do seu API Key. Nesse caso, você coloca aí o mesmo e tá de boas, tá? Então, você criando essas API Keys, a gente vai precisar guardá-las em um arquivo .env, tá? Então, eu vou colar aqui pra vocês...

**[05:27]** um arquivo chamado .env.example. O que isso significa? Aqui vão estar as variáveis que você vai substituir pela sua API key. Mas o que você vai fazer antes? Você vai duplicar esse .env.example, chamando ele apenas de .env, e aí você vai colar as suas API Keys aqui. Então, eu estou dando um colar aqui para a gente, ou seja, eu tenho já as minhas API Keys aqui para mim configuradas. Maravilha? Agora que eu tenho essa minha API key configurada aqui, eu já estou pronto para começar a desenvolver e conseguir fazer interação aqui com tanto o OpenAI quanto o Google Gemini aqui para a gente. Então vamos começar a fazer isso no nosso próximo vídeo.

---

← [Configurando ambiente de desenvolvimento](../m03-primeiros-passos/fc18-m03-a01-configurando-ambiente-de-desenvolvimento.md) · [Chamando LLM pela primeira vez](../m03-primeiros-passos/fc18-m03-a03-chamando-llm-pela-primeira-vez.md) →
