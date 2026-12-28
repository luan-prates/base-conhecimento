---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 9
titulo: "Relatorios e consolidação de informações"
duracao: "17:22"
status: transcrita
conteudo_id: 9333
video_id: "810bfb16-6c82-4d68-8b28-a64b98ed6c96"
temas: []
---

# Relatorios e consolidação de informações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Bancos de dados](../m06-patterns/f324-m06-a08-bancos-de-dados.md) · [Transactional Outbox](../m06-patterns/f324-m06-a10-transactional-outbox.md) →

## Transcrição

**[00:00]** Bom, pessoal, falando ainda sobre bancos de dados, a gente vai pensar em uma situação que realmente é muito louca, que é o seguinte. Vamos imaginar que eu preciso gerar um relatório, vamos lá, vou colocar aqui, relatórios, e o que acontece, eu tenho o microserviço 1, microserviço 2, esses caras têm o seu próprio banco de dados, microserviço 3, aí o que acontece, o seu cliente quer relatórios que um pedaço dos dados estão aqui, um outro relatório que os pedaços dos dados estão aqui, e o relatório que os pedaços dos dados estão aqui.

**[01:03]** Então, de uma forma ou de outra, você vai precisar realizar uma consolidação, porém, não é fácil e não é rápido você simplesmente fazer uma geração de um relatório pegando os dados do 1, se comunicando com o microserviço 2, se comunicando com o microserviço 3, e daí exportar já um relatório aqui para o cara. Isso aqui é muito complexo, já dá para você imaginar, e pode tomar tempo e você pode fazer com que o cliente fique esperando ali na tela do navegador. Então, nesse momento, você vai ter algumas opções. A primeira opção que você vai ter, vai ser a seguinte, gerar o relatório em background fazendo o microserviço consolidar a informação.

**[02:20]** Eu não sei se você já pediu um extrato bancário no banco, alguma coisa que tenha muitos dados e não seja algo comum que você tenha ali no seu dia-a-dia. E daí ele fala, olha, eu quero 24 horas para te retornar esse dado. Por que ele faz isso? É porque consolidar todos esses dados, pegar todos esses dados, pode ser muito custoso, pode fazer com que o usuário fique esperando, pode gastar muito poder computacional em uma hora que tem muito acesso e você quer poupar. Então você fazer essa consolidação depois e depois entregar para o cliente, depois de algumas horas, ou avisar para o cliente que está pronto, manda depois um e-mail para o cara, clica aqui e você vai baixar o relatório, é uma opção.

**[03:06]** Outra opção que você tem aqui nesse momento é o seguinte, você vai criar um quarto microserviço, deixa eu até pintar esse cara aqui, de relatório, o que esse microserviço de relatório faz? Esse cara o tempo todo simplesmente fica se comunicando com outros sistemas e quando você precisa de algum relatório, você vai acessar direto o microserviço de relatórios específicos.

**[04:06]** Mas o que acontece nesse momento? Quando você acessa esse microserviço de relatório específico, você ainda aqui no seu microserviço 1, se comunica com ele, pega as informações do relatório para você trazer para o seu cliente. Então vamos imaginar que eu tenho aqui o meu microserviço 1 e ele vai acessar esse microserviço de relatório para pegar as informações. E uma outra opção que você tem, obviamente, é acessar direto o microserviço de relatório. Então o microserviço 1 acessa o microserviço de relatório para pegar os dados, tem a opção que você acessa diretamente o microserviço 4 e gera o relatório a partir dali.

**[05:15]** E uma opção super interessante aqui também é o seguinte, trabalhar com tabelas de projeção. O que significa isso no final das contas e você pode utilizar o microserviço 4 para fazer isso ou você pode não utilizar e fazer com que o microserviço 1, 2 e 3 façam essa tabela para você. Vamos imaginar aqui que é o seguinte, que eu quero pegar para mim, eu quero gerar o seguinte relatório, vamos imaginar, vamos colocar assim, geração do relatório X. E nessa geração desse relatório, quais são os dados que eu quero pegar aqui para mim?

**[06:06]** Eu vou pegar os seguintes dados, nome, e-mail, telefone, está no microserviço 1. E eu quero pegar saldo, está no microserviço 2. E eu quero pegar, sei lá, prazos, empréstimos realizados aqui para mim. Então se você perceber, imagina que eu quero gerar um relatório com toda essa informação aqui para mim. E cada informação está num microserviço diferente.

**[06:53]** O que você pode fazer? Você pode, como você sabe o formato padrão do relatório, você sabe o quê no final das contas, você sabe como que ele vai ser visualizado, a melhor forma para você conseguir ler esses dados. Então vamos imaginar que nesse momento, o que eu vou fazer, deixa eu ver se esse cara tem alguma tabela aqui, eu vou criar uma tabela projetada aqui. Então o que eu vou fazer? Eu vou ter uma coluna aqui, nome, uma coluna aqui, e-mail, uma outra aqui, telefone, e uma outra coluna aqui, saldo, e uma outra aqui, empréstimos.

**[07:41]** Aqui pode ser até um JSON, sei lá, alguma coisa desse tipo. Legal? E o que acontece aqui nesse aspecto? Vamos imaginar que eu estou trabalhando com uma arquitetura baseada em eventos, que cada vez que alguém fala para eu atualizar o meu nome, eu atualizo o nome no meu banco de dados principal, mas automaticamente eu posso fazer esse microserviço e botar aqui o meu nome Wesley. Legal? O meu e-mail, o meu telefone, aqui para mim.

