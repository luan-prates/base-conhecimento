---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 2
titulo: "Chando OpenIA com SDK"
duracao: "04:20"
status: transcrita
conteudo_id: 18286
video_id: "9f6ce759-621f-4281-9ecf-f0e3342634a8"
temas: []
---

# Chando OpenIA com SDK

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Introdução - Integrações com IA](../m03-ai-gateways/fc11-m03-a01-introducao-integracoes-com-ia.md) · [Adicionando Anthropic como opção](../m03-ai-gateways/fc11-m03-a03-adicionando-anthropic-como-opcao.md) →

## Transcrição

**[00:00]** Bom pessoal, só para a gente ter algo um pouco mais prático aqui, então o que eu fiz é o seguinte, eu tenho um prompt que ele é bem simples, Criar um exemplo usando o SDK nativo em Python da OpenAI. É um projeto para a gente gerar na nossa aula, onde eu vou ter três arquivos, o main.py, o requirements.txt para instalar as dependências, e um .env.example, vale para não usar frameworks, dependência no requirements.txt, e trabalhar ali com a dependência da OpenAI e o Python.dev, simplesmente para ele carregar a variável de ambiente, tá? Então, o que eu estou fazendo aqui é, a ideia é ele fazer uma chamada diretamente para o modelo e falar, você é um arquiteto que vai responder perguntas sobre AI Gateway. Basicamente é isso, tá? Então, um programa bem simples.

**[00:45]** Estou pedindo aqui para o Raico executar aqui para a gente, porque ele é mais rápido, né? E é uma aplicação simples de forma geral. Então, eu vou dar um exemplo, esse cara aqui. e vamos ver ele desenvolvendo em tese, isso aqui tem que ser rápido aí pra gente, tá? Então vamos nessa. Ele falou que vai criar o exemplo em Python, de acordo com a especificação, criou o .env.example, e ponto, e fez ali, tá? Então ele falou, pra usar, faça essa instalação, então o que eu vou fazer é o seguinte, primeiro eu vou duplicar o .env.example aqui, vou deixar apenas ele no .env, para eu colocar a minha variável de ambiente.

**[01:41]** Colei a minha variável de ambiente aqui. Só para garantir que você não ia ver a minha variável de ambiente. E agora eu vou pedir para ele fazer aqui. Try it out. Botei aqui para ele rodar. Então ele está executando isso aqui para mim. E vamos ver se esse cara aqui funciona. Então ele está instalando as dependências. Lendo a minha .env. Ativando ali o meu virtualenv. E vai executar a aplicação. Vamos nessa. Eu acho que o ponto que mais demora, na realidade, é a latência da resposta, né? Porque eu acho que esse prompt, ele faz com que a resposta possa vir meio que grande no meio da história, né? Então vamos ver o que que rola.

**[02:36]** Vamos aguardar. Prontinho, funcionou. E aqui ele trouxe o resultado. Então ele trouxe que funcionou, né? E formatou e etc. Mas eu queria ver o resultado daqui. Então deixa eu. Colocar aqui, mas eu vou colocar para ele, aqui no prompt que ele usou aqui, produção. Responda com dois parágrafos, para não demorar muito a nossa resposta. Então, em tese, isso aqui vai ter que funcionar, né? Deixa eu dar um source, source .vnv Bin barra activate, né?

**[03:27]** Aqui para mim, e eu vou dar um Python, um main.py, e Vamos executar esse cara aqui e ver se ele funciona. Mas, assim, Vai funcionar e não tem muito segredo no meio aqui da história. Então, O modelo é esse, a pergunta e eu trouxe a resposta, E o resumo da história aqui é que, inclusive, tudo aqui é baseado no quê? Nesse trecho, onde eu escolho a quantidade de tokens, Eu coloco o chat completion.create, E eu estou chamando o meu modelo direto. Então, Eu acho que a maioria das pessoas que às vezes acabam trabalhando com IA, Acabam fazendo uma implementação parecida com essa. Mas, novamente, A gente começa a ter aqueles problemas de acoplamento e agora a gente vai Avançar um pouco no próximo vídeo como se eu quisesse mudar o meu provider.

**[04:15]** E aí as coisas começam a ficar um pouquinho diferentes. Então, vamos nessa no nosso próximo vídeo.

---

← [Introdução - Integrações com IA](../m03-ai-gateways/fc11-m03-a01-introducao-integracoes-com-ia.md) · [Adicionando Anthropic como opção](../m03-ai-gateways/fc11-m03-a03-adicionando-anthropic-como-opcao.md) →
