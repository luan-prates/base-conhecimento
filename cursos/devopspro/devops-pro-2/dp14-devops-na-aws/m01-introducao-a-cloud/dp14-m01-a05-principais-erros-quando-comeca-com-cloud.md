---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Introdução a Cloud"
aula: 5
titulo: "Principais erros quando começa com Cloud"
duracao: "07:32"
status: transcrita
conteudo_id: 367
video_id: "687383ac-91a2-4529-87fb-00d5638c30bd"
temas: []
---

# Principais erros quando começa com Cloud

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Introdução a Cloud](dp14-m01-introducao-a-cloud.md)

← [Tipo de serviço](../m01-introducao-a-cloud/dp14-m01-a04-tipo-de-servico.md) · [Introdução](../m02-introducao-a-aws/dp14-m02-a01-introducao.md) →

## Transcrição

**[00:00]** Pô, só de bola. Então, você já está ali dando seus primeiros passos no mundo de nuvem, já entendeu a importância de nuvem, as vantagens, qual é a diferença do modelo tradicional para o modelo de cloud, os principais tipos de serviços. Mas agora eu quero bater um papo com você sobre um assunto muito importante. Porque você que está começando com cloud, está começando a implementar DevOps no mundo de nuvem, provavelmente você vai escutar de alguns profissionais, de algumas empresas, alguns artigos, enfim, você vai ouvir que cloud não funciona, que tiveram experiências terríveis com cloud, que cloud é caro, que cloud não é seguro. E aí entra um ponto muito importante, que são os principais erros cometidos no mundo de nuvem.

**[00:49]** Então eu quero bater um papo com você aqui, falar sobre alguns erros muito comuns quando se está começando com nuvem, que eu não quero que você cometa, para que você não tenha esse tipo de experiência, e entenda que quando alguém chegar e falar isso com você, provavelmente cometeu algum desses erros. Se você cavar um pouquinho, mas vocês faziam isso aqui, como é que é a implementação, você vai ver que é exatamente isso, certo? Então vamos lá, vamos conhecer aqui um pouquinho dos principais erros cometidos quando a gente fala em ambiente de nuvem. fala em ambiente de nuvem. O primeiro deles é a falta de planejamento de custo. O primeiro deles é a falta de planejamento de custo. Muitas vezes, quando a gente trabalha no modelo tradicional de infraestrutura, como o hardware já está lá, a nossa infraestrutura já está lá, já foi comprada, é muito comum colocar um serviço para rodar enquanto está sendo utilizado e quando terminar de utilizar, deixar ele lá rodando e beleza.

**[01:46]** Às vezes até se esquece que aquilo ali está ali. E quantas vezes você não já passou pelo cenário de que, cara, o que tem rodando nesse servidor? Pô, não sei, vamos desligar e ver quem é que reclama. Quem nunca? Quem nunca passou por isso? Eu já vi em mais de um lugar isso acontecendo. Então, essa falta de planejamento de custo, de provisionamento, Quem nunca passou por isso? Eu já vi em mais de um lugar isso acontecendo. Então, essa falta de planejamento de custo, de provisionamento, governança dos elementos de infraestrutura é muito importante. Se você não está utilizando um serviço computacional, um serviço do Cloud Provider, desliga ele. Porque, como eu disse, quando a gente fala em computação em nuvem a gente fala de taxímetro tá rodando o sistema está ali o serviço está rodando vai ser cobrado terminou de utilizar desliga que você não vai ser cobrado o taximento vai ser desligado então isso é muito importante esse gerenciamento de custo e também um planejamento para você prever quanto você vai gastar porque o que acontece vamos dizer o seguinte pô eu tenho aí meu sistema eu preciso rodar ele o ano inteiro eu sei mais ou menos ali quanto que ele vai consumir de recurso computacional quanto de recurso de processamento eu vou precisar quanto de s2 de máquina virtual de kubernetes eu tenho que utilizar durante esse ano você pode fazer um planejamento em que você consegue fazer um contrato com o cloud provider falando olha eu vou necessitar de X recursos de vocês durante o ano.

