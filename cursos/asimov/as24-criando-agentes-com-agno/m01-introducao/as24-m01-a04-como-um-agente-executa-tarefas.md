---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Introdução"
aula: 4
titulo: "Como um agente executa tarefas?"
duracao: "03:40"
status: transcrita
conteudo_id: 65691
video_id: "08eda075-d973-4725-8974-c899776b5b80"
temas: []
---

# Como um agente executa tarefas?

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Introdução](as24-m01-introducao.md)

← [O que são agentes de IA?](../m01-introducao/as24-m01-a03-o-que-sao-agentes-de-ia.md) · [Agno ou Langchain?](../m01-introducao/as24-m01-a05-agno-ou-langchain.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Transcrição

**[00:00]** E agora eu espero que tenha vindo uma segunda dúvida na cabeça de vocês, que é como que o agente executou isso? Porque, cara, se vocês lembrarem da aula teórica que a gente teve, o modelo de linguagem só gera texto. Eu tenho aqui na minha tela rodando, por exemplo, uma LLM local, que é o Llama da meta. Está rodando na minha máquina, no terminal, sem interface nenhuma. E qualquer coisa que eu escrever para ele aqui, a única capacidade que ele tem é de me devolver texto. Ele não faz nada além disso. Ele não clica na minha tela, ele não executa coisas, ele não roda comandos, ele não tem nada. Ele é um modelo, uma rede neural gigantesca, que gera texto. Então, como que ela executa? Como é que ela faz para executar coisas? E a verdade é, o modelo de linguagem não executa nada.

**[00:45]** O máximo que ela pode fazer é pedir para alguém executar por ela. E como que isso foi possível? Uma das primeiras novidades lançadas em relação a isso foi lá em junho de 2023, quando a OpenAI publicou esse artigo chamado Function Calling and Other API Updates. Nesse artigo aqui, ela descrevia um modelo novo que eles estavam lançando, que tinha uma espécie de fine tuning que permitia que, no prompt, a gente passasse para o modelo. Modelo, você tem acesso a essas funções aqui. Para executar essas funções, você deve enviar texto desta forma aqui. E o modelo de linguagem conseguia entender aquilo e devolver mensagens padronizadas para que nós entendêssemos que ele quer chamar algumas dessas funções aqui de alguma forma. Então, na prática, aqui no Agno, e vocês vão entender tudo isso aqui ao longo do curso também, se eu voltar no exemplo que eu acabei de executar do modelo executando essa chamada de funções aqui, deixa eu mostrar para vocês como que isso aconteceu na prática, o texto puro, a conversa pura de verdade que aconteceu.

**[01:45]** Então, eu entraria aqui em Show Details, e aqui eu tenho todo o system prompt desse meu agente, tudo o que eu já programei a priori sobre como ele deveria se comportar, é um grande texto aqui, que foi antes da pergunta que eu mandei. E aqui, e aqui embaixo, eu tenho essa pergunta que eu passei. Olá, você poderia listar para mim todos os criadores de conteúdos que temos no banco de dados? Esse modelo aqui, se eu não me engano, é o modelo da OpenAI, o GPT 4.1. Todo esse bloco de texto, tanto essa pergunta quanto o system prompt, foram enviados para a OpenAI, e a OpenAI devolveu esta mensagem aqui. Isso aqui, na verdade, seria um JSON com um padrãozinho que a OpenAI usa, dizendo um ID, a função que ela quer chamar e os argumentos. Essa mensagem voltou para mim, no caso, para o Agno.

**[02:32]** O Agno entendeu que ela quer fazer uma chamada de List Creators. O Agno, no meu computador, executou essa função, e ela é uma função que não tem nenhum parâmetro adicional, ela simplesmente quer chamar isso. O Agno foi lá, executou aqui, pegou o resultado, devolveu para ela, e aqui está o resultado, esses são os conteúdos que ele tinha aqui. E ao receber isso aqui, ela processou essa informação, ela viu a pergunta do usuário, a chamada de função que ela fez, a resposta da função, e agora, tudo isso na janela de contexto dela, ela foi capaz de nos dar essa resposta final. Então, é assim que um modelo de linguagem executa coisas. Ele tem que pedir para alguém executar, e no caso, vai ser ou o framework ou a aplicação que ela está rodando que vai executar isso por ela.

**[03:20]** No nosso caso, isso aqui está rodando na minha máquina, por conta do Agno estar sendo rodado aqui, mas, de repente, quando vocês estão utilizando o chat GPT e pedem para ele, poderia me dar 10 recomendações de restaurante em Porto Alegre e devolver isso aqui, é esta aplicação do chat GPT aqui que executou isso para ele e devolveu para o modelo de linguagem formatar esse texto.

---

← [O que são agentes de IA?](../m01-introducao/as24-m01-a03-o-que-sao-agentes-de-ia.md) · [Agno ou Langchain?](../m01-introducao/as24-m01-a05-agno-ou-langchain.md) →
