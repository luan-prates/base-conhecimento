---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 31
titulo: "Falando sobre as alterações dos contratos"
duracao: "06:40"
status: transcrita
conteudo_id: 8191
video_id: "0912310c-906f-41e7-95a5-6b120415d9ff"
temas: []
---

# Falando sobre as alterações dos contratos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Corrigindo endpoint update](../m06-api-interface-adapters/f336-m06-a30-corrigindo-endpoint-update.md) · [Fazendo um teste com contrato snake case](../m06-api-interface-adapters/f336-m06-a32-fazendo-um-teste-com-contrato-snake-case.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E bom, nessa aula aqui a gente vai falar um pouco sobre os contratos da nossa API, né? A gente vê aqui no Categories, por exemplo, a gente vê aqui que o contrato, né, está esperando que venha aqui o camel case, né, começa com minúsculo e aí maiúsculo separado das palavras, né, name, description, isActive. A gente tem aqui alguns contratos também do retorno, belezinha. Então, a gente vai falar um pouco sobre os contratos, né. É uma situação que acontece bastante, né, no mercado, né. A gente está criando uma API para um front que já existe, né. Inclusive é o que está acontecendo mesmo no curso, né. O nosso front aqui já existia de versões passadas do curso Full Cycle, né. Full Cycle 2, Full Cycle 1. Essa aqui, enquanto eu gravo aqui, é a versão 3, né.

**[00:45]** É a versão aí que a gente está trazendo bastante coisa legal. Então, o nosso contrato já existia, né. E ele foi feito lá no princípio com o Laravel. E o Laravel, ele tem algumas aplicações diferentes, né. Esse createJet, por exemplo, ele não seria assim. Ele seguiria sniff case, né. O sniff case, ele separa por underline as palavras. Não seria separado assim por camel case. Aqui também, né, o isActive seria separado por underline. Então, o nosso front hoje, ele está mandando por underline. A gente pode pensar, poxa, a gente está em um empreendedor, a gente poderia falar para o front, cara, faz de novo aí. Mas digamos aqui que na nossa situação hipotética, a gente decidiu por, poxa, não, o front continua como ele está e a gente vai fazer o back e conversar com o front do jeito que ele está, né.

**[01:34]** Essas divergências de contrato poderiam ser resolvidas no BFH da vida também, no API Gateway ali na frente fazendo a transformação, né. Mas no nosso caso, a gente vai colocar aqui no nosso front mesmo que é para demonstrar a flexibilidade que a gente tem e como isso tudo que a gente vai alterar, vai alterar somente a camada de application ali. Somente aquela camada de interface adapter, somente a parte ali dos endpoints do controller e a gente vai isolar todo o resto para trás. Então, vai ser legal a gente fazer isso, né. Então, um ponto é esse, né. O isActive não é mais isActive, né. Ele vai ser isUnderlineActive. É, vai ser isActive, mas não vai ser camel case. Vai ser sniff case. Ou seja, os nossos endpoints a gente vai ter que respeitar sniff case, não mais camel case como está hoje aqui. A gente vai ter que fazer essa adaptação, beleza?

**[02:20]** Bom, uma outra adaptação legal que a gente vai ter que fazer, deixa eu abrir aqui o meu VS Code para exemplificar também, vai ser esse carinha aqui. Deixa eu trazer aqui para a gente. Hoje, um exemplo de retorno é esse cara que a gente já tem aqui atrás. Esse aqui é um retorno. Esse cara aqui, por exemplo. É um retorno, né. Ali é o nosso categórico. Porém, novamente, o que a gente tem hoje no front, e a gente vai ter que respeitar e vai ter que adaptar o nosso back a isso, é o retorno que bate ali no front, não vai ser o retorno que bate no front. O retorno que bate ali no front não vai ver assim o objeto direto. O retorno que vai bater no front, ele vai ver da seguinte maneira.

**[03:06]** A gente vai ter um deira. E esse deira que vai trazer o nosso objeto. E a gente também vai ter um outro cara que é um mera. E esse mera, ele vai ter dados, os metadados ali. Por exemplo, quando eu quero pegar uma categoria só, vai vir assim. Está tranquilo, uma categoria só vem assim. Não tem muito o que fazer. Mas digamos que eu vou pegar, na verdade eu dei um get ali, numa lista de categorias. Aí o que vai acontecer vai ser assim. Vai vir aqui. Deixa eu só colocar aqui no estilo JSON certinho. Vai vir aqui um total pages. E aí esse total pages vai ter lá, são as 20 páginas.

**[03:55]** Vai ter o current page. E aí vai ter aqui as 30 páginas. Na verdade eu estou na página que eu estou, décima. A décima página que eu estou. E aqui no deira, esse deira ele vem um array. E nesse array eu tenho meus objetos. Bom, acho que então ficou bem claro. E bom, quando eu não estou numa listagem, eu não tenho muito mera ainda, então posso tirar esse cara. Mas em algum momento eu posso ter, aí é só eu colocar. Então vai ser isso. A gente vai ter essas duas alterações aí a fazer. É o nosso ponto aí de final da API. Claro, depois ainda vai ter as outras agregações que a gente vai trazer.

**[04:42]** Mas aí a nossa API já vai estar redondinha, vai ser bem mais fácil. Mas é isso. Então a gente vai precisar dessas duas adaptações para a gente conversar com a nossa fonte atual. Novamente, em um ambiente ali, a gente faria o estudo. Ah, vale a pena mudar o front? Ah, vale a pena colocar um BFT para fazer essas transformações? Enfim, a gente poderia fazer esse estudo. Mas aqui, entre a gente aqui do Full Cycle, ficou decidido que a gente vai respeitar o front como ele é hoje e fazer o nosso serviço responder de acordo. E isso vai envolver alterações apenas ali na nossa interface adapters. Apenas ali na parte por fora, a parte dos endpoints. Então vai ser bem tranquilo. Então os dois pontos que a gente vai ter que proceder com adaptações na nossa API, vai ser... E novamente, eu trouxe isso agora justamente para a gente ver que a gente fez tudo ali e agora a gente vai só adaptar.

**[05:32]** Então vai ser bem fácil, não vai envolver muita coisa para a gente fazer. E bom, novamente então, as duas coisas são... Primeiro, não vai ser mais Cable Case, vai ser Snip Case. Inclusive ali embaixo eu já vou alterar também. Vai ser assim que a gente presenta. Active vai vir assim. Is Active, né? Algum filtro, enfim, tudo vai vir Snip Case. E aí a gente vai responder Snip Case também. Ok, até aí então. E bom, também a gente vai adaptar as nossas responsas para essa maneira. Usando um Data que vem dentro do Data. Quando eu busco uma categoria específica, vai vir dentro do Data. Quando eu busco uma estágio, vai vir Mera e Deira. O Mera vem os metadados e o Deira vem os dados de fato.

**[06:21]** Enfim, a gente vai ter essas adaptações. Uma adaptação é adicionar Mera e Deira. A segunda adaptação é Snip Case. Beleza? E aí a gente vai fazer as nossas próximas aulas para a gente fechar o design da nossa API e partir para os próximos agregados. Beleza? Espero que vocês tenham gostado. Obrigadão, abração e até a próxima aula. Valeu!

---

← [Corrigindo endpoint update](../m06-api-interface-adapters/f336-m06-a30-corrigindo-endpoint-update.md) · [Fazendo um teste com contrato snake case](../m06-api-interface-adapters/f336-m06-a32-fazendo-um-teste-com-contrato-snake-case.md) →
