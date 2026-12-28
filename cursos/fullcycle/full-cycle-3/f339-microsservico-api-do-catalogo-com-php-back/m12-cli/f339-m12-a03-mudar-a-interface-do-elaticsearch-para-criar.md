---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CLI"
aula: 3
titulo: "Mudar a interface do elaticsearch para criar índices"
duracao: "02:27"
status: transcrita
conteudo_id: 11215
video_id: "96480317-4db3-452b-b84b-f818698d8521"
temas: []
---

# Mudar a interface do elaticsearch para criar índices

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CLI](f339-m12-cli.md)

← [Exportar dados do elasticsearch para a base de testes](../m12-cli/f339-m12-a02-exportar-dados-do-elasticsearch-para-a-base-de.md) · [Importar dados da base de testes para o elasticsearch](../m12-cli/f339-m12-a04-importar-dados-da-base-de-testes-para-o.md) →

## Transcrição

**[00:00]** agora antes de fazer o nosso comando que vai importar dados do que a gente tem nossa base de teste aqui pro Elasticsearch, o que a gente precisa antes disso é preparar para fazer isso. Hoje por exemplo nossa interface é aquela Elastic Client Interface, esse cara aqui ó, que tem apenas o search que procura eu vou criar uma nova implementação dele, que vai ser um por exemplo um WaitIndex, para criar um novo index que não existe ainda e nesse cara aqui o que eu vou receber? O nome do index e mais um array com os dados, chamar de body e a opção de refresh, que é a implementação do próprio package que tem, que é do tipo boolean beleza vou deixá-lo com o valor de true, que é para atualizar os dados, para fazer o refresh dos dados Qual a vez que a gente implementa esse cara na interface, agora que a gente vai implementar essa interface vai dar um erro porque não tem esse método WaitIndex ainda então vamos lá criar esse método WaitIndex, para criar um novo index dentro do Elasticsearch o que a gente tem aqui dentro de app, nossos drivers, podemos chamar de adapter também Elasticsearch driver, deixa ele estar dando um erro, porque não tem o nosso método WaitIndex e agora a gente implementa de acordo com o pacote, lembrando que na documentação desse pacote que a gente utilizou, esse cara aqui, ele tem como que faz isso basicamente a gente faz um this, find, se não me engano é index, é isso mesmo? é e aqui no index a gente passa esses valores, um array com todos os parâmetros

**[01:44]** então o primeiro parâmetro aqui é um adaski do nosso array é index, o nome do index é esse nome aqui o segundo é um refresh a gente passa o nosso refresh e por último a gente passa um body é isso que ele precisa para criar um novo índice, perfeito e se eventualmente um dia eu trocar esse nosso driver, ou seja, trocar esse nosso pacote simplesmente implementa essa interface e tem esses dois métodos, só isso e nada mais então está feito e agora basta simplesmente utilizar

---

← [Exportar dados do elasticsearch para a base de testes](../m12-cli/f339-m12-a02-exportar-dados-do-elasticsearch-para-a-base-de.md) · [Importar dados da base de testes para o elasticsearch](../m12-cli/f339-m12-a04-importar-dados-da-base-de-testes-para-o.md) →
