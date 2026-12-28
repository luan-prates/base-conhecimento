---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 9
titulo: "Event sourcing vs Command sourcing"
duracao: "09:05"
status: transcrita
conteudo_id: 10067
video_id: "4250cb92-d433-4050-8afa-1fda564f6cf8"
temas: []
---

# Event sourcing vs Command sourcing

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [CQRS e separação física de dados](../m01-base-conceitual/f325-m01-a08-cqrs-e-separacao-fisica-de-dados.md) · [Como implementar CQRS](../m01-base-conceitual/f325-m01-a10-como-implementar-cqrs.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou um pouquinho sobre a separação física de dados quando nós estamos trabalhando com CQRS, mas uma coisa que normalmente o Greg Young fala quando a gente está conversando sobre CQRS é o que? Ele junta esse cara aqui com, vou aumentar bem a fonte aqui, ele junta muito isso aqui com event sourcing, isso aqui galera é um pouco controvérsio, porque tem muitas pessoas que dizem eu posso trabalhar com CQRS e não trabalhar com event sourcing, já pelo que você pode perceber no posicionamento do Greg Young, esses caras eles andam de forma conjunta e eu quero destrinchar um pouco esse assunto aqui com você, vamos pensar o seguinte pessoal, quando nós estamos falando de CQRS, a gente está falando dessa separação, muitas vezes aqui essa leitura ela vai estar numa estrutura diferente na estrutura de gravação, agora a minha pergunta aqui que eu tenho para você é, como?

**[01:38]** Na hora da gravação eu vou ter que escrever em vários bancos de dados só para eu ter uma view materializada? Eu vou ter que ter um outro sistema fazendo essa materialização o tempo inteiro? Como é que funciona essas coisas? Então o que acontece, se você pensar que todos os comandos que acontecem aqui geram efeitos colaterais e a gente recebe aqui em cima todos os eventos, o que eu posso fazer aqui com esses todos os meus eventos? Eu posso fazer o que? Um playback dos meus eventos e na hora que eu faço o playback dos meus eventos, eu posso pegar um outro tipo de banco de dados, sei lá, um NoSQL por exemplo, e pegar os dados que estão aqui e jogar no formato que eu estou querendo aqui, da forma que eu quiser.

**[02:45]** Eu posso pegar os dados que estão aqui e eu posso colocar num banco de dados com grafo, entende? Então se você pensar bem, materializar essas views muitas vezes vai ser mais do que necessário e uma das formas para você materializar é pegando tudo que está acontecendo aqui e materializando as views para que esse lado do sistema aconteça. Então se você olhar por esse ponto, o event sourcing é mais do que necessário para que você consiga trabalhar com CQRS, porque se você tiver apenas comandos e na hora que você for fazer consulta, você for usar o mesmo banco de dados de gravação sem nenhuma view materializada, você pode, não está errado inclusive, mas essa consulta aqui às vezes pode ser um pouco mais hard de se fazer, não pode ser tão performático dependendo da situação, entendeu?

**[03:53]** Então assim, é muito comum onde você chegar e ouvir falar sobre CQRS, você vai ver também as pessoas falando sobre event sourcing. Eu estava assistindo uma entrevista do Greg Young e ele falou uma coisa até um pouco curiosa aqui, que é o seguinte, olha só que louco que ele falou, e isso eu nunca tinha nem pensado em falar. Ele chamou isso aqui de command sourcing, olha só que loucura galera, o que isso significa? Você pode ter todos os comandos e você pode fazer o playback dos seus comandos na sua aplicação e daí você deve estar pensando, como assim Wesley?

**[04:52]** Como assim fazer playback dos comandos? Olha só que interessante galera, você concorda comigo que o event sourcing, ele no final das contas, ele é o resultado de um evento que foi gerado? Sim, esse resultado é o processamento de algo que aconteceu, legal? E esse processamento de algo que aconteceu, aconteceu em um momento do tempo, numa linha do tempo. Vamos imaginar que eu executo um comando, sei lá, em 1998, onde se eu fizer essa compra vai ter uma determinada taxa de juros e uma forma de calcular imposto, e aí eu tive um resultado de um evento.

**[05:48]** Com esse event sourcing aqui, os eventos daqui, eles têm o resultado de algo que foi processado naquele período, ok? Mas eu não tenho aqui, no event sourcing, quais foram os comandos executados para eu ter esse resultado, você concorda comigo? Eu não tenho essa informação, eu só tenho o resultado do que aconteceu. Agora, olha que interessante, já pensou se eu pudesse ter o armazenamento dos comandos que eu executei e pudesse fazer o playback, ou seja, todas as minhas requests, não seria muito interessante?

**[06:44]** Se eu pegar todas as requests que eu tenho agora e dar um playback, fazer um playback, e dessas requests que aconteceram, sei lá, em 1998, e ver qual seria a diferença agora dos dados dessas duas aplicações, vamos imaginar uma coisa, eu estou pensando alto aqui junto com você na hora de explicar, mas o que acontece? Eu não sei se você manja, mas quando você está trabalhando com bolsa de valores e coisas desse tipo, você vai ver a sua ação, você tem um histórico dos últimos cinco anos do que aconteceu com aquela ação, você pode olhar e ver, para tentar pensar numa posição se você vai comprar mais, se você vai vender, se vale a pena você investir naquele ativo ou qualquer coisa desse tipo, dos cinco anos atrás.

**[07:42]** Agora já pensou que interessante, hoje, você executar todos os comandos que foram executados nos cinco anos atrás, para ver qual o resultado que daria, não sei, podem ter diversas situações que isso faça sentido, eu não estou dizendo, a partir de agora, que você tem que usar comand sourcing, olha só, a gente estava falando sobre CQRS e event sourcing, mas isso aqui foi algo bem interessante, bem curioso, que eu acabei achando, do que o próprio Greg Young falou. Mas de uma forma geral, pessoal, é super importante você conseguir entender esse desmembramento e saber que essa consulta, ela não precisa estar alinhada aos agregados do seu domínio, porque elas só querem retornar informações, o event sourcing, ele vai te ajudar a mudar os formatos do banco de dados, vai te ajudar com a parte de auditoria, vai te ajudar com uma pancada de coisa e pode ser uma ótima opção para você utilizar em conjunto com o CQRS, agora, uma coisa que você deve estar pensando é, como que eu implemento o CQRS?

**[09:01]** Vamos falar disso no próximo vídeo.

---

← [CQRS e separação física de dados](../m01-base-conceitual/f325-m01-a08-cqrs-e-separacao-fisica-de-dados.md) · [Como implementar CQRS](../m01-base-conceitual/f325-m01-a10-como-implementar-cqrs.md) →
