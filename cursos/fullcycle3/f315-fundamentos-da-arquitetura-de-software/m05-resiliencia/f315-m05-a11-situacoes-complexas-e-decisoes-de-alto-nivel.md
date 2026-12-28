---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Fundamentos da arquitetura de software"
modulo: "Resiliência"
aula: 11
titulo: "Situações complexas e decisões de alto nível"
duracao: "07:29"
status: transcrita
conteudo_id: 7497
video_id: "87039e9e-c6f7-409b-85aa-27dafa3b583f"
temas: []
---

# Situações complexas e decisões de alto nível

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Fundamentos da arquitetura de software](../f315-fundamentos-da-arquitetura-de-software.md) › [Resiliência](f315-m05-resiliencia.md)

← [Garantias de entrega com Kafka](../m05-resiliencia/f315-m05-a10-garantias-de-entrega-com-kafka.md)

## Transcrição revisada pela plataforma

E para encerrarmos, somente para falar sobre resiliência, eu queria fazer algumas provocações aqui para você. Hoje em dia resiliência é algo extremamente importante, ela tem que ser sempre pensada no dia zero, de forma intencional, como eu falei logo no começo para vocês. Por outro lado, existem situações complexas que fazem com que os nossos planos, para tentar deixar o nosso sistema mais resiliente, falhem. Como eu tenho a resiliência da resiliência? É isso que eu estou querendo trazer aqui como provocação para você. 

 

Vou citar alguns exemplos e quero mais que você pense, do que necessariamente espere uma solução minha, por isso, eu gostaria muito que você pensasse em alguns aspectos. Vamos lá! O que acontece se o seu message broker cair? E se o seu Kafka cair? O que acontece se o SQS cair? Ou se o Rabbitmq cair? Você vai perder mensagem? Como o seu sistema vai se comportar? O seu sistema vai dar um crash? Tem sistema que nem sobe se ele não estiver conseguindo falar com Rabbitmq, por exemplo. Então, como você trataria esse tipo de informação? Você perderia mensagem? O seu sistema ficaria fora do ar? Como garantir resiliência em situações inusitadas? Então, se você perceber, a gente sempre vai ter algo que chamamos de single point of failure, por exemplo, se estou querendo dizer que toda a resiliência que eu vou me apoiar está no Apache Kafka, significa que o meu Apache Kafka é meu single point of failure, porque se ele cair, cai tudo. Como eu consigo evitar isso? Como conseguir preparar, por exemplo, o meu sistema para que se o Apache Kafka caia, eu não perca a informação e quando ele voltar eu continue mandando essas informações? Portanto, para isso fica a minha provocação. 

 

Resiliência é algo extremamente complexo. É algo que realmente, em relação a gerenciar riscos, cada 99.999 que você vai colocando no seu sistema, vai custar muito mais caro para sua empresa e aí você vai ter que definir e gerenciar os riscos com seu chefe, com seu CTO, com o CEO da empresa e falar: você quer mais resiliência? É mais tanto. O custo é alto e eu vou precisar de mais devs. O que acontece se essa situação der errado, se o Kafka cair? como todo mundo vai agir aqui dentro? Você terá um esforço dobrado para deixar as aplicações um pouco mais preparadas para uma situação dessas, que eventualmente é improvável, mas e se acontecer? entende? Portanto, quanto mais coisas você acha na sua mente que é improvável, mais resiliência, mais disponibilidade você vai querer ter no seu sistema e mais caro fica. Eu vou dar um exemplo, qual a probabilidade da WS cair em uma região inteira? Então vamos pensar, na WS eu consigo trabalhar com multi zona, ou seja, zonas de disponibilidade e para eu configurar as minhas máquinas em diferentes zonas de disponibilidades é de graça. Assim, não tem um motivo pelo qual não trabalhar com AZ. Agora, se a minha região inteira cair eu consigo migrar rapidamente para outra região? Se a Amazon desaparecer eu consigo migrar rapidamente para a Azure? Perceba, são cenários que cada vez vão ficando mais e mais improváveis. Sabemos que, por exemplo, a WS já caiu diversas vezes e quem estava dependendo apenas de uma zona de disponibilidade se enrolou. Daí começou a trabalhar com duas, e se uma região inteira cair? Como eu consigo migrar? Por que tem empresas hoje que estão trabalhando com multicloud? Será que é só em relação aos custos ou por questões de segurança, resiliência e disponibilidade? Então, o que eu estou querendo dizer é o seguinte: sempre vai ter um limite que você vai setar a sua resiliência, quanto mais resiliência, mais esforço e mais caro fica. E será uma decisão estratégica da empresa para onde seguir.

 

