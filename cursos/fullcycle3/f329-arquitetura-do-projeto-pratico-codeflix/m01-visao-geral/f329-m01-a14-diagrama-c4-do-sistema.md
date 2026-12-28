---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 14
titulo: "Diagrama C4 do sistema"
duracao: "08:06"
status: transcrita
conteudo_id: 7618
video_id: "f4f48cca-81f0-4a03-a45e-c6340918f06f"
temas: []
---

# Diagrama C4 do sistema

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Desenvolvimento e deploy](../m01-visao-geral/f329-m01-a13-desenvolvimento-e-deploy.md) · [Download do Diagram C4](../m01-visao-geral/f329-m01-a15-download-do-diagram-c4.md) →

## Transcrição

**[00:00]** Bom pessoal, e para a gente finalizar com chave de ouro, eu preparei aqui para vocês um diagrama C4, focado na parte de containers, ou seja, para a gente conseguir ter uma ideia geral de tudo que vai ter aqui nos nossos sistemas, e esses sistemas são administrados por nós. Somente para você ter uma ideia, quando a gente está criando um diagrama C4, a gente tem diagramas de contexto, onde a gente tem os sistemas, a gente tem sistemas externos que a gente acaba se falando, mas o que acontece? Quando nós temos diversos micro-serviços, e esses micro-serviços fazem parte de um sistema único, e eles são administrados por você mesmo, normalmente você já faz essa visão baseada em containers.

**[00:54]** Então uma coisa que eu queria mostrar e compartilhar aqui contigo, para ficar um pouco mais fácil tudo que a gente, para que a gente consiga entender tudo melhor, aqui baseado nesse diagrama. Então olha só que interessante pessoal, eu vou aumentando o zoom aqui para ficar mais fácil, conforme a gente vai olhando aqui. Nós temos três tipos de pessoas que vão acessar o nosso sistema, a gente tem o assinante da plataforma, que assina a plataforma para ver os vídeos, a gente tem os assinantes, o administrador dos assinantes, e a gente tem o administrador do nosso catálogo de vídeos. Então olha só que interessante, o assinante da plataforma, o que esse cara pode fazer aqui de forma geral? Ele vai poder assistir os vídeos, então ele vai acessar o nosso catálogo de vídeos, que vai ser feito em React, e esse catálogo de vídeos, o que ele faz?

**[01:49]** Ele acessa uma API, que é a nossa API do catálogo de vídeos, legal, show de bola, isso aqui está muito claro, acredito aí para todo mundo, legal. Agora uma coisa interessante também, em relação a tudo isso, que é o seguinte, o assinante da plataforma, o que ele vai fazer aí no final das contas? Ele também vai acessar a plataforma de assinatura, onde ele faz a assinatura do usuário. Então isso é um ponto importante, ele vai cadastrar, ele vai contratar seu plano aqui, e da mesma forma que ele vai contratar o plano aqui, a gente vai ter o administrador de assinantes que também gerencia e utiliza essa plataforma. Agora uma coisa interessante de tudo isso é que tanto esse cara quanto esse cara, essa plataforma aqui utiliza como ponto de autenticação o nosso Key Cloak, que faz a autenticação aqui do usuário, legal?

**[02:48]** Olha só que interessante, e olha só que bacana também é que toda vez que o assinante da plataforma quiser acessar a plataforma, ele faz autenticação também pelo Key Cloak, que é o nosso serviço de identidade, legal? Então esse aí é um ponto importante para a gente se ligar. Agora tem coisas mais interessantes aqui também, que é o nosso administrador do nosso catálogo de vídeos, ele gerencia os vídeos, os catálogos e as categorias dos nossos vídeos. Esse cara aqui ele vai acessar o nosso front-end de administração do catálogo de vídeos, que vai ser uma SPA feita aqui em React. Então olha só que interessante, porém para essa SPA funcionar e para esse cara conseguir acessar, ele tem que se autenticar também aonde?

