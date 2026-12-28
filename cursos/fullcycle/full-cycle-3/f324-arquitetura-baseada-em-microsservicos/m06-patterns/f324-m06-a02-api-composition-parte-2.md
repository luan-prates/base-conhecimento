---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 2
titulo: "API Composition parte-2"
duracao: "07:25"
status: transcrita
conteudo_id: 9309
video_id: "a4f2945c-95e3-449c-b846-be1da33ab345"
temas: []
---

# API Composition parte-2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [API Composition parte-1](../m06-patterns/f324-m06-a01-api-composition-parte-1.md) · [Decompose by business capability](../m06-patterns/f324-m06-a03-decompose-by-business-capability.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior, a gente falou aqui sobre API Composition. Eu acredito que não seja um bicho de sete cabeças para você entender a necessidade, mas tudo que a gente fez até agora aqui é em relação à parte de combinação de dados. Mas a gente pode chegar em algum momento que nós vamos ter esse mesmo problema, mas referente a regras de negócio. Então o Composer, você vai ter um Service Composer, que é um cara muito claro nesse nosso caso. E o que ele faz aqui, esse nosso Service Composer? Deixa eu pegar aqui o Service Composer.

**[00:49]** Esse nosso Service Composer aqui, ele vai ser responsável a partir de dados ou operações que você registra no microserviço A, registra no microserviço B. Ele como um microserviço C, ele vai operar, fazer operações com os dados, e com essas operações com os dados, ele vai retornar um resultado final. Então perceba aqui, que nesse caso, são regras de negócio podendo rodar aqui, aqui e aqui, para daí ele gerar um resultado final. E muitas vezes, essas regras de negócio, elas podem ser inclusive chamadas.

**[01:40]** Vamos imaginar que para eu, por exemplo, pegar todos os meus clientes, eu estou aqui no microserviço A, e no microserviço B eu tenho os meus produtos. Então como que eu consigo, por exemplo, gerar um modelo matemático, sei lá, dos produtos mais comprados, por tipo de idade de clientes, e conforme a gente chegar num nível de idade, num range de idade, a gente vai ter que, por exemplo, enviar um e-mail com uma determinada promoção. Então olha só que maluquice galera, eu posso bater no serviço A, passar um ID do meu produto, bater no serviço B, vendo, baseado nesse produto quem comprou, pegar esses dados, obviamente que eu vou juntar, vou fazer um processamento e vou, sei lá, disparar um e-mail.

**[02:44]** Nesses nossos casos aqui, se você perceber, a gente está fazendo API Composition e não necessariamente fazer API Composition é trabalhar de forma super, ultra, sincrona, porque eu posso deixar isso aqui rodando de back em background, e isso aqui pode rodar em background, isso aqui pode ser um job, e eu não tenho front-end para esse tipo de coisa. Eu simplesmente vou fazer essa operação com os meus dados, e essa chamada aqui, ela pode ser síncrona, ela pode funcionar de forma síncrona, de tempos em tempos.

**[03:36]** Ainda assim, todas essas complexidades e esses problemas eu ainda posso ter. Então, olha só galera, trabalhar com API Composition não é algo incomum. É muito comum você ter um microserviço que chama um, que chama outro, baseado nesses resultados dos dois, você gera um terceiro resultado, e se você já faz isso o tempo todo e não sabia como isso era chamado, você saiba que isso aí é chamado de API Composition Pattern. Tem patterns para regras de negócio, para sem regras de negócio, como utilizações com API Gateway, sem API Gateway, um terceiro serviço pegando dados dos dois, para geração de relatórios é muito comum, às vezes você tem que gerar um microserviço para pegar dados de outros microserviços, mas o maior ponto, um dos pontos muito importantes aqui de alerta, eu vou até colocar aqui, um ponto de alerta, quando a gente tem que colocar aqui, você sempre tem que pensar em resiliência, e o porquê que eu estou falando isso, se os dados do microserviço A vem, mas os dados do microserviço B não vem, e o vem aqui é de vir, não é de não vem, ou seja, se eu dou um get nesses dados aqui, o que acontece

**[05:20]** aqui para mim galera, eu vou ter que me virar e tomar uma decisão de ver, eu consigo responder isso, nem que seja com uma informação reduzida para o meu client, somente com os dados de A, ou vice-versa, então essa parte de resiliência é muito importante, porque você sempre vai ter que ter o que? Um plano B, caso algo esteja fora, ou se comportando de forma inesperada, então você sempre vai ter que pensar, se trabalhar com resiliência para a gente sempre foi importante, aqui está um exemplo mais do que claro, de como ter microserviço resiliência são importantes, lembra, a gente tem que tomar muito cuidado galera, porque os microserviços eles tem que ser autônomos, mas esse cara aqui, ele não tem tanta autonomia, se esses dois microserviços não estiverem ok, ele tem a autonomia de servir dados que ele já tem, mas novos dados ele fica rodando capenga, então sempre olhem para os microserviços e pensem, esse cara é autônomo? Esse cara consegue sobreviver sem esses dois? Será que realmente eu preciso desse cara? Será que não é melhor eu gerar esse land point no A e o A só chamar o B e está tudo bem? Então, assim galera, não existe uma bala

**[07:03]** de prato, não existe a melhor solução, depende do contexto, mas o mais importante que você tem que se ligar sempre, é saber que você tem opções, o que eu quero nesses próximos vídeos aqui, é dar as opções para você, de saber que muita gente já pensou nelas, bacana? Um grande abraço para você e até o nosso próximo vídeo.

---

← [API Composition parte-1](../m06-patterns/f324-m06-a01-api-composition-parte-1.md) · [Decompose by business capability](../m06-patterns/f324-m06-a03-decompose-by-business-capability.md) →
