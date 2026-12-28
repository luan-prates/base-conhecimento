---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Sistemas Agenticos com Langchain"
modulo: "Módulo 1"
aula: 8
titulo: "Custo dos modelos"
duracao: "06:42"
status: transcrita
conteudo_id: 81617
video_id: "72920816-5218-400e-a12d-3f0a8450dc4f"
temas: []
---

# Custo dos modelos

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Sistemas Agenticos com Langchain](../as16-criando-sistemas-agenticos-com-langchain.md) › [Módulo 1](as16-m01-modulo-1.md)

← [Usar ou não frameworks de AI? Porque Langchain?](../m01-modulo-1/as16-m01-a07-usar-ou-nao-frameworks-de-ai-porque-langchain.md) · [Trabalhando com Modelos](../m02-modulo-2/as16-m02-a01-trabalhando-com-modelos.md) →

## Transcrição

**[00:00]** E, pessoal, para fechar esse primeiro módulo, eu decidi colocar uma aula bem rápida que me foi muito pedida sobre custos dos modelos. Porque, como vocês sabem, a gente está utilizando eles através da API e a API tem uma precificação diferente do que vocês estão acostumados. Porque, provavelmente, vocês estão acostumados a abrir o cloud, abrir o GPT, sair falando e pagar R$100 por mês e acessar quando quiser. Vocês estão utilizando o Cloud Code, ele vai permitir que vocês codem o quanto quiserem até baterem no limite de três horas. Vocês não pagam mais do que um certo valor. E aqui, no modelo de API, desenvolvendo apps como esse, a gente precisa cuidar, a gente precisa ter um tratamento diferente, porque nos é cobrado por token gasto. Como é que a gente sabe esse custo? Bom, um simples Google já ajuda. Então, cada modelo de EA que vocês estão utilizando vai ter um custo diferente.

**[00:46]** Dependendo do provedor que vocês estão usando, vai ter um custo diferente. Mas existe uma forma meio padronizada do mercado, que 90% dos provedores costumam seguir, que é cobrar por tokens e separar custo de tokens de entrada e custo de tokens de saída. Existem outros termos, como custo de tokens cacheado, custos por batches. Não vamos entrar nisso por hora, vamos focar nesses dois, input e output. Vindo aqui no site da OpenAI, a gente pode acessar isso vindo no Google, digitando OpenAI Models Pricing. Sempre vai ser assim, OpenAI Pricing, coisas do tipo. A gente caiu aqui num site, onde ele me mostra essa tabelinha que eu falei para vocês. Tem muita coisa aqui, só que é uma lógica, inclusive, da OpenAI. Ele tem uma diferenciação também, se o nosso contexto está cheio ou não. Ele tem uma lógica de cobrança diferente.

**[01:33]** Mas em resumo, isso aqui que vai importar mais, que é o input e o output. O que é o input? Toda vez que eu mando um texto, esse nosso app aqui, vou fechar esse do Cloud, a gente vai crescendo esse message e ele vai crescendo, ganhando de tamanho. Quem assistiu o curso de por dentro das LLMs já sabe a lógica dos tokens, entender o que é um token, como que mais ou menos a gente faz o cálculo de palavras para token. Mas isso aqui é convertido em tokens e a contagem é feita com tokens. E se eu mando uma mensagem, ele põe esse message aqui. Se o agente responde algo, eu ponho no message. Se eu mando mais uma, ele põe no message. O message vai crescendo. Toda vez que eu mando esse caminhão de mensagens para lá, ele conta para mim quantos tokens tem e me cobra por isso em tokens de entrada. E ele também me cobra por tokens de saída, que é quanto ele teve que processar para me dar uma resposta.

**[02:22]** Se ele gerou mil tokens de saída, vai ter um custinho. Na imensa maioria das vezes, nos é cobrado um valor, aqui no caso, 5 dólares, por milhão de tokens. Ou seja, eu vou pagar, se eu utilizar o modelo mais poderoso da OpenAI de hoje, que é o GPT 5.6 Sol, ele vai me cobrar por volta de 30 dólares para cada um milhão de tokens, que é bastante coisa, daria mais ou menos 600 mil palavras, porque um token, na média, costuma ser quatro letras. Então, umas 600 mil palavras é bastante coisa, mas é esse custo aqui, 30 dólares. De entrada, ele vai me cobrar um sexto disso, 5 dólares, que é o que ele cobra para um milhão de tokens de entrada. E aqui os diferentes custos. Então, o melhor modelo deles é o mais caro e a gente pode ir adaptando aqui, escolhendo modelos mais baratos até chegar ali em 75 centavos para um milhão de tokens ou 4 dólares para um milhão de tokens.

