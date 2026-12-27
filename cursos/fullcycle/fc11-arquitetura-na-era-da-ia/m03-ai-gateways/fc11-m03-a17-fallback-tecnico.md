---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 17
titulo: "Fallback técnico"
duracao: "06:32"
status: transcrita
conteudo_id: 18328
video_id: "53a95a41-6a51-402d-856b-31b3fd563889"
temas: []
---

# Fallback técnico

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Adicionando e alternando modelos no Proxy](../m03-ai-gateways/fc11-m03-a16-adicionando-e-alternando-modelos-no-proxy.md) · [Fallback com modelo fraco](../m03-ai-gateways/fc11-m03-a18-fallback-com-modelo-fraco.md) →

## Transcrição

**[00:00]** Bom, pessoal, e agora a gente vai começando a entrar num ponto onde a gente acaba falando um pouco mais sobre resiliência, vamos dizer assim, ou vamos dizer assim, fallbacks. Então, o que acontece muitas vezes? E é comum, e eu acredito que se você for desenvolvedor já deve ter acontecido com você, que é o seguinte, quando nós, às vezes, chamamos uma API, pode ser que essa API esteja fora do ar. O sistema esteja fora do ar e você vai receber um erro no meio dessa história. E o mesmo pode acontecer com um modelo. Às vezes eu posso, sei lá, chamar o GPT modelo tal naquele momento e aquilo está fora do ar. Mas o meu cliente não está nem aí se o modelo que eu estou utilizando está fora do ar. Então, o que eu posso ter? Eu posso ter algo que a gente chama de fallback técnico.

**[00:49]** O que isso significa? Significa que quando eu chamar um modelo e esse modelo, por algumas tentativas, eu não conseguir fazer a chamada dele, Ele vai fazer o fallback, ou seja, ele vai chamar um outro modelo reserva. É como se fosse um modelo de backup. Ou seja, não deu certo essa chamada desse cara, eu vou chamar um outro modelo de backup para substituir esse que eu estou trabalhando. Então, nesse caso aqui, o que acontece? Eu tenho o meu config do meu LightLLM, mas agora as coisas mudaram um pouco. O que acontece? Eu tenho aqui o meu modelo normal, que a gente tinha desde o início, o Developer Assistant, com GPT-4.1 Mini, e que é a minha chave da OpenAI.

**[01:35]** Agora, eu tenho um outro modelo, que eu chamei de Developer Assistant Backup, e esse cara aqui está utilizando o Cloud SoneT 4.6 aqui nesse caso. Já é um modelo antigo, mas beleza. Usando a chave da Anthropic. Até aqui, não mudou nada. Do que a gente fez no vídeo anterior, a não ser que antes era Architecture Assistant, alguma coisa desse tipo, e agora os nomes estão meio parecidos, mas eles fazem sentido, porque esse é o principal, e esse aqui é o backup, ou seja, quando der algum problema com esse cara aqui, o que vai acontecer, a gente vai chamar esse cara aqui como fallback. E daí como que isso funciona? Eu tenho as minhas configurações, então significa assim, eu vou... chamar o LLMSettings aqui, estou falando de fallbacks, e eu estou falando que o Developer Assistant, ele vai ter aqui o Developer Assistant Backup, no meio dessa história. E aí, quando isso acontecer, ao invés de chamar um modelo, ele vai... tá, chamando o outro, mas eu como desenvolvedor aqui no meu main.py, eu não tenho a menor ideia do que tá acontecendo por trás de toda aquela história, tá? Como que eu consigo saber disso aqui?

**[02:52]** Deixa eu rodar de novo o Docker Compose Down, poderia dar um restart, mas deixa eu reconstruir esse cara aqui, vai, não custa nada, tô gravando, então vamos lá, app -d, eu podia dar um restart também, mas beleza. Então, o que acontece? Como que eu consigo testar isso em primeira mão? Então, a primeira coisa que eu vou fazer é eu vou dar um Python main.py e vou chamar, e ele vai chamar o modelo principal. E está dando problema porque ele ainda, provavelmente, na minha variável de ambiente, está aquele modelo antigo. Então, eu preciso do meu Developer Assistant, que é o modelo que eu criei aqui. Então, vou colocar meu Developer Assistant como estava antes, porque senão não vai funcionar.

**[03:41]** Ele não achou o modelo, ele estava com aquele modelo, não existe mais o Architecture Advisor. Então, vamos lá, agora vai. Vou rodar. E agora, o que vai acontecer é que, em primeira mão, provavelmente, nesse momento, ele está chamando o meu GPT 4.1 Win. Agora, o que acontece? Como que eu consigo saber que tem um fallback aí no meio dessa história? Eu posso fazer o seguinte. Perceba que o modelo é Developer Assistant. O que eu vou fazer agora aqui é, eu vou mudar a variável de ambiente do OpenAI Key, ou seja, colocando um A aqui no meio, ou seja, essa aqui é inválida. Ou seja, se eu tentar nesse momento chamar a OpenAI diretamente, o que vai acontecer no meio dessa história? A gente vai ter um erro, óbvio. A minha API Key está errada. Mas, em tese, a minha aplicação deveria falhar, porque eu estou com uma key errada, mas eu tenho um fallback. Então, o que vai acontecer nesse momento?

**[04:40]** Eu vou chamar o meu proxy e o meu proxy vai ver que a minha OpenAI Key está inválida ou que eu não estou conseguindo me comunicar com a OpenAI. E nesse caso, o que ele fez por padrão? Chamou por baixo dos panos o Cloud Sonnet, que é o que a gente tinha configurado. Por que aqui está aparecendo Developer Assistant ainda e não Developer Assistant Backup? Porque a minha aplicação não sabe que eu tenho um backup e ela nem precisa saber. Quem sabe e quem configura o backup é o meu próprio proxy aqui no meio dessa história. Então, por isso que aqui eu começo a ter um pouco mais de redundância. As coisas começam a ficar um pouco melhor aqui para mim porque eu tenho mais segurança de dar...

**[05:30]** essas informações. E aí a gente começa a entrar em um aspecto que é um pouco complexo, tá, galera? Por quê? Porque na prática, isso aqui, do jeito que a gente colocou aqui, funciona uma maravilha. Mas nós temos um problema e é isso que eu quero que você coloque em mente, tá? Não é porque eu tenho um fallback, é que esse fallback, ele é aceitável. Como assim? Uma vez que agora ele não chamou a OpenAI e ele chamou, por exemplo, a Anthropic, pode ser que a resposta ou a qualidade da resposta ou o comportamento desses caras não sejam iguais. Então não adianta ter um fallback apenas e fazer com que esse fallback chame um modelo que não vai resolver o problema que está acontecendo.

**[06:22]** E aí a coisa começa a ficar um pouco... pior aqui no meio dessa história. Mas vamos avançar com isso, Eu acredito que você entendeu a ideia até aqui. Vamos nessa.

---

← [Adicionando e alternando modelos no Proxy](../m03-ai-gateways/fc11-m03-a16-adicionando-e-alternando-modelos-no-proxy.md) · [Fallback com modelo fraco](../m03-ai-gateways/fc11-m03-a18-fallback-com-modelo-fraco.md) →
