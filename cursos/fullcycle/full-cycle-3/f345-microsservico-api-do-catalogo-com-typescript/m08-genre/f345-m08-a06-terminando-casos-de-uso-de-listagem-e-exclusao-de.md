---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Genre"
aula: 6
titulo: "Terminando casos de uso de listagem e exclusão de Genre"
duracao: "02:54"
status: transcrita
conteudo_id: 14818
video_id: "bdddef38-4041-48da-b62e-d8633b056657"
temas: []
---

# Terminando casos de uso de listagem e exclusão de Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Genre](f345-m08-genre.md)

← [Criando caso de uso de salvar Genre](../m08-genre/f345-m08-a05-criando-caso-de-uso-de-salvar-genre.md) · [Consequências de desnormalização e normalização de documentos no ES](../m08-genre/f345-m08-a07-consequencias-de-desnormalizacao-e-normalizacao.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Conte o nosso site, que é a nossa API do catálogo. Vamos terminar, então, os casos de uso restantes, que tem a da exclusão, a listagem de todos os gêneros, e a listagem de um gênero só. São casos de uso muito simples, que são linguagens de categoria, eu só quero ponderar aqui na aula o que eu fiz. Então, nós vamos ter para as listagens, a listagem de um gênero e de vários, o output vai ser apenas um categories e array com os dados na verdade aqui eu delete the data, vou até deixar, mas ele nem precisava também, tem aqui o meu mapeador para que eu possa fazer isso, então tenho aqui a captura de um gênero só, se não existir not found, caso contrário converte e a listagem de todos os gêneros.

**[00:48]** Nós vamos ter pelo menos, por enquanto, ali na... Na verdade não temos mesmo lá no front-end a parte que eu pesquiso o gênero, porque também são poucos apenas lá um combo box, então a gente lista todos os gêneros. Então já está aqui e a parte da exclusão também que não tem nada além. Então já tem os testes básicos aqui e aí a gente encerra essa parte pessoal. Encerramos aqui a parte do gênero mas vai ter uma questão em relação à exclusão da categoria que está relacionada com o gênero. E a gente vai lidar com isso e vai envolver uma operação ali no Elasticsearch e vai fazer sentido por conta que a gente fez aquele copy to no operamento lá do Elasticsearch a gente vai acrescentar algumas coisinhas bem legais e vai dar um entendimento de como a gente lida com essas situações, né?

**[01:48]** Porque eu tô num banco NoSQL, que na verdade até tem um tipo de relacionamento dentro do Elasticsearch, mas é um relacionamento que você pega, por exemplo, o gênero tá relacionado com uma categoria só, não tem esse relacionamento com vários ao mesmo tempo. É até difícil encontrar, às vezes, no Ciclo que tem, e tem no Ciclo que tem essa questão, mas o ponto é que é o tipo do armazenamento, a gente tem que saber lidar com ele, controlar, de fato, a consistência da transação, para que, de fato, a gente consiga evitar que eu faça uma operação de negócio e fique ali alguma coisa pela metade se alguma coisa falhar. Inclusive, isso é um problema porque em bancos tradicionais a gente tem aquele modo transacional que eu posso fazer rollback.

**[02:37]** No Elasticsearch não tem. Então, quando tem essa situação de mexer com vários documentos ao mesmo tempo, a gente vai ter que lidar com aquele script lá do Elasticsearch, mas a gente vai vendo isso nas próximas aulas, pessoal. Então, vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Criando caso de uso de salvar Genre](../m08-genre/f345-m08-a05-criando-caso-de-uso-de-salvar-genre.md) · [Consequências de desnormalização e normalização de documentos no ES](../m08-genre/f345-m08-a07-consequencias-de-desnormalizacao-e-normalizacao.md) →
