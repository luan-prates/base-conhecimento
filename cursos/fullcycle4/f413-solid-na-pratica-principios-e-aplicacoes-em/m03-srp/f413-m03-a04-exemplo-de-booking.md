---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 4
titulo: "Exemplo de Booking"
duracao: "04:33"
status: transcrita
conteudo_id: 15415
video_id: "c49a3814-f4cb-4e71-b3c1-c388b09bc885"
temas: []
---

# Exemplo de Booking

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Atores como stakeholders e como componentes](../m03-srp/f413-m03-a03-atores-como-stakeholders-e-como-componentes.md) · [Booking sem violação](../m03-srp/f413-m03-a05-booking-sem-violacao.md) →

## Transcrição

**[00:00]** Bom, pessoal, o seguinte, o que a gente vai fazer aqui em conjunto? Eu vou trazer para vocês uma série de exemplos onde nós temos violação de SRP e exemplos de como que a gente poderia contornar essas violações. E depois disso, nós vamos também, além de eu apenas ficar mostrando exemplos, nós vamos codificar um pouco, utilizando um domínio simples, mas com diversos detalhes, e a gente vai sempre ter aquela sensação que nós estamos, vamos dizer, programando bem, com uma baita arquitetura e etc. Mas quando a gente analisa de forma fria, nós vamos começar a perceber que existem diversos erros sutis e são exatamente esses erros que acabam nos levando a quebrar esse princípio do solid.

**[00:52]** Então, eu estou querendo trazer um nível de profundidade maior e principalmente de reflexão para não ficar também falando, uma classe só tem que ter uma única responsabilidade, beleza? Então, vamos dar uma olhada aqui nesse tipo de exemplo que eu estou trazendo. E eu quero que, antes de eu, entre aspas, falar a solução, eu quero que ou você pause o vídeo, ou fique pensando por que esse tipo de classe acaba violando o SRP, beleza? Então, o lance é o seguinte, vamos olhar aqui, ó, eu tenho o meu Booking Service, onde eu tenho o Process Booking. O Process Booking, o que ele tá fazendo? Ele valida a data, ele calcula o preço total e faz o envio de um e-mail, tá?

**[01:37]** Então, nesse momento, a primeira reação que todo mundo, em tese, deveria ter é, essa classe está fazendo coisa demais. Ela valida, ela faz cálculo de preço, ela envia e-mail. E quando isso acontece, eu estou tendo mais de uma responsabilidade, ou tem mais do que um motivo para mudança, logo, eu estou quebrando o SRP. Mas aqui que está a grande pegadinha, tá, pessoal? Essa classe, sim, ela está violando o Single Responsibility Principle. Mas o problema da violação dele não é pelo fato dele validar uma data, fazer o cálculo do preço e enviar um e-mail, tá? Por que que não? Porque existem componentes, classes do seu sistema, que elas são classes, vamos dizer assim, orquestradoras. E essas classes, elas existem exatamente pra isso.

**[02:26]** Por exemplo, eu quero fazer o processamento de um agendamento. Quando eu faço isso, eu definitivamente, eu preciso validar dado. Eu preciso ter o preço para eu fazer a persistência do dado. E eu preciso ter eventos para fazer uma confirmação. Como que eu consigo fazer isso sem ter múltiplas responsabilidades? Então, esse que é o grande ponto. A múltipla responsabilidade ou o diferente tipo, o diferente razão para mudança, não está no processamento apenas em si. Porque a gente precisa de orquestração entre objetos. O ponto é a forma de como isso está implementado. Ou seja, esse cálculo aqui, por exemplo, ele possui regras, ele possui formas de fazer esse cálculo e etc.

**[03:19]** E se esse cálculo mudar, o que vai acontecer? Eu tenho um motivo diferente de mudança do que necessariamente de como eu faço essa minha validação, que pode ter uma outra regra, que aqui pode ter uma outra regra. Como eu consigo, de forma geral, manter um orquestrador, vamos dizer assim, que vai fazer múltiplas coisas, mas que se esses componentes tiverem alterações, ou seja, tiverem motivos diferentes para mudar, eles só consigam afetar determinadas partes do sistema, mas a minha orquestração ainda continua valendo. Então, eu acho que esse é o primeiro ponto que eu quero que você reflita comigo. Porque é simples você ver uma classe que faz um cálculo e depois faz isso.

**[04:08]** Então, eu consigo ver claramente isso. Mas nós temos classes orquestradoras que realmente fazem mais de uma coisa porque ela é responsável por um fluxo. Beleza? Então, vamos fazer o seguinte. No próximo vídeo, eu quero trazer esse mesmo Booking Service com uma abordagem diferente, mas ainda assim fazendo a mesma orquestração, né? Minimizando esse problema do single responsibility. Então, vamos nessa galera!

---

← [Atores como stakeholders e como componentes](../m03-srp/f413-m03-a03-atores-como-stakeholders-e-como-componentes.md) · [Booking sem violação](../m03-srp/f413-m03-a05-booking-sem-violacao.md) →
