---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 3
titulo: "Proteger e ser protegido"
duracao: "08:49"
status: transcrita
conteudo_id: 9073
video_id: "e05a4ad3-858d-48fd-86dc-576d5a573d9a"
temas: []
---

# Proteger e ser protegido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [O que é resiliência?](../m04-resiliencia/f324-m04-a02-o-que-e-resiliencia.md) · [Health check](../m04-resiliencia/f324-m04-a04-health-check.md) →

## Transcrição

**[00:00]** Agora que a gente entendeu que resiliência é uma forma de você se adaptar intencionalmente para ponto de falha que você tem no seu sistema e ao mesmo tempo conseguir fazer com que você diminua os riscos quando alguma coisa acontecer, você vai perceber que você precisa ter uma série de estratégias para conseguir lidar com isso. Nesse vídeo aqui especificamente a gente vai começar a falar sobre quais são as principais estratégias para te ajudar nesse todo o processo. Então vamos entender aqui, primeira coisa que a gente sempre tem que pensar quando você está trabalhando com micro serviços é que você vai estar dentro de um ecossistema, você vai estar recebendo requisições, você vai estar enviando requisições.

**[00:57]** Então nesses momentos a primeira coisa que você tem que pensar é, você tem que proteger e ser protegido. O que significa isso? Vamos tentar entender. Um sistema em uma arquitetura distribuída ele precisa adotar mecanismos de autopreservação para garantir ao máximo a sua operação com qualidade. E vamos tentar entender então essa parada aqui. Primeira coisa, você tem que conseguir fazer com que o seu sistema se autopreserve, com que ele consiga manter um nível de qualidade. E nesse momento você deve estar pensando o que é qualidade? Qualidade é um sistema bom?

**[01:50]** Na realidade existem diversas definições aí que você pode entender por qualidade. A nossa definição aqui é o seguinte, vamos imaginar que você tem uma cerveja de altíssima qualidade, você toma e ela é muito boa, muito gostosa, mas cada vez que você toma você percebe que o gosto está um pouco diferente, que cada vez ela está um pouco diferente. E eventualmente você toma uma cerveja ruim. A cerveja ela é ruim mesmo por si só, mas todas as vezes que você vai tomar a bendita da cerveja, o que vai acontecer? Ela é ruim exatamente do mesmo jeito, ela é idêntica por todas as vezes. Então se você perceber nesse momento eu tenho duas formas, duas perspectivas para falar sobre qualidade.

**[02:59]** A primeira é falar que qualidade é algo muito bem feito e a segunda forma de você pensar em qualidade é garantir que você sempre vai ter o mesmo comportamento de algo independente do que está acontecendo. Então no nosso primeiro ponto a primeira cerveja ela tem mais qualidade de gosto, mas ela não mantém uma uniformização, isso não é uniforme porque cada vez tem um gosto diferente. Então o controle de qualidade da cerveja é ruim, apesar de ela ser boa, o controle de qualidade é ruim, porque cada vez ela varia. No outro lado você tem uma cerveja ruim, mas o controle de qualidade é bom. A gente vai estar falando, quando a gente fala aqui manter a sua operação com qualidade, significa o nosso segundo exemplo da cerveja, o seu sistema ele sempre tem que se comportar da mesma forma. Então se você tem um sistema que tem que responder todas as vezes em 500 milissegundos, não importa quantas requisições você receba, você pode ter uma requisição, você vai ter que responder até 500 milissegundos e se você tiver um milhão de requisições, você vai ter que responder em até 500 milissegundos. Isso é você conseguir garantir qualidade.

**[04:29]** Então quando a gente fala aqui em proteger, e ser protegido, o primeiro ponto aqui é você ter um mecanismo no sistema de autopreservação, para você garantir que todas as requisições que chegam, você vai conseguir responder exatamente com aquele mesmo response time, que o sistema vai funcionar. Mas para isso você vai ter que se autopreservar. Se você sabe que com um milhão de requisições, você não vai conseguir responder em até 500 milissegundos, você vai barrar um monte de requisição para garantir que todas que vão chegar, você vai entregar no mesmo tempo, porque daí você consegue manter qualidade. Mas para isso você tem que se proteger, ok?

**[05:28]** Então o que acontece? A gente tem outro ponto também, que é o seguinte, um sistema ele não pode ser egoísta ao ponto de realizar mais requisições em um sistema que está falhando. Eu não sei se você já se ligou, mas muitas vezes o que acontece? Você manda uma requisição e você vê que aquele sistema está lento pra caramba, o outro sistema está lento pra caramba, e daí de repente o que vai acontecer? Simplesmente você vai ter um time out. Aí ao invés de você esperar um tempo pra ver se esse sistema volta no ar, em seguida você manda um retry. Tá lento, você manda outro retry. É que nem chutar cachorro morto galera. Então o seu sistema ele não pode ser egoísta ao ponto de ver que um sistema está falhando e você continuar mandando requisição pra ele. Por isso que eu digo que você tem que proteger outros sistemas e também você tem que se proteger pra você conseguir garantir o seu nível de qualidade. Então quando a gente está falando sobre isso, a gente está falando sobre resiliência, porque a gente vai, como que eu consigo mitigar os riscos para eu não ficar fazendo um retry que nem um maluco no sistema que está caindo? Como que eu consigo mitigar os riscos para garantir que eu sempre vou conseguir retornar requisições em 500 milissegundos?

**[07:02]** São nesses pontos aqui que a gente tem que começar a pensar, legal? Então o que acontece? A gente sempre tem que pensar, principalmente quando a gente está falando em micro serviços. Às vezes um sistema lento no ar, muitas vezes é pior do que um sistema fora do ar. Por quê? Porque um sistema lento ele pode causar um efeito dominó muito grande, porque todo mundo fica lento, todo mundo que está chamando ele acaba ficando lento por tabela. E quem está chamando o sistema lento por tabela vai ficar lento e isso aí vai gerar um problema. Muitas vezes retornar um erro 500 de cara, falar que aquele serviço está fora do ar porque ele não está aguentando requisições, é melhor do que você ter um sistema lento. Não estou falando que são todos os casos, mas muitas vezes isso é melhor. Então o grande ponto que você sempre tem que se ligar é como que eu consigo proteger e ser protegido? São pensar nesses pontos para eu garantir qualidade, para eu conseguir me tocar e ter mecanismos para eu verificar se um sistema está lento, minhas políticas de retry, como que eu espero, como que eu consigo realmente criar regras de eventualmente barrar as minhas requisições para não ficar mais lento do que eu estava esperando.

**[08:32]** Então é isso aí galera, esse é o nosso primeiro ponto que é proteger e ser protegido. Show de bola? Então vamos lá para o nosso próximo ponto, próximas estratégias para garantir que você vai ter micro serviços com qualidade.

---

← [O que é resiliência?](../m04-resiliencia/f324-m04-a02-o-que-e-resiliencia.md) · [Health check](../m04-resiliencia/f324-m04-a04-health-check.md) →
