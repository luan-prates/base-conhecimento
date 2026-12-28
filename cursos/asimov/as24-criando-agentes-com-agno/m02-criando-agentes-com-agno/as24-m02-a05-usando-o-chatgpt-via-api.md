---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Criando Agentes com Agno"
aula: 5
titulo: "Usando o ChatGPT via API"
duracao: "06:21"
status: transcrita
conteudo_id: 65696
video_id: "b9c3d3df-00d1-48b4-90f9-0229c508d334"
temas: []
---

# Usando o ChatGPT via API

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Criando Agentes com Agno](as24-m02-criando-agentes-com-agno.md)

← [Criando nossas proprias Tools](../m02-criando-agentes-com-agno/as24-m02-a04-criando-nossas-proprias-tools.md) · [AgentOS e AgentUI: instalação e integração](../m02-criando-agentes-com-agno/as24-m02-a06-agentos-e-agentui-instalacao-e-integracao.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Transcrição

**[00:00]** Nessa aula eu vou ensinar a vocês duas coisas. Como é que a gente faz para trocar esse modelo para um da OpenAI? Usar um GPT aqui da vida. E vou apresentar também o Playground do Agno. Porque executar os nossos modelos dessa forma aqui é legal, só que terminal, cara, é um pouco difícil a gente conseguir entender. Não tem como clicar aqui e ver a sequência das coisas. É tudo bonitinho, tudo organizadinho, mas tem uma forma muito melhor no navegador. Vamos começar com o modelo da OpenAI. Gente, o procedimento para vocês se conectarem com qualquer provedor é sempre o mesmo. Vocês vão digitar ali tipo GPT, ou Gemini, ou OpenAI, ou API. Pode ser API. A gente vai começar aqui com StartBuilding. Porém, os principais provedores do mundo são pagos, que é o caso também da OpenAI.

**[00:48]** Vamos entender um pouquinho melhor essa parte de pricing aqui, como é que isso funciona. Em geral, os modelos vão cobrar por vocês de duas formas principais. Duas que são bem padrões, que é a que eu vou me atentar aqui. Que é o custo de input e o custo de output. O que é o custo de input? O modelo cobra diferente quantas informações a gente está enviando em termos de tokens, quantos tokens a gente está enviando. E para o modelo gerar esses tokens, ele tem um custo normalmente muito maior. Porque é mais caro para o modelo processar, é mais caro para o modelo gerar prompts do que processar prompts de entrada. E o que significa isso? Por exemplo, aqui na OpenAI, a gente tem uma tabela que indica que o custo do GPT 4.1 Mini, que é um modelo bem acessível deles e com uma performance bem boa. Vocês vão ver que ele já resolve a grande maioria dos problemas.

**[01:41]** Ele nos custa 40 centavos de dólar para cada um milhão de tokens. E um milhão de tokens, mais ou menos, dão 600 mil palavras. É difícil quantificar isso, porque eu quando faço alguns vídeos na internet, eu costumo fazer a relação de 200 palavras por minuto. Se eu começar a falar com vocês aqui, mais ou menos eu vou gerar isso, pelo menos pela minha velocidade. Então façam as contas aí, 600 mil dividido por 200 dá 3 mil minutos, eu acho, 30 horas, não sei. É muita coisa, é muita coisa. E de output a gente tem um pouco mais caro, mas também a gente está falando de um milhão de tokens. 1 dólar e 60 ou 40 centavos, então mais ou menos aqui, 2 dólares é o modelo que a gente mais vai utilizar. O que eu quero dizer com isso, galera? Não sei se ficou claro o suficiente aqui, mas o ponto é, usar modelos de linguagem via API é muito, muito, muito barato hoje em dia.

**[02:32]** Está muito barato. Na época que a gente tinha o chat GPT-4, que ele recentemente tinha sido lançado, o custo era infinitamente maior do que a gente tem aqui. Existem alguns modelos que são bem caros. A gente tem, por exemplo, aqui uns modelos de pensamento, de reasoning, como o GPT-4O mini, O3, custam 8 dólares. Esse aqui, cara, 4 mil dólares, o cara está louco da cabeça. Muito caro. Mas vocês vão perceber que este modelo aqui, eu uso na grande maioria dos meus projetos. Ou esse. Ou quando esse aqui não dá certo, eu pulo para esse. E mesmo assim, com o cara. Se vocês querem a conta de vocês aqui, eu recomendo colocar o mínimo, que é 5 dólares. Hoje dá em torno de 25, 30 reais. E com 30 reais de investimento, vocês vão conseguir desenvolver por muito tempo. Muito, muito, muito, muito tempo mesmo.

**[03:18]** E vão ter acesso a um modelo excelente. É a minha recomendação. Se não quiserem, podem ficar na Grok. Testar outros modelos que a Grok oferece aqui. Modelos um pouco maiores. De repente, testar esses modelos de baixo aqui. Os do DeepSeek. Porém, os da OpenAI, ou os do Cloud, ou os do Gemini são os melhores. Eu acho que agora a gente tem o Gemini 2.5 Pro. Que é um modelo barato também. Deixa eu ver quanto é que está o pricing dele. Olha, ele custa 1.25 por milhão de tokens de entrada. E 10 dólares por milhão de tokens de saída. Ele é um pouco mais caro que o GPT 4.1 Mini. Mas ele é um modelo um pouco melhor também. Então, fiquem à vontade para trocar. Entre o Cloud Gemini e o OpenAI, vocês vão estar super bem servidos.

**[04:04]** O passo a passo é o mesmo de sempre. A gente vai criar uma conta aqui. Façam o login de vocês. E no caso da OpenAI, aqui nesse cantinho em Settings. A gente vai ter a parte de Billing. Deixa eu ver se eu acho o Billing. Billing. Eu, no caso, coloquei 9 dólares aqui. Reparem aqui. Os meus projetos, eu usando bastante. Usei nos últimos 30 dias, eu acho. Nos últimos 30 dias, fazendo vários projetos. Não cheguei nem a meio milhão de tokens usados. E usei bastante. Gerei bastante coisas. E aqui, cara, 10 centavos de dólar. O dia que eu mais gastei aqui, eu usei muito, muito, muito.

**[04:49]** 37 centavos de dólar, que dá 1 real e pouco, quase 2 reais. Então, é bem barato. Recomendo que vocês façam um depósito inicial aqui de 25 reais. E gerem uma API Key da mesma forma. Gerado a API Key, vocês vão entrar aqui no .env, de sempre. Vamos colocar OpenAI underline API underline Key. E agora a gente pode trocar os nossos modelos. Comentar aqui o da Grok. Não precisamos mais utilizar ele por hora. E a gente pode vir aqui e colocar agno.models.openai openai-chat E aqui embaixo, eu vou instanciar um outro modelo agora. Que vai ser o GPT 4.1-mini Vamos ver como é que se comporta no projeto anterior que a gente fez.

**[05:37]** Esse novo modelo, se ele acerta em relação ao Grok. O mesmo erro de sempre, faltou instalar a biblioteca. Nesse caso, a biblioteca da OpenAI. Então, uv-add-openai. Ele vai instalar rapidinho. Vou executar o projeto. E agora ele começou a executar a função. O Tev vai passar para ele a resposta da pesquisa, que vai ser bem longa. Hoje a temperatura de Porto Alegre máxima é de 18 graus. Temperatura máxima de 18. Blá, blá, blá, blá, blá. E agora reparem, ele fez uma chamada de função mais correta. Ele colocou ali 18. Porque ele entendeu esse texto aqui e não alucinou. Que nem o da Grok alucinou. Então, minha recomendação é essa. Fiquem em modelos melhores.

---

← [Criando nossas proprias Tools](../m02-criando-agentes-com-agno/as24-m02-a04-criando-nossas-proprias-tools.md) · [AgentOS e AgentUI: instalação e integração](../m02-criando-agentes-com-agno/as24-m02-a06-agentos-e-agentui-instalacao-e-integracao.md) →
