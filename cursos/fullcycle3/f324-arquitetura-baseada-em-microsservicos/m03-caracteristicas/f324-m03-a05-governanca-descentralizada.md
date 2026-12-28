---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 5
titulo: "Governança descentralizada"
duracao: "05:32"
status: transcrita
conteudo_id: 9025
video_id: "6c664f39-0f6c-420f-a9ec-53271b1cc7b3"
temas: []
---

# Governança descentralizada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Smart endpoints e dumb pipes](../m03-caracteristicas/f324-m03-a04-smart-endpoints-e-dumb-pipes.md) · [Dados descentralizados](../m03-caracteristicas/f324-m03-a06-dados-descentralizados.md) →

## Transcrição

**[00:00]** Bom pessoal, agora outra característica que a gente vai falar aqui é sobre governança descentralizada. O que acontece é o seguinte, quando você tem uma única forma de tratar todo o ecossistema da sua empresa, vamos imaginar você tem um sistema monolítico ou você consegue ter alguns sistemas e você centraliza a sua governança, ou seja, a forma de trabalhar, de manter as tecnologias, de editar quais tecnologias você vai utilizar, você acaba tendo aquele problema de padronização e eventualmente padronizar as coisas não necessariamente é a melhor forma de conseguir se trabalhar. Eu não estou dizendo que padronizar, criar regras ali seja algo ruim, mas eventualmente você acaba caindo nessa situação, inclusive o Martin Fowler cita aqui, nem todo problema é um prego e nem toda solução é um martelo, ou seja, às vezes para resolver um problema você precisa de uma solução, quer dizer, às vezes para ter uma solução você precisa resolver esse problema de uma forma diferente do que a empresa está ditando. Então normalmente quando você está trabalhando com micro serviços, você tem a opção de criar outras formas de resolver problemas e muitas vezes quem vai gerenciar isso são times, são gestores diferentes, são áreas diferentes, ao invés

**[01:44]** de você criar uma regra única ali na empresa para você conseguir trabalhar. Não estou dizendo que você não vai ter governança na sua empresa quando você trabalha com micro serviços e diversas tecnologias, por outro lado, essa governança sim ela pode ser descentralizada. Um ponto importante é, apesar de essa governança ser descentralizada, o Martin Fowler fala que é algo muito importante, que é o seguinte, não é porque você pode fazer alguma coisa que você vai fazer, que você deve fazer. Por exemplo, a gente tem 90% dos sistemas da empresa são Java e 10% é Go por uma razão muito específica. Poxa, não é porque a gente tem esses 10%, a gente vai criar um outro que eventualmente poderia ser em Java.

**[02:36]** A gente não é porque a gente tem algo que a gente vai abusar dessa parada. Agora um outro ponto também é importante, uma vez que você tem gestões descentralizadas, tecnologias diferentes, você tem que ter contratos para que os sistemas eles consigam se comunicar e você não tenha esse tipo de problema. Então nesse caso, a gente acaba falando de conseguir trabalhar de uma forma de Consumer Driven Contracts. O que isso significa? Você sempre vai ter um contrato muito claro para que um microserviço possa consumir outro microserviço. Se esses caras estão falando a mesma língua e nesse caso a mesma língua é ter um contrato claro, vai servir a HTTP a comunicação com esses campos, dessa forma com essas regras. Se as regras do jogo estão claras, eu sei que na hora que eu for consumir esses dados, independente da tecnologia, eu vou conseguir me comunicar e o sistema que disponibilizou esse contrato não vai ficar preocupado se ele está funcionando ou não, porque ele está se monitorando e ele não está preocupado com o outro sistema que vai consumir, porque ele já ditou as regras do jogo. Então o Consumer Driven, quem está desenvolvendo o sistema sempre vai pensar naquela parada de suporte com a melhor forma para eu criar o meu sistema para que outras pessoas consigam consumir. Ou novamente a gente cai naquele ponto de Software Development Lifecycle, onde o último bloquinho disso aí é o que? Suporte. Suporte não é ficar atendendo o telefone e resolvendo

**[04:19]** o problema do cliente final, mas suporte é você conseguir deixar da melhor forma possível o seu sistema para que ele possa ser consumido, com a melhor documentação, com a melhor forma de se comunicar, com a melhor forma explícita de protocolos e como o seu sistema vai se comportar. Dessa forma você consegue ter um ambiente funcionando independente de tecnologias com essa gestão descentralizada. Então basicamente essa pegada. Então vamos colocar aqui governança descentralizada. Vamos colocar mais um carinha aqui para a gente não esquecer. Governança descentralizada. Como escreve descentralizada? Vamos abrir o Google, dá um enter, é isso assim mesmo, descentralizada. Show de bola! Então resolvemos mais um carinha aqui que a gente vai trabalhar. Próximo vídeo a gente continuar com a próxima característica. Vamos nessa!

---

← [Smart endpoints e dumb pipes](../m03-caracteristicas/f324-m03-a04-smart-endpoints-e-dumb-pipes.md) · [Dados descentralizados](../m03-caracteristicas/f324-m03-a06-dados-descentralizados.md) →
