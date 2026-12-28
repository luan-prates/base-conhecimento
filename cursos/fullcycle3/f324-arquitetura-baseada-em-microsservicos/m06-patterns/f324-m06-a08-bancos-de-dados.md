---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 8
titulo: "Bancos de dados"
duracao: "09:20"
status: transcrita
conteudo_id: 9332
video_id: "b1ee0930-de40-496e-9fb5-b9146874e4ec"
temas: []
---

# Bancos de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [BFF](../m06-patterns/f324-m06-a07-bff.md) · [Relatorios e consolidação de informações](../m06-patterns/f324-m06-a09-relatorios-e-consolidacao-de-informacoes.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar de um tema polêmico e que acaba gerando muitas dúvidas quando a gente está falando sobre micro-serviços. O que acontece? A gente vai falar um pouco de bancos de dados. Bom, seguindo a nossa lógica que a gente falou até agora em relação a micro-serviços, a ideia é que o micro-serviço seja o mais independente possível. Então eu tenho o micro-serviço 1, tenho aqui o micro-serviço 2 e vamos imaginar agora aqui que eu tenho o meu banco de dados. O que acontece aqui nessa situação quando nós temos nossos bancos de dados?

**[00:47]** Eu consigo fazer com que o micro-serviço 1 acesse esse banco de dados, eu consigo fazer com que esse micro-serviço 2 acesse o banco de dados. Nesse ponto aqui a gente tem uma baita vantagem, por quê? Porque a maior dificuldade hoje em dia quando a gente trabalha com micro-serviços no final das contas é a parte de comunicação, ou seja, quando o micro-serviço tem que falar com outros micro-serviços. Agora, se esses caras estão compartilhando o mesmo banco de dados, a gente evita muitas voltas de comunicação, exatamente porque você consegue acessar os dados diretamente.

**[01:35]** Bom, eu não preciso nem falar que isso aqui é uma baita vantagem e muita gente utiliza dessa forma, ou existem situações que a sua vida vai ser facilitada muito dessa forma. O que muita gente faz e que tem que tomar muito cuidado nesse processo é conseguir definir pedaços do banco de dados onde você sabe quais são os seus dados, os dados que o seu micro-serviço mais acessa em relação ao do outro micro-serviço. Invariavelmente todo mundo vai começar a acessar dados de todo mundo, então você tem que ter um belo de um combinado.

**[02:21]** Agora, perceba, toda vez que eu vou tentar quebrar um sistema monolítico em sistemas baseados em micro-serviços, se eu manter o banco de dados compartilhado, ainda assim é muito mais fácil, é muito mais suave essa minha migração desses micro-serviços, porque não existe essa barreira tão forte na área de comunicação, eu consigo garantir consistência, eu consigo garantir processos de transação que a gente vai realizar no banco de dados, resolve muito os meus problemas de concorrência, então nesse caso aqui a gente tem muitas e muitas vantagens. Por outro lado, qual que é o nosso grande problema nesse caso?

**[03:13]** Se o micro-serviço 2 fizer uma alteração no esquema aqui, pode quebrar o micro-serviço 1. A gente tem um outro problema aqui nesse caso, que é o seguinte, se esse micro-serviço 2, ele começa a ter muito acesso ao banco de dados, e esse banco de dados dá uma reada, o micro-serviço 1 vai ter uma queda de performance por conta disso. Por isso que desde quando nós falamos sobre micro-serviços, a gente acaba falando que os micro-serviços tem que ser independentes o mais autônomo possível, por quê? Porque ele é responsável pelo seu próprio banco de dados, então isso aqui acaba ajudando muito a nossa situação, porque você evita interferência externa, você fica livre para mexer no seu próprio esquema, você não depende de qualquer outro cara, ficar combinando isso em relação às equipes.

