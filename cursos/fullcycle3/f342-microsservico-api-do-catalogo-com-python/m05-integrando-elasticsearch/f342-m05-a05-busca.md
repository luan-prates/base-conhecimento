---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Integrando Elasticsearch"
aula: 5
titulo: "Busca"
duracao: "05:35"
status: transcrita
conteudo_id: 14945
video_id: "30422ed6-87b2-443d-96a8-15e222541bce"
temas: []
---

# Busca

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Integrando Elasticsearch](f342-m05-integrando-elasticsearch.md)

← [Paginação](../m05-integrando-elasticsearch/f342-m05-a04-paginacao.md) · [Teste de integração](../m05-integrando-elasticsearch/f342-m05-a06-teste-de-integracao.md) →

## Transcrição

**[00:00]** Vamos lá, pessoal. Agora a gente vai implementar a função de busca, mas não só essa busca que a gente implementou aqui, que só está trazendo todos os elementos. A gente quer a função de busca que, por exemplo, eu passe uma palavra para o meu repositório e ele retorne todas as categorias que tem aquela palavra, ou no nome, ou na descrição. Então, para isso, eu vou copiar mais uma vez aqui um dos casos de teste que eu já tinha escrito, só o nome dele pelo menos. mais uma vez aqui um dos casos de teste que eu já tinha escrito, só o nome dele pelo menos, então esse aqui é só o padrão que é basicamente quando eu passar um termo de busca ele vai me retornar todas as entidades que tem um match que encontram de certa forma esse termo, seja no nome ou seja na descrição delas, tá bom? Então pra isso, vamos implementar aqui juntos rapidinho, a gente dá essa formatação, que até hoje eu não sei porque o PyCharm faz isso, quando a gente coloca, dá um enter ali, eu vou querer o populated ES, beleza?

**[00:50]** E vou querer aqui o category, o move category e o series category. Eu acho que são só essas três coisas que eu preciso, precisar de mais alguma audição depois. Então eu tenho um repositório já populado com esses dois elementos, ok? E o que eu quero fazer aqui? Eu quero o seguinte, eu vou fazer um repositório igual a lastSearchCategoryRepository, igual eu tinha feito antes, tá bom? Um cliente que é o populated. E agora eu vou fazer um search por search igual a filme, por exemplo. Por que filme? Porque se eu olhar movie category, o nome dela é filme, tá bom? Então, estou aqui, filme, igual a movie category. Eu espero que retorne apenas ela, ok? Deixa eu ver o que ele está dando.

**[01:36]** Ah, faltou uma search. A search aqui. Então, eu vou fazer essa busca, digamos, aqui. E é claro que vai falhar, por quê? Porque retornou duas coisas. Porque lá no nosso repositório, a gente não está implementando nenhuma funcionalidade de consulta. E dessa vez, como a sintaxe é um pouquinho mais chata, eu vou copiar e colar, tá bom? E deixa eu pegar aqui. Mais uma vez, vai ser no nosso body, e vai ser o novo atributo, o query. E mais uma vez, você pode olhar na documentação do Elasticsearch pra ver todas as opções de consulta, porque mais uma vez, o forte do Elasticsearch é exatamente consulta em documentos. Então, você pode ver o que você pode fazer, buscas diferentes, tudo mais, vários campos. Mas basicamente, o que a gente tá fazendo aqui, a gente tá dizendo que eu quero fazer uma consulta e essa cláusula tem que ser verdadeira.

**[02:27]** Para ela ser verdadeira, ela precisa que essa parte aqui seja verdadeira. Eu estou fazendo multimatch, porque eu quero fazer um match em vários campos, tá bom? E aí eu passo essa search finalmente, que é o meu termo aqui. Então, por exemplo, aqui é onde iria estar, por exemplo, a minha string filme, ok? Então eu passo essa search aqui e eu estou buscando ela em dois campos, tanto no name quanto no description. E aí, mais uma vez, a gente faz aquele if search, se não, eu dou um match all. Só porque, caso eu não passe a search, eu estou buscando tudo no meu banco de dados. Tudo o Elasticsearch. Não estou fazendo nenhum tipo de filtro aqui. Então, com essa sintaxe agora, a gente já tem a implementação da nossa busca nesses dois campos da nossa entidade Category. Então, deixa eu voltar aqui e agora eu vou rodar e você vai ver que agora a gente vai ter apenas a Category cadê? Ah, o nosso teste passou porque agora tem só o Move Category.

**[03:20]** E, por exemplo, se você quiser testar outras buscas, aqui você pode ver que, olha, ripple.search, se eu buscar agora por categoria, que eu acho que ambas têm, vamos verificar aqui, categoria de filmes, categoria de séries, olha que legal. Se eu buscar por categoria, vamos voltar aqui embaixo no nosso teste, você vai ver que isso vai ser igual a movie category e series category, olha só. Falhou, vamos ver por quê. Ah, tá. Porque a ordem, mais uma vez, a ordem importa aqui, né? Então, vamos fazer aquele esquema de colocar sort por sortableFields.name e direction igual sortDirection.ascendente, ok? E tentando formatar aqui, vamos deixar assim só pra ficar mais claro o que está acontecendo então agora eu estou fazendo uma busca pelo nome pelo nome ou pela palavra pelo termo categoria e ele encontra essa palavra tanto na descrição de movie quanto na descrição de categoria de filme, então eu posso rodar esse teste agora e você vai ver que meu teste passou mesmo com essas duas assertions.

**[04:26]** Ok? Então, bem simples assim. A implementação é um pouquinho chata por causa dessa sintaxe. Tem que olhar na documentação direitinho do Elasticsearch como fazer. Mas, no nosso caso, como a gente está fazendo uma busca simples, o que importa para a gente aqui é dizer em quais campos a gente vai fazer essa busca. Inclusive, quando a gente for implementar ela para outras entidades, por exemplo, gênero, cast member, a gente também tem que dizer em quais campos a gente quer buscar esse termo. E com isso a gente termina essas funcionalidades de paginação, ordenação e busca aqui do nosso repositório. Nas notas da aula 5.5, a gente tem outros casos de teste que eu recomendo que você dê uma olhada neles e tente implementar antes de olhar a minha implementação, tá bom? Eu acho que é legal você mesmo ter essa chance de tentar implementando, tentar coisas diferentes, colocar mais exemplos aqui, mais documentos no nosso banco de dados de teste.

**[05:16]** Eu recomendo você testar, por exemplo, questões de ser case sensitive ou insensitive, ou seja, ignorar ou não ignorar letras maiúsculas e minúsculas. Ou seja, fazer seus testes para que a sua busca funcione como você quer. Como você acha que faz sentido aqui. E com isso a gente finaliza essa aula e eu espero vocês na próxima.

---

← [Paginação](../m05-integrando-elasticsearch/f342-m05-a04-paginacao.md) · [Teste de integração](../m05-integrando-elasticsearch/f342-m05-a06-teste-de-integracao.md) →
