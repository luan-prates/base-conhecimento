---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Pagamento"
aula: 7
titulo: "Finalizando Factory"
duracao: "03:33"
status: transcrita
conteudo_id: 8749
video_id: "a004ff7f-ec81-4cf1-afc7-1481594ca2c2"
temas: []
---

# Finalizando Factory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Pagamento](f323-m07-pagamento.md)

← [Implementando PaymentFacade](../m07-pagamento/f323-m07-a06-implementando-paymentfacade.md) · [Criação de módulo de Invoice](../m08-invoice/f323-m08-a01-criacao-de-modulo-de-invoice.md) →

## Transcrição

**[00:00]** E agora galera, pra gente finalizar esse módulo aqui com chave de ouro, nós vamos criar a nossa Factory, então vamos lá, vou criar uma pastinha chamada de Factory aqui pra mim e aqui eu vou criar o nosso querido de, opa, aqui ó, payment.facade.factory.ts aqui pra gente e esse cara aqui no final das contas ele é bem simples né, então eu vou dar um export default class, payment.facade.factory e esse cara aqui ele vai ter um método estático chamado de create, onde esse create ele vai ter um payment.facade.interface. Olha só galera, o que que o meu copilot fez aqui pra mim e vamos ver se funciona, ele quer primeiro uma Factory, tá, então nesse caso aqui é o PaymentRepository, vamos lá, o nosso repositório como que ele chama é Transaction mesmo, TransactionRepository, o nosso UseCase é o Payment, esse cara aqui e a nossa facade recebe o nosso camarada aqui e esse cara aqui ó, o PaymentFacadeInterface ele tem que ter no final das contas aqui pra gente um método né, que ele vai conseguir

**[01:41]** trabalhar, então é isso aí galera, então toda vez que a gente chamar um PaymentFacadeFactory o que que ele vai fazer é retornar a façade aqui pra gente e eu não preciso saber detalhes de implementação desse cara, então quando eu chegar aqui por exemplo, o que que eu posso fazer, eu posso simplesmente fazer o seguinte, const facade é igual a PaymentFacadeFactory.create e prontinho, esse cara tem que funcionar exatamente da mesma forma, agora galera, um módulo a menos, a gente fechou aqui todo esse nosso módulo aqui de Payment, então agora a gente tem o StoreCatalog, o ProductADM, a gente tem aqui o Payment, o ClientADM, o que tá faltando aqui pra gente?

**[02:38]** Tá faltando Invoice pra gente gerar uma fake nota fiscal, vamos dizer assim, e depois o Checkout né, que todo mundo vai passar por ele através das façades e aí que a gente vai mostrar como que trabalhar com sistemas monolíticos de forma desacoplada vão te ajudar muito, bom, eu acredito que é isso então galera, deixa eu apagar esses caras aqui que a gente não precisa deles, show de bola, eu acredito que tá tudo em ordem, é isso aí meu povo, então vamos que vamos até o nosso próximo módulo onde a gente vai falar sobre Invoice, estamos prontos, estamos quase chegando aí ao fim desse nosso módulo sobre sistemas monolíticos, vamos nessa!

---

← [Implementando PaymentFacade](../m07-pagamento/f323-m07-a06-implementando-paymentfacade.md) · [Criação de módulo de Invoice](../m08-invoice/f323-m08-a01-criacao-de-modulo-de-invoice.md) →
