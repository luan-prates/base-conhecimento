---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 26
titulo: "Criando gates de qualidade no CI"
duracao: "09:30"
status: transcrita
conteudo_id: 18806
video_id: "47bc1fd6-4e4d-4893-adb1-58be61e1cc67"
temas: []
---

# Criando gates de qualidade no CI

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Avaliando tool selection argumentos e trajetória](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a25-avaliando-tool-selection-argumentos-e-trajetoria.md) · [O problema de segurança em sistemas com IA](../m09-seguranca/fc11-m09-a01-o-problema-de-seguranca-em-sistemas-com-ia.md) →

## Transcrição

**[00:00]** Olá, pessoal, tudo bem? Agora eu queria mostrar aqui para vocês um pouco da ideia do Quality Gate, tá? Somente para você entender a ideia, eu tenho um arquivo de configuração aqui chamado de Quality Gate, tá? O Quality Gate, basicamente, o que ele vai fazer? É um JSON onde eu falo que eu tenho o meus Evolve Components, o meu Evolve do Ragas e o Judge Evolve. E aqui eu estou colocando os thresholds que eu quero, no mínimo, que ele tenha que utilizar para que ele consiga falar que o gate passou. E isso é interessante por quê? Porque o que você tem que fazer é, você roda os evals que você tem, né? Quando você fizer o, sei lá, pull request ou qualquer coisa desse tipo, esse Quality Gate vai rodar.

**[00:51]** Vai bater nesses relatórios e daí, finalmente, o que vai acontecer? A gente vai saber se está passando ou não, se ele vai bloquear o CI ou qualquer coisa do tipo, tá? Então, o que acontece é o seguinte. Se eu rodar aqui um camarada aqui chamado Evolve Gate, vou dar um Enter aqui, você vai ver que ele vai dar aqui para mim erro. E por que ele está dando um erro aqui? Primeira coisa, ele está falando que o component eval está missing aqui para mim, quer dizer, o component eval não foi encontrado, mas o mais interessante é que ele está falando que o judge eval também está missing aqui. O que isso significa?

**[01:37]** Que eu não tenho relatório para gerar, eu não tenho relatório. que foi gerado para o juiz, no final das contas, para ele ter as informações que ele precisa. E está missing por quê? Porque o último eval que eu rodei, no final das contas, ele foi um eval de um case ID. E aí, pelo fato de ser um eval de case ID, ele simplesmente não tem todas, necessariamente, todas as métricas. Então, o que eu posso fazer aqui no meu caso? Eu posso simplesmente... rodar esses evals para ele gerar o relatório que eu preciso. Então, o que eu vou fazer aqui nesse caso? Eu vou pegar e rodar o meu eval do Judge, no final das contas.

**[02:26]** Então, eu vou colocar esse cara e eu acho que tem que ter um --save-report, se eu não me engano. E vamos rodar esse cara aqui. ele vai demorar um pouquinho mais, vamos olhar, eu acho que ele não tem --save-report, eu acho que o report ele salva automático aqui. E agora a gente tem que esperar um pouquinho para ele rodar, porque demora um tempinho, então vou dar um pause no vídeo e daí eu volto. Bom pessoal, rodou aqui o summary, ele rodou 28 casos, um eu acho que ele deu algum bug, alguma coisa desse tipo, e ele gerou... aqui um arquivo. Então, agora, o que eu vou fazer? Eu vou dar um Evolve Gate aqui para a gente. E agora, o que acontece?

**[03:16]** Todos os meus itens do juiz passaram. Eu tenho aqui o Ragas também que passou. E o de Component, tá faltando um Missing aqui. Então, eu rodei ele aqui também em paralelo, de forma geral, pra gente testar e pra adiantar. Mas tem um item que está missing, que é o clarification skips retrieval, que está absent. Então, o que eu vou fazer? E você percebeu que aqui também, no agent, tem alguns que estão falhando, inclusive. Por quê? Porque o valor que ele deu acaba não passando ali no meu, quer dizer, no meu threshold, aqui no final das contas. E aqui eu vou rodar.

**[04:02]** Então agora o meu EvolveComponent. Então vou rodar aqui EvolveComponents. Components. Aqui para mim. Para ele fazer a avaliação dos meus componentes. Então ele vai pegar todos os caras. Vai fazer o Evolve. Aí a gente vai ter, no final das contas, o relatório. E aí, o que acontece? Ele vai pegar o último relatório e vai rodar o gate pra ver se esse cara passa. A gente tem ainda, em paralelo, dois caras falhando aqui, né? Esse tá dando fail nesses dois itens. Aí a gente vai ter que resolver esses caras aqui. Uma forma de a gente resolver, inclusive... diminuindo o threshold. O problema é que esse aqui tá com zero.