O grande ponto é que não é responsabilidade do desenvolvedor definir qual é o nível de resiliência, e sim de um CTO, de um CEO e C levels para cima, porque eles têm que saber qual o risco estão tomando para o negócio. Então, se você que está assistindo esse curso for um CEO, um CTO e etc, saiba que é você que tem que definir qual é o nível de risco que você está tomando, que você está disposto a ter. Agora, comunicação entre um sistema e outro, perder dados dessa forma, não tentar retry, coisas desse tipo, isso sim é coisa que os devs têm que entender e acabou. Mas conforme a coisa vai ficando cada vez mais alto nível, mais alto é o nível de decisão para ser tomada. E isso implica em dinheiro, mão de obra, especialidade e muito mais. Esses foram alguns fundamentos em relação à arquitetura de software de uma forma geral. Nós acabamos vendo resiliência, vendo escalabilidade, performance, entendemos os papéis de arquiteto, papéis de software e tudo mais. Espero que tenhamos dado uma visão geral, eu sei que é um assunto que, além de complexo, é bem teórico, meio complicado e chatinho. Mas ele é totalmente necessário para você conseguir ter uma visão um pouco maior sobre arquitetura de software. Até a próxima!

## Transcrição

**[00:00]** E pra gente encerrar aqui, galera, somente pra gente falar sobre resiliência, eu queria fazer algumas provocações aqui pra você, tá? Hoje em dia, resiliência é algo extremamente importante, ela tem que ser sempre pensada no dia zero, de forma intencional, como eu falei logo no começo aqui pra vocês, tá? Por outro lado, existem situações complexas que fazem com que os nossos planos pra tentar deixar o nosso sistema mais resiliente, eles falhem, né? Como que eu tenho a resiliência da resiliência? É isso que eu tô querendo trazer aqui como provocação pra você.

**[00:49]** Eu quero citar alguns exemplos e eu quero que mais que você pense do que necessariamente espere uma solução minha aqui, tá? Mas eu gostaria muito que você pensasse em alguns aspectos. Vamos lá. O que que acontece se o seu message broker cair? O que que acontece se o seu Kafka cair? O que que acontece se o seu SQS cair? O que que acontece se o seu RabbitMQ cair? Você vai perder mensagem? Como que o seu sistema vai se comportar? O seu sistema vai dar um crash? Tem sistema que nem sobe se ele não tiver conseguindo falar com o RabbitMQ, por exemplo. Então como que você trataria esse tipo de informação?

**[01:40]** Você ia perder mensagem? Na real. O seu sistema ia ficar fora do ar? Como que você garante resiliência em situações inusitadas? Então se você perceber, galera, a gente sempre vai ter alguns, algo que a gente chama de single point of failure, tá? Por exemplo, se eu tô garantindo, se eu tô querendo falar que toda a resiliência que eu vou me apoiar está no Apache Kafka, significa que o meu Apache Kafka é meu single point of failure. Porque se ele cair, cai tudo. Como que eu consigo evitar isso? Como que eu consigo preparar, por exemplo, o meu sistema para que se o Apache Kafka caia, por exemplo, eu não perca informação e quando ele voltar eu continue mandando essas informações, tá?

