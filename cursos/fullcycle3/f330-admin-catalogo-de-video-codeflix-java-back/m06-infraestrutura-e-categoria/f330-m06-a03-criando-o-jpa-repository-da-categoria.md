---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 3
titulo: "Criando o jpa repository da categoria"
duracao: "04:16"
status: transcrita
conteudo_id: 8418
video_id: "1e267a00-c563-4918-bd78-9b23ae368222"
temas: []
---

# Criando o jpa repository da categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Criando as migrations da entidade categoria](../m06-infraestrutura-e-categoria/f330-m06-a02-criando-as-migrations-da-entidade-categoria.md) · [Criando a implementação do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a04-criando-a-implementacao-do-gateway-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. Na aula passada a gente criou as migrations, então agora a gente vai criar o nosso repositório do Spring Data JPA, que é basicamente o cara que a gente vai utilizar, a interface que o Spring cria uma implementação dinamicamente e que a gente vai utilizar para de fato se comunicar com o banco de dados, ou seja, para persistir uma informação, obter uma informação, atualizar, deletar, todo o crude. Então vamos lá, o package de infraestrutura, nessa altura do campeonato você já deve saber que tudo que é framework e persistência e essas camadas ficam em infraestrutura. Então vamos lá no source, main, java, category, no package persistence, a gente vai criar aqui uma interface chamada category-repository.

**[00:56]** Esse cara ele vai estender do jpa-repository e esse jpa-repository recebe dois tipos aqui com base em generics. O primeiro é a entidade que ele vai utilizar, jpa-entity, e o segundo é o tipo da propriedade, que é o tipo da propriedade id, que no caso é uma string. Então, beleza, esse cara já está pronto para a gente utilizar e começar a criar as implementações, a gente até pode fazer um teste aqui e criando um bin apenas para a gente testar, que é o seguinte, a gente vai criar aqui um bin público, application runner e runner, e ele vai receber o nosso repository e ele vai retornar args e beleza.

**[02:02]** Então aqui esse método vai ser chamado depois que o Spring subir o contexto inteiro e ele vai passar para a gente aqui o nosso repository e aqui a gente pode testar, por exemplo, a gente pode chamar um findall para ver o que retorna e ele vai provavelmente retornar vazio. A gente pode criar uma nova categoria aqui, new category, filmes, a descrição vai ser nula e ativo true, a gente pode assinar uma variável filmes, deixa eu colapsar aqui, e a gente pode persistir esse cara, então category jpa-entity.from filmes e ele vai persistir.

**[02:47]** Vamos colocar aqui o save and flush e depois a gente vê no banco os dados desse cara, depois a gente até pode pôr um delete all para que tudo seja apagado do banco. Então se a gente botar a nossa aplicação aqui com o modo debug, ele vai subir, esse cara ele vai cair aqui, porque o Spring vai executar esse runner depois de estar tudo de pé. Vamos lá, show de bola, caiu aqui, ele vai cair no findall e ele vai retornar vazio, porque a gente ainda não tem nada infelizmente, vai persistir, então se a gente for lá no banco aqui agora, já estamos vendo esse cara, ele já está se comunicando e a gente vai dar um delete all aqui, porque a gente não quer essa informação no banco de dados.

**[03:42]** E a gente sabe que agora está funcionando, a gente já consegue manipular, persistir e obter informação através da interface do Spring e da JPA, que o Spring cria dinamicamente. A implementação é esse cara aqui, simplejparepository, esse cara é quem é a implementação por detrás dos panos e agora já está pronto para a gente dar o nosso próximo passo, que é começar a criar a implementação do nosso gateway e juntar todas as peças do quebra-cabeça. Então vejo vocês na próxima aula.

---

← [Criando as migrations da entidade categoria](../m06-infraestrutura-e-categoria/f330-m06-a02-criando-as-migrations-da-entidade-categoria.md) · [Criando a implementação do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a04-criando-a-implementacao-do-gateway-de-categoria.md) →