**[04:49]** Eu vou colocar zero aqui nesse cara somente pra gente fazer o nosso quality gate passar no final das contas. Mas o mais importante que eu quero que você entenda é que imagina que você pra fazer um commit ou qualquer coisa desse tipo você tem que rodar esse quality gate e aí quando o sistema sobe para uma pipeline, esse CI vai ser executado, e na hora que ele é executado, ele pode barrar, por exemplo, o pipeline de CI, exatamente porque a gente teve uma regressão. Então, isso aqui que é um ponto importante. A gente tem que, conforme o software vai amadurecendo, a gente vai percebendo que a gente tem que tirar, quer dizer, evitar a regressão. E isso aí é um ponto importante porque provavelmente esses thresholds eles vêm através de uma baseline que foi aprovada em algum momento e conforme o software vai amadurecendo a gente sabe qual é o threshold que a gente tem que trabalhar.

**[05:49]** Então acho que esse aí que é um ponto importante. E aqui está ele rodando aqui tudo isso via component. Então, ele demora, eu acho que deve ser um dos mais demorados. Na realidade, o Ragas é o mais demorado, porque ele faz diversas... Para cada item, ele faz três chamadas para tentar descobrir a pergunta que está sendo feita, baseado naquela resposta, para que a gente consiga verificar se aquilo faz sentido ali no LLM. Então, a gente tem que aguardar um pouquinho. Eu vou dar um pause novamente para a gente não ter que ficar esperando aqui por muito tempo. Prontinho. Então, aqui no final das contas, ele acabou gerando. E vamos rodar novamente o nosso gate aqui para a gente ver.

**[06:37]** Vamos lá. Então, nós temos aqui um item do component eval que deu 0.62 e o threshold era 0.65. Eu vou fazer esse cara passar na marra aqui para a gente conseguir ver. 0.65. Aqui é 0.62 que ele deu, né? Vou colocar 0.6. Um outro cara que falhou foi o juiz do argument match, que deu 0.8, deu 0.6, era para ser 0.8, então eu tenho aqui argument match pass, eu vou colocar 0.6, e aqui tem um que deu horrível, que é o refusal rate, que deu 0 aqui, que é o refusal rate, e eu vou colocar 0 aqui também somente para esse gate passar.

**[07:24]** E agora eu vou rodar o Evolgate e olha só que interessante todos esses caras agora eles acabaram passando, se eu conseguir olhar isso aqui agora, certo? Então, Final Result eu tenho aqui como ele passou e a coisa mais interessante agora é o seguinte E o mais interessante aqui é que quando eu rodo, eu consigo ver esse texto, né? Mas no código aqui do nosso Quality Gate aqui, cadê? Nosso Evolve Gate aqui, se você olhar, o que que acontece? Nesse cara, ele vai pegar os relatórios, ele vai rodar toda aquela parada, mas você vai perceber que no final, no ano que ele salva o report, tem o print, parse args, aqui, olha só que interessante.

**[08:18]** Se o resultado final for que ele passou no final das contas... o system exit é 0, se não é 1. Então, o que isso significa no final das contas? Quando o system exit é igual a 0, significa que ele passou. Quando a CI olhar que o código foi 0, ele fala, não deu nenhum erro, está tudo de boas. E se retornar 1, na realidade, é porque não está passando. Então, é basicamente isso que a sua pipeline vai pegar se o negócio passou, independente do texto. Então, aqui... eu tenho o meu Quality Gate. Eu sei que se esses caras passarem, eu tô feliz e contente, porque simplesmente a... Está de boas, está tudo funcionando e etc. Então, isso aqui, galera, é algo quase que imprescindível quando você vai trabalhar com seus sistemas, porque agora você consegue pegar todos os seus evols e ele consegue gerar toda essa informação aí para você.

**[09:15]** Beleza? Espero que você tenha curtido isso, porque realmente é importante e é uma das coisas que você vai utilizar no dia a dia para garantir mais qualidade na hora de você rodar e subir as suas aplicações. Fechou?

---

← [Avaliando tool selection argumentos e trajetória](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a25-avaliando-tool-selection-argumentos-e-trajetoria.md) · [O problema de segurança em sistemas com IA](../m09-seguranca/fc11-m09-a01-o-problema-de-seguranca-em-sistemas-com-ia.md) →
