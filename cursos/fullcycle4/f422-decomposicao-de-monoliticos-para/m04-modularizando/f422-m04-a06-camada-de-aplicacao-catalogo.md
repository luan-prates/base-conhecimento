---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Modularizando"
aula: 6
titulo: "Camada de Aplicação - Catálogo"
duracao: "05:56"
status: transcrita
conteudo_id: 16804
video_id: "4689e849-ba7e-47b9-bb84-02269377a3ca"
temas: []
---

# Camada de Aplicação - Catálogo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Modularizando](f422-m04-modularizando.md)

← [Subdomínio de Reservas](../m04-modularizando/f422-m04-a05-subdominio-de-reservas.md) · [Camada de Aplicação - Hóspedes](../m04-modularizando/f422-m04-a07-camada-de-aplicacao-hospedes.md) →

## Transcrição

**[00:00]** Nós começaremos agora, pessoal, a trabalhar na camada de aplicação. E nessa aula, nós vamos trabalhar especificamente no contexto de catálogo. Por isso que eu criei aqui esse projeto, Hotel Reservation Catalog Application, já com o diretório de use cases, e eu criei também aquele projeto compartilhado que nós teremos com o mesmo propósito que nós criamos o projeto compartilhado de domínio, tá? Eu já criei aqui dentro a pasta exceptions, porque nós temos aqui dentro do nosso projeto de application, na parte do monolito, nós temos essa pasta exceptions que possui o not found exception, que é uma exceção genérica. Se nós estivéssemos falando de uma exceção específica de um contexto, nós iríamos, evidentemente, colocar essa exceção dentro do seu respectivo contexto, mas não é o caso aqui. Essa é uma exceção bem genérica que poderia ser utilizada em qualquer aplicação. Então, eu vou mover essa classe aqui para dentro do nosso projeto compartilhado. Vou, inclusive, excluir aqui a pasta exceptions. Vou adicionar uma referência a esse projeto compartilhado. Então, agora, o nosso projeto de application aqui referencia esse projeto compartilhado.

**[01:04]** E o nosso projeto de application da parte do catálogo também vai referenciar este projeto compartilhado. Então, vamos colocar aqui application e nós já vamos também adicionar o domínio do catálogo. Então, observe que nós não referenciamos nenhum outro módulo. relacionado a... Na verdade, nenhum outro projeto relacionado a um outro módulo, tá? Nós vamos adicionar aqui somente coisas relativas ao catálogo. Beleza? Adicionamos aqui. E agora nós vamos mover os use cases de fato, tá? Os use cases aqui, no caso, são hotel, rate e room. São esses três diretórios com todos os seus use cases. Então, simplesmente recortar aqui e colar aqui dentro. Vamos aguardar alguns instantes, beleza. Aqui nós já temos, claro, alguns erros. É porque nós precisamos, agora, referenciar aqui dentro de WebAPI o nosso novo projeto de application. WebAPI é o nosso ponto de entrada, onde nós recebemos as nossas requisições. Então, dentro desse projeto, nós estamos conectando todos os módulos, todos os outros projetos.

**[02:13]** Beleza, nós já não temos nenhum erro aqui, mas nós temos um erro aqui dentro do nosso projeto de application, do nosso novo projeto. Bom, nós temos aqui o Unit of Work, e esse Unit of Work, por enquanto, ele também será uma instância compartilhada, será um componente compartilhado, já que nós temos uma única instância de unidade de trabalho para todos os módulos. Portanto, assim como nós fizemos para a exceção not found exception, nós faremos também para essa interface. Eu vou recortar aqui e vou colar na própria raiz aqui desse projeto compartilhado, tá? Vamos remover essa pasta common. E agora nós já não temos nenhum erro aqui em create hotel. provavelmente nós não teremos também nos outros projetos. Nós temos aqui um using apontando para um domênio que nós não temos uma referência para ele, mas nesse caso basta nós tirarmos essa referência, tá? Porque nós na verdade não estamos utilizando. Vamos verificar aqui dentro de getRate, beleza? Ele já não tem nenhum problema. E em room nós devemos ter aqui o mesmo problema, tá? Um using que nós não precisamos, beleza? Vamos aqui para getRoom.

**[03:27]** E perfeito, não temos mais nenhum erro aqui nos nossos use cases. Nós vamos agora fazer o refactor. Na verdade, nós ainda temos um componente que nós precisamos colocar aqui dentro, tá? Que é o nosso Service Collection Extensions. Aqui nós estamos adicionando todos os Use Cases, porém agora nós temos Use Cases que não estão aqui dentro deste projeto de Application, o projeto de Application do nosso monolito. Então, nós vamos copiar agora, né? Na verdade, nós precisamos copiar e não recortar. Nós vamos copiar aqui para dentro de Application, porém aqui eu vou renomear este método para Add Catalog, Use Cases, tá? O código aqui permanece exatamente o mesmo, nós não precisamos alterar. E agora nós vamos fazer aquela refatoração, né? Vamos verificar aqui só onde nós temos outro erro. Program... Eu acho que é porque ele tem aqui um conflito, mas beleza. Eu acho que a partir do momento que nós fazermos a refatoração, ajustarmos as nossas namespaces, né?

**[04:32]** Eu acho que nós não teremos mais nenhum problema. Beleza? Namespaces ajustadas. Ao voltarmos aqui, sim, nós já não temos aqueles problemas mais. Bom, nós precisamos, agora, aqui dentro, adicionar os nossos use cases, agora, relativos ao catálogo. Então, eu vou colocar aqui, ó, Edge Catalog Use Cases. Eu acho que eu preciso... Vou colocar aqui antes de addRepositories, porque esse carinha aqui eu acho que ele está retornando void, tá? Catalogue. Beleza, vamos importar aqui. Deixe eu só alterar, ao invés dele retornar void, nós vamos retornar aqui iserviceCollection para que a gente consiga fazer aquele encadeamento de chamadas. Então, agora eu vou simplesmente retornar return services. E se eu voltar aqui em program, eu já não tenho mais nenhum problema, tá?

**[05:30]** Então, essa parte de catálogo aqui é bem simples, porque nós não temos aquelas emissões de eventos, nós não temos comunicação com outros contextos. É por isso que nós começamos, inclusive, por este contexto, por este contexto específico. Agora nós vamos rodar aqui os nossos testes. Provavelmente eles vão funcionar, porque foi uma alteração simples. Então, vamos aguardar aqui finalizar. E mais uma vez, os nossos testes foram executados com sucesso.

---

← [Subdomínio de Reservas](../m04-modularizando/f422-m04-a05-subdominio-de-reservas.md) · [Camada de Aplicação - Hóspedes](../m04-modularizando/f422-m04-a07-camada-de-aplicacao-hospedes.md) →
