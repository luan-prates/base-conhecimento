---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 1
titulo: "Boas vindas ao módulo de agregado de genre"
duracao: "02:10"
status: transcrita
conteudo_id: 8637
video_id: "db2a649e-51c8-4fbe-93c0-2ec47f2cd5f3"
temas: []
---

# Boas vindas ao módulo de agregado de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Testes de regressão manual com postman](../m09-testes-e2e-de-categoria/f330-m09-a08-testes-de-regressao-manual-com-postman.md) · [Testes unitários da nova entidade de genre](../m10-entidade-genre/f330-m10-a02-testes-unitarios-da-nova-entidade-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e eu gostaria de dar boas-vindas a vocês para o novo módulo de entidade de Genra, que seria de gênero, né. E nos módulos passados, a gente já fez toda a nossa camadinha aqui dessa cebola maravilhosa passando por, desde o domain, a entidade, depois a criação da camada de application, que são os casos de uso, depois a camada de infraestrutura e por último a camada de interfaces, né, que a gente criou uma web interface, uma REST API. E agora a gente vai voltar de novo para a camada lá de dentro, que é a de domínio, para trabalhar no domínio de gênero, né, o nosso agregado de gênero. Ele é um agregado muito especial, porque ele vai ter o primeiro relacionamento importante, que é um relacionamento de N para N com as categorias, né, então um gênero não necessariamente precisa ter uma categoria para existir, né, ele é um agregado, mas ele pode se relacionar com várias categorias, assim como uma categoria pode se relacionar com vários gêneros, né, então é N para N.

**[01:23]** Esse é um relacionamento bem legal, a gente vai começar a ter esse tipo de coisa com esse mapeamento, né, no Hybrid e vai ser muito bacana, porque vocês vão ver as melhores maneiras de mapear o mapeamento N para N com o Hybrid e não vamos mexer em nada do que existe de categoria, né, só o gênero vai ter ciência, através da tela de gênero que a gente vai fazer essa associação, né, e além disso, o que mais que o gênero vai ter, né, vai ter um nome, vai ter o comportamento de ativar e desativar, a parte de auditoria, né, que seriam as datas de criação, atualização e deleção, assim como a categoria, e a gente vai validar também que o nome não pode ser nulo ou nem branco, né, então é isso, sejam bem-vindos ao módulo, vejo vocês na próxima aula.

---

← [Testes de regressão manual com postman](../m09-testes-e2e-de-categoria/f330-m09-a08-testes-de-regressao-manual-com-postman.md) · [Testes unitários da nova entidade de genre](../m10-entidade-genre/f330-m10-a02-testes-unitarios-da-nova-entidade-de-genre.md) →
