---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 2
titulo: "Setup testes Create Video"
duracao: "11:49"
status: transcrita
conteudo_id: 9760
video_id: "e7902746-75ae-43f9-bb79-e3be3c9d5a12"
temas: []
---

# Setup testes Create Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Introdução ao capitulo](../m16-videos-use-cases/f336-m16-a01-introducao-ao-capitulo.md) · [Iniciando os testes do Create Video](../m16-videos-use-cases/f336-m16-a03-iniciando-os-testes-do-create-video.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai fazer o setup para os nossos testes dos use cases referentes ao vídeo, ok? Então, eu virei aqui nos testes, dessa vez vai ser os testes da application, porém, ainda são use cases. Vem aqui no application, a gente ainda não tem o vídeo, vou adicionar. Vídeo. E bom, e aqui, ainda seguindo aquela linha da gente fazer algumas coisas diferentes, mas para a gente mostrar que tem ainda maneiras de fazer, eu vou fazer um pouquinho diferente. Eu tenho aqui o nosso common, e aí o nosso common tem só o basic fixture até aqui, porém, eu vou colocar outras fixtures específicas também, como a fixture de vídeo, porque a gente vai utilizar ela na application também. O que a gente acabou fazendo nas outras, foi tendo essa fixture common aqui, essa daqui, e aí ela tem, por exemplo, o nosso getExampleCacheMember, getValidName, porém, se a gente ver na domain, se eu vier aqui, por exemplo, na nossa CacheMember, a minha fixture tem algo bem parecido, getValidName, getRandom, getExampleCacheMember.

**[01:06]** Então, a intenção aqui é a gente reaproveitar esse código, mostrar como a gente poderia reaproveitar. Na verdade, lembrando também que esse reaproveitamento é uma maneira de acoplamento, porque agora aqueles dois testes, eles estão um pouco acoplados àquele componente que eles reaproveitaram. Então, uma alteração que um teste precisa fazer, mas se quebre algo do outro, começa já a precisar ir de uma gestão de dependências melhor. Então, às vezes fazer separado também é super bom. A gente se preocupa muito em não repetir, não repetir o código, não repetir o self, mas, às vezes, o não repetir é uma maneira de a gente manter as coisas totalmente acopladas. Mas, aqui, eu vou trazer uma outra maneira que a gente poderia fazer, ok?

**[01:52]** Então, vamos lá, a gente tem o nosso application aqui, e aí a gente tem o nosso com. Eu poderia fazer aqui, então, fazer o seguinte, eu vou pegar o nosso vídeo aqui, e a gente tem a vídeo fixture, né, e eu vou criar a vídeo fixture base nesse local aqui, né. A gente tem aqui a vídeo test fixture, e vai ter a vídeo test fixture base. Então, vamos criar esse cara. Aqui é a nossa com. Vou criar aqui um fixtures. Na verdade... É, pode ser fixtures mesmo. Fixtures. E aqui a gente cria...

**[02:44]** Nossa common fixture base. Na verdade, vídeo common fixture... Vídeo test fixture base, pode ser vídeo test fixture base mesmo, ok? Pegar esse cara. Criamos... Esse cara pode ser interno, não tem importância. Só apagar esses carinhas aqui, achei que tivesse apagado. Remove necessary, beleza. Dá uma quebra de linha aqui. Vamos deixar esse cara interno mesmo, já que externo, ninguém externo vai utilizar, né. Ao menos não por enquanto, se precisar depois a gente altera. Ok, então, esse cara, ele vai ser abstrato também, né. Internal, abstract class, vídeo test class fixture. E agora, eu vou pegar lá o que a gente tem na nossa vídeo test fixture.

**[03:30]** E, na verdade, aqui eu vou aproveitar tudo o que está aqui. Pegar tudo isso aqui. E colocar tudo isso aqui na nossa classe base. Beleza. É, na verdade, faltam esses carinhas, vamos só pegar aqui. Pegar esse cara aqui. Colocar os outros. Colocar os aqui. Bom, acho que é isso. Esse carinha aqui também tem que ser da base fixture. Perfeito, tudo aqui.

**[04:21]** Vamos tirar aqui o que a gente não está usando. Certo. Ok. Agora, a gente volta aqui no nosso vídeo, vai no vídeo test. Na verdade, na fixture, né. E essa fixture, ao invés de herdar da base fixture, vai herdar da nossa vídeo test fixture base. E aí, a gente pode remover todo esse carinha daqui. Ok. Ainda assim, é legal a gente deixar as fixtures separadas. Ah, por que eu não posso usar direto a fixture base, então, lá, né. Ainda assim, é legal deixar separado, porque caso eu precise de algo que só esse teste aqui vai precisar e o outro não, aí eu deixo ele separadinho aqui. Ok.

**[05:06]** Eu estou reclamando da inconsistência na visibilidade. Ah, na verdade, né. Como eu vou herdar e herdar para ser público, esse carinha aí vai acabar tendo que ser público também. Mas, ok. Perfeito. Bom, ok, então. Agora, a gente já tem aqui o nosso carinha, né. E o nosso vídeo test fixture, agora, ele ficou vazio aqui, mas continua tudo ok. Vamos só rodar os testes para ver se continua mesmo tudo ok. Senão, vai acabar causando nenhum problema para ele. Espera só os testes aparecerem. Belezinha. A gente vem aqui nos nossos unit tests, vai ter a parte do vídeo aqui. Entity vídeo. E também vai ter o validation. Validation. Os variables que são carinhas novas que a gente criou, né. Acho que é isso, então.