**[02:36]** Então pra isso fica a minha provocação, galera. É algo extremamente complexo, é algo realmente em relação a gerenciar riscos, né? Cada 99.999 que você vai colocando no seu sistema vai custar muito, mas muito mais caro pra sua empresa e aí você vai ter que definir e gerenciar riscos com o seu chefe, com o seu CTO, com o CEO da empresa e falar, olha, você quer mais resiliência?

**[03:22]** É mais tanto. O custo é mais tanto, eu vou precisar de mais débil, vou te mandar isso. O que que acontece se essa situação der ruim, se o Kafka cair? Como que todo mundo vai agir aqui dentro? Vai ter que ter um esforço dobrado de deixar as aplicações um pouco mais preparadas pra uma situação dessa, que eventualmente é improvável, mas e se acontecer, entende? Então quanto mais coisas que você acha na sua mente que é improvável, mais resiliência, mais disponibilidade você vai querer ter pro seu sistema e mais caro. Eu vou dar um exemplo, qual que é a probabilidade da AWS cair uma região inteira?

**[04:11]** Então vamos lá pensar, opa, a AWS eu consigo trabalhar com multizona, né? Ou seja, zonas de disponibilidade e pra eu configurar as minhas máquinas em diferentes zonas de disponibilidade é de graça, então não tem um motivo pelo qual eu não trabalhar Agora, se a minha região inteira cair, eu consigo migrar rapidamente pra outra região? Se a Amazon desaparecer, eu consigo migrar rapidamente pra Azure? Perceba galera, são cenários que cada vez vão ficando mais e mais improváveis. A gente sabe que, por exemplo, a AWS já caiu diversas vezes, quem estava dependendo apenas de uma zona de disponibilidade se enrolou, daí começou a trabalhar com duas, e se uma região inteira cai?

**[05:10]** Como que eu consigo migrar? Por que que tem empresas hoje que estão trabalhando multicloud? Será que é só por custos ou é por questões de segurança, resiliência, disponibilidade? Então, o que eu tô querendo dizer aqui pra vocês é o seguinte, sempre vai ter um limite que você vai setar a sua resiliência, quanto mais resiliência, mais esforço, mais caro é, e aí vai ser uma decisão estratégica da empresa pra onde seguir. O grande ponto é que não é a responsabilidade do desenvolvedor definir qual é o nível de resiliência, e sim de um CTO, de um CEO, C-Levels ali pra cima, porque esses caras eles têm que saber qual o risco que eles estão tomando pro negócio, tá?

**[06:05]** Então se você que tá assistindo esse curso for um CEO, um CTO e etc, saiba que é você que tem que definir qual é o nível de risco que você tá tomando, que você tá disposto a ter. Agora, galera, comunicação entre um sistema e outro, perder dados dessa forma, não tentar retry, coisas desse tipo, isso sim, é coisa de deve, que tem que manjar e acabou, mas conforme a coisa vai ficando cada vez mais em alto nível, mais alto nível a decisão vai ter que ser feita, e isso implica em dinheiro, mão de obra, especialidade e muito mais. Maravilha galera, então espero que isso aí tenha sido alguns fundamentos em relação a arquitetura de software de forma geral, né?

**[06:56]** A gente acabou vendo aí, resiliência, escalabilidade, performance, a gente entendeu papéis de arquiteto, papel de software e tudo mais, então espero que a gente tenha dado uma visão geral, tá? Eu sei que é um assunto que, além de complexo, é bem teórico, é meio que complicado, né? Meio complicadinho, chatinho eventualmente, mas ele é totalmente necessário pra você conseguir ter uma visão um pouco maior ali sobre a arquitetura de software. Maravilha, um grande abraço pra você, tudo de bom e até a próxima.

---

← [Garantias de entrega com Kafka](../m05-resiliencia/f315-m05-a10-garantias-de-entrega-com-kafka.md)
