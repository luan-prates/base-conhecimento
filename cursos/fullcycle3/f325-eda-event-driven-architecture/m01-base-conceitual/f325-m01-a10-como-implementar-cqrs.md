---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 10
titulo: "Como implementar CQRS"
duracao: "07:23"
status: transcrita
conteudo_id: 10068
video_id: "203fb574-ca75-4d25-896f-f3b62add3833"
temas: []
---

# Como implementar CQRS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Event sourcing vs Command sourcing](../m01-base-conceitual/f325-m01-a09-event-sourcing-vs-command-sourcing.md) · [Código-fonte](../m02-codigo-fonte/f325-m02-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** Bom pessoal, agora ainda falando sobre CQRS, como que eu implemento CQRS no meu software? Bom pessoal, seguinte, primeira coisa que eu vou falar aqui pra você, não existe regra, o software é seu, você faz do jeito que você quiser. Poxa Wesley, que resposta né? Mas é verdade de forma geral. Existem diversas linguagens de programação, sugestões de implementação de CQRS, etc. Mas aqui vai a minha dica de como que eu penso, de como eu costumo sempre fazer. O lance é o seguinte, toda vez que você vai olhar o seu software, o que que acontece?

**[00:49]** Primeira coisa que você tem que pensar é, quando você olhar o seu software, ele tem que gritar pra você do que ele se trata. Então esse é o primeiro ponto. O segundo ponto é, pelo fato dele ter que gritar pra você do que esse software se trata, você não quer olhar ali e ver só Controller, View, Entity, isso aí não quer dizer nada em relação ao seu software. Então primeira dica que eu dou, sempre tente trabalhar da forma mais modular possível e o nome dos módulos, ele tem que interessar, ele tem que importar, não é um nome qualquer, esse nome normalmente ele tem que seguir a linguagem ubíqua da sua aplicação, pensando sempre no seu domínio.

**[01:42]** Agora uma coisa interessante é que vai chegar em algum momento que o seu software, ele vai ter que ser separado pela parte de comando e leitura, concorda comigo? Então o mínimo que eu gostaria de fazer é, você vai ter que ter a parte de comandos e você vai ter que ter a parte de consultas. O que que muita gente acaba colocando é fazendo algo assim, e dentro desse cara eu tenho o meu domínio.

**[02:28]** Porém, isso aqui de forma geral é, entre aspas, errado. Wesley, como assim? Não faz parte do domínio eu conseguir fazer mudanças, rodar comandos e coisas assim no meu programa? Faz e não faz, por quê? Quando você está trabalhando com o seu domínio, faz até sentido o seu domínio ter a ver com os seus comandos, mas as suas consultas não necessariamente elas tem a ver com os comandos. A sua consulta, ela pode ser totalmente ignorante, agnóstica ao seu domínio, porque ela apenas traz informações, ela pega apenas dados, ela não quer saber das regras de negócio.

**[03:17]** Então a partir daqui, quando você tiver o domínio, os seus comandos, tudo que você vai trazer, aqui nas suas consultas, o que que você vai ter no final das contas? A intenção do usuário em relação aos dados que você vai consultar. Como que eu faria aqui nesse caso? Eu sim, trabalharia com uma espécie de use cases, para que? Para saber o que o usuário quer, ok? Porém dentro desses use cases, você vai ter que ter o quê? Ainda assim os seus repositórios, ou ao invés de trabalhar com repositórios, já que você não está trabalhando com um modelo de domínio, você pode trabalhar com DAOs, que é um Data Access Object, que é um objeto de acesso aqui para a gente aos dados, e daí com isso você traz esses dados no formato que você vai querer trazer.

**[04:31]** Então você pode pensar nisso, versus isso, então isso aqui é uma coisa importante para você trabalhar, já que nesse caso, você não tem muito o que fazer, você realmente vai ter a intenção do usuário, e você vai ter que ter, entre aspas, os seus repositórios, porque o repositório, no final das contas, ele vai retornar o quê para você? O seu agregado, já na consulta eu não preciso retornar agregado, então não necessariamente eu preciso ter repositórios, o que eu preciso ter é um objeto que tem os dados que eu quero retornar para o usuário, e aí baseado nisso, você tem que pensar, poxa, então será que eu preciso ter o use case em si?

**[05:23]** Será que o use case pode ser o meu controller? Use case, dois pontos, pode ser meu controller? Trabalhar para evitar complexidade, nesse caso, eventualmente dá, às vezes aqui, apenas um controller que retorna informação, chamando os dados de consulta, já é mais do que o suficiente para eu trabalhar os dados e retornar para o usuário, entende que é interessante? Aqui já é um pouco mais complexo, às vezes, porque eu tenho DTOs, o Data Transfer Object, o dado que eu recebo, o dado que eu termino, o retorno do que aconteceu com o meu comando, eventualmente aqui eu não preciso muito dessa informação, então pessoal, sempre pense o seguinte, não existe uma regra, aqui para você, quando você está trabalhando com CQRS, o importante é você entender que, ao lado da consulta, você não precisa seguir fielmente o domínio, você vai poder ter até views materializadas, esses dados aí que você vai retornar, podem, eventualmente, rodar até na camada de controller, use case não necessariamente são tão importantes quanto são importantes nos comandos, então pense um pouco dessa forma, veja o que faz sentido realmente para você e manda ver, a gente vai fazer testes de implementação aqui com CQRS e coisas do tipo, mas é importante

**[07:06]** você sempre lembrar que CQRS é uma ideia, não é um formato padrão de implementação, fechou? É isso aí galera, um grande abraço para você e até o nosso próximo vídeo.

---

← [Event sourcing vs Command sourcing](../m01-base-conceitual/f325-m01-a09-event-sourcing-vs-command-sourcing.md) · [Código-fonte](../m02-codigo-fonte/f325-m02-a01-codigo-fonte.md) →
