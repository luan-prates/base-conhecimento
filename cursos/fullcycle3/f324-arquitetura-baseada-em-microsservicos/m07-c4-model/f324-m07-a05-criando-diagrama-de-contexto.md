---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "C4 Model"
aula: 5
titulo: "Criando diagrama de Contexto"
duracao: "11:01"
status: transcrita
conteudo_id: 9388
video_id: "a7259674-bca8-48e1-a641-6166afc49bc0"
temas: []
---

# Criando diagrama de Contexto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [C4 Model](f324-m07-c4-model.md)

← [graphviz](../m07-c4-model/f324-m07-a04-graphviz.md) · [C4 PlantUML](../m07-c4-model/f324-m07-a06-c4-plantuml.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que você já tá ninja, já tá funcionando aí no seu VSCode o Plain2ML, o que nós vamos fazer? Nós vamos falar sobre o nosso projeto, e como que eu quero explicar pra vocês o que a gente vai fazer com o nosso projeto utilizando o próprio C4. O nosso projeto vai ser um projeto de forma geral bem simples, mas que ele vai representar pra gente, de acordo com os recursos que a gente vai utilizar, entre micro serviços, muita coisa, tá? Então basicamente é isso. Então, olha só que top que nós vamos fazer. Eu vou colocar aqui um title. Primeira coisa que eu vou fazer, eu vou renomear esse de teste, que agora não é mais teste, eu vou chamar isso aqui de Context, tá? E aqui, como title, eu vou colocar, adivinha só?

**[00:59]** Digital Wallet Full Cycle. Agora sim, hein? Fala a verdade que se você não se empolgou, né? Então, basicamente, qual que é a nossa ideia? A nossa ideia é que nós tenhamos um cliente, uma pessoa. Então, eu vou chamar esse cara aqui pra gente de Client, legal? E esse nosso cliente aqui, o que ele é? Ele vai ser um cliente Digital Wallet User, legal? É um cara que vai utilizar a nossa Digital Wallet. E a nossa Digital Wallet, no final das contas, o que ela vai ser aqui no final? Ela vai ser um sistema, tá? E esse sistema aqui, eu vou chamar esse cara aqui de Wallet, apenas, que é o nosso sistema, legal? E aqui eu vou chamar esse cara aqui de Digital Wallet System. E aqui eu vou chamar assim, de Full Cycle Digital Wallet. Então, eu não sei se você percebeu aqui, até o momento, tá? Nesse momento, eu estou colocando aqui pra gente, tá? Os sistemas e as pessoas que vão utilizar esse nosso sistema, ok? Depois disso, o que a gente vai fazer? A gente vai mapear a relação entre elas. Então, se eu acessar agora aqui, você vai perceber que eu tenho dois caras agora. Eu tenho o meu cliente e eu tenho a minha

**[02:40]** Wallet, legal? Então, isso aqui é um ponto importante aqui pra gente, legal? Maravilha? Então, olha só, a gente já tem um contexto. Eu tenho um cliente, eu tenho a Digital Wallet aqui, que a gente vai trabalhar, tá? Eu não sei porque eu estou colocando o cliente dessa forma aqui. Dessa forma, doutor Wesley? Deixa eu ver se... porque que eu estava trabalhando errado. Aí, agora sim. Beleza. Então, o que acontece? Porém, pessoal, nós vamos ter três coisas básicas nesse sistema, tá? Quais são essas coisas? Nós vamos ter um APM, tá? O que é um APM? É um Application Performance Monitoring, tá? Basicamente, é o que vai ficar monitorando a nossa aplicação. Outra coisa, a gente vai ter um Collector, para receber os logs e as nossas métricas. E a gente vai ter também um outro sistema externo, que vai ser um Payment Gateway, tá? Esse Payment Gateway é onde que a gente realiza o pagamento, né? Então, para a pessoa botar dinheiro na Wallet, ela tem que realizar um pagamento. Passar um cartão de crédito, o dinheiro vai entrar na Wallet. E a gente precisa de um Payment Gateway, legal? E esses caras aqui, outra coisa que a gente precisa também, é um Secret Manager, tá? Para guardar as nossas credenciais da forma mais segura possível.

**[04:14]** Então, eu não sei se você percebe, tá? Que isso aqui é o que a gente vai desenvolver. O que está aqui fora, eu vou chamar de External System, tá? Porém, preste bem atenção no que eu estou dizendo nesse momento, tá? Porém, existe uma vertente falando que, se o sistema é você que está tomando conta, ele é seu e não deveria ser External, tá? Por exemplo, se você tem um Bucket da AWS, o Bucket é da AWS, mas é você que coordena isso, você que toma conta. Então, o Bucket é seu. Então, em tese, isso é um sistema seu, tá? Mas, somente para deixar mais claro do que a gente vai programar, eu vou deixar isso como External, tá? Então, eu vou digitar assim, System ext, e aqui eu vou colocar assim para a gente. Olha só que interessante. Eu vou colocar a Secret Manager, tá? E aqui eu vou colocar, que é um Credentials Manager, aqui pra gente. E eu vou falar que ele é da AWS, por exemplo. Então, eu vou chamar de AWS Secret Manager, legal? Então, isso aqui é um sistema aqui pra gente. Aqui, deixa eu botar o nome desse cara, assim. Galera, eu só tive uma dúvida aqui. Deixa eu ver só uma coisa aqui. Vamos voltar. Então, é isso mesmo,

**[06:02]** galera. Eu só estava na dúvida da aspas no começo. Realmente, eu não preciso das minhas aspas. Foi um delírio momentâneo que eu tive, tá? E que a gente não precisa dessa aspa inicial. Esse primeiro item aqui, galera, é o nosso ID, é a nossa Key, que a gente vai utilizar para relacionar esses itens com os outros, legal? Então, eu tenho o meu Secret Manager, eu vou ter aqui o meu APM, meu APM, tá? Então, eu vou colocar aqui, ó, APM, e aqui eu vou chamar esse cara aqui de Application Performance Monitoring. Aí, eu vou ter aqui também, o que eu terei?

**[06:49]** Eu terei um Collector, e esse Collector, eu vou chamar ele de Hotel, Open Telemetry, ok? Collector. Vamos lá. Open Telemetry Collector. E depois, eu também terei o meu Payment Gateway, que também vai ser um sistema externo. Eu vou chamar ele de Payment Gateway. E esse cara poderia ser, vou chamar ele aqui de Payment Processor, tá? É o cara que vai processar os nossos pagamentos. Então, se você perceber agora aqui, eu tenho todos os sistemas de pessoas que vão participar aqui para Se eu der um Enter agora, o que nós veremos? Vamos lá. Olha só que interessante.

**[07:43]** Então, eu tenho o Cliente, eu tenho o meu Sistema Digital Wallet, e tenho esses caras aqui que são sistemas externos aqui pra gente. Agora, o que eu preciso é fazer a relação desses caras. Eu, normalmente, costumo declarar tudo que a gente tem, tá? E depois, eu crio o relacionamento desses caras, tá? Então, como que a gente vai relacionar esses caras aqui? Primeira coisa que a gente vai relacionar, tá? A gente vai falar que o nosso Cliente vai ter uma relação com a nossa Wallet, tá? Então, eu vou colocar a relação do Cliente. Deixa eu deixar esse Wallet com letra minúscula. Então, eu vou colocar aqui, ó, Client e Wallet aqui ligado. E eu vou falar que o Client uses a Wallet, tá? Via HTTPS aqui pra gente. Legal? E tá maravilha aqui pra mim.

**[08:44]** Vamos ver o que acontece agora. Vamos gerar esse cara para ver se a gente está fazendo tudo certinho. Vamos lá. Então, olha só que bacana. Então, Client, Digital Wallet User, acessa Digital Wallet System. Legal? Perfeito. E agora, o que que eu quero? Eu quero falar que o meu sistema, a minha Wallet, vai usar esses outros sistemas aqui. Então, eu vou fazer o seguinte, eu vou falar que a minha Wallet usa o Secret Manager. Eu vou falar que a minha Wallet usa o APM, usa o Collector e usa o Payment Gateway aqui Então, nesse momento, eu fazendo assim, eu simplesmente chego nesse resultado. Vamos ver se vai dar certo aqui, galera.

**[09:33]** Aí! Olha só que maneiro, pessoal. Então, a gente tem a nossa Digital Wallet Full Cycle, onde o nosso Client, via HTTP, acessa o nosso Digital Wallet System. E tudo que a nossa Digital Wallet System faz, ela fica pegando os dados do Secret Manager, mandando os dados para o APM, mandando os dados aqui para o hotel e também vai precisar utilizar um Gateway externo aqui de pagamento. Legal? Então, olha que maneiro, pessoal. Eu acredito que você, só de bater o olho, já consegue entender o que está acontecendo nesse camarada aqui.

**[10:21]** Então, fica tudo muito fácil de você ver. Então, esse é o nosso contexto. Quando eu olho, eu vejo isso. Legal? Agora, o nosso próximo passo aqui vai ser o que? Abrir esse nosso box azul, que é o nosso Digital Wallet System. Esse system vai ter vários containers e esses containers, no final das contas, serão os nossos micro-serviços, os nossos bancos de dados, sistemas de mensageiria e tudo mais que a gente vai trabalhar. Maravilha? Então, estamos chegando lá, galera. Próximo vídeo, a gente vai para o nosso próximo passo. Abraços!

---

← [graphviz](../m07-c4-model/f324-m07-a04-graphviz.md) · [C4 PlantUML](../m07-c4-model/f324-m07-a06-c4-plantuml.md) →
