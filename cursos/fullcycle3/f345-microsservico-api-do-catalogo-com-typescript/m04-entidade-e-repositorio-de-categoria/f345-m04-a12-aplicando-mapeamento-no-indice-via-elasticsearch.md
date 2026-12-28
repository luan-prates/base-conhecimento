---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Entidade e repositório de Categoria"
aula: 12
titulo: "Aplicando mapeamento no índice via elasticsearch-js"
duracao: "03:21"
status: transcrita
conteudo_id: 13782
video_id: "87ed469a-2778-4b79-9919-d9376ed21371"
temas: []
---

# Aplicando mapeamento no índice via elasticsearch-js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Entidade e repositório de Categoria](f345-m04-entidade-e-repositorio-de-categoria.md)

← [Criando operação de inserir Categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a11-criando-operacao-de-inserir-categorias.md) · [Construindo todas as consultas do repositório de categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a13-construindo-todas-as-consultas-do-repositorio-de.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos essa saga aqui, a nossa API do catálogo. Agora vamos aplicar o mapa ali no índice dos testes, porque é importante, antes de a gente começar a fazer as operações de consulta no repositório, para não ter surpresas. A gente está falando que o mapeamento é importante para já definir os tipos dos dados e assim não ter nenhuma discrepância, nenhum comportamento inesperado na hora da gente trabalhar com a recuperação desses registros principalmente. Então, bora aqui para o código, isso vai ser algo bem simples. A gente poderia fazer um put ali passando o mapeamento, mas com o Elasticsearch.js se torna muito simples. Elasticsearch.js, se torna muito simples. Acessa-se a parte de índices, put mapping, ele vai fazer um put de fato.

**[00:54]** Qual é o índice que eu quero passar e o mapeamento nós já temos, já está feito anteriormente. Então, fica dessa forma, depois do índice ser criado, então são duas operações diferentes, e depois também a gente ter excluído lá em cima. Então vamos rodar aqui com o debug e nós vamos... eu posso até pesquisar aqui mais rápido. Depois de ele ter criado o índice aqui em cima, aí tem a operação de mapping. Então eu vou fazer um put para o nome do índice, barra mapping. Tem esse underscore índice aqui. A gente já viu ele outras vezes. E aí se passa ali no BOR todo o mapeamento com properties. Pode ter outras coisas também. Inclusive, a gente pode colocar o número de registros base, que eu acho que o search vai retornar. Porque vamos supor que você tenha um bilhão de registros base que o Elasticsearch vai retornar, porque vamos supor que você tem um bilhão de registros, você não vai retornar um bilhão na consulta.

**[01:50]** Então, você pode colocar 50 registros por forma padrão, a gente tem como fazer várias outras coisas além desses campinhos aqui. E aí, ele colocou aqui o Acknowledge Got True, que significa que ele reconheceu a operação que deu certo. É a forma que ele usa quando ele não tem que retornar nada. Então, nós já temos o nosso mapeamento feito. Nós podemos agora brincar com as consultas de forma mais confiável, sem ter nenhuma surpresa. Acontece também, não só surpresa, mas dependendo de como você espera que as informações sejam armazenadas, na hora que você monta a consulta, igual a gente tem a consulta, a gente fez uma consulta básica aqui para poder pegar registros com o GET.

**[02:40]** Na verdade, nem tem uma consulta avançada. Mas quando você começa a trabalhar com o método search, você não define o mapeamento, dependendo de como o Elasticsearch está armazenando as informações, você vai tentar fazer a busca ali e ele vai começar a te apontar problemas na forma que você está delimitando essa busca. Olha, você passou esse dado aqui, mas ele não é compatível com o tipo de dado que está armazenado lá. Então, esse mapeamento é essencial para que a gente normalize esses dados da forma que a gente espera. Show de bola, pessoal. Então, vamos seguindo a nossa saga. Na próxima aula, a gente vai mandar ver com as consultas. É isso aí. E até a próxima.

---

← [Criando operação de inserir Categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a11-criando-operacao-de-inserir-categorias.md) · [Construindo todas as consultas do repositório de categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a13-construindo-todas-as-consultas-do-repositorio-de.md) →