**[04:17]** Então eu não sei se você consegue perceber como tudo tem vantagem e tudo tem desvantagem. Agora honestamente, eu não acho que tenha certo e errado, se você falar com muitas pessoas hoje em dia, muitas delas vão falar o seguinte, olha, você não pode compartilhar banco de dados em micro-serviços por conta da independência, todos esses motivos que eu estou falando para você. Mas o que acontece? Não é fácil você fazer a migração de um banco de dados, ainda mais aquente um banco de dados que está recebendo milhões de acessos a todo momento.

**[05:06]** Então o que acontece? A minha principal dica aqui para você é o seguinte, se você está passando por um processo de quebrar o seu sistema em micro-serviços e tudo mais, o que eu faria hoje? Eu não migraria o banco de dados de cara, e daí muita gente pode falar, nossa Wesley, não sei o que, boa prática e tal. Eu faria o seguinte, eu faria um processo de transição, ou seja, vai ser um processo muito mais seguro, muito mais tranquilo, por quê? Porque primeiro você sobe os micro-serviços, aí o que vai acontecer nesse momento?

**[05:51]** Você vai começar a perceber cada vez mais quais as tabelas que você usa mais, quais são os dados que você mais acessa, quais dados que você precisa, quais dados que você não precisa, e depois disso você começa a fazer o quê? Você cria essa nova estrutura no seu próprio banco de dados individual, começa a fazer essa migração e mantém as coisas rodando em paralelo, até que vai chegar um momento que você vai desligar o acesso do outro lado e vai ter totalmente o seu banco de dados, e obviamente você vai ter que fazer o seu processo de comunicação síncrona-síncrona para conseguir manter o seu banco de dados atualizado, quando dados que você não mexe são atualizados em outros lugares do sistema.

**[06:40]** Mas ainda assim, galera, preste atenção que isso aí é um processo de maturidade. Se não você tenta mexer em muita coisa ao mesmo tempo, obviamente se você já tem experiência, está tudo ok, mas se você quer fazer um processo de transição mais tranquilo, fazer essa migração do banco de dados depois talvez seja uma forma um pouco mais tranquila, desde que você faça, certo? Eu acho que a todo momento vale a pena sempre falar, um banco de dados por micro-serviço e acabou. Entenda isso como uma guideline e entenda isso como um objetivo a ser seguido.

**[07:27]** Então, vamos lá, você pode ter um padrão de banco de dados compartilhado, você pode ter um padrão com banco de dados individuais. Agora, uma coisa que eu já consigo adiantar aqui para você, e que essa é uma das perguntas inclusive que a gente vai falar nos vídeos a seguir, que é o seguinte, relatórios, o que isso significa? Vamos imaginar que você quer gerar um relatório consolidado, como que você faria? Esses dados são espalhados por múltiplos bancos de dados, como que você faria isso? Então a gente vai falar sobre esse assunto aí já nos próximos vídeos, mas eu acho que isso que eu acabei de falar, eu acho que dá para você usar como uma guideline.

**[08:20]** O importante é você ter uma big picture de tudo isso e saber que você pode fazer essa transição. É importante você fazer essa transição, mas você também não está cometendo nenhum crime ao criar microserviços com bancos compartilhados, e depois você ir fazendo essa separação. Isso é uma opinião minha, eventualmente você pode conversar com outras pessoas e as outras pessoas falarem, não, no dia 1 eu tenho que estar com banco de dados separado, e está tudo bem, entendeu? É uma questão de direção. Eu prefiro fazer essa transição e você tem mais tranquilidade e você tem mais tempo para perceber quais os dados você mais utiliza para criar o seu banco de dados, somente com os dados que você realmente vai utilizar.

**[09:17]** Fechou? Então até o nosso próximo vídeo.

---

← [BFF](../m06-patterns/f324-m06-a07-bff.md) · [Relatorios e consolidação de informações](../m06-patterns/f324-m06-a09-relatorios-e-consolidacao-de-informacoes.md) →
