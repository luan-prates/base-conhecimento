---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 15
titulo: "Idempotência e políticas de fallback"
duracao: "07:33"
status: transcrita
conteudo_id: 9085
video_id: "cfb2abe9-37a2-4e6f-9d9e-f5f8a6e39b46"
temas: []
---

# Idempotência e políticas de fallback

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Garantias de recebimento](../m04-resiliencia/f324-m04-a14-garantias-de-recebimento.md) · [Observabilidade](../m04-resiliencia/f324-m04-a16-observabilidade.md) →

## Transcrição

**[00:00]** Galera, outra coisa importante aqui é quando a gente está trabalhando com micro-serviços, o que vai acontecer? A todo tempo a gente vai estar se comunicando, são sistemas conversando com sistemas o tempo todo. Obviamente, quando nós não estamos trabalhando com micro-serviços, a gente está trabalhando com sistemas monolíticos, o que vai acontecer? Obviamente essas comunicações vão acontecer dentro do próprio sistema, através de bibliotecas e tudo mais. Mas, quando a gente está com micro-serviços, são vários sistemas se comunicando e mandando mensagens. A gente trabalhando com esses sistemas de mensageiria, com essas garantias de recebimento e tudo mais.

**[00:46]** E, então, a gente muitas vezes também não se liga em uma coisa. Isso aí é chamado de idempotência. O que é idempotência, galera? Idempotência, basicamente, é o ato, vamos dizer assim, de você conseguir lidar com duplicidades de informação. Então, eu vou dar um exemplo aqui para você. Vamos imaginar que eu tenho uma mensagem e essa mensagem chegou para mim, eu já processei essa mensagem. Aí, o que acontece? Vamos imaginar que é um depósito, então eu recebi uma mensagem de um depósito, eu fui lá e depositei, ou seja, adicionei lá na coluna do banco de dados que o depósito aconteceu.

**[01:41]** Aí, o que acontece? Por algum erro do consumidor, por algum erro do cara que está dando um publish na mensagem ou do sistema de mensageiria, ele manda essa mesma mensagem novamente. Aí, o que acontece no meio dessa história? Você vai adicionar no saldo de novo e vai dar um rolo gigantesco. Então, você ser idempotente é você ter a condição de perceber essas duplicidades e conseguir fazer o descarte dessas mensagens repetidas exatamente para evitar problemas que podem ser exatamente catastróficos no dia a dia.

**[02:33]** Então, o que acontece? Você sempre vai ter que perceber que a mensagem tem um ID, você vai ter que perceber alguma coisa ali para conseguir deixar você idempotente, para evitar esses tipos de problema. Então a gente tem toda essa história aí quando a gente está trabalhando com banco de dados e coisas do tipo. Então trabalhar com idempotência é algo fundamental e você vai ter que se virar, não tem o que fazer. Esse é o tipo de problema que não dá nem para pensar, esse tipo de risco. É um risco que nem dá para pensar você não mitigar, você tem que conseguir trabalhar dessa forma. Adiciona aí na sua checklist porque você não pode ficar fora disso, legal?

**[03:21]** Outra coisa interessante aqui é que quando você começa a receber um monte dessas mensagens, alguma coisa pode estar errada, inclusive pode gerar problemas no seu sistema. Outra coisa clara quando você está trabalhando com micro serviços é políticas claras de fallback. O que isso significa? Lembra que eu falei que você tem que sempre pensar em plano A, B, C e etc? Você vai ter que ter esses planos A, B e C documentados na melhor forma possível, mas você vai ter que pensar adiante sempre quais são esses problemas que podem acontecer. Eu vou dar um exemplo muito claro para vocês galera que pode parecer uma loucura, mas sim, isso aconteceu.

**[04:12]** Há uma empresa que tem muitos servidores e eles trabalham com AWS. Eu não sei se você sabe, mas quando você trabalha com Cloud Providers, você vai criar uma Virtual Private Network, uma VPC e você também vai criar uma subnet, ou seja, grupos de subrede e esse grupo de subrede é onde você vai subir as suas máquinas virtuais. O que aconteceu? Para todo mundo que manja de rede, você vai fazer sempre uma divisão de subnet para caber a quantidade de máquinas que você estima ali na sua subnet e estava tudo bem subindo milhares de máquinas ali no ar, rodando essa empresa muito grande e aí o que aconteceu?

**[05:04]** Essas subredes, cada subrede dessa ficava numa zona de disponibilidade, ou seja, em serviços diferentes para garantir, inclusive, que caso aconteça algum problema em algum serviço ou outro, os serviços não caiam fora do ar. Então até então parece que está tudo ok, parece que está tudo perfeito, tudo feito da melhor forma possível. Aí o que aconteceu? A AWS vai fora do ar e o que acontece? Uma zona de disponibilidade cai fora. Todas as máquinas que estavam naquele grupo de subrede caíram.

**[05:51]** Aí o que eles fazem? Eles fazem uma política de drenagem, ou seja, todas as máquinas, os recursos computacionais que estavam em uma zona de disponibilidade, eles começam a jogar em outro, ou seja, era só questão de tempo de subir essas outras máquinas e ia estar tudo ok. O grande problema, galera, adivinha qual foi? Como eles têm muitas máquinas, essa quantidade exorbitante de máquinas não coube naquela zona de disponibilidade pelo fato da subnet que foi configurada, não caber a quantidade de máquinas naquele grupo, naquele range de IPs, eles não iam ter IPs suficientes, e aí eles tiveram um problema muito grande.

**[06:39]** Então perceba, obviamente, que esse tipo de problema que eu te falei é um problema que raramente qualquer pessoa vai ter pelo fato de nem todo mundo trabalhar numa big tech ou coisa desse tipo, mas mesmo quem trabalha numa big tech acabou não pensando que esse tipo de problema iria acontecer. Então a gente tem que ter políticas claras de fallback, você sempre vai ter alguma coisa que vai acontecer que você não pensou antes, e daí você vai arrumar, e daí você vai investigar, e daí você vai conseguir trabalhar. Galera, trabalhar com microserviços não é fácil quando você tem muita máquina, quando você tem muitos microserviços. Por isso que eu digo, as empresas, principalmente que estão querendo começar com microserviços, tem seu nível de maturidade pessoal para não cair em nenhuma cilada.

**[07:29]** Beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Garantias de recebimento](../m04-resiliencia/f324-m04-a14-garantias-de-recebimento.md) · [Observabilidade](../m04-resiliencia/f324-m04-a16-observabilidade.md) →
