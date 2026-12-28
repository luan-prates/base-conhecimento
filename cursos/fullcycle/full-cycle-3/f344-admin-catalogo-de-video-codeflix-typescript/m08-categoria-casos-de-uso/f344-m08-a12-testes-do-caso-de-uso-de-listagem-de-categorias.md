---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 12
titulo: "Testes do caso de uso de listagem de categorias"
duracao: "04:03"
status: transcrita
conteudo_id: 11568
video_id: "c3c1d95a-109b-499f-8857-ee5e85763d0f"
temas: []
---

# Testes do caso de uso de listagem de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Caso de uso de listagem de categorias](../m08-categoria-casos-de-uso/f344-m08-a11-caso-de-uso-de-listagem-de-categorias.md) · [Desafio - Cobertura de testes Typescript e Casos de uso de categoria](../m08-categoria-casos-de-uso/f344-m08-a13-desafio-cobertura-de-testes-typescript-e-casos-de.md) →

## Transcrição

**[00:00]** Continuando a acessar aqui o nosso CodeFlix, assistindo o catálogo, para a gente poder fechar os nossos casos de uso. Agora vamos ver os testes da listagem, é a mesma dinâmica que a gente já viu com os outros casos de uso, então, bora lá. Eu já trouxe aqui os testes, tanto o de unidade quanto o de integração. Então, olhando aqui para o nosso caso de uso, nós temos o Execute, que inicia os parâmetros de busca, passa para o Execute, os parâmetros de busca passam para o repositório e depois gera o Output. Então, logo de cara, ali no teste de unidade, a gente poderia testar isso aqui de forma separada, não interessa se é privado, se é bem simples no JavaScript. É interessante ver se isso aqui está funcionando.

**[00:46]** E testar as variações dos parâmetros aqui, vendo os resultados. A gente pode testar isso tanto na unidade mais na integração para ver de fato ali se o que está acontecendo lá no SQLite é o que a gente espera de fato. Então, temos aqui o nosso teste, que vai iniciar o caso de uso, vai receber o repositório em memória. Aí tem o ToOutput, a gente passa um vazio de itens aqui. A gente vai ver o quê como resposta aqui no nosso Output. A gente vai ter um total com o entityPage1, como ali em cima, perPage2, lastPage1, e itens vazios.

**[01:33]** Agora, se eu passar uma entidade qualquer, que poderíamos usar também o TestDataBuilder, aí ele tem que, na verdade, serializar... Não posso falar serializar, porque a gente vai ter esse conceito lá com o controller, mas ele vai forçar ali a entidade a virar um CategoryOutput. Então, a gente pode até usar dessa forma aqui. Eu usei dessa forma aqui, porque tem outros testes para frente que a gente vai acabar querendo ver se resultou de um CategoryOutputMapper, mas daria para a gente poder fazer só a chamada diretamente aqui dentro do próprio array. Mas isso também é uma forma elegante passando a própria assinatura da função.

**[02:19]** Aí depois a gente vai fazendo aquela mesma lógica, porque não tem nenhuma lógica em si ali no caso de uso, a gente acaba passando para o repositório. Então, eu quero ver a saída quando a gente não está passando nada para o nosso input de dados ali da busca. Então, se eu fizer aqui uma categoria com a outra, ele tem que retornar ela com a ordem reversa com os devidos dados. É aquele mesmo teste que a gente já viu lá com o repositório. Já no caso de teste de integração, vai ser a mesma dinâmica, mas aqui a gente não está focado em testes de unidade. Até eu não fiz aqui, mas a gente poderia ter feito um SpyOn, se chama o método search.

**[03:09]** A gente se preocupa mais com esse comportamento primordial ali das linhas. Aqui no caso da integração, a gente vai fazer as variações. E sempre quando a gente quiser ver o resultado, usa ali o CategoryOutputMapper para poder fazer a avaliação aqui, porque quando eu tenho esse output, a gente vai ter o resultado esperado, mas a entidade em si eu não vou ter, eu vou ter apenas o output dela. Então, está aqui concluídos os nossos casos de uso. São crudes, não são difíceis de fazer, mas a gente ainda vai fazer algumas mudanças aqui, pensando agora em um nível mais maduro de lidar com essa questão toda do domínio.

**[03:55]** Mas isso fica para os próximos capítulos, pessoal. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Caso de uso de listagem de categorias](../m08-categoria-casos-de-uso/f344-m08-a11-caso-de-uso-de-listagem-de-categorias.md) · [Desafio - Cobertura de testes Typescript e Casos de uso de categoria](../m08-categoria-casos-de-uso/f344-m08-a13-desafio-cobertura-de-testes-typescript-e-casos-de.md) →
