---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Exemplo de uso freestyle do REST"
aula: 6
titulo: "Uso pobre dos status code"
duracao: "05:38"
status: transcrita
conteudo_id: 14744
video_id: "856ad36b-04e7-4301-a612-697504abd989"
temas: []
---

# Uso pobre dos status code

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Exemplo de uso freestyle do REST](f406-m03-exemplo-de-uso-freestyle-do-rest.md)

← [Mal uso de media types](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a05-mal-uso-de-media-types.md) · [Não ser stateless](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a07-nao-ser-stateless.md) →

## Transcrição

**[00:00]** E tal, das beleza? Continuamos a passar aqui o nosso curso de REST. Agora vamos falar sobre o mau uso de status codes. À medida que a web foi evoluindo, inclusive quando o HTTP versão 1.1 ali que o Warfield participou foi criado, foi adicionado alguns status codes. Os status codes servem justamente para a gente poder ter uma linguagem melhor ainda de informar qual o resultado daquela solicitação que você teve. Nesse caso do REST, representando a mudança de estado. Pode ter acontecido um erro, pode ser meu como servidor, ou seu como um cliente, ou às vezes esse recurso aqui eu tenho que redirecionar, ou dependendo do erro que aconteceu aconteceu nós podemos ser mais específicos.

**[00:48]** Então existe toda uma variação para que a gente tenha uma melhor disposição das informações do que aconteceu. E a nossa aplicação não faz isso. Vamos aqui pegar o caso de um cliente que não existe. de um cliente que não existe, né? Se eu passar aqui esse customer, tentar pegar um customer com esse customer aí de sem nenhum valor, o que ele vai responder? Customer not found e um 200. Isso aqui está errado, tá? Porque 200 é status code de sucesso. E você não conseguiu encontrar o customer. A gente vai falar, na hora que for implementar, vou falar mais especificamente. Isso aqui, inclusive, gera debate às vezes em desenvolvedores que isso aqui está certo.

**[01:35]** Isso aqui não está certo. Essa API, no final das contas, ela não está utilizando nenhum outro status code. É sempre, ah, vai 200 mesmo. Então, é basicamente que a história, você falhou com sucesso. Olha que bonito. Você acabou falhando com sucesso. Se eu criar aqui um customer, por exemplo, com dados inválidos, faltando o nome, olha o que vai acontecer. Eu tentei criar esse customer, ele me retornou aqui, inclusive os dados que eu enviei, e está aqui a mensagem que não está muito descritiva, isso aqui é um outro problema também, acaba sendo do próprio MediaType porque eu não tenho uma padronização dos retornos dos dados, mas eu tenho 200, acabamos de falhar com sucesso novamente.

**[02:26]** Isso vai fazer com que quem consuma a sua API vai ter que ter um controle muito mais apurado, ele não tem ideia do que pode vir no 200, pode vir tudo de erro do servidor, erro de dados que você está enviando, o próprio sucesso, como que você vai saber de fato que isso aqui errou, você vai ter que ter um fazer um adivinho, você vai ter que ser uma pessoa que prevê o futuro, e pense a gente tem aqui uma série de endpoints não vai ter como prever, então o tratamento disso aqui vai ser muito complicado vai dar muitos problemas, justamente a gente cria essa interface uniforme, a gente está falando aqui o tempo inteiro de interface uniforme, para que fique fácil realizar essa comunicação com a API.

**[03:15]** Eu acho que não tem mais nenhum outro erro, ou tem aqui em relação ao Customer, se eu tentar criar ele duas vezes, isso aqui também já vai acontecer Deu um 200 novamente, mas aí Não retornou um JSON Pega-se A exceção que a aplicação acabou lançando E você coloca um texto aqui E ainda um HTML Aqui em cima, a gente não sabe se isso aqui é um HTML Pode ser apenas um texto, né? E aí, como que eu vou tratar essa mensagem? Eu tenho toda hora um padrão diferente também. Entra no MediaType, né? Eu não sei como fazer. Pode vir cada hora uma coisa, né? É você... É como se você estivesse naquelas máquinas lá de Las Vegas e joga sua moedinha e cruza o dedo para ver o que vai acontecer.

**[04:08]** Imagina você se comunicar com uma API dessa, está vendo como que gera uma série de problemas? Porque você não vai tendo padrões, a API vai crescendo e aí vai virando uma mistura do que cada um acha que é correto. Então, não tem padrão de nada aqui em relação a status code é somente 200 pra tudo e pronto, vão até pegar aqui o caso do customer quando eu vou excluir até que aqui não estaria muito ruim mas tem outras coisas tem outro status code que seria melhor adequado nesse caso, tipo muitas vezes a gente mandou os dados, fez o processamento correto e aí você tem que colocar além do 200 a mensagenzinha lá, ah, aconteceu com sucesso, mas se já tá no 200, já aconteceu com sucesso precisa realmente dessa mensagem aqui é justamente o preciosismo em cima do próprio REST.

**[05:10]** Isso aqui, pessoal, não é REST, tá? Isso aqui não é REST. Isso aqui é um uso mau. Você está usando o HTTP de forma totalmente freestyle. É o que eu estou falando. Não tem problemas de você fazer isso. Você pode fazer. O seu sistema pode funcionar por anos e pode retornar milhões para a sua empresa. Mas se você continuar a manter isso aqui, vai perder o controle. Esse é o ponto. Show de bola. Então, vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Mal uso de media types](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a05-mal-uso-de-media-types.md) · [Não ser stateless](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a07-nao-ser-stateless.md) →
