---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 5
titulo: "Interface do repositório de Gênero"
duracao: "03:49"
status: transcrita
conteudo_id: 12010
video_id: "6c5d25e7-257c-4fb6-98e9-ca7adff6916b"
temas: []
---

# Interface do repositório de Gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Criação da entidade Gênero](../m09-agregado-de-genero/f337-m09-a04-criacao-da-entidade-genero.md) · [Criação das Fixtures para os use cases de Gênero](../m09-agregado-de-genero/f337-m09-a06-criacao-das-fixtures-para-os-use-cases-de-genero.md) →

## Transcrição

**[00:00]** Olá seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós iremos criar a interface do nosso repositório de gênero tá que é a única coisa que na verdade nos falta aqui para finalizar a parte de gênero na camada de domínio então vamos lá vamos adicionar uma nova interface dentro da pasta repositórios o nome dessa interface será iGenryRepository e nós teremos aqui três operações SaveGenry, DeleteGenry e SearchGenry que são exatamente as operações definidas na nossa interface base aqui na nossa iRepository a única coisa que nós precisamos fazer é definir aqui iRepository de Genry e eu acabei colocando aqui uma classe né então vamos definir aqui interface e beleza já temos aqui a interface do nosso repositório porém eu gostaria de fazer um ajuste na entidade de categoria porque lembra que eu falei pra você que nós vamos salvar cada gênero com todas as categorias relacionadas àquele gênero em um único documento lá no Elasticsearch?

**[01:03]** bom cada uma dessas categorias relacionadas conterá simplesmente as propriedades id e name porém se nós olharmos aqui olharmos na entidade categoria nós veremos que Description é uma propriedade obrigatória nós podemos passar em input porém nós não podemos passar em NULL, nós poderíamos manter essa validação dessa forma criar um construtor onde nós receberemos simplesmente o id e o name e passar uma Description vazia porém eu acho que faz mais sentido nós removermos essa validação tá, caso a gente receba nulo a gente vai considerar essa propriedade como nula não precisamos dessa validação, essa validação já acontece lá no Admin lá no Admin pode fazer sentido mas aqui pra nós nós não precisamos dessa propriedade tá, então nós vamos aqui criar um outro construtor deixa eu só remover esse Base que não é necessário nesse construtor existente e ajustar aqui também um Description que agora ele pode ser nulo e nós vamos criar o construtor, esse construtor receberá dois parâmetros que serão na verdade o id e o name, nós vamos colocar aqui o name como NULL porque nós vamos validar esse valor e para simplificar ao invés de nós fazermos a atribuição diretamente nós podemos chamar o próprio construtor que nós já criamos né, através da palavra chave this colocar aqui this, beleza, nós vamos passar o id, o name, nós vamos passar Description como NULL, nós iremos passar agora o createdAt como sendo dateTerminal e o isActive como true, esses são os valores de default tá, então agora

**[02:47]** nós já temos aqui o nosso construtor e nós iremos utilizar esse construtor no momento em que nós salvarmos o gênero com as entidades de categoria relacionadas então é isso, nós já temos aqui a nossa categoria pronta também, porém você deve imaginar que nós iremos ter um problema nos nossos testes unitários né, porque nós tínhamos a validação aqui da categoria e agora da descrição na verdade e agora nós deixamos de ter, então vamos navegar até os nossos testes unitários, vamos navegar aqui até o teste da entidade de categoria e nós temos aqui um cenário onde nós validamos descrição quando for igual a NULL, nós podemos remover essa validação e podemos executar os testes novamente, então deixa eu aqui executar os testes somente dessa classe, que foi a classe impactada, a classe de categoria e beleza todos os nossos testes estão passando, então é isso, dessa forma nós finalizamos a camada de domínio para a entidade de gênero, eu espero que você esteja gostando e nós nos vemos na nossa próxima aula

---

← [Criação da entidade Gênero](../m09-agregado-de-genero/f337-m09-a04-criacao-da-entidade-genero.md) · [Criação das Fixtures para os use cases de Gênero](../m09-agregado-de-genero/f337-m09-a06-criacao-das-fixtures-para-os-use-cases-de-genero.md) →
