---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 9
titulo: "Testando o find all retornando vários registros"
duracao: "05:53"
status: transcrita
conteudo_id: 13094
video_id: "5edebf23-3ed7-469a-851c-e903615bd33a"
temas: []
---

# Testando o find all retornando vários registros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testando o find all retornando vazio](../m09-camada-de-infra-de-planos/f340-m09-a08-testando-o-find-all-retornando-vazio.md) · [Validar o retorno do tipo dos items do array](../m09-camada-de-infra-de-planos/f340-m09-a10-validar-o-retorno-do-tipo-dos-items-do-array.md) →

## Transcrição

**[00:00]** Então, continuando aqui, agora o que a gente vai fazer? Nós vamos fazer um segundo cenário, onde vai ter registros, então o que eu vou fazer? Eu vou, CodeReturn, Array, uma rede de entidades de planos. Basicamente, agora eu vou persistir alguns valores, então para isso eu pego aqui o nosso Model, um Factor, Create, assim vai criar um único registro, no caso eu quero que crie vários. Um Count, e retornar 10, está ótimo, não vai ser tão pesado o teste aqui, se fosse 1000, poderia. Até mesmo porque esse final a gente tem que tomar bastante cuidado para utilizar ele, porque como vai retornar todos os registros, então pode pesar o que retorna, então tem que usar com moderação.

**[00:48]** Se tiver muito registro, tem ali o nosso paginate. Beleza, então aqui agora eu espero que esse cara aqui, vou fazer um Count, um Count desse cara tem que ser igual a 10, a mesma quantidade de registros que a gente teve ali. Então vamos dar um teste aqui para ver, tem um erro aqui, vamos ver porque entender aqui. Certo, dando um erro. Não deu nem o nosso Expect, dando um erro lá no próprio repositor.

**[01:33]** O argumento aqui precisa de um Model Plano, mas recebeu um Array. Veja que agora que tem registros, deu um erro. Por que? Porque aqui eu converti para Array. E aqui eu estou falando que o tipo é Moda, então eu posso simplesmente não trabalhar com tipo. Vai dar problema, porque aqui no nosso convert, eu preciso passar o próprio Model. Então o ArrayMap para esse caso aqui não funcionar, eu poderia utilizar um ForEach? Vamos pensar que outra forma que a gente pode fazer. Aqui eu tenho o próprio Map. Vamos ver como o Map vai dar certo.

**[02:24]** Vou ver isso aqui. Deixa eu dar uma acidentada nesse código, quebrar um pouco aqui. Beleza, agora sim eu vou dar um Map, passar no Model, agora sim eu tenho um Model e retorno isso. Já falhou até o nosso teste do Empty lá também, então já deu uma bagunçada legal. Aqui tem Map, certo? Vou dar um DD nesse cara para a gente ver o que tem aqui. Vamos isolar esse cara aqui só para ficar mais fácil de entender.

**[03:11]** Aqui eu tenho o nosso Carry, de Response. Vamos declarar o nosso Response, recebe a Carry. Por enquanto tem essa forma aqui. E agora eu faço um Return do Map. E agora eu dou um DD nisso aqui, para ver o que exatamente está retornando independente do cenário. De novo. Retornou um Array vazio ali, maravilha. Agora eu vou rodar apenas esse teste aqui, então vou colocar um On, para ver quando eu tenho registros o que acontece. Não se esqueça depois de tirar esse On, você vai ter dor de cabeça.

**[03:57]** E quando eu tenho registro, está retornando aqui os nossos itens bonitinhos, olha só que legal. O grande ponto é estar retornando os itens dentro de aItems. Então está retornando uma Collection. Então já sei o que a gente vai fazer. Basta simplesmente converter esse cara daqui, para o Array. Agora é um Array, um Array de plano, muito bom, bonitinho. E para quando eu não tiver o registro, eu removo o nosso On, para dar o teste de cima também.

**[04:43]** Vamos ver. Olha só, um Array vazio. Simplesmente faltou este detalhe. O que a gente corrigiu? Basicamente faltou aqui um ToArray. ResponseMap, e aqui a gente converte no final do Map, coloca um ToArray. Eu removo o nosso cd. E é isso. Passou perfeitamente. Então veja agora com dados e sem dados, funcionou. Então a gente fez um Refactor aqui que ficou bem legal. Beleza? Então é isso que a gente precisa. No nosso próximo teste a gente vai validar aqui a ordem.

**[05:29]** E aqui vamos deixar com ordem. Eu digo qual coluna que eu vou ordenar. Por exemplo, pelo nome. E aqui eu passo o nosso ORDER BY. Vou dar o teste de novo, veja se não quebrou nada. Perfeito. Então a gente já está ordenando aqui também. É isso aí, e bora continuar.

---

← [Testando o find all retornando vazio](../m09-camada-de-infra-de-planos/f340-m09-a08-testando-o-find-all-retornando-vazio.md) · [Validar o retorno do tipo dos items do array](../m09-camada-de-infra-de-planos/f340-m09-a10-validar-o-retorno-do-tipo-dos-items-do-array.md) →
