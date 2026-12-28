---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Categoria"
aula: 1
titulo: "O que são as entidades?"
duracao: "04:42"
status: transcrita
conteudo_id: 7573
video_id: "d4b8efdb-31d9-4099-ad6e-14640e5f2386"
temas: []
---

# O que são as entidades?

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Categoria](f336-m03-dominio-categoria.md)

← [Código-fonte](../m02-codigo-fonte/f336-m02-a01-codigo-fonte.md) · [Inciando o teste e o ciclo do TDD (Criação)](../m03-dominio-categoria/f336-m03-a02-inciando-o-teste-e-o-ciclo-do-tdd-criacao.md) →

## Transcrição

**[00:00]** Fala pessoal, beleza? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. Bom, nessa aula a gente vai estar destartando a parte prática do nosso projeto. Seguimos com o projeto do Admin de Catálogo de Vídeos e agora a gente vai atacar o primeiro agregado do Admin de Catálogo de Vídeos. Do back-end do Admin do Catálogo de Vídeos, na verdade. E o primeiro agregado que a gente vai atacar vai ser a entidade categoria, né? A entidade e raiz de agregação categoria. Beleza? E vamos lá. Aqui, só para a gente estar se situando aí de onde vamos começar o projeto, a gente vai começar aqui nas entidades. Aqui, o que o Robert Marston chama de entidades, que até dá uma descrição breve de... É a Enterprise Business Rules, né? Falando bom português, isso são as regras de negócio. As regras de negócio estão nas entidades, né? As regras de aplicação, né? As regras de negócio de aplicação estão aqui nos use cases.

**[00:49]** Mas as regras de negócio estão na entidade. E se a gente ver, ela é o centro, né? Ela é tudo ali que está em volta dela. E até para a gente pensar também na questão da ordem de dependência, os devices, né? A web conhece os controllers, os controllers conhecem os use cases e os use cases conhecem as entidades. Porém, as entidades não podem conhecer nada para trás. A entidade ali, a bolinha mais do centro, nunca conhece as camadas mais externas, né? As bolinhas mais externas. Então, a entidade tem que ser totalmente independente, né? Ela não vai conhecer nada. E vai ser onde a gente vai estar colocando ali as nossas entidades, nossos agregados, nossos valuables, eventuais specifications, eventuais domain services que é necessário. Enfim, e até falando nisso, a gente já chega na nossa próxima parte aí, que é puxando um pouco do DDD, né?

**[01:37]** Se você viu ali, as entidades, né? A bolinha do centro ali são as entidades que estão onde a gente vai ter as regras de negócio. E isso nada mais é do que o domínio, né? Se a gente pensar também ali no livro do Eric Ivas ou no livro do Balberno, é o domínio. O domínio é onde a gente coloca as regras de negócio, né? A gente coloca tudo que é específico do negócio ali. Então, por que eu estou falando desses dois pontos? Porque a gente vai estar usando o pre-architecture e o DDD. Os dois encaixam perfeitamente, ok? E, bom, ali na bolinha de entidades, na verdade, a gente não vai ter só entidades. Vai ter valuables, como eu falei, eventuais domain services, eventuais specifications, enfim, a declaração ali, né? Interfaces dos repositórios, enfim, vai estar tudo ali, beleza? Então, a gente vai estar encaixando o DDD e o pre-architecture ali tranquilamente e da maneira mais legal possível, ok?

**[02:25]** E aqui eu trouxe um overview dos agregados que a gente tem de maneira geral aí no admin do catálogo de vídeos, que é categorias, gêneros, membros de elenco e os vídeos, né, para frente disso. Então, a gente vai estar atacando o nosso primeiro caminho, que é categorias. Depois a gente vai para cada um deles, beleza? E, bom, aqui eu trouxe aqui para a gente ver o que a gente vai estar fazendo também, né? A categoria, mas o que a categoria tem? Vamos dizer que na nossa situação hipotética aqui, né, a gente conversando lá com o PO, com o PM e etc., ele trouxe para a gente que, ah, da categoria, o que é relevante para o negócio, o que é relevante para a nossa modelagem no sistema aqui, tem que ser o que é relevante para o negócio, a nossa modelagem segue o que é relevante para o negócio? É, o nome da categoria, a descrição, eles querem ativar e desativar as categorias, eles também querem, em alguns momentos, saber quando foi criada uma categoria.

**[03:16]** Então, isso aqui vai acabar se traduzindo nas nossas propriedades das categorias, no que ela vai ter, ok? E, bom, digamos aí, na nossa situação hipotética também, que ali o designer de produto, junto com o PM ali, fizeram um discovery e trouxeram para a gente algumas regras ali, né? Digamos que o nome da categoria tem que ter no máximo 255 caracteres, porque isso, acima disso, já atrapalha as vendas e etc, né? E também o nome tem que ter no mínimo 3 caracteres, porque senão não fica suficientemente expressivo ali para saber que filme que é, né? O nome tem que pelo menos ter alguma coisa um pouco mais expressiva, só hipoteticamente mesmo, né? Só para a gente ter regrinhas aí. E também a descrição, né? A descrição vai ter no máximo 10 em 1 caracteres, não vai passar disso também por algum motivo de negócio, ok?

**[04:02]** E, bom, eu trouxe aqui esses pontos porque num cenário real vai ser isso, né? Deve ser isso no seu dia a dia. O PO, o PM ou a pessoa responsável ali pelo sistema que está à frente, né, do produto, vai te trazer essas informações, né? O que é importante para o negócio, quais são as regras que você tem que modelar, enfim. E o que é importante para o negócio e as regras do negócio é isso que a gente vai modelar, beleza? Pensando em DDD, em Architecture, é olhando para o negócio que a gente trabalha. Então, a gente vai ver aqui o que eles querem, quais são as regras que a gente vai ter que obedecer e a gente vai modelar isso aí no nosso software, beleza? E, bom, é isso que eu tinha para essa primeira aula. Espero vocês na próxima aí que vai ser muito massa, muito massa mesmo. Bora botar a mão na massa. Abraço também. Até a próxima aula.

---

← [Código-fonte](../m02-codigo-fonte/f336-m02-a01-codigo-fonte.md) · [Inciando o teste e o ciclo do TDD (Criação)](../m03-dominio-categoria/f336-m03-a02-inciando-o-teste-e-o-ciclo-do-tdd-criacao.md) →
