---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 1
titulo: "Entendendo de verdade o SRP"
duracao: "05:24"
status: transcrita
conteudo_id: 15412
video_id: "2be587d2-cfbb-403b-8dd8-abd6d3017f74"
temas: []
---

# Entendendo de verdade o SRP

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Acrônimo e o real criador](../m02-fundamentos/f413-m02-a06-acronimo-e-o-real-criador.md) · [Atores e razoes para mudança](../m03-srp/f413-m03-a02-atores-e-razoes-para-mudanca.md) →

## Transcrição

**[00:00]** e agora pessoal nós vamos aí pro nosso primeiro princípio e que eu vou dizer uma coisa pra vocês pessoal, esse foi um dos princípios que eu acho que mais demorou pra mim, né, pra cair a ficha né, porque todo mundo, o nome ele é muito óbvio e daí faz com que a gente tome decisões que a gente pensa que é óbvia, mas não é tão óbvia assim. E esse aí é o princípio da responsabilidade única. Eu tive a oportunidade de participar de uma mentoria do Uncle Bob, e o Uncle Bob também, ele deu aula pra gente num MBA aqui da Full Cycle, e uma coisa que ele sempre diz é que se ele pudesse renomear um dos princípios, seria o princípio da responsabilidade única, porque o nome desse princípio acabou não sendo um nome muito bom, e você vai entender o porquê.

**[00:57]** Vamos falar sobre esse cara. O primeiro ponto do Single Responsibility Principle é que uma classe deve ter apenas uma responsabilidade bem definida com um único motivo para mudança. E aqui que é o grande ponto. Se eu pudesse definir esse princípio com uma pequena sentença, eu diria que o princípio da responsabilidade única significa que ele é o princípio da única razão para a mudança. No final das contas, esse deveria ser o nome do princípio na realidade. Então, o que isso significa? Que cada classe deve se especializar em fazer uma tarefa específica com excelência, criando código modular e coeso.

**[01:50]** Ou seja, o código pode ser modularizado, coesão é que você consegue deixar as coisas que são próximas de forma conjunta, vamos dizer assim. Aquilo que faz algo ali tem que estar junto, então coesão é algo muito importante. E uma das coisas interessantes desse princípio é que a gente acaba sendo, como que a gente pode dizer, interpretando do tipo, ah, se uma classe, ela manda um e-mail e se essa classe, ela faz um cálculo matemático, ela tem muita responsabilidade. Então, ela está ferindo esse princípio. E sim, mas a questão é como que a gente consegue entender se algo tem muita responsabilidade, ou se ela tem uma única responsabilidade, tá?

**[02:42]** Então, o grande ponto aqui é, se ela tem múltiplas responsabilidades, essa classe vai aumentar diretamente a complexidade e vai ter risco de manutenção. Então, qual que é o principal problema para você entender o SRP? Interpretação literal. O erro comum é pensar que uma coisa significa uma única linha de código ou uma única função. Tem gente que acha que uma classe tem que ser tão pequena fazendo só um negocinho. Daqui a pouco a gente vai criar uma classe pra soma, uma classe pra subtração, uma classe pra divisão, porque as operações não podem estar conjuntas na mesma classe. A gente tem que conseguir entender que a coisa não é tão bem assim, tão ferro não podem estar conjuntas na mesma classe. A gente tem que conseguir entender que a coisa não é tão bem assim, tão ferro e fogo.

**[03:29]** Um outro ponto é o escopo restrito. Normalmente, a galera entende que o SRP significa limitar drasticamente a funcionalidade de uma classe. E a ideia é muito pelo contrário. A ideia é que o Single Responsibility responsibility principle consiga ampliar ao máximo a responsabilidade daquela classe, mas baseada no que ela veio para fazer. Ou seja, para quem ela veio servir. E a gente vai entender um pouco mais sobre para quem ela veio servir. Ok? E um outro ponto aqui é abstração inadequada. Então, qual que é o grande ponto e a maior dúvida das pessoas? Já que uma classe tem que ter uma única responsabilidade, como que eu consigo entender se ela está quebrando isso?

**[04:25]** Como que eu consigo entender se ela tem mais de uma responsabilidade? Porque saber que ela tem que fazer um cálculo e saber que ela tem que enviar um e-mail, talvez seja meio óbvio, mas existem situações que as coisas não são tão claras dessa forma. Existe uma zona cinzenta aí. Como que você vai tomar essa decisão? Então, o nível de abstração é a parte mais complexa para que você consiga entender o princípio da responsabilidade única. E, novamente, como eu falei para você, a grande sacada que está no Single Responsibility é aquela pequena sentença que eu falei pra você. Um único motivo pra mudança. Mas ainda assim, isso acaba gerando alguma dúvida.

**[05:14]** Porque, afinal de contas, o que é um motivo pra mudança? Da onde que isso vem? E no próximo vídeo, eu quero esclarecer isso de uma vez por todas aí pra você.

---

← [Acrônimo e o real criador](../m02-fundamentos/f413-m02-a06-acronimo-e-o-real-criador.md) · [Atores e razoes para mudança](../m03-srp/f413-m03-a02-atores-e-razoes-para-mudanca.md) →
