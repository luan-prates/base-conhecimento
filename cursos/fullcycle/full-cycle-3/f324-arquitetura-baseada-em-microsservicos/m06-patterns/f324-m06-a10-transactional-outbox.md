---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 10
titulo: "Transactional Outbox"
duracao: "13:18"
status: transcrita
conteudo_id: 9334
video_id: "7206d8cb-04f3-403f-89c2-882350980a21"
temas: []
---

# Transactional Outbox

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Relatorios e consolidação de informações](../m06-patterns/f324-m06-a09-relatorios-e-consolidacao-de-informacoes.md) · [Secret Manager](../m06-patterns/f324-m06-a11-secret-manager.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar de um assunto que, na minha opinião, é um dos assuntos mais importantes quando a gente está falando sobre micro serviços, que envolve resiliência, ou seja, você ter um plano A, um plano B e garantir que você não vai perder informação, fazendo com que o seu micro serviço trabalhe da forma mais correta possível, de acordo com o contexto que ele tem, de acordo com os sistemas que estão no ar em volta dele e tudo mais. Então eu quero dar um exemplo aqui muito claro do que eu quero falar e depois eu vou colocar o nome desse padrão aqui somente para ajudar a gente. Vamos imaginar o seguinte, eu tenho um micro serviço A, micro serviço 1 aqui, e eu tenho um micro serviço 2.

**[00:53]** O que acontece? Vamos imaginar que em determinado momento, o micro serviço 1 vai ter que fazer uma chamada para o micro serviço 2, uma chamada de API mesmo, HTTP aqui. Mas o que acontece nesse momento? Esse micro serviço aqui, ele vai, adivinha, ele vai sair do ar, cadê a minha cor aqui? Esse micro serviço, ele sai do ar exatamente nesse momento. O que eu faço com essa mensagem, e aqui eu vou colocar normalmente como eu costumo brincar, sete dígitos, ou seja, é uma transação para cima de milhão, certo?

**[01:52]** O que acontece se esse micro serviço estiver fora? Esse cara aqui vai fazer um retry, e esse cara aqui vai ficar fora do ar por X tempo. Se você olhar bem, hoje em dia, como que você faz isso? Eu garanto que no seu sistema, estou brincando, mas vai saber, nunca a gente sabe, que você ia perder essa transação, ia dar um pau, você ia dar um exception, e daí você ia ver o que ia fazer, ou às vezes você nem pensou num plano de contingência, e aí deu ruim a história aqui para você, legal? Então o que acontece, perder essa transação é muito crítico, mas você não consegue garantir que o seu micro serviço vai estar funcionando 100%, porque ele depende diretamente de outro micro serviço aqui para a gente.

**[02:50]** Então o nosso principal ponto aqui para a gente pensar é, como garantir que você não vai perder essa mensagem? Como garantir que quando esse micro serviço voltar para o ar, essa mensagem vai ser processada? E eu sei que de cara você tem uma solução. Se um dia você já ouviu falar em filas, mensageria, broker, etc, eu mando para lá e fico tranquilo, mas não, vamos fingir que não existe message broker aqui no meio dessa história. Como que você faria isso? Bom, fazer isso é algo necessário para todas as situações.

**[03:37]** Na real, eu recomendo que você faça isso para tudo, se você puder. A parada é a seguinte, você vai ter uma tabela aqui no seu banco de dados, essa tabela vai ter um ID da mensagem, ela vai ter para qual micro serviço, estou dando um exemplo, ela vai ter a metadados, ela vai ter provavelmente aqui um timestamp e ela vai ter aqui a request que você tem que fazer.

**[04:25]** Então basicamente, o que vai acontecer aqui nesse momento? Antes de você chamar diretamente esse cara, você vai primeiro persistir os dados nessa tabela e uma vez que os dados são persistidos, o que você vai fazer? Você vai mandar a sua requisição, quando essa requisição estiver ok e você receber a resposta, o que você vai fazer? Você vai chegar aqui e deletar.

**[05:15]** Eu vou até tirar daqui, senão vai parecer a impressão que o microserviço 2 vai deletar, mas o seu próprio microserviço 1 deleta após response. Então o que acontece galera? Uma vez que você consegue fazer isso, se esse cara está fora do ar, você tem todas as suas requests pendentes e aí o que você vai fazer no final das contas? Você vai colocar um processo seu, do próprio microserviço 1, MS1, consumer e esse cara vai ficar fazendo o que no final das contas? Ele vai ficar lendo essa tabela aqui e ele vai fazer o que?

**[06:08]** Mandar as requisições que não deram certo aqui pra esse cara. Você manda a requisição, deu tudo certo, você apaga. Deu problema na requisição, ok, você vai pra outra e aqui você vai encher de linhas aqui. Esse cara aqui vai ficar lendo de tempos em tempos essa tabela, vendo as transações que foram perdidas e reenviando pra cá. Quando reenviar você pode apagar aqui, você não precisa guardar dados nessa tabela, você lê e depois apaga, entendeu? Quais soluções que você pode utilizar pra fazer essas informações aqui, tá? Eu vou dar um exemplo aqui de banco de dados e situações que você pode trabalhar.

**[06:55]** Algumas opções de bancos que você pode utilizar. Você pode utilizar um RDBMS, um banco de dados relacional, você pode criar uma tabela lá no seu próprio banco de dados, mas eventualmente você não quer ficar misturando as bolas, uma coisa são os dados do seu sistema, outra coisa são dados buferizados, mas você pode utilizar um RDBMS, mas você pode usar um RDBMS ou com esquema separado, por exemplo.

**[07:42]** Você pode utilizar um KVM, um key velho, por exemplo um DynamoDB. Você pode utilizar um cache, como o Redis, e antes de você falar que o Redis não é um banco de dados, você pode falar que ele pode persistir os dados em disco, caso ele dê um caso de crash ou qualquer coisa desse tipo. Então assim, você tem diversas opções que você pode utilizar para essa situação. O importante é o quê?

**[08:29]** Você não ficar misturando essa tabela com a sua própria base de dados. Isso aí é um ponto importante, porque são responsabilidades diferentes, entendeu? Então tente não jogar no seu próprio banco de dados e ponto. Agora, como fazer isso de forma inteligente? O que eu recomendo você fazer, se você puder, é o seguinte, a gente vai falar disso inclusive melhor no próximo vídeo, mas crie um SDK interno na empresa. O que esse SDK interno vai fazer?

**[09:23]** Esse SDK, ele simplesmente faz o seguinte, toda requisição vai, obrigatoriamente, ter um retry, caso não tenha um retry, grava no buffer. E aí, ao invés de você usar a sua forma de como você faz request normal, você dá um doRequest e daí fica com paz de espírito. Porque você sabe que esse doRequest, no final das contas, ele faz o retry, se não der certo ele guarda na tabela.

**[10:16]** Então, você deixa isso automático, transparente para o desenvolvedor que vai trabalhar. Obviamente, existem transações que você precisa pegar realmente os dados na hora. Aí, apenas jogar no buffer não vai adiantar, porque você precisa receber os dados. Você não vai guardar no buffer para depois alguém retornar um CEP para você, isso você precisa da resposta na hora, aí não tem mágica, não tem mágica mesmo, mas eventualmente transações que vão perpetuar um tempo aí no sistema, você consegue trabalhar aqui dessa forma.

**[11:02]** O nome desse padrão, que a gente ficou falando agora e tudo mais, vou colocar aqui. Esse padrão é chamado de Transactional Outbox. Essa Transactional Outbox, ou isso que eu acabei de falar para você, também se aplica a garantias de entrega em sistemas de mensageiria, message broker, sistemas de stream e etc. O que isso significa? Se você manda uma mensagem para o seu message broker e o seu message broker está fora do ar, o que você vai fazer?

**[11:50]** Você vai chorar? Não vai chorar. O que você vai fazer? Você vai guardar uma Transactional Outbox, uma Outbox aqui para você, entendeu? Então isso vai servir tanto com chamadas que você realiza via HTTP, como chamadas se você vai enviar a mensagem para o sistema de mensageiria e o sistema de mensageiria não vai te responder, ou ele vai responder que perdeu a mensagem e que a mensagem não foi persistida, mas como você é uma pessoa esperta, você guarda aqui dentro. Eu já vi, pessoal, empresas, só para você saber, eu já vi empresas que mantém essa tabela e não apagam os dados nessa tabela por medo, honestamente, se você fizer os processos certos, você não mantém esse cara no dia 1, porque se os dados forem enviados para outro microserviço, acabou a responsabilidade desse, acabou, entendeu?

**[12:53]** Então, se você quiser fazer um replay depois dos seus dados, trabalhe de outra forma com Event Sourcing ou qualquer coisa desse tipo, mas esse padrão, ele serve aqui para realmente fazer mensagens entre sistemas não serem perdidas, então você consegue garantir um pouco mais de resiliência aqui nesse nosso caso. Beleza? É isso aí, galera. Um grande abraço e até o nosso próximo vídeo.

---

← [Relatorios e consolidação de informações](../m06-patterns/f324-m06-a09-relatorios-e-consolidacao-de-informacoes.md) · [Secret Manager](../m06-patterns/f324-m06-a11-secret-manager.md) →
