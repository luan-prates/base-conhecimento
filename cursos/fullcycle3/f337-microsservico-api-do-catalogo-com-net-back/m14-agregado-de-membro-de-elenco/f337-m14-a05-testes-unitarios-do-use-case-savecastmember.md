---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Membro de Elenco"
aula: 5
titulo: "Testes unitários do use case SaveCastMember"
duracao: "04:23"
status: transcrita
conteudo_id: 12691
video_id: "6fbb82a2-06c8-4164-bf9d-bc9948fbc6c6"
temas: []
---

# Testes unitários do use case SaveCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Membro de Elenco](f337-m14-agregado-de-membro-de-elenco.md)

← [Criação da fixture para os use cases de Membro de Elenco](../m14-agregado-de-membro-de-elenco/f337-m14-a04-criacao-da-fixture-para-os-use-cases-de-membro-de.md) · [Implementação do use case SaveCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a06-implementacao-do-use-case-savecastmember.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Agora que nós já temos a feature criada para o nosso SaveCastMember, nós podemos criar a nossa classe de teste, e nós faremos isso muito baseado nos testes que nós criamos para a categoria, tá? Nós temos aqui dois cenários de teste, até porque o UseCase é muito simples, o UseCase de categoria ele é muito semelhante ao que nós iremos criar para CastMember, então por isso nós vamos utilizá-lo como uma base, como um template, tá? Nós temos um cenário de sucesso, onde nós criamos um input válido, nós verificamos se o nosso repositório foi chamado e se as propriedades que nós recebemos como retorno são equivalentes as propriedades que nós enviamos como input. Nós temos aqui também um cenário de teste para quando o input é inválido, aqui nós verificamos que o repositório ele não foi chamado, claro, e nós verificamos também que esse UseCase ele retornou uma exceção do tipo EntityValidationException, com essa mensagem de erro, o name should not be empty or null, e esses dois cenários são muito parecidos com os cenários que nós teremos para CastMember. Então nós vamos copiar aqui toda essa definição, acho que nós podemos copiar aqui a classe inteira, beleza? Vamos criar uma nova classe aqui dentro de SaveCastMember, que será a classe SaveCastMemberUseCaseTeste, beleza?

**[01:24]** Aqui nós vamos substituir, né, substituir esse conteúdo, eu vou só pegar o nome certinho aqui da classe, porque nós estamos seguindo um padrão um pouquinho diferente, nós estamos colocando UseCase também como sufixo, a nossa feature também ela segue um padrão um pouquinho diferente, vamos colocar aqui TestFeature, beleza, certinho, agora sim, vamos alterar também o construtor, e agora eu acho que nós podemos simplesmente fazer aquela substituição que nós sempre fazemos, né? Primeiro nós temos aqui uma, nós temos duas namespaces, né, eu acabei copiando coisa a mais aqui, então deixa eu remover, e agora nós vamos substituir tudo que é categoria por CastMember, então vamos dar um replaceAll, deixa eu verificar se nós temos catégorias aqui no plural, não temos, vamos verificar se nós temos aqui com a letra minúscula, não temos, então está certinho, podemos deixar dessa forma, vamos só criar esse alias para o nosso UseCase, então, using, UseCase é igual a FC CodeFlixCatalog, agora nós estamos na camada de aplicação, e UseCases, teremos aqui uma nova namespace que será a namespace CastMember, e nós teremos aqui o nosso SaveCastMember, perfeito, nós temos aqui a instanciação do nosso UseCase SaveCastMember, recebimento repositório, temos o input válido, nós teremos aqui a configuração do nosso mock, na verdade aqui nós estamos verificando o nosso mock,

**[03:05]** nós precisamos de um alias também para DomainEntity, então vamos definir esse alias aqui, vamos ser no DomainEntity, e ele vem de FC CodeFlixCatalog, DomainEntity, e pronto, já temos aqui o nosso alias definido, agora nós estamos validando o nosso output de acordo com o input, só que aqui nós não temos um description, nem um isActive, nós temos simplesmente aqui um type, que é uma propriedade adicional que nós não temos em categoria, beleza, vamos verificar aqui agora o cenário de input inválido, que é bem parecido, nós teremos aqui a nossa chamada ao UseCase, agora o nosso repositório não pode ter recebido nenhuma chamada aqui para o SaveAsync, e a nossa mensagem de e-mail será exatamente igual ao tipo da exceção também será exatamente igual, e dessa forma nós finalizamos a criação dos nossos testes, tá, claro que eu poderia ter feito isso aqui manualmente, linha a linha, mas não faz sentido, já que nós vimos esse tipo de teste aqui várias vezes no recorrer deste curso, e também enquanto nós estávamos fazendo ou desenvolvendo o Admin do catálogo de vídeos, tá, eu espero que você tenha gostado e nós nos vemos na nossa próxima aula.

---

← [Criação da fixture para os use cases de Membro de Elenco](../m14-agregado-de-membro-de-elenco/f337-m14-a04-criacao-da-fixture-para-os-use-cases-de-membro-de.md) · [Implementação do use case SaveCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a06-implementacao-do-use-case-savecastmember.md) →
