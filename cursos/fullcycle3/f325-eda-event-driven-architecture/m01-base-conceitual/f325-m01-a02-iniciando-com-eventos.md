---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 2
titulo: "Iniciando com eventos"
duracao: "06:37"
status: transcrita
conteudo_id: 10060
video_id: "15715777-191d-444e-8e69-603fb07b3205"
temas: []
---

# Iniciando com eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Introdução](../m01-base-conceitual/f325-m01-a01-introducao.md) · [Event notification](../m01-base-conceitual/f325-m01-a03-event-notification.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos lá, vamos retomar, vamos pensar um pouquinho aqui sobre esse título, né? Arquitetura baseada em eventos ou event-driven architecture, tá? Então arquitetura baseada em eventos. O que que é uma arquitetura guiada a eventos no final das contas, né? Então a arquitetura guiada a eventos, ela é uma arquitetura que espera eventos, coisas que aconteceram em um sistema para tomar alguma decisão, né? Normalmente eventos, no final do dia, eles são efeitos colaterais de um sistema.

**[00:46]** Pode ser coisas extremamente simples ou coisas extremamente complexas e a gente vai perceber que nós temos tipos diferentes de eventos, legal? Mas uma coisa que a gente tem que entender em relação a partes de características de um evento, é que um evento é algo que aconteceu sempre no passado, né? Então vamos lá, eventos, o que que são eventos? Deixa eu colocar aqui para a gente conseguir enxergar um pouco melhor aqui nesse camarada. Eventos são coisas que aconteceram, situações que ocorreram no passado, tá?

**[01:36]** Então isso aqui para a gente é muito importante a gente entender, legal? E quando algo acontece, normalmente ele acaba, normalmente deixa efeitos colaterais. Como assim efeitos colaterais? Se a gente tem que uma porta abriu, a porta do carro abriu, né? Porta do carro abriu. Pelo fato da porta estar aberta, eu tenho que ligar a luz interna, legal? Ou seja, o que acontece pelo fato de um evento ter gerado, ou seja, a consequência de um efeito gerado, no final das contas, é o que a gente chama de efeito colateral, legal?

**[02:34]** E é interessante que dependendo do tipo de sistema que você vai criar, você pode disparar eventos para tudo, né? E todos os sistemas podem gerar, todos os componentes do seu sistema, eles podem gerar um evento. Você pode colocar isso como política, né? Isso inclusive normalmente a gente vai falar depois sobre event collaboration, tá? Mas o grande ponto aqui é a gente entender que um evento é algo que acontece no passado. Agora, uma coisa importante também, quando nós estamos falando sobre evento, é que o evento, ele pode trabalhar de forma internalizada no software ou externalizada, como assim Wesley?

**[03:33]** Como internalizada ou externalizada? Muitas vezes o evento que você roda, ele vai ser lido, ele vai ser escutado somente por componentes que estão dentro do mesmo sistema. Então quando a gente está falando dessa forma, nós estamos dizendo que nós temos eventos de forma internalizada, legal? Por outro lado, o que a gente tem que entender também, é que eventualmente você quer expor esses eventos para o mundo fora de um sistema, né? Isso aí pode acontecer através de um sistema de mensageiria, um sistema de stream de dados, não interessa. Mas você pode conseguir e desejar fazer isso, fazer com que isso seja externalizado.

**[04:21]** Então ele sai do escopo local, o escopo de componentes locais, e ele vai para o mundo afora para que outros sistemas em algum momento possam consumir aquela informação que foi gerada. Legal? Então isso aqui é importantíssimo você entender. E eu não sei, espero que você já tenha estudado um pouco sobre Domain Driven Design, mas normalmente nós temos algo também, que normalmente a gente chama de Domain Events, ou eventos de domínio. O que isso significa, galera? A gente tem que ir acostumando com os nomes.

**[05:07]** Significa que algo aconteceu na aplicação, mas não necessariamente na camada de sistema, mas sim na camada de domínio, ou seja, na camada onde você tem a sua regra de negócio. Então toda vez que a gente falar evento de domínio, é pelo fato de nós termos uma mudança no estado interno da aplicação barra regra de negócios. A gente pode estar falando aqui nos nossos agregados, por exemplo. Então isso aqui para a gente é super importante, porque se você começar a ver, a gente tem um monte de tipo de evento, um monte de gente começa a falar evento isso, evento aquilo, evento disso, evento daquilo, e a gente começa a falar, nossa cara, que salada do que eles estão falando.

**[06:07]** Então é super importante você começar a entender cada vez mais quando a gente está falando nesse mundo de eventos. Legal? No nosso próximo vídeo, somente para não deixar esse cara aqui muito grande, nós vamos falar sobre três tipos de eventos que são extremamente importantes quando os sistemas precisam se comunicar. Então vamos lá, vamos ali para o nosso próximo vídeo.

---

← [Introdução](../m01-base-conceitual/f325-m01-a01-introducao.md) · [Event notification](../m01-base-conceitual/f325-m01-a03-event-notification.md) →
