---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 1
titulo: "Introdução aos repositórios"
duracao: "06:51"
status: transcrita
conteudo_id: 11498
video_id: "9d18fbd3-babf-47a8-87e2-8103e83e9ef9"
temas: []
---

# Introdução aos repositórios

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Desafio - Criando projeto e entidade Categoria - Administração do Catálogo de vídeo com TypeScript » Criando projeto e entidade Categoria](../m04-categoria-entidade/f344-m04-a18-desafio-criando-projeto-e-entidade-categoria.md) · [Criando interface para repositórios](../m05-categoria-repositorio/f344-m05-a02-criando-interface-para-repositorios.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando essa saga aqui no nosso CodeFix, vamos se juntar ao catálogo. A gente terminou a criação da entidade de categoria, agora vamos começar a falar sobre repositórios, porque, de alguma forma ou de outra, a gente vai pegar essas entidades e salvar nos bancos de dados. Então, o que a gente tem que ficar ligado em relação a esses repositórios é que repositório se tornou um conceito muito amplo. Ele é usado em diversos lugares, e esses conceitos, normalmente, não significam a mesma coisa. Então, esse repositório que você usa no seu URM, por exemplo, tem lá no micro-URM repositório, no type-URM também tem repositório, no SQLite também tem conceito de repositório, esse repositório não é o mesmo repositório do Domain Design.

**[00:56]** Mas, no final das contas, o repositório acabou se tornando um conceito que vai ser uma camada que vai lidar com uma entidade. Mas a diferença em relação ao DDD é que os repositórios do DDD lidam com as entidades do DDD, ou seja, uma entidade que tem dados e comportamento, uma entidade que tem uma modelagem rica. Na verdade, os repositórios são criados a partir de agregados, categoria é um agregado, mas a gente vai chegar ainda nesse conceito aqui no curso. Mas, a princípio, a gente sempre vai ter um repositório para cada agregado. Para a entidade, a gente não tem. Então, apesar de a gente não ter chegado ainda nesse conceito de agregado, a gente vai criar esse repositório para a categoria, mas lá na frente ele vai ser um agregado, a gente vai entender o porquê.

**[01:49]** Então, vamos fazer aqui o seguinte, pessoal. A gente vai ter aqui um... Vamos acabar criando um category repository.ts e o que a gente vai acabar criando aqui vai ser uma interface. Por quê? A gente não sabe quem vai querer implementar o repositório, como vai ser implementado. Então, a gente vai criar aqui um category repository e a gente vai criando os métodos. Por exemplo, eu tenho lá o insert, eu recebo sempre a minha entidade. Ah, eu quero fazer um find também, eu vou retornar a minha coleção de entidades.

**[02:49]** O repositório do DDD não fica fragmentando isso. Então, se eu vou fazer alguma coisa, eu passo a entidade. Se eu vou retornar alguma coisa, eu lido com aquela entidade específica. O Venom fala no livro vermelho que, eventualmente, a gente precisa passar aqui como parâmetros outras coisas que não sejam entidade, por exemplo, para poder fazer um filtro, aí eu posso trabalhar com objetos de valores, tudo bem. Mas use objetos de valores, porque eles são auto-validados, ele tem a imutabilidade, são fáceis de testar. Às vezes, também, um repositório pode retornar algo que não seja necessariamente a entidade ou o agregado. Se eu tiver um método para poder contar quantas categorias tem, então eu devolvo um número.

**[03:38]** Então, não tem esse radicalismo, esse... Essa visão que a gente tem que sempre trabalhar somente com a entidade. Para as operações convencionais de CRUD que a gente está acostumado a fazer, sim, a gente vai trabalhar sempre com a entidade, com o agregado. Mas envolve outras necessidades também no repositório, como contar, como fazer outras determinadas operações. Aí você devolve, às vezes, um objeto de valor aqui. Você devolve um valor puro, não tem problema.

**[04:24]** Cuidado com isso. O que não pode ter dentro do seu repositório vai ser o changeName. Isso que normalmente nos ORMs tem. Isso aqui é regra de negócio. Isso não é método de repositório. Repositório está preocupado apenas com uma questão que é armazenamento, que é storage. E não é armazenamento necessariamente em banco de dados. Eu posso ter um repositório que armazena a minha categoria num arquivo, num XML, no Excel. A questão que o repositório vai cuidar de recuperar desse storage e de mandar para lá. Mas ele só preocupa com armazenamento. Qualquer regra de negócio fica dentro da entidade. Por isso que tem essa separação.

**[05:10]** Às vezes eu vejo algumas pessoas confundindo. Aí você vai colocando o seu changeName. Fazer a venda aqui, sei lá, fazer a venda. Não, você só vai salvar o estado da venda. Você só tem a preocupação, de fato, aquela preocupação estrita do CRUD. Ela está aqui, que a gente já está mais que careca de saber, mais que careca de fazer CRUD. Isso vai ficar bem claro também na hora que a gente fizer os casos de uso. Essa separação do uso do repositório para poder recuperar e armazenar. E o uso da regra de negócio. Então, a gente vai acabar tendo aqui o nosso repositório. Vamos pensar que esse repositório aqui vai poder ser implementado de várias formas.

**[05:57]** Ele pode ser em memória, que a gente vai ter essa implementação aqui também. Pelo SQLizer, que vai ser o carinha, o ORM que vai nos dar suporte aqui ao banco de dados. Então, por isso que ele vai ser uma interface que aqui no meu domínio eu não posso definir. Eu só vou definir o contrato do que tem que acontecer. E como isso também vai ser bem parecido com as outras entidades que a gente tem, com Cast Member, com gênero, com vídeo. Seria interessante ter um contrato mais abstrato, de alto nível, que todo mundo implementa. E se cada um tiver as suas próprias necessidades, acaba-se implementando aqui um método XPTO específico para categoria ou para vídeo. Mas um contrato abstrato nos ajuda já a ter um padrão para poder trabalhar com todos os nossos repositórios. Então, vamos começar a trabalhar aqui no nosso módulo de repositório.

**[06:46]** Uma nova saga aqui no nosso módulo. É isso aí. E até a próxima.

---

← [Desafio - Criando projeto e entidade Categoria - Administração do Catálogo de vídeo com TypeScript » Criando projeto e entidade Categoria](../m04-categoria-entidade/f344-m04-a18-desafio-criando-projeto-e-entidade-categoria.md) · [Criando interface para repositórios](../m05-categoria-repositorio/f344-m05-a02-criando-interface-para-repositorios.md) →