**[03:36]** No Key Cloak, está aqui feita essa autenticação. E aí o que acontece, que coisa interessante aqui para a gente também é o seguinte, olha só que interessante, quando esse cara que for conversar, precisar fazer as ações, ele vai acessar o nosso back-end, que vai ser a API que ele vai conversar. E aqui nessa nossa API, olha só que interessante, essa API aqui, ela vai ter um banco de dados próprio, que vai ser uma SQL, onde tem todos os dados dos vídeos guardados aqui com ele, legal? Então isso aí é um ponto importante. Agora, a cereja do bolo está aqui nessa comunicação, pode parecer até algo complicado, mas não é.

**[04:22]** Olha só que interessante, esse administrador do catálogo de vídeos, o que vai acontecer? Ele tem uma ligação assíncrona, por isso que a gente tem esses tracinhos tracejados, significa que é uma comunicação assíncrona, que vai acontecer o seguinte, o nosso encoder de vídeo, que é o camarada que vai encodar o nosso vídeo, ele vai ficar consumindo os dados via RabbitMQ na fila novos vídeos, vídeos.new aqui. E toda vez que surgir um novo vídeo, ele consome esses dados para começar a encodar. E toda vez que ele terminar de encodar um vídeo, ele vai publicar aqui também, numa fila chamada vídeos.converter, falando que o vídeo está convertido.

**[05:10]** Agora, olha só que interessante, da mesma forma, esse back-end aqui, ele vai ficar lendo e consumindo os dados daqui via a fila vídeos.converter, então toda vez que aparecer um vídeo convertido, esse cara vai consumir aqui e vai mudar o vídeo como publicado para que ele seja visível lá na nossa plataforma, lá no catálogo de vídeos. Então isso aí é um ponto importante para a gente trabalhar. E obviamente, cada vez que a gente fizer o upload de um vídeo, o que vai acontecer? A gente vai publicar falando que existe um vídeo novo e que esse vídeo foi publicado num bucket. E esse bucket aqui é um bucket raw, ou seja, o vídeo bruto que a gente está recebendo aqui via HTTP e vai ficar gravado ali no GCP, no Google Cloud Platform aqui para a gente.

**[06:06]** E esse encoder de vídeo, olha só que interessante. Toda vez que ele encodar o vídeo, ele vai jogar esse vídeo aonde? Num vídeo convertido, ou seja, num bucket específico de vídeo encodado. E toda vez que ele precisar iniciar o processo de encodem, ele vai ter que fazer o download desse vídeo nessa parte, nesse bucket raw aqui para a gente. Então de forma geral, galera, aqui está o diagrama C4, onde a gente tem aqui basicamente todos os nossos bancos de dados, os serviços que a gente vai utilizar. Se você olhar aqui, a gente tem o Apache Kafka e o Kafka Connect. Então o Kafka Connect, ele acessa os dados daqui, via um conector chamado The Vision e para acessar o MySQL, pega os dados que estão no MySQL e joga num Elasticsearch através de um SYNC, de um conector SYNC aqui do Kafka Connect chamado de Elasticsearch, SYNC Elasticsearch aqui para a gente.

**[07:06]** E obviamente que todos esses dados, eles ficam gravados aqui no Apache Kafka, num tópico do Kafka aqui, legal? Então essa que é a ideia do nosso sistema de forma geral, essa é uma forma um pouco mais sucinta para a gente ver tudo, apesar de ter muita coisa se conectando. Já dá para perceber que quando você bate o olho, você vê as coisas conversando. É um ecossistema bacana, mas eu acho que fica cada vez mais claro. A gente poderia ter simplificado um pouquinho mais e ter colocado apenas uma comunicação assíncrona, mas eu resolvi colocar todas as relações para ficar muito claro o que cada cara aqui está fazendo. Bacana? Então fica aí o nosso diagrama C4 do nosso projeto, esse diagrama ele está mostrando ao nível de container, tá bom?

**[07:55]** Então é isso aí, espero que você tenha gostado, eu acredito que agora a gente está pronto para colocar a mão na massa e começar a desenvolver o projeto prático. É isso aí.

---

← [Desenvolvimento e deploy](../m01-visao-geral/f329-m01-a13-desenvolvimento-e-deploy.md) · [Download do Diagram C4](../m01-visao-geral/f329-m01-a15-download-do-diagram-c4.md) →
