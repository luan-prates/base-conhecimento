---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Introdução"
aula: 5
titulo: "Apresentando o projeto prático"
duracao: "04:54"
status: transcrita
conteudo_id: 16789
video_id: "2321099b-a3de-45f1-9e33-270682b6c910"
temas: []
---

# Apresentando o projeto prático

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Introdução](f422-m01-introducao.md)

← [Microsserviços - Vantagens e Desvantagens](../m01-introducao/f422-m01-a04-microsservicos-vantagens-e-desvantagens.md) · [Modelo do Domínio](../m01-introducao/f422-m01-a06-modelo-do-dominio.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que nós já conhecemos algumas vantagens e desvantagens de microserviços, nós conseguimos avaliar se o nosso sistema, de fato, precisa de uma migração para uma arquitetura baseada em microserviços. Se nós decidirmos que sim, nós precisamos traçar uma estratégia, nós precisamos conhecer alguns padrões que vão nos possibilitar realizar essa migração de uma forma um pouco mais tranquila. Bom, para que a gente fale sobre esses padrões, fale sobre essas estratégias, nós iremos utilizar um projeto prático. Nós iremos ter aqui um exemplo e à medida que nós trabalharmos nesse exemplo, nós vamos falar sobre esses padrões. O nosso projeto prático é um sistema web de reservas de hospedagens inspirado no Booking. É claro que é algo muito mais simples, com regras de negócio que eu mesmo inventei, somente para facilitar os nossos exemplos, mas é um domínio, é um contexto que a maioria das pessoas já tem algum conhecimento, porque já teve contato com um aplicativo de reservas. Bom, nesse sistema, nós iremos permitir o cadastro de hotéis, de categorias ou tipos de quartos, dos quartos de fato, então cada quarto de cada hotel terá ali uma instância de quarto no nosso sistema, tá? Nós iremos também trabalhar com as taxas, com os valores, de fato, das hospedagens e também permitiremos ali o gerenciamento de hóspedes.

**[01:24]** O nosso sistema deve possibilitar a reserva de quartos, evidentemente, a parte mais importante do sistema. E nós também vamos gerenciar os pagamentos. Nessa parte aqui de gerenciamento de pagamentos, nós não iremos nos comunicar com nenhum gateway de pagamento. Nós vamos simplesmente gerenciar o status dos pagamentos, para simplificar. E aqui na parte também de cadastro, nós não teremos todo o CRUD, todas as operações. Nós vamos ter aí um número limitado de operações, também para simplificar, até porque muitas dessas entidades aqui são entidades simples e nós teríamos ali operações de CRUD bem básicas. Os nossos endpoints, então, serão os seguintes. Nós iremos ter aqui um post de hotel, ou seja, permitiremos a criação de um novo hotel, permitiremos também a exibição de detalhes de um hotel específico.

**[02:13]** Nós teremos a mesma coisa para quartos, então a criação de um novo quarto e a exibição dos detalhes de um quarto. E teremos também um endpoint que permite a listagem das taxas, dos valores das nossas hospedagens, de acordo com alguns parâmetros. Teremos aqui o ID do hotel. o tipo do quarto, o início, o término da hospedagem e a quantidade de quartos. Todos esses parâmetros aqui no nosso exemplo serão obrigatórios, porém nós poderíamos alterar para permitir que alguns desses parâmetros aqui fossem opcionais, mas para simplificar eu deixei obrigatórios. Nós teremos aqui também o seguinte. Um endpoint para permitir o cadastro de hóspedes. Teremos um endpoint que permite a atualização do status de um pagamento, por isso eu coloquei aqui um pet, porque nós estamos atualizando somente um campo específico. E nós teremos aqui agora a parte de reservas. Nós permitiremos a criação de uma nova reserva.

**[03:08]** Permitiremos a listagem de reservas, mas para isso nós precisamos aqui do parâmetro guest ID, ou seja, nós iremos somente listar as reservas daquele hóspede específico, daquele usuário específico. Nós iremos também permitir a exibição de detalhes de uma reserva e iremos também permitir o cancelamento da reserva. Bom, algumas regras de negócio que nós teremos aqui, as mais importantes. Quando uma reserva for realizada, nós precisamos que um registro de pagamento pendente seja criado. Eu coloquei o status pending, porque todo o nosso código está em inglês. Quando um registro de pagamento tiver o status alterado, o status da reserva associada também deve ser atualizado. Os casos são os seguintes. Quando o pagamento for finalizado com sucesso, A nossa reserva deve ser atualizada aqui para paga, o status aqui de paid. Quando o nosso pagamento falhar, a reserva associada deve ser atualizada com status de rejected. E quando o pagamento for reembolsado, então a nossa reserva deve ser atualizada com status de cancelada.

**[04:20]** Bom, talvez na vida real faça muito mais sentido nós primeiro cancelarmos a reserva, então abrirmos uma solicitação de reembolso, por exemplo. Mas aqui, novamente, para simplificar, eu criei essa regra aqui de negócio que quando o pagamento for reembolsado, Então, a reserva será cancelada e não o contrário. E beleza, essas aqui são as principais regras de negócio, o resto são coisas mais simples. Nós teremos também algumas regras a mais quando nós falarmos sobre o cálculo das taxas, o cálculo dos valores das hospedagens. Porém, eu acho que dá para nós falarmos sobre isso quando nós estivermos dando uma olhada no código.

---

← [Microsserviços - Vantagens e Desvantagens](../m01-introducao/f422-m01-a04-microsservicos-vantagens-e-desvantagens.md) · [Modelo do Domínio](../m01-introducao/f422-m01-a06-modelo-do-dominio.md) →
