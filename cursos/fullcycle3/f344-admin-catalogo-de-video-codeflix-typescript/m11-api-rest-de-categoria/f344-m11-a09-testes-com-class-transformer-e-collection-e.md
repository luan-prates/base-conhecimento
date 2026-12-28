---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 9
titulo: "Testes com class transformer e collection e pagination presenter"
duracao: "04:51"
status: transcrita
conteudo_id: 11731
video_id: "87fcda48-eb59-4533-b1ca-e1ce6b1daa46"
temas: []
---

# Testes com class transformer e collection e pagination presenter

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando operação de listar categorias](../m11-api-rest-de-categoria/f344-m11-a08-criando-operacao-de-listar-categorias.md) · [Testes de unidade no controller de categoria](../m11-api-rest-de-categoria/f344-m11-a10-testes-de-unidade-no-controller-de-categoria.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continua a sua saga aqui no nosso Codeflip, nossa admin do catálogo. Nessa aula, eu quero mostrar para vocês um teste, na verdade, dois testes que a gente... Na verdade, é bom fazer testes ali naquele Collection Presenter e no Pagination Presenter, principalmente pela questão do Cluster Transformer, só para não ter nenhuma surpresa na hora de a gente trabalhar. Inclusive, até a gente não implementou o teste no próprio Categories Presenter, que também seria um bom teste, porque tem a parte do Transformer ali, a gente precisa ter certeza de que está funcionando, não precisa testar ele integrado com o controlador para ver se, de fato, está funcionando. Então, vamos dar uma olhadinha nesses testes?

**[00:45]** Primeira coisa, o nosso Pagination Presenter. Ele tem vários Transformers aqui. Na verdade, não tem muita lógica envolvida, então, eu poderia, primeiro, fazer um teste passando ali os valores, aferindo se os valores estão chegando realmente nas variáveis de forma correta. E aqui vem um teste também que a gente já vê que se eu passar, apesar de eu forçar que preciso receber as informações como inteiro, se eu passar uma String também, ele vai aceitar. Mas o teste mais valioso está aqui. Então, se eu passar 1, 2, 3, 4, os valores, usar o Instance To Plane, que, na verdade, aqui, quando eu uso o Instance To Plane, ele não vai converter para um JSON em texto.

**[01:39]** Ele vai converter para um objeto JavaScript puro. E aí, converter para um JSON é simples. Então, quando eu estou usando aqui, eu quero ver se eu tenho um objeto puro com os mesmos valores. Mas, se eu passar uma String, eu quero ver se todo mundo é inteiro. Então, esse teste aqui é indispensável de fazer. Até mesmo, às vezes, pode ter alguma configuração que está faltando do seu TypeScript, você deixou de ativar lá os decorators, etc. Então, esse teste aqui é muito importante. Então, vamos pegar aqui agora o teste do Collection. O Collection Presenter é uma classe abstrata. Então, eu não consigo instanciar diretamente. Nós usamos aquela mesma estratégia do stub para poder ter, pelo menos, um data com alguma coisa e poder fazer os testes.

**[02:33]** Então, eu passo aqui para o nosso stub. Quero testar aqui apenas as propriedades de paginação. Então, primeiro, na hora que eu faço um new nesse cara, eu quero ver se o Pagination Presenter foi criado certinho com as variáveis, que é muito importante. Então, eu avalio todas as variáveis. Como a variável é privada, a gente vai acessar dessa forma. E quero ver se o Mira acaba sendo igual ao Pagination Presenter, porque nós temos um método Mira que devolve esse cara. Beleza? Agora, a gente vai usar o InstanceToPlay.

**[03:18]** Então, no momento que eu tiver o meu Presenter, se eu fizer o InstanceToPlay, eu tenho que ter um Deira com os valores que já estão aqui, porque a variável está pública, ele vai acabar serializando, eu não coloquei nada nela. E o Mira com todas as informações. Como a gente está usando aqui o ToStrictEqual, então, eu avalio o objeto na íntegra. Eu sei aqui que não tem nenhuma informação que um XPTO da vida, até mesmo o Pagination Presenter, o perigo dele ser serializado, porque nós colocamos o Exclude nele. Aqui, né? Então, a gente já consegue ter esse comportamento validado. Se eu passar também ele a String, todos os valores vão ser inteiros.

**[04:06]** Vamos só fazer aqui o teste Watch, só para ver se está tudo ok. Então, olha só. Maravilha. Então, o teste também que seria legal de fazer, esse eu vou deixar como dever de casa para vocês, é justamente o teste aqui no Presenter. É um teste muito simples de fazer, um teste de unidade que vai ser basicamente fazer a avaliação dos valores sem ter nenhuma complexidade. Maravilha, pessoal. Então, agora a gente vai começar os testes em cima do controller para poder garantir que ele está funcionando. A gente vai ver a diversificação entre testes de unidade nele, de integração e depois do end-to-end para a gente poder fechar esse capítulo. Então, é isso aí e até a próxima.

---

← [Criando operação de listar categorias](../m11-api-rest-de-categoria/f344-m11-a08-criando-operacao-de-listar-categorias.md) · [Testes de unidade no controller de categoria](../m11-api-rest-de-categoria/f344-m11-a10-testes-de-unidade-no-controller-de-categoria.md) →
