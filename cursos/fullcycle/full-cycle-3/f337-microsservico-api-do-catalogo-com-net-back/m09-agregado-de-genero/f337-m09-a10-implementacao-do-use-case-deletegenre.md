---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 10
titulo: "Implementação do use case DeleteGenre"
duracao: "03:05"
status: transcrita
conteudo_id: 12015
video_id: "743e941b-d788-4722-b12a-7729813d7476"
temas: []
---

# Implementação do use case DeleteGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Testes unitários do use case DeleteGenre](../m09-agregado-de-genero/f337-m09-a09-testes-unitarios-do-use-case-deletegenre.md) · [Testes unitários do use case SearchGenre](../m09-agregado-de-genero/f337-m09-a11-testes-unitarios-do-use-case-searchgenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos criar a implementação do use case DeleteGenry. Então nós vamos navegar até o projeto Application e abaixo da pasta UseCases barra Genry nós iremos adicionar um novo diretório que será o diretório DeleteGenry. E aqui dentro nós teremos três arquivos, tá? O primeiro deles será a nossa classe de input, DeleteGenryInput. Em seguida nós precisamos definir a interface do nosso use case, que será a interface IdeleteGenry. E por fim nós vamos criar a classe que implementa essa interface, que se chama DeleteGenry. Beleza? Vamos criar primeiro o nosso input. Aqui dentro nós teremos uma única propriedade, que será do tipo Guide, chamada id.get os set públicos. E aqui nós vamos criar um construtor, né? Então deixa eu utilizar aqui a ideia para nos ajudar com essa tarefa. Nós na verdade podemos deixar essa propriedade aqui somente com... podemos deixar com private set, tá? Beleza? Nós vamos agora definir a nossa interface, que simplesmente implementa iRequestHandler e o input desse RequestHandler é o DeleteGenryInput. Nós vamos ter um erro porque nós precisamos que o nosso input, ele implemente iRequest. Como nós não esperamos retornar nada nesse use case, nós vamos definir aqui o iRequest sem nenhum tipo de saída, tá?

**[01:30]** E agora finalmente nós vamos implementar o nosso use case. Deixa eu só ajustar aqui, assim. Beleza? Nós vamos colocar aqui ideleteGenry e nós vamos implementar o método handle. Para isso nós precisamos do nosso repositório, então vamos defini-lo aqui, né? Nós teremos uma propriedade read-only do tipo ideleteGenryRepository, nós vamos chamar de repository e nós vamos receber esse cara que através de rejeição de dependência no nosso construtor. Dessa forma nós conseguimos fazer o set, assim. Perfeito? E agora nós temos uma única chamada ao nosso repositório, tá? Nós não precisamos validar porque nós esperamos simplesmente um id, então nós vamos aqui chamar o nosso repositório, delete, delete async, passando o request.id e passando também o cancellation token, tá?

**[02:28]** Nós podemos deixar dessa forma ou podemos aqui também colocar um async e await, tá? Dessa forma nós concluímos o desenvolvimento do use case deleteGenry, mas é claro, nós precisamos testar para verificar se está funcionando corretamente. Então vamos até os testes criados na aula anterior, deixa eu navegar aqui até deleteGenry, beleza. Aparentemente nós não temos nenhum erro de compilação, então já vou diretamente executar aqui os testes, tá? Run all, vamos esperar a compilação ser feita e nós temos aqui que todos os testes foram bem-sucedidos. Espero que você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Testes unitários do use case DeleteGenre](../m09-agregado-de-genero/f337-m09-a09-testes-unitarios-do-use-case-deletegenre.md) · [Testes unitários do use case SearchGenre](../m09-agregado-de-genero/f337-m09-a11-testes-unitarios-do-use-case-searchgenre.md) →
