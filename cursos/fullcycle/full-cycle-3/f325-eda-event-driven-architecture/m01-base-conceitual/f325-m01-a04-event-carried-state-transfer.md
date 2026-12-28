---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 4
titulo: "Event Carried State Transfer"
duracao: "06:18"
status: transcrita
conteudo_id: 10062
video_id: "d080b3dd-b98c-4376-b066-0b2a28b5c594"
temas: []
---

# Event Carried State Transfer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Event notification](../m01-base-conceitual/f325-m01-a03-event-notification.md) · [Event sourcing](../m01-base-conceitual/f325-m01-a05-event-sourcing.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior a gente falou sobre, adivinha só, event notification. A gente entendeu a ideia principal desse tipo de evento. Porém, nós também temos um outro tipo de evento. Vamos colocar aqui, vamos dar nome aos bois, que normalmente a gente chama de event carried state transfer. Nossa, que nome bonito, event carried state transfer. O que isso significa? Esse é um formato mais completo quando você vai trafegar as informações.

**[00:46]** Formato completo para trafegar as informações. Normalmente, quando a gente trabalha nessa abordagem, a gente não necessariamente, inclusive, vai utilizar um sistema padrão de mensageria. O que isso significa? Sistemas de mensageria, normalmente, eles mandam notificação, eles notificam o sistema de um lado para o outro. São notificações de sistema. Mas, eventualmente, eu não quero mandar apenas uma mensagem, eu quero mandar o dado em si. E, normalmente, quando a gente tem dados muito grandes, ou dados que fazem sentido dentro de um escopo global, o que acontece, simplesmente, nós temos stream de dados. E esse stream de dados, eles conseguem, não digo que um sistema de mensageria, ele não serviria para trafegar dados maiores, eles servem. Mas, não necessariamente, eles são feitos para isso. Porque, quando você está trabalhando com stream de dados, normalmente, você grava, inclusive, essa informação. Então, normalmente, a gente coloca isso aqui, stream de dados. Na realidade, stream é uma categoria de dados. E esse tipo de evento, no final das contas, ele traz o dado, ele não traz a mudança, uma simples notificação. Como assim, Wesley? Ele vai trazer algo do

**[02:31]** tipo para a gente. Opa, quer ver? Ele vai trazer algo assim, do tipo, pedido 1, produtos, aí ele vai colocar o nome dos produtos aqui para a gente. Entendeu? Depois, que ele fizer isso, ele vai colocar valor 10, tax 1%, sei lá, estou dando um exemplo. E ele vai trazer toda a informação. Comprador Wesley. Então, ele vai trazer as informações mais completas. Wesley, para que eu preciso as informações completas? Para uma série de razões.

**[03:23]** Como assim, uma série de razões, Wesley? Bom, vamos imaginar que você, pegando esses dados completos, você pode adicionar essas informações num outro banco de dados, você pode mandar para um sistema que não vai usar todos os dados, mas tem algumas informações que fazem mais sentido. Obviamente, quanto mais completo o dado, mais informação você consegue ter para conseguir fazer com que os seus sistemas trabalhem. Às vezes, apenas mandando o ID e o status, não vai ajudar um determinado sistema que precisa de outras informações. Então, o dado em si, enviar esse cara tem muita vantagem, dependendo da situação. Por outro lado, isso aí tem um custo.

**[04:13]** Você vai precisar de um sistema de stream mais robusto, você vai precisar de trafegar muito mais dados na rede, todos os seus sistemas vão ter que parciar, gastar mais CPU para processar todas essas informações. Então, tudo tem vantagem e desvantagem. Quando você tem ali bilhões de informações trafegando, raramente você vai ver essas informações aqui extremamente completas. Normalmente, você trabalha com notificação, mas eventualmente, o que vai acontecer, por exemplo, você quer mandar um monte dessas informações para um Data Lake, para a área de Machine Learning, depois tirar alguma informação ou coisas assim. Então, eventualmente, você vai ter e vai trabalhar com Event Carried State Transfer. Mas é importante você entender essas diferenças. Inclusive, tem muita pegadinha em entrevistas de emprego, que acabam perguntando qual é a diferença de Event Notification para Event Carried State Transfer. Então, aqui está uma definição para você.

**[05:26]** Ele é um formato completo, tem todas as informações. Normalmente, trafega um stream de dados. Como ele é um stream de dados, não é simplesmente um papelzinho. É diferente da minha esposa falar hoje à noite tem sushi. Nesse caso, seria hoje, hoje, data tal, segundo hora tal, prato, sushi, código 1, quantidade de sashimi, etc, participantes Wesley, Mariana, etc, etc, etc. Entendeu? Então, a pegada é diferente. Às vezes, você precisa trocar um status. Às vezes, você precisa da informação completa. Então, aqui está aí essas diferenças para a gente.

**[06:11]** Beleza? Então, é isso aí, galera. Vamos falar do outro tipo também no próximo vídeo. Vamos nessa!

---

← [Event notification](../m01-base-conceitual/f325-m01-a03-event-notification.md) · [Event sourcing](../m01-base-conceitual/f325-m01-a05-event-sourcing.md) →
