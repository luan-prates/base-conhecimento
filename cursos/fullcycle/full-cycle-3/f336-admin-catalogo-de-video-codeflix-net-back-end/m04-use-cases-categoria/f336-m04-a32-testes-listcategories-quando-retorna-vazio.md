---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 32
titulo: "Testes ListCategories quando retorna vazio"
duracao: "05:11"
status: transcrita
conteudo_id: 7779
video_id: "c4e0217c-4e6f-4e8e-bb77-d2e4a24072e6"
temas: []
---

# Testes ListCategories quando retorna vazio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [Implementando valores default no ListCategoriesInput](../m04-use-cases-categoria/f336-m04-a31-implementando-valores-default-no.md) · [Refactoring das fixtures](../m04-use-cases-categoria/f336-m04-a33-refactoring-das-fixtures.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E bom, nessa aula aqui a gente vai fazer o nosso último teste. Na última aula a gente fez o nosso teste ali do input com os valores de full, que eu não preciso passar todos os parâmetros para o input, para que me retorne uma listagem, eu utilizei os valores de full para a gente não precisar ficar sempre passando todos os parâmetros. E bom, nessa aula a gente vai falar sobre a listagem vazia, que é outro ponto que a gente comentou na última aula também. Quando a listagem for vazia, nós teremos que o nosso output do use case nos retorne vazio, ou seja, quando o repositório não encontrar nenhum item que demete para aquela consulta, ele vai retornar um output search vazio. E o nosso repositório, por sua vez, vai nos retornar um list category de output com itens vazios.

**[00:46]** A gente não quer receber um extraction, não quer receber outra coisa, a gente quer receber o output search mesmo sem itens ali. Então é isso que a gente vai testar agora, vamos fazer esse carinha retornar vazio de fato. Inclusive, se estiver tudo ok, ele já está fazendo isso até, não precisa da gente alterar nada, mas a gente vai fazer esse teste para garantir que está fazendo e que sempre vai continuar. Então aqui eu vou pôr list OK WHEN EMPTY. Bom, não sei se ele teria um nome mais expressivo, mas é que ele tem que estar realmente mesmo quando estiver vazio, mesmo quando não retornar os itens. O nosso mock, ele está retornando aqui o nosso output repository search, que retorna o category list example. Inclusive, a gente não precisa mais dessa lista, porque agora a lista vai ser vazia, então não precisamos mais desse cara.

**[01:36]** E esse carinha aqui, a gente pode tirar esse cara e fazer um new list category. E aí, a gente também tem um carinha aqui que a gente pode estar usando, que ele já vai virar um read-only, que é o EXTREAD-ONLY. Então, se a gente quiser, a gente pode fazer assim, ele já vai virar uma listagem read-only e a gente nem precisa usar aquele cache, mas também fica na hora do critério. O cache aceita fazer um cache de list, porque uma lista read-only é um subset da lista. Bom, perfeito então. Aqui o random, o total na verdade agora é zero, já que não trouxe nada, vai retornar o total zero em uma lista vazia.

**[02:28]** Então, perfeito. Aqui no nosso assert, eu já não vou fazer esse assert aqui, porque eu não vou ter itens para validar em um por um. Esse HEAVY COUNT, eu preciso verificar se o HEAVY COUNT é zero. E bom, o TOTAL, eu também tenho que verificar se o TOTAL que ele colocou ali é zero. Beleza, o currentPage e o perPage é o que foi passado por parâmetro, então está tranquilo, mas o TOTAL e o item tem que confirmar se é zero. No nosso repositório, eu continuo verificando se ele fez o search, passando todos os parâmetros que a gente passou lá no input e continua tudo ok. Então, é isso aqui o nosso teste para ver se ele continua listando. Vamos ver aqui. Então, list when empty. Perfeito, listando também.

**[03:21]** Se a gente rodar todos os testes, está tudo ok. Tudo passando aí, tudo rodando. Belezinha. E bom, fechamos então o nosso último use case. O nosso list categories, que era o último use case relacionado à categoria que a gente estava fazendo. E nas próximas aulas a gente vai encerrar. Tem alguns refactorings aqui nas fixtures que eu gostaria de fazer, então a próxima aula vai ser um refactoring nas fixtures. Apenas mostrando, pelo menos é uma maneira como eu faço. Também pode acontecer de você já ir fazendo um reuso desde o início das fixtures. Mas eu gosto de primeiro focar somente na nossa implementação, sem focar tanto no reuso dos testes. Mas claro, o reuso dos testes é super importante. Agora que já fiz todas as fixtures, já fica fácil bater o olho em todas as fixtures.

**[04:11]** Ver o que é a intersecção, o que faz sentido unificar em um lugar comum. E aí a gente usa o polimorfismo para trazer uma classe base que implementa esses caras que são mais genéricos. E fecha as fixtures, os métodos específicos, somente para o que é específico de cada use case. É o que a gente vai fazer na próxima aula. Bom, mas de maneira geral, os use cases a gente fechou. Na próxima aula a gente faz esse refactoring rápido nas fixtures. Aí também fechamos os testes das fixtures. E então a gente parte para a nossa camada de infra, que aí realmente vai envolver... Realmente a gente lidar, porque até aqui a gente usou tudo mocado. Os nossos use cases chamam repositórios mocados. Mas a partir das próximas aulas a gente vai mudar isso. A gente vai realmente implementar lá o nosso repositório.

**[04:58]** A gente vai começar com os testes de integração. Vai realmente ver esses use cases indo até um banco. Então vai ser bem legal mesmo. Beleza? E bom, te vejo na próxima aula. Obrigadão por estar aqui. Abração, hein? Até lá.

---

← [Implementando valores default no ListCategoriesInput](../m04-use-cases-categoria/f336-m04-a31-implementando-valores-default-no.md) · [Refactoring das fixtures](../m04-use-cases-categoria/f336-m04-a33-refactoring-das-fixtures.md) →