**[05:51]** Vamos rodar esses caras e ver se está tudo certo. Aí, aí. Está buildando. Isso. Passando, então. Os testes continuam tudo ok. Perfeito. Então, vamos voltar lá para o nosso teste, né. Os testes da application. A gente já tem o vídeo. Nosso vídeo test fixture base aqui. E vamos criar o setup dos testes da application. Agora, vem aqui na application. A gente já criou o vídeo.

**[06:36]** Vamos lá. Add. E aqui a gente vai ter os use cases, né. Conforme a gente tem aqui. Mas, a gente vai criar um base. Na verdade, aqui a gente vai acabar não criando esse common base aqui. Porque esse cara, ele já é o que a gente criou ali. Então, a gente não precisa dele por enquanto. Ok. Aqui a gente não precisa criar esse base. A gente já vai direto, então, para criar o nosso create video, né. Vamos lá, então. Vai adicionar uma pastinha. Essa pastinha vai ser a create video. Ok. E aí dentro, a gente vai seguir igual. A gente vai ter o create video test, né. E aqui a gente vai ter o create video test. A gente vai ter o create video test, né. E aqui a gente até criou um data test generator. Mas, a gente não precisa, né. Gerar assim, randomicamente. Se precisar, também, né. A gente gera. Mas, como cada vez que a gente rodar já vai gerar dados randomes.

**[07:23]** A gente não precisa gerar uma amostra de dados aqui. A primeiro momento, pelo menos. Ok. Se conforme a gente for desenvolvendo. E no decorrer aí da manutenção do projeto. A gente vê que está tendo problemas. Ou está, enfim. Está indo bugs, alguma coisa. A gente cria um, né. Um data generator ali. E gera, pelo menos, umas 20 amostras diferentes. Para sempre, para os testes. Mas, por enquanto. Acho que está tranquilo aqui. A critério da gente só fazer os testes básicos aqui. Que a gente precisa. Ok. Bom, então. Vamos criar, né. O nosso create video test. Senão, é clássico. A gente vai começar pelo create video, né. O use case que a gente vai fazer primeiro. Então. Create. Video. Test. Ok.

**[08:11]** E também, create video test fixture. Vamos lá. Adicionar. Nova classe. Create. Video. Test. Fixture. Ok. Vamos ver o que a gente vai usar. Quebrar essa linha. Ok. Aqui, a gente já pode colocar public. Public. Class. Create video test. Ok. Esse é o teste. Tá. Vamos lá na fixer. Porque a fixer vai tomar um pouco de tempo demais. Apagar essa garaguinha toda aqui. Dar descarinha para baixo. Vamos segurar aqui um public. Class.

**[08:56]** Create video test fixer. Ok. E aqui a gente já traz. A nossa video. Fixer. Video test fixer base, na verdade, né. A gente já traz dela. Por enquanto, a gente vai precisar só do que realmente atalhe nela. Mas, a gente vai precisar também, né. Da fixer collection. Então, eu vou vir aqui e criar exatamente. Uma fixer collection desse cara. Então, vai ser um public. Create video test fixer collection. Ela vai implementar aí. Fixer. Collection. Vai receber esse cara aqui. Que é a nossa fixer ali embaixo, na verdade. Sabe o que eu esqueci aqui, né.

**[09:42]** Public class. Ok. Fixer collection. A gente tem que puxar. Opa. É collection fixer. Collection fixer. A gente puxou dois aqui juntos. Já tá ali. Então, aqui em cima. Eu acabo fazendo. Essa daqui é uma collection definition. Collection definition, né. E name of. Name of. Da nossa. Create video test fixer. Ok. Eu quebro esse cara. E beleza. Ah, deixa eu só dar um zoom, né. Perdão. Acho que o zoom não estava dos mais legais. Agora que eu reparei. Mas, beleza. Então, aqui. Ok. Eu botei a minha fixer. E aí, também.

**[10:27]** Na minha. Collection de fixer. Ok. Então, bora aqui no create video test. E aqui, agora, a gente vai fazer. Que esse cara vai receber a collection. Collection. Name of da fixer. Name of. Da fixer. E já sabe que a gente vai receber essa fixer. Então, vem aqui. Vai ser um. Private. Video only. Vai ser a nossa fixer. Fixer. Ok. E aqui no nosso. A gente pode criar um. Constructor. Extract class. Na verdade. Generate constructor. Gerar com a fixer mesmo. Aqui a gente gera com.

**[11:13]** Com a expression mesmo. E belezinha. E bom. Aqui, pelo menos a. A base, né. Para os nossos testes. Para iniciar, né. A fixer. O teste. A gente já criou aqui também. A nossa common. Aqui com. Nosso video test fixer. Ok. Para conseguir reaproveitar. Tanto nos testes do domínio. Quanto nos testes da aplicação. Então, acho que está. Tudo certinho. Só confirmar que está. Buildando. E aí. Na próxima aula. A gente parte. De fato, né. Para testar. De fato. Para escrever o nosso primeiro teste. Beleza. E bom. Muito obrigado. Por estar comigo. Até a próxima aula.

---

← [Introdução ao capitulo](../m16-videos-use-cases/f336-m16-a01-introducao-ao-capitulo.md) · [Iniciando os testes do Create Video](../m16-videos-use-cases/f336-m16-a03-iniciando-os-testes-do-create-video.md) →