**[08:26]** Legal? Ou esse microserviço faz essa gravação aqui, toda vez que os dados foram atualizados, porque a gente manda mensagens num Kafka, num RabbitMQ ou alguma coisa desse tipo, ou toda vez que eu atualizar essa mensagem aqui, eu também faço a atualização do dado que está aqui. Então perceba que esse microserviço, ele é responsável para fazer o que no final das contas? Mexer em três colunas. Quando esse microserviço tiver uma mudança de saldo, esse microserviço pode chegar aqui e fazer o que? Ele tem R$10.000, sei lá. Então vamos lá, esse microserviço chega até aqui.

**[09:16]** Opa, opa, deixa eu voltar aqui. Esse microserviço, ele chega até aqui e esse microserviço 2, ele vai até aqui. E o microserviço 3, ele vai até aqui, legal? Então quando você tem isso e você precisar gerar o seu relatório, ao invés de você acessar o seu banco de dados normal, o seu banco de dados principal, você acessa essa tabela projetada aqui e quando você acessar essa tabela, os dados, eles já vão estar totalmente lindões, perfeitos aqui para você, entendeu?

**[10:19]** Então a sacada é ver quem atualiza o que. Vamos lá, deixa eu só formalizar isso aqui no documento, porque talvez eu não tenha sido claro aqui para você. A nossa opção 1 aqui, deixa eu colocar aqui, opção 1 de atualização. A primeira opção aqui é que cada vez que o microserviço 1 mudar o nome, ele muda nos dois bancos de dados, ok?

**[11:10]** Opção número 2, o microserviço 4 escuta os eventos de alteração e faz a atualização da tabela. Com essas opções aqui, você vai ter muito mais tranquilidade de conseguir gerar relatórios em tempo real, porém você sempre vai ter algo que a gente chama de consistência eventual, porque eventualmente os dados aqui não estarão sempre atualizados.

**[12:04]** Às vezes você pode ter alguns milissegundos de diferença, mas é diferença, às vezes você pode ter alguns segundos e etc. Então essa aqui é uma das opções muito importantes na hora de você pensar na geração de relatório. É uma coisa que vem na cabeça de todo mundo. Wesley, estou cada um com microserviço, cada microserviço tem seu banco de dados, e agora para gerar relatórios. Então essa é uma opção bem bacana para você conseguir trabalhar. A gente não saiu falando muito em eventos aqui ainda, então somente para você saber o que é um evento aqui, eu vou colocar aqui para a gente conseguir se ligar. Exemplo de evento.

**[12:56]** Vamos imaginar que o microserviço 1 atualiza o nome, então é gerado um evento chamado de nome atualizado. E esse evento que esse cara está fazendo aqui, que ele acabou de gerar aqui, ele vai publicar esse evento, deixa eu ver se ele tem uma paradinha de fila aqui, ele não tem, mas eu vou colocar esse cara aqui. Ele joga esse cara aqui em um tópico de dados pessoais, por exemplo.

**[13:54]** E nesse momento aqui, quando ele faz essa publicação dessa atualização, o que vai acontecer simplesmente? O que vai acontecer? Todo mundo que tiver interesse em pegar os dados pessoais, vai ficar escutando essa mudança aqui. Então quem que vai ter interesse em pegar essa informação? O microserviço 4, para depois ele atualizar a tabela projetada. Então aqui nesse caso, o microserviço 4 fica ouvindo esses dados, quando o microserviço 1 atualizar, o que ele vai fazer?

**[14:49]** Ele vai chegar aqui, os dados pessoais não, ele vai chegar aqui e vai ter os dados pessoais alterados aqui para ele. Então o que acontece? Você está trabalhando com eventos, e isso aqui, ele pode ser considerado, por exemplo, um message broker, um sistema de mensageiria que fica fazendo a mudança aqui o tempo todo. E o interessante de você trabalhar com esses tipos de sistema, é que mesmo que esse microserviço 4 esteja fora do ar por algum motivo, o dado não é perdido, ele fica aqui paradinho.

**[15:38]** Quando esse microserviço sobe para o ar, ele lê os dados e atualiza essa tabela. Por isso que eu digo que os dados aqui, eles são consistentemente, eles são eventualmente consistentes. Por quê? Porque nem sempre essa informação vai ser a última, mas eventualmente, para um cliente que está querendo um relatório, ele não precisa ter o relatório atualizado no último milissegundo. Entendeu? Então esses tipos de coisa, eles são realmente importantes. Então está aqui as minhas dicas para você, os meus centavos de contribuição em relação a quem está querendo gerar relatório no dia a dia.

**[16:24]** Isso aqui ajuda demais, ou à noite você fica sincronizando e entrega depois as informações. Eu gosto muito dessa opção de ter uma tabela projetada, mas você tem que cada vez mais se acostumar a trabalhar com eventos. Por outro lado, honestamente falando, se você está trabalhando com microserviços hoje, você vai começar sim a trabalhar com eventos, não tem muito para onde fugir em determinadas situações. Mas essa história de eventos a gente vai falar um pouco depois, no próximo módulo e tudo mais.

**[17:11]** Fechadíssimo? Então está aqui os meus 200 em relação a relatórios, bancos de dados, consistência e tudo mais. Até o nosso próximo vídeo.

---

← [Bancos de dados](../m06-patterns/f324-m06-a08-bancos-de-dados.md) · [Transactional Outbox](../m06-patterns/f324-m06-a10-transactional-outbox.md) →
