---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Modularizando"
aula: 7
titulo: "Camada de Aplicação - Hóspedes"
duracao: "02:13"
status: transcrita
conteudo_id: 16805
video_id: "0908d44d-98b9-4965-acd9-10cd924cd7cc"
temas: []
---

# Camada de Aplicação - Hóspedes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Modularizando](f422-m04-modularizando.md)

← [Camada de Aplicação - Catálogo](../m04-modularizando/f422-m04-a06-camada-de-aplicacao-catalogo.md) · [Camada de Aplicação - Reservas - Use Cases](../m04-modularizando/f422-m04-a08-camada-de-aplicacao-reservas-use-cases.md) →

## Transcrição

**[00:00]** Agora nós vamos extrair o contexto de hóspedes do nosso monolito, tá? Esse contexto é particularmente simples na camada de aplicação, porque nós temos um único use case, e nós não temos nenhum event handler dentro desse contexto. Então, nós vamos simplesmente copiar aqui, na verdade, recortar esse use case, e nós vamos colar aqui dentro de use cases do novo projeto que eu criei. O projeto FC4, então Reservation Gashes Application, tá? Nós vamos também fazer a importação aqui do nosso módulo de hóspedes, porém da camada de domínio. Beleza. E nós iremos também referenciar o nosso projeto compartilhado, o projeto shared application. Então adicionando aqui, eu acho que agora nós não teremos mais nenhum erro. Beleza, aparentemente nada de errado aqui por enquanto, porém nós precisamos do nosso service collection extensions. Então nós vamos colar aqui também, e eu vou alterar para ao invés de AddUserCases, AddGuestUserCases, tá? O resto aqui permanece igual, porque esse TypeServiceCollectionExtension está referenciando a própria classe dentro desse projeto. Então, os serviços serão registrados a partir deste assembly ou deste projeto. Agora nós vamos também ajustar aqui o nosso WebAPI, né, porque nós precisamos referenciar este novo módulo. Beleza.

**[01:24]** Aqui em depoiments, provavelmente, nós não teremos mais os erros que nós tínhamos, porém, nós precisamos aqui conectar todos esses módulos, né? Então, nós vamos voltar aqui em program, e agora nós vamos adicionar guest use cases. Beleza? Deixa eu só alterar aqui para retornar o iServiceCollection, e eu vou retornar essa instância de services, para a gente conseguir fazer o encadeamento. Agora sim, tudo certo. Para nós finalizarmos, vamos fazer aqui a refatoração ajustando todas as nossas namespaces. E agora, para nós verificarmos se de fato está funcionando, nós precisamos executar os nossos testes de integração. Então, vamos rodar aqui os testes de integração. Testes concluídos com sucesso e mais uma extração bem-sucedida.

---

← [Camada de Aplicação - Catálogo](../m04-modularizando/f422-m04-a06-camada-de-aplicacao-catalogo.md) · [Camada de Aplicação - Reservas - Use Cases](../m04-modularizando/f422-m04-a08-camada-de-aplicacao-reservas-use-cases.md) →
