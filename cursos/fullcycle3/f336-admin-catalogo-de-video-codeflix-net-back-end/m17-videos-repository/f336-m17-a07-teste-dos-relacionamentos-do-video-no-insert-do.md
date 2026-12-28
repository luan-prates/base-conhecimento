---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 7
titulo: "Teste dos relacionamentos do vídeo no insert do repositório de vídeo - Parte 2"
duracao: "04:21"
status: transcrita
conteudo_id: 10292
video_id: "8e6b871f-3b7b-4bf1-b793-1d22099fcdf1"
temas: []
---

# Teste dos relacionamentos do vídeo no insert do repositório de vídeo - Parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Teste dos relacionamentos do vídeo no insert do repositório de vídeo - Parte 1](../m17-videos-repository/f336-m17-a06-teste-dos-relacionamentos-do-video-no-insert-do.md) · [Implementando os relacionamentos no VideoRepository](../m17-videos-repository/f336-m17-a08-implementando-os-relacionamentos-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aqui a gente vai dar continuidade ainda na última aula. A gente fez toda essa parte aqui dos objetos aqui, adicionar a fábrica, adicionar a nossa amostra de dados aí para testar os relacionamentos. E agora a gente vai de fato fazer a searching aqui dos relacionamentos. A searching vai ser bem legal porque lembra, né? Esse vídeo aqui são IDs apenas, né? Ele vai fazer aqui com os IDs. A gente não vai trazer o objeto aqui, né? Eles são uma lista de IDs. Então, bom. Primeiro aqui, os gêneros, né? Eles should be equivalent to...

**[00:46]** E aí equivalente ao quê? Eu vou pegar os nossos gêneros que a gente virou aqui, né? Vou pegar os gêneros. Eu vou dar um select nesse cara. Select. E aí aqui vai ter o gênero, né? Gênero. Gênero ID, né? Vou mapear para o ID, né? E aí é isso, né? Não precisa nem dar um utilístico. Enfim, então gêneros, né? Deve ser equivalente ao gênero. Select gênero, gênero. E pega o ID aqui. Então, ele vai verificar se os IDs de gênero que vieram é o equivalente ao que a gente mapeou aqui. Somente para pegar os IDs do gênero ali. Aqui também a gente vai fazer a mesma coisa, né?

**[01:31]** Na categories, a gente vai pegar categories. Categories. Na verdade, é isso aqui, né? Mas aqui é o shouldBeEquivalent. ShouldBeEquivalentTo. Beleza. Mesma coisa. E aqui a mesma coisa. Vamos ver se o compiler vai ajudar. ShouldBeEquivalentTo. E aí ele já pegou os cached members aqui. Belezinha. Só que aí também é outra coisa, né? A gente também tem que confirmar aqui. A gente pode... ShouldDbVideoId. Não precisamos verificar o ID não. Mas vai ser dbvideo. Nosso gêneros. Gêneros, gêneros.

**[02:18]** ShouldHeadCount igual a gêneros count. Aqui a gente tem que verificar, né? Primeiro, só para ficar mais fácil, a gente verifica se está batendo a contagem. Se não está batendo, bom, já tem algo errado aí, né? Esse count aqui é um método. Beleza. E aí aqui a gente faz a mesma coisa só para o categories. dbcategories. ShouldHeadCount. Categories count. Beleza. E aí a gente faz exatamente a mesma coisa para o cached members também. Belezinha. Então aqui... dbvideo. Gêneros. ShouldHeadCount. Gêneros count. dbcategories. ShouldHeadCount. E shouldHeadCount. Beleza. Aqui a gente está testando as contagens se está batendo e também depois a gente verifica.

**[03:05]** O beacon shoe, né? Ele vai pegar todos os ID's que estão dentro desse gênero e vai verificar se está batendo com os ID's que vão vir aqui do nosso teste. Belezinha? Bom, vamos ver aqui. Acho que então é isso. É só pegar as duas aqui, né? Esse cara também eu preciso chamar ele de, na verdade, um search with relations. Belezinha. Criou aqui a amostra de dados, inseriu e no final está testando. Se a gente vier aqui no nosso teste, esse cara aqui, vamos rodar os dois para garantir que está tudo ok. Só que o primeiro vai passar, né? Com certeza ele já estava passando. E o segundo não vai passar, né? A gente não implementou nada. Então não tem código de introdução.

**[03:50]** Provavelmente ele vai já quebrar e falar que é zero, né? Beleza, é isso mesmo. A gente não salvou para ver algo diferente de zero. Então, na próxima aula, a gente parte para fazer a criação do fluxo de salvar. Na verdade, essa aula vai ficar até pequena, né? Apenas 4 minutos aí. Mas mais para a gente... Só para a gente terminar aqui. E na próxima aula a gente pega o contexto ali de fazer a implementação de fato inteira. Belezinha? Obrigado por estar comigo e até a próxima aula. Valeu. Abraço.

---

← [Teste dos relacionamentos do vídeo no insert do repositório de vídeo - Parte 1](../m17-videos-repository/f336-m17-a06-teste-dos-relacionamentos-do-video-no-insert-do.md) · [Implementando os relacionamentos no VideoRepository](../m17-videos-repository/f336-m17-a08-implementando-os-relacionamentos-no.md) →
