---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Fluxos de Chamada"
aula: 5
titulo: "Trabalhando de forma síncrona na prática"
duracao: "04:51"
status: transcrita
conteudo_id: 18315
video_id: "e61bad7d-cd8f-4228-8057-8ab271975c03"
temas: []
---

# Trabalhando de forma síncrona na prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Fluxos de Chamada](fc11-m04-fluxos-de-chamada.md)

← [Quando transformar IA em processamento assíncrono](../m04-fluxos-de-chamada/fc11-m04-a04-quando-transformar-ia-em-processamento-assincrono.md) · [Exemplificando com streaming](../m04-fluxos-de-chamada/fc11-m04-a06-exemplificando-com-streaming.md) →

## Transcrição

**[00:00]** Bom pessoal, já que a gente falou dessas três categorizações no formato de a gente trabalhar, vou trazer um pouquinho aqui de código apenas para que você dê uma olhada nesses três aspectos que eu coloquei. Lembrando que eu usei aqui como Python, mas isso poderia ser utilizado com qualquer linguagem de programação. Então é o seguinte, esse primeiro exemplo, basicamente, o que eu tenho, só para você entender? Eu tenho como esquemas, ou seja, um model básico, que é o request que eu vou receber no endpoint HTTP, que vai ser a mensagem do cliente, e aqui eu vou ter o base model. Ali que vai trabalhar no final das contas com análise, ou seja, o response que vai trabalhar.

**[00:46]** Então, eu vou ter um endpoint onde eu faço um request e recebo um response no meio de toda essa história. Então, se você olhar o meu main aqui, basicamente é isso que você vai ver. Então, independente de linguagem de programação que você utiliza, dá para perceber que eu tenho aqui um POST mandando para /barra tickets, /barra analyze, onde eu passo o... aquele request, quer dizer, eu passo esse request e recebo o response aqui para mim. E aqui, lembrando que eu vou fazer a chamada para IA, ou seja, esse analyze ticket, no final das contas, é uma chamada que eu vou fazer para IA. Então, se você olhar aqui, eu tenho o meu AI client. O AI Client vai trabalhar aqui com o modelo padrão do GPT-4.1 Mini, poderia ser qualquer outro modelo, e tem a chave no arquivo .env aqui também.

**[01:39]** E aqui eu tenho um System Prompt muito parecido nos outros exemplos. Você é um assistente que analisa tickets de suporte, sempre retorna um JSON válido, e trouxe aqui as chaves, categoria, prioridade e resumo. E aqui eu tenho basicamente a função que vai fazer isso. Ou seja, eu estou fazendo a chamada para a API da OpenAI, passando o prompt e a mensagem do usuário que eu recebi aqui. E aí, no final das contas, eu tenho o resultado e se tiver algum problema, é tratado esse erro. Caso contrário, no final das contas, eu vou retornar isso no formato... do ticket analysis, né? Que, no final das contas, vai ser retornado um JSON, né? E lembrando que isso aqui é só um PyDent, que é um modelo pra gente trabalhar, pra ele formatar e deixar os dados dentro do formato que eu queria.

**[02:32]** Beleza? Então, basicamente, é isso. E quando eu vou rodar, somente pra que você saiba, né? Quando eu fizer a execução desse cara, eu tenho um main aqui fora, tá? Ou seja, eu tenho dentro da pasta app um main. Mas eu tenho um main.py aqui que vai executar o servidor web, que eu preciso agora de um servidor. Então, basicamente, esse main simplesmente vai rodar o meu servidor. Então, o que eu vou fazer agora? Eu vou rodar aqui um Python main.py e agora aqui ele está chamando o servidor. Para facilitar a nossa vida, o que eu fiz? Eu criei um requests.http. E se você tem esses plugins, que por exemplo, REST, HTTP Client, no seu próprio VS Code ou coisas desse tipo, Esse plugin fica mais fácil para a gente ver os resultados.

**[03:26]** Então, eu criei um exemplo de cada. Então, se eu clicar aqui, Send Request, ele vai mandar Analyze, e aqui tem a mensagem que vai entrar, que é Fui cobrado duas vezes. Então, deixa eu dar um System Request aqui, ele vai abrir aqui para mim uma janelinha do lado. Vamos lá, deixa eu... Ver, ele tem que abrir a janelinha. Será que foi? Foi, mas ele não abriu a minha janela do lado aqui. Pera aí. Bom, pessoal, depois eu ter apanhado um pouquinho aqui com VS Code e Cursor e etc. Era uma bobeira. Basicamente, quando eu dei um Send Request, aqui ele trouxe Billing High e etc. Se eu tenho um outro exemplo aqui, quando eu clico aqui, o tipo era Technical High e a app trava ou abriu o relatório. Se você olhar...

**[04:17]** Olha como é que aparece aqui a mensagem. Ou seja, ele está fazendo uma classificação normal, né? E aqui, quando eu não passo nada, ele tem o erro de validação normal do JSON que está sendo feito ali pelo Pydantic, tá? Basicamente, é isso que acontece. Então, isso aqui é uma chamada síncrona normal, que acontece rápido porque eu recebi uma mensagem e eu consigo categorizar. Então, parte síncrona, eu acho que é aqui, chover no molhado, então o próximo passo pra gente vai ser a parte de streaming que muda um pouquinho o comportamento, então vamos nessa

---

← [Quando transformar IA em processamento assíncrono](../m04-fluxos-de-chamada/fc11-m04-a04-quando-transformar-ia-em-processamento-assincrono.md) · [Exemplificando com streaming](../m04-fluxos-de-chamada/fc11-m04-a06-exemplificando-com-streaming.md) →
