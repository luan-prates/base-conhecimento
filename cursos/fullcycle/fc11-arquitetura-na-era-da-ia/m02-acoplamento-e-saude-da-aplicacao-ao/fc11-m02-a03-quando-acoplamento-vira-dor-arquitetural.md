---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 3
titulo: "Quando Acoplamento Vira Dor Arquitetural"
duracao: "06:25"
status: transcrita
conteudo_id: 18113
video_id: "8cb77a9d-b084-4240-b0f3-bbc2a4c7ce7a"
temas: []
---

# Quando Acoplamento Vira Dor Arquitetural

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Tipos de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a02-tipos-de-acoplamento.md) · [Main Sequence e As Zonas de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a04-main-sequence-e-as-zonas-de-acoplamento.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre acoplamento aferente, acoplamento eferente e instabilidade. A gente viu que a direção das dependências muda completamente a leitura do sistema. Agora a gente vai avançar para o próximo passo, entender... quando esses números começam a mostrar ali a dor arquitetural. Para isso, a gente precisa juntar as duas ideias, estabilidade e abstração. Quando um módulo é estável pela métrica, significa que muita gente depende dele e ele depende de pouca coisa. E isso pode ser bom. Um conjunto de tipos bem definidos pode ser muito bem usado e ainda assim ser saudável. Agora, o problema aparece quando algo muito estável também é muito concreto. Pensa num database global. uma classe de banco de dados global importado diretamente por vários módulos.

**[00:52]** Pensa num sistema de logger instanciado com um new em várias partes do sistema. ou numa mistura de dados de moeda, geração de ID ou um cálculo de total que é concreto e ali está dentro de outras classes. Esses componentes podem até parecer pequenos, mas eles ficam perigosos porque muita gente depende deles diretamente e a arquitetura fica rígida e não porque o código parou de funcionar, mas porque para mudar qualquer coisa ali passa a ter um risco bem maior. Então essa região é conhecida como zona de dor. É quando um componente é difícil de mudar porque muita gente depende dele. E difícil de estender porque não existe uma abstração clara protegendo o resto do sistema.

**[01:42]** O logger é um bom exemplo. O log é algo normal em qualquer aplicação. O problema não é registrar o log. O problema é espalhar o new logger pelo sistema inteiro. A partir desse momento, vários módulos deixam de depender de uma capacidade e passam a depender de uma implementação específica. Se amanhã você precisar trocar esse logger ou simular ele nos testes, por exemplo, essa troca não é mais simples. Você não troca simplesmente uma peça, você precisa alterar vários pontos da aplicação. E é por isso que a inversão de dependência é tão importante. Não porque... a interface deixa o código ali mais bonito, mas porque ela protege o módulo de alto nível dos detalhes concretos. O service não deveria depender diretamente do detalhe de infraestrutura.

**[02:29]** Ele não deveria depender de um... Ele deveria depender de um contrato. Só que criar interface por criar também não resolve nada. Às vezes existe uma interface, sei lá, Payment Gateway, mas os services continuam fazendo new... no Stripe Gateway, diretamente. Nesse caso, a interface existe, mas não inverteu a dependência. Ela não protegeu o código, ela virou só mais um arquivo. Então, a pergunta certa não é apenas se a interface existe. A pergunta certa é quem depende dela? O código passou a depender do contrato ou ele continua preso numa implementação concreta? Então, essa leitura ajuda quando a gente olha para abstrações e instabilidade. Os componentes estáveis tendem a precisar mais de abstração. Se muita gente depende deles, eles precisam ser mais fáceis de estender sem quebrar todo mundo.

**[03:22]** Mas nenhum número sozinho acaba explicando uma arquitetura inteira. Um order service pode aparecer como concreto e instável, só que se ele depende de 15 módulos, o CE dele, o acoplamento aferente bruto, mostra outro problema. Ele conhece coisa demais. Ele pode estar virando ali uma classe deus. Por outro lado, um logger pode parecer estável, porque quase não depende de nada, mas se 14 módulos dependem dele diretamente, ele é concreto, e concreto, ele tem ali uma zona de dor muito clara. Um outro sintoma aparece na duplicação de regra. Imagine que eu tenho uma regra de cupom que deveria estar num serviço de promoção, mas ele acaba sendo copiado dentro do order service.

**[04:14]** Depois a regra evolui em um lugar e não evolui no outro. Agora mesmo o cenário pode gerar respostas diferentes dependendo do caminho executado. Então isso não é só um bug, é um sinal de fronteira mal definida. Então a responsabilidade não ficou só num lugar claro. E o acoplamento começou a espalhar regras de negócio. E ainda a gente tem ciclo de dependência. Um módulo chama o outro, que chama o outro. Em algum momento a cadeia volta para o primeiro e isso cria ali um emaranhado. No meio do nosso código e essas nossas camadas, elas perdem ali a direção. Cada alteração acaba ficando mais difícil de prever. Então, quando a gente analisa acoplamento, a ideia é encontrar sinais mais práticos, rigidez, fragilidade, abstração desperdiçada, regra duplicada e ciclos ali que a gente acaba nem pensando que podem acabar existindo.

**[05:08]** Então, arquitetura boa não é aquela arquitetura que ela não muda. Arquitetura boa é aquela que permite mudar com menos medo, com menos efeito colateral e com mais controle sobre impacto, mas ao mesmo tempo a gente não faz aquela overengineering. Eu não sei se você é esse tipo de desenvolvedor, mas eu conheço muitos desenvolvedores que, para criar uma classe, ele cria uma interface antes para tentar manter a abstração. Mas aí, dependendo da situação, ele tem tantas interfaces que são utilizadas apenas para um arquivo. Então, nesse caso, eventualmente, ele vai cair numa zona, vamos dizer, de inutilidade. Porque você não precisa também a todo momento sair criando interface. Você tem que usar ali o seu bom senso. Se você começa a perceber que aquilo vai começar a ser utilizado em diversos locais do sistema, aí sim você vai criar uma interface ali muito clara.

**[06:01]** Eu não estou dizendo que eu sou contra a interface. Eu sou contra utilizar... e criar excessivamente interfaces que acabam sendo, entre aspas, inúteis no sistema. Aquelas interfaces que claramente não vão ser utilizadas por várias partes ou por várias classes naquele contrato. Então a gente tem que ficar ligado nisso também. Fechou?

---

← [Tipos de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a02-tipos-de-acoplamento.md) · [Main Sequence e As Zonas de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a04-main-sequence-e-as-zonas-de-acoplamento.md) →