**[03:26]** E aí você consegue um valor mais barato. Cada cloud provider tem ali a sua forma de baratear o seu recurso computacional se você se comprometer a ter um consumo X durante o ano. Você pode utilizar o que a gente chama de máquinas spot, que são máquinas que estão ociosas lá no seu serviço de nuvem, e aí você consegue também gastar menos. Cara, você ter um planejamento financeiro, uma governança do que você está executando, é muito importante para que você reduza custos e, principalmente, não jogue dinheiro fora, deixando a máquina lig ligada rodando o sistema que ninguém está usando. Certo? Além disso, nós temos também um ponto muito importante que é dar acesso limitado aos usuários.

**[04:14]** Cara, se você deixar a conta da sua AWS, do Azure, do Google, seja lá qual for o Cloud Provider, na mão de um profissional, um desenvolvedor, de um dev, de um profissional de QA, um profissional de inteligência artificial, machine learning, sei lá. Se você deixar a conta solta, meu irmão, vai criar o que tiver que criar, não vai desligar, não vai ter controle nenhum, a galera vai fazer ali a festa no seu serviço e consequentemente na sua conta de de nuvem então o gerenciamento dos usuários é muito importante e não só gerenciar criar um usuário para cada um criar os grupos de usuários mas também criar as restrições corretas. Você não deixar, quem não deve criar recurso, criar.

**[05:07]** Você não pode deixar, porque senão, cara, o controle sobre as despesas, sobre o provisionamento da sua infraestrutura vai pro saco. Quando a gente fala em ambiente on-premise, você não tem que fazer um inventário do seu recurso computacional, das suas máquinas, dos seus servidores, do seu armazenamento, do seu storage. É a mesma coisa, cara. Você tem que ter ali um inventário. Quem pode criar, quem não pode, o que está criado, para quem foi criado. Deixar tudo ali marcado, etiquetado, como é feito em data center. É lógico que você não vai pegar uma etiqueta e colocar aí no data center lá da AWS ou do Azure, enfim. Mas você tem como gerenciar isso através de tags. A gente vai ver como fazer isso.

**[05:53]** Mas é importante que tenha esse controle e a limitação de usuário. Outra coisa, achar que cloud é VPS. Pegar ali o seu servidor físico e jogar para a nuvem, simplesmente pegando a máquina virtual e jogando lá para o seu serviço de nuvem. Essa abordagem, inicialmente, você pode até fazer. Existem muitos cenários em que a migração inicial é feita dessa forma. Mas você precisa progressivamente atualizar a aplicação, fazer com que ela rode no serviço adequado, porque muitas vezes rodar em serviço virtualizado, uma EC2, uma máquina virtual, enfim, não é a melhor forma, não é a forma que você vai ter o melhor desempenho da aplicação, que você vai ter o melhor custo-benefício, que você vai ter a melhor economia.

**[06:46]** E isso vem junto com um outro ponto, que é entender os serviços de nuvem. O que cada serviço vai fazer, como funciona, qual é a aplicação, qual é o tipo de aplicação mais adequado para aquele serviço e como esse serviço é cobrado porque esse entendimento vai fazer com que você faça a migração da maneira correta e não simplesmente pega na máquina virtual coloca lá na nuvem e já era beleza então levanta esses pontos toma muito cuidado com esses itens que eu falei que com toda certeza você vai ter aí uma jornada maravilhosa no mundo de nuvem, beleza? Bom, dito isso tudo, vamos agora entender mais sobre os Cloud Providers, começando pela AWS.

---

← [Tipo de serviço](../m01-introducao-a-cloud/dp14-m01-a04-tipo-de-servico.md) · [Introdução](../m02-introducao-a-aws/dp14-m02-a01-introducao.md) →
