---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 1
titulo: "Boas-vindas ao módulo de usecases de genre"
duracao: "01:34"
status: transcrita
conteudo_id: 8700
video_id: "3456cd27-54f3-48ca-98a2-e3126f789aeb"
temas: []
---

# Boas-vindas ao módulo de usecases de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Criar a interface do gateway de genre](../m10-entidade-genre/f330-m10-a12-criar-a-interface-do-gateway-de-genre.md) · [Testes unitários do caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a02-testes-unitarios-do-caso-de-uso-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá, sempre bem-vindos a mais uma aula e bem-vindos ao nosso módulo de caso de uso de entidade, do nosso agregado de Genre, conhecido como gênero aqui em português. Então, bora lá, né? A gente vai começar aqui a parte dos casos de uso de gênero, a gente andou trabalhando na entidade no último módulo, agora a gente vai pra camada de fora aqui da nossa arquitetura limpa, que é a camada dos casos de uso, dentro do package Application, então Application Business Rules, e vamos fazer aqui, basicamente, o nosso cadastro, a edição, a deleção, a listagem e o find by ID, e o cadastro e a edição tem uma peculiaridade, que é que a gente tem um relacionamento, um relacionamento de N pra N com as categorias, então é um módulo que a gente ainda não vai ver tanta reflexão do desafio de mapeamento aqui nesse módulo, vai ficar pro próximo, que é o de infraestrutura, onde a gente mais vê isso, mas, de qualquer forma, tem algumas coisas a mais que a gente vai precisar fazer pra deixar compliance, pra fazer isso funcionar, como, por exemplo, adicionar um novo método no gateway de categoria, pra fazer as validações necessárias. Então é isso, espero que vocês estejam ansiosos como eu, e vamos para o código.

---

← [Criar a interface do gateway de genre](../m10-entidade-genre/f330-m10-a12-criar-a-interface-do-gateway-de-genre.md) · [Testes unitários do caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a02-testes-unitarios-do-caso-de-uso-de-criacao-de.md) →
