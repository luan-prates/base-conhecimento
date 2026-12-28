---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 20
titulo: "Arquitetura baseada em eventos"
duracao: "01:34"
status: transcrita
conteudo_id: 10058
video_id: "b18eddca-5c5d-45e5-9855-7f4a34a8005f"
temas: []
---

# Arquitetura baseada em eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Implementando e testando Transactions](../m08-microsservico-walletcore/f324-m08-a19-implementando-e-testando-transactions.md)

## Transcrição

**[00:00]** Bom pessoal, a gente desenvolveu as principais operações que a gente precisava fazer aqui na nossa Wallet Core, mas eu não sei se você percebeu, a partir de agora, essas transações que a gente acaba fazendo, elas precisam ir para outros micro serviços terem esses dados, e esses dados que vão para esses micro serviços, eles vão ser gerados através de eventos. Então a gente vai precisar implementar event dispatchers, a gente vai ter que implementar handlers, a gente vai ter que implementar bastante coisa importante, inclusive, nesse mundo dos eventos. Agora, como que a gente vai fazer isso?

**[00:47]** A gente vai ter que trabalhar com mensageria, a gente tem que entender os tipos de evento, a gente tem que entender alguns detalhes, e é para isso que nós criamos o nosso módulo sobre event-driven architecture. Então a partir de agora, esse vídeo finaliza essa ideia básica sobre micro serviços, e obviamente a gente vai continuar esse mesmo projeto, utilizando micro serviços, mas adicionando uma arquitetura baseada em eventos nesse cara, e essa arquitetura, ela será implementada no nosso módulo de event-driven architecture. Então te vejo nesse próximo módulo. Vamos nessa, galera!

---

← [Implementando e testando Transactions](../m08-microsservico-walletcore/f324-m08-a19-implementando-e-testando-transactions.md)
