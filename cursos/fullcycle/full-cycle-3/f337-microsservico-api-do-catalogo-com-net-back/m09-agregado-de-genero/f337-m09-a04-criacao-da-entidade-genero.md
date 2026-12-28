---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 4
titulo: "Criação da entidade Gênero"
duracao: "02:18"
status: transcrita
conteudo_id: 12009
video_id: "de24a04f-2dfb-4026-ab0c-cb7a62a83776"
temas: []
---

# Criação da entidade Gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Testes unitários da entidade de Gênero](../m09-agregado-de-genero/f337-m09-a03-testes-unitarios-da-entidade-de-genero.md) · [Interface do repositório de Gênero](../m09-agregado-de-genero/f337-m09-a05-interface-do-repositorio-de-genero.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos criar a entidade de gênero, uma vez que todos os testes unitários para essa entidade já foram criados. Então vamos aqui no nosso projeto de domínio adicionar uma nova classe na pasta Entity com nome January. A primeira coisa que nós faremos é adicionar as propriedades dessa entidade, que são id, nome, uma flag indicando se esse gênero está ativo ou não, a data de criação, a lista privada de categorias, e nós expomos essa lista de categorias como um region list, para que nenhum client, nenhuma outra classe interagindo com essa instância de gênero possa adicionar ou excluir itens desta lista. Ótimo, com as propriedades aqui definidas, nós precisamos também definir um construtor para essa entidade.

**[00:53]** Nós teremos aqui um construtor com id, names, active categories e data de criação. Todas as propriedades são setadas aqui, porém nós verificamos se a lista de categorias é diferente de NULL. Se for diferente de NULL, nós adicionamos todos os itens dentro da nossa lista privada categorias. Nós vamos ter também uma chamada para o método validate, que nós vamos definir agora, e simplesmente valida se o id e o nome são diferentes de NULL ou vazio. Vamos aqui importar o using, nós vamos só alterar a ordem das propriedades aqui, porque nos nossos testes nós definimos primeiro a data de criação e depois a lista de categorias. Deixa eu ajustar aqui. Perfeito, já ajustado, e a nossa classe já foi criada, já foi definida. Vamos navegar até os nossos testes para verificar se nós temos erros de compilação. Vamos ajustar aqui a classe GenUidDataGenerator.

**[01:44]** Nós precisamos importar a namespace. Ótimo, já não temos nenhum erro nessa classe. Em seguida nós iremos ajustar a nossa classe de testes, onde nós temos aqui o nosso FluentAssertions, que não foi importado. Beleza, eu acho que nós já não temos mais nada para corrigir. Nós podemos executar todos os nossos testes. Então, deixa eu rodar aqui, Run All. Nosso projeto está sendo compilado e todos os testes foram executados. Eu espero que você tenha gostado e nós nos vemos na nossa próxima aula.

---

← [Testes unitários da entidade de Gênero](../m09-agregado-de-genero/f337-m09-a03-testes-unitarios-da-entidade-de-genero.md) · [Interface do repositório de Gênero](../m09-agregado-de-genero/f337-m09-a05-interface-do-repositorio-de-genero.md) →
