---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 3
titulo: "Decisões para os microsserviços"
duracao: "05:02"
status: transcrita
conteudo_id: 7607
video_id: "81b3450e-9d2a-4595-81d2-3dbe84fcd1e3"
temas: []
---

# Decisões para os microsserviços

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Entendendo o projeto com mais detalhes](../m01-visao-geral/f329-m01-a02-entendendo-o-projeto-com-mais-detalhes.md) · [Escalabilidade](../m01-visao-geral/f329-m01-a04-escalabilidade.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, o que a gente fez, a gente entendeu com mais detalhes como é que funciona o nosso projeto, quais são as áreas, quais são os sistemas que a gente tem. O camarada vai assinar, vai navegar, vai dar playback, a gente vai fazer o importing do vídeo, a gente vai administrar esses vídeos. Então dá pra perceber, galera, que não é apenas um monte de crude, a gente tem diversas ações que a gente vai ter que trabalhar ali. E por conta disso, inclusive pra facilitar e trazer mais didática a todo o nosso processo e conseguir trazer pra você uma experiência mais pautada ainda no mundo dos micro-serviços, a gente vai trabalhar nesse projeto utilizando uma arquitetura baseada em micro-serviços.

**[00:49]** Como é que vai funcionar essa parada? Nessa arquitetura baseada em micro-serviços, nós vamos, por exemplo, tentar utilizar algumas tecnologias mais adequadas para determinados contextos. Eu vou dar um exemplo aqui pra você. Nessa nossa ferramenta de transcoding de vídeo, por padrão, a gente vai utilizar a linguagem Go pra fazer. Por quê? Porque o Go trabalha muito facilmente com multi-threading, ele é muito performático, ele vai conseguir ler filas, ele vai conseguir subir os vídeos e fazer o transcode mais baixo nível dos vídeos de uma forma muito mais simples. Então esse aí é um exemplo muito claro. Por outro lado, você também vai perceber que diversas outras linguagens vão servir muito para os mesmos problemas que a gente vai resolver.

**[01:35]** E é por isso, inclusive, que você pode escolher a linguagem de programação ali pra você desenvolver seus principais micro-serviços. Legal? Então, o que acontece? O fato é que não existe, pessoal, uma verdade absoluta. Esse micro-serviço tem que ser feito nessa linguagem, senão a sua decisão está errada. Uma coisa que você tem que aprender logo de cara. Toda vez que você vai escolher uma tecnologia, provavelmente você vai estar num contexto que vai fazer com que você adote uma determinada decisão. Eu vou dar um exemplo pra você. Vamos imaginar que eu estou num time que todo mundo sobe, manja de .NET.

**[02:23]** Todo mundo ali arregaça em C Sharp, mas vai ter um micro-serviço ali que é um monte de crude, um negócio ali, aqui, e falaram que é mais rápido fazer em PHP com Aravel, por exemplo. Meu, na real, você vai fazer isso em C Sharp? O seu time inteiro manja dessa parada, não tem o porquê você inventar muita moda. Então toda vez que a gente vai escolher tecnologia, a gente tem que levar em consideração qual vai ser a curva de aprendizagem que o seu time vai ter. Você vai ter que levar em consideração se aquela tecnologia realmente tem um fit bacana para aquele tipo de problema, se ele vai conseguir atender aquele problema, se o tempo que você vai demorar para desenvolver com aquela tecnologia vai ser o suficiente para você entregar.

**[03:11]** Então tem diversos fatores que você vai ter que analisar. O grande ponto é que você já pode subir uma flagzinha ali do seguinte ponto. Toda vez que alguém falar para você que tal tecnologia é melhor, já levanta essa red flag aí, porque provavelmente essa pessoa pode estar sendo um pouquinho mais extremista. Outro ponto importante, os micro-serviços podem ser substituídos por outros com tecnologias diferentes. E é por isso, inclusive, que nessa nossa versão aqui, você pode simplesmente, se esses micro-serviços tiverem os mesmos endpoints, as mesmas especificações e tudo mais, eles podem ser totalmente substituídos por outras linguagens, por outras tecnologias.

**[04:03]** E você vai ver daqui a pouco quais são, inclusive, as tecnologias que a gente vai trabalhar aqui por padrão, que você vai poder escolher, que você vai fazer. Legal? E um outro ponto aqui é o seguinte, cada micro-serviço vai ter que ter o seu processo de CI e de CD, ou seja, a parte de Continuous Integration. Toda vez que você publicar, criar um pull request, por exemplo, no branch develop, você vai ter que rodar os testes, você vai ter que subir e garantir que está tudo funcionando. Toda vez que essa parada for para o master, a gente vai ter que fazer o deploy isso em produção. Então, a gente vai ter que tomar esses tipos de cuidado e entender quais ferramentas nós vamos trabalhar. Legal? E, no nosso próximo vídeo, a gente vai falar um pouquinho mais como a gente pode pensar em escala, de forma geral, e eu já consigo te dar um spoiler ali.

**[04:55]** Olha aquele logo que está aparecendo ali para a gente. Bacana? Então, vamos nessa!

---

← [Entendendo o projeto com mais detalhes](../m01-visao-geral/f329-m01-a02-entendendo-o-projeto-com-mais-detalhes.md) · [Escalabilidade](../m01-visao-geral/f329-m01-a04-escalabilidade.md) →