**[03:13]** Se eu digitar aqui, Cloud API Pricing, eu vou chegar no site da Antropic e tem uma tabelinha parecida com essa. Ah, esse é um ponto importante, reparem que eu caí no site padrão, que é para assinatura da Antropic. Não é isso que eu estou falando, eu estou falando da API, o custo por API, que em geral é em outro lugar, é aquela nossa tabelinha padrão. Reparem que a gente tem a mesma coisa, based on tokens, 10 dólares por milhão de tokens, 50 dólares por milhão de tokens. Então, é um modelo bem mais caro. E todos os outros provedores que vocês forem ver, vamos aqui no Open Router, a gente vai ter a mesma lógica. Cara, esse modelo aqui, o Gemini 3.7 Flash, do Google, custa 37 centavos por milhão de tokens de entrada, um dólar por milhão de tokens de saída. Esse é o nosso custo, é assim que a gente mede. Então, é entendendo essa metrificação que vocês conseguem estimar o custo de rodar algum agente ou algo do tipo.

**[04:01]** E um segundo ponto, que eu demorei um pouco para entender até agora, que vocês devem estar pensando assim, cara, se o custo de saída é muito maior que o custo de entrada, reparem que ele é sempre maior em qualquer modelo. Gerar é muito maior do que ler, 12 para 2, 1,20 para 20. Pô, eu deveria me preocupar mais com a saída então, porque ela é muito mais cara. Ela é seis vezes mais caro gerar o token do que entrar. E aí que a gente costuma se enganar, porque normalmente as saídas dos modelos são curtas, são poucos tokens. Ele vai dar a resposta dele, se ele mandar uma caminhão de texto, ainda assim é pouca coisa. Ele gerar um código inteiro, sei lá, 20 mil tokens, se gerar um código de uma vez. Agora a gente tem que cuidar muito com o de entrada, porque olha o potencial que esse negócio tem para crescer. Toda mensagem que eu mando para ele, eu preciso mandar todo o histórico junto.

**[04:48]** Eu mando o histórico para obter o final, ele me devolve. Eu mando mais uma, mando novamente todo o histórico. Se meu histórico aqui tiver 10 mil tokens e eu falar 10 vezes com ele, a gente já gastou 100 mil. 10 mil, volta mais um pouco, cresce. Daqui a pouco eu mando de novo, 10 mil de novo, volta, 10 mil de novo, volta. E a prova disso, eu vou mostrar para vocês aqui no meu Open Router, e não se assustem com os custos, quando eu estava utilizando o Open Router com OpenCLO, nos primeiros meses que a gente rodou. Então, esses aqui foram os custos quando eu estava com o OpenCLO ativo. Gastei aqui em três meses quase R$700, gastei bastante testando até, muito com o OpenCLO. Aqui os diferentes modelos que eu usei até para testar ele. Caso vocês me perguntem e queiram saber, hoje eu não uso mais o OpenCLO, estou usando o Hermes, eu também não uso com o Open Router, eu uso com uma conexão direta com o GPT, que traga esse custo, gasta muito menos do que isso.

**[05:41]** Mas olha que legal, se eu voltar nesse tempo aqui, eu vou abrir esses R$700 para entender mais ou menos onde a gente estava gastando. E olhem só esse gráfico aqui em específico. Ao longo dos meses, quantos tokens eu gastei e quanto eu fui cobrado. Esse aqui, no mês de abril, que foi o mês onde eu gastei R$116, R$600, R$210 milhões de tokens enviados na parte do prompt, que é o prompt que eu mando para o modelo, e o completion, que é ele me completando, um milhão de tokens de resposta. Ou seja, por mais que normalmente a gente tenha uma relação dos tokens de saída custarem seis vezes mais que os tokens de entrada, aqui eu estou com 200 vezes mais tokens de entrada enviado.

**[06:27]** Ou seja, é natural que isso aqui tenha um custo muito, muito, muito maior. Então, a lição final aqui que eu queria deixar é é assim que se normalmente se cobra entrada e saída e cuidem dos tokens de entrada. Aí que vai pesar o custo nos agentes de vocês.

---

← [Usar ou não frameworks de AI? Porque Langchain?](../m01-modulo-1/as16-m01-a07-usar-ou-nao-frameworks-de-ai-porque-langchain.md) · [Trabalhando com Modelos](../m02-modulo-2/as16-m02-a01-trabalhando-com-modelos.md) →
