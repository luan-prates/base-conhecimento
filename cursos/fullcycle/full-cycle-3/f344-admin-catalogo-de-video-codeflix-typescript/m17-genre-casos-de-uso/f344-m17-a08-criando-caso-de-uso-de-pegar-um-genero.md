---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 8
titulo: "Criando caso de uso de pegar um gênero"
duracao: "04:05"
status: transcrita
conteudo_id: 11901
video_id: "3672a52a-9c72-4c0d-a646-54b899b04e33"
temas: []
---

# Criando caso de uso de pegar um gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Criando caso de uso de atualização de genre](../m17-genre-casos-de-uso/f344-m17-a07-criando-caso-de-uso-de-atualizacao-de-genre.md) · [Criando caso de uso de listagem de gêneros](../m17-genre-casos-de-uso/f344-m17-a09-criando-caso-de-uso-de-listagem-de-generos.md) →

## Transcrição

**[00:00]** Salve, Devs, beleza? Continuamos a nossa saga aqui no nosso CodeFlix, nosso divino do catálogo. Agora, vamos para o caso de uso de pegar um Genebra, que é muito simples, não tem nenhuma diferença em relação ao que a gente já fez ali de categoria. Então, bora lá para o VSCode, para a gente poder fechar esse caso de uso. Nós vamos receber aqui os dois repositórios, porque para poder consolidar ali o output, precisamos ter os dados mais completos de categoria. Então, mesmo o FindById, né? E aqui, até aproveitando uma discussão que normalmente acaba acontecendo, poxa, mas eu estou olhando para os meus casos de uso e essa linha aqui está idêntica. Então, eu tenho duplicação de código.

**[00:49]** E aí, o Uncle Bob fala de dois tipos de duplicação, a acidental e a intencional. Para poder tranquilizar o nosso coração. Essas duplicações que estão acontecendo aqui, justamente porque nós estamos delegando essas lógicas ao repositório, não tem nenhuma duplicação aqui de lógica, de coisas que estão sendo feitas. A gente está pegando o trecho de código, copiando entre os casos de uso. Não, eu só estou usando o repositório. Então, é uma duplicação acidental, ela, no momento, os casos de uso estão compartilhando essas linhas de código, mas como são intenções diferentes de usuário, a tendência é que elas mudem com o tempo, mas também se elas não mudarem, não tem problema nenhum.

**[01:39]** Porque a gente justamente está com a lógica dentro do próprio repositório. O problema é se a gente fizesse aqui linhas de código, mais linhas de código, para poder fazer essa consulta, então, a gente vai ter que mudar as linhas de código. Para poder fazer essa consulta, imagina só, por exemplo, chamaria aqui um serviço de database, colocaria carry, o pior caso, porque, às vezes, eu posso estar trabalhando com modelo não purista, mas se eu fizesse isso aqui e fosse duplicando entre os repositórios, isso, sim, é uma duplicação intencional, que vai fazer com que depois, quando um mude, você vai ter que mudar em todos os lugares, aumentando a chance de bugs, dificultando a refatoração do seu código.

**[02:32]** Vou voltar aqui até o ponto do comentário, porque está tudo certinho. E aí, se eu não quiser fazer essa duplicação, eu posso trabalhar com aquele modelo que eu já falei do CQS. Os dois casos de uso de consulta, que é esse lá o de listagem consolidar os dados, ou da exclusão não tem retorno, os updates e da criação retornariam apenas o ID. Então, na verdade, nem teria duplicação mais, enfim. Então, fique aí à vontade para poder fazer essas implementações, mas o importante é saber, diferenciar, saber as variedades de formas que a gente poderia resolver esses problemas.

**[03:17]** Então, pessoal, feito isso aqui, vamos para os testes, eu não vou encerrar a aula. A gente tem o ID do gênero, consulta se existe ou não retorno ou erro, consolida a saída. Aí tem o teste de unidade, que apenas a gente vai envolver o relacionamento, e ver se ele está colocando as duas categorias envolvidas, e o caso do índice SPEC de integração, que vai usar o banco de dados. Aí não tem o use-of-work envolvido. Nesse caso aqui não tem use-of-work, não tem necessidade nenhuma, a gente não tem operação para poder manter a consistência, só mesmo a consulta. Então, agora sim estamos com a consulta pronta, vamos evoluir nossa saga, é isso aí, e até a próxima.

---

← [Criando caso de uso de atualização de genre](../m17-genre-casos-de-uso/f344-m17-a07-criando-caso-de-uso-de-atualizacao-de-genre.md) · [Criando caso de uso de listagem de gêneros](../m17-genre-casos-de-uso/f344-m17-a09-criando-caso-de-uso-de-listagem-de-generos.md) →
