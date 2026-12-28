---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 4
titulo: "Caso de uso de edição de categoria"
duracao: "04:21"
status: transcrita
conteudo_id: 11560
video_id: "5f1024f5-cc83-4960-b237-be741b486f8f"
temas: []
---

# Caso de uso de edição de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Testes do caso de uso de criação de categoria](../m08-categoria-casos-de-uso/f344-m08-a03-testes-do-caso-de-uso-de-criacao-de-categoria.md) · [Testes do caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a05-testes-do-caso-de-uso-de-edicao-de-categoria.md) →

## Transcrição

**[00:00]** Continuamos a acessar aqui o nosso CodeFlip, o nosso admin do catálogo. Próximo caso de uso que nós vamos desenvolver vai ser o de atualização. Ele não tem muita diferença de criação, apenas pelos quesitos, que a gente pode atualizar de forma flexível em todos os campos. Eles não vão ser obrigatórios. Eu tenho que passar o ID no input e se a categoria não existir, vou ter que passar o ID no input. Vai ter que lançar um erro de Not Found para as camadas mais exteriores que estão utilizando o caso de uso. Sejam notificados que essa categoria não existe. No caso do API, vai acabar resultando lá no 404. Então, bora dar uma olhada no código.

**[00:45]** Eu já trouxe aqui o código. Não tem nem por que a gente desenvolver isso do zero. Então, a mesma dinâmica, a gente vai ter o Update Category Use Case. Ele está juntinho aqui com o de criação, que vai implementar o nosso Use Case. Recebe o repositório. Então, o input é diferente do de criação, porque todas as propriedades são facultativas, porque aí eu posso atualizar somente o que realmente precisa ser atualizado. Mas o ID é o único que é obrigatório. No Output, vai ser a mesma coisa do de criação. Tem todos os dados ali. Então, a primeira coisa que eu faço quando eu inicio aqui é gerar o UUID para que eu possa fazer o Find.

**[01:38]** Então, aqui ele vai retornar um NULL. Inclusive, até seria bom que a gente estivesse aqui no contrato. Ele está como NULL aqui. Mas engraçado que ele não está aparecendo. O que é que pode ser NULL? O que é que eu tenho um E ou NULL? Bom, mas fica a questão de tipo. Se eu não tiver a categoria, ele vai lançar o erro ali. Beleza, eu não processo mais nada. Daqui para baixo, nós temos um código para poder ter essa flexibilidade. Eu vou analisar cada campo. Ah, eu tenho o nome? Aqui eu nem usei o if, dá para usar a operação lógica.

**[02:27]** Se eu tiver algo no name, eu faço change name. Agora, o caso da descrição, como ela pode ser... Não precisa ser necessariamente passada. Eu tenho que tomar cuidado aqui, porque... Eu tenho que analisar se ela está presente dentro do input. Para poder fazer alguma coisa, para não fazer uma mudança. Ao contrário do name, porque se eu tiver alguma coisa, o name, se eu tiver, passei alguma coisa, eu mudo. Agora, o description, eu tenho que tomar cuidado. Somente se eu tiver um description igual a undefined, igual a NULL, que foi passado, a gente vai preferir trabalhar com NULL, beleza.

**[03:19]** Então, ele está presente. Agora, se eu tiver um input que não tem nada, aí eu não mexo. Para o caso do isActive, é bom fazer dois ifs, porque às vezes pode ter um undefined nele também. E aí, eu não vou fazer nada. Mas olha como que o caso de uso, ele orquestra, ele organizou a nossa operação. Isso aqui está mostrando claramente que os campos só vão ser atualizados se eles forem realmente passados. E, no final das contas, faça o update e retorna-se os dados. Então, a mesma coisa que a gente já viu do caso de uso com apenas algumas variações. Utilizando aqui apenas programação mesmo para poder descrever a nossa necessidade. Então, isso aqui caberia perfeitamente lá no patch do verbo rest para fazer a atualização de forma parcial.

**[04:12]** Maravilha, pessoal. Então, na próxima aula, nós vamos olhar o teste de unidade e também de integração. Vamos seguir nossa saga. É isso aí e até a próxima.

---

← [Testes do caso de uso de criação de categoria](../m08-categoria-casos-de-uso/f344-m08-a03-testes-do-caso-de-uso-de-criacao-de-categoria.md) · [Testes do caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a05-testes-do-caso-de-uso-de-edicao-de-categoria.md) →
