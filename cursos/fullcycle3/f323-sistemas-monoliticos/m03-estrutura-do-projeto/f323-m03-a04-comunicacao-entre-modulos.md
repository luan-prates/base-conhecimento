---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Estrutura do projeto"
aula: 4
titulo: "Comunicação entre módulos"
duracao: "13:51"
status: transcrita
conteudo_id: 8494
video_id: "0c48ba0a-d860-40d6-b9e4-b6792676b29d"
temas: []
---

# Comunicação entre módulos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Estrutura do projeto](f323-m03-estrutura-do-projeto.md)

← [ContextMap](../m03-estrutura-do-projeto/f323-m03-a03-contextmap.md) · [Comunicação interna vs externa](../m03-estrutura-do-projeto/f323-m03-a05-comunicacao-interna-vs-externa.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, no vídeo anterior a gente falou aqui sobre os nossos contextos e agora eu quero que a gente comece a pensar, poxa vida, eu tenho tudo isso que eu tenho que desenvolver, talvez se cada cara desse aqui fosse um módulo e cada módulo desse aqui fosse cada vez mais independente, talvez eu posso dizer que esse cara vai ser o meu sistema monolítico e cada contexto vai ser um módulo dentro do meu sistema. A minha grande questão é que, invariavelmente, esses módulos vão precisar se comunicar, e uma vez que eu faço a comunicação de um módulo para o outro dentro do mesmo sistema eu estou gerando o que?

**[00:52]** Acoplamento. E o que a gente quer fazer é reduzir o acoplamento. E para reduzir o acoplamento, o que normalmente você faz? Você separa bem essas coisas, mas como a gente está falando de sistemas monolíticos, como que eu vou isolar esses contextos? Como que eu vou fazer com que um cara não dependa diretamente do outro? Aí que está a grande questão. Aí que está o grande pulo do gato para que você consiga realmente criar sistemas monolíticos modulares de uma forma que você evite ao máximo o acoplamento. Sempre vai ter um acoplamento dentro do sistema monolítico, o que você tem que fazer é criar estratégias para reduzir isso ao máximo, e para você conseguir reduzir esse acoplamento, uma forma de você conseguir fazer isso é fazer os caras se comunicarem através de fachadas, como assim Wesley?

**[01:50]** O que acontece é o seguinte, vamos imaginar que para que eu consiga fazer a compra, o checkout de um produto, eu tenho que ter acesso aos dados desse produto. Mas eu não quero que o meu checkout chegue aqui, eu vou fazer assim para ficar um pouco mais fácil. Eu vou chegar aqui, vou colocar bem assim dessa forma, Database, chamar esse cara aqui de banco de dados para ficar mais claro. Eu não quero que o meu sistema de checkout venha aqui na tabelona de produtos que a gente tem e faça a consulta do produto, por quê?

**[02:39]** Porque cada hora eu estou tendo mais acoplamento, porque quem está mexendo nessa tabela é esse cara aqui e esse cara aqui. Então eu começo a evitar esse tipo de mudança, isso não significa que um módulo ou outro não podem ter acesso à mesma tabela dentro de um sistema monolítico, principalmente quando você está trabalhando apenas com um single database e não com múltiplos databases embaixo de um sistema monolítico. Então para evitar isso, eu preciso fazer com que esse cara fale com esse cara para quando eu passar o ID do meu produto, eu consiga recuperar os dados desse produto para eu exibir lá no checkout. Agora o que acontece?

**[03:25]** Vamos imaginar que eu vou chegar e vou falar para esse cara chamar esse aqui. Esse cara aqui tem um use case de retornar produtos, uma API de retornar produtos com o JSON onde eu passo o ID do produto e eu retorno os dados desse meu produto, legal? Agora vamos imaginar que um usuário quer fazer o checkout, então na hora que ele faz o checkout ele vai bater no checkout, ele vai acessar o use case daqui e esse checkout vai acessar o use case daqui. Isso aí galera, não rola. Um use case chamar o outro não faz sentido, porque o use case tem um objetivo único, que é retornar a intenção de um usuário, legal?

**[04:24]** O grande ponto que a gente tem que pensar é que se eu fizer com que esse cara fale diretamente com esse cara, eu estou gerando um acoplamento muito forte. Se um dia eu quiser desmembrar esse sistema num microserviço e esse num outro, vai ficar muito difícil, porque o meu checkout está dependendo de um método específico desse cara. Se esse cara mudar esse método, ferrou aqui. Esse cara no final das contas tem que saber a implementação desse cara, ele tem que saber quais são os use cases que ele tem, então consegue perceber que quanto mais eu fizer isso, quanto mais um módulo chamar diretamente um outro, mais complexo vai ficar o meu sistema e mais acoplado vai ficar esse meu sistema, legal?

**[05:20]** Então como que eu consigo resolver esse tipo de problema? Eu consigo resolver esse problema através de façades. O que a minha façade faz? Esse meu checkout jamais vai falar direto com o meu catálogo de produtos. Esse meu checkout vai falar com a minha façade de catálogo de produtos, ou seja, essa façade aqui, ela tem um contrato, ou seja, ela tem uma interface de implementação. Então quando o checkout fizer a chamada, ele vai fazer a chamada somente para o que esse meu catálogo quer disponibilizar.

**[06:08]** Esse checkout, ele não tem ideia de como é retornado esse meu ID. Esse meu checkout, ele não tem ideia se quando eu chamar a minha façade, se essa minha façade ela vai fazer uma chamada HTTP para retornar um serviço. Ele não sabe se essa façade está chamando um microserviço, ele não sabe se essa minha façade está chamando um use case, por exemplo. Por quê? Porque eu estou querendo evitar o meu acoplamento. Então, nesse momento, o meu checkout conseguiu realmente desacoplar. Se eu tiver uma mudança nos use cases, criar outra coisa aqui, ou utilizar uma estrutura totalmente diferente, se esse cara aqui estiver conseguindo falar com ele, não tem problema, eu não quebro esse cara aqui.

**[07:06]** Então, desde que eu implemente uma interface, eu vou ficar tranquilo entre a comunicação entre os sistemas. Lembrando um ponto importante aqui, que nesse caso eu estou falando, quando um módulo chama diretamente o outro, eu não estou falando de eventos. Quando a gente trabalha com uma arquitetura baseada em eventos, você vai ver que a gente tem eventos de domínio, e a gente tem eventos de integração. Mas nesse nosso ponto aqui, o que eu quero que você entenda é que a comunicação entre um módulo e outro são feitas através de fachadas. E essas fachadas são as que chamam os módulos internos. Legal? Como que, no nosso caso aqui, como que vai ser a dinâmica de como que a gente pensou isso aqui?

**[08:01]** O meu catálogo, ele vai precisar chamar um banco de dados, onde a gente vai ter a nossa tabelinha lá de produtos. A minha administração de produtos também vai chamar essa mesma tabela. Wesley, mas isso é ruim, não gera um acoplamento? Gera. Mas galera, se eu quiser separar totalmente as duas tabelas aqui, em duas tabelas diferentes os meus produtos, o que vai acontecer? Eu estou gerando uma complexidade que eventualmente acaba sendo complexa dentro do meu próprio sistema.

**[08:50]** Eu estou em um sistema monolítico, a não ser que eu crie um database para cada situação, mas se eu estou utilizando o mesmo banco de dados, o que eu vou ter que me policiar aqui é para que esse cara não mude a estrutura da tabela desse cara aqui, da mesma tabela, que vai quebrar esse cara. Você tem esse risco? Tem esse risco. Qual é a outra forma para evitar esse risco? Criar um banco de dados por módulo. Criar um banco de dados por módulo gera uma outra complexidade, porque quando eu adicionar um novo produto aqui, eu vou ter que enviar um evento de domínio, esse cara vai pegar esse evento e vai ter que atualizar a tabela dele e vai duplicar os dados ali que importam para ele.

**[09:42]** Então, olha só que coisa interessante. Então, você vai perceber que não existe almoço grátis, você sempre vai ter uma desvantagem. A vantagem de eu utilizar a mesma tabela reduz a complexidade, separar as tabelas significa que eu aumento a complexidade, mas diminuo o risco de gerar conflito, e aí você vai ter que definir. O importante é que você sabe as opções que você tem. Você sabendo as opções, você sabe os seus riscos e fica mais fácil para você poder tomar a sua decisão. Legal? Outra coisa que vai acontecer aqui é que o nosso checkout vai precisar ter acesso a quem?

**[10:31]** Ao nosso cliente. Por quê? Esse cara pode querer fazer login nesse, esse cara vai precisar na hora de fazer a contratação criar uma nova conta, e quando ele criar uma nova conta, ele tem que inserir o cliente em algum lugar. Onde que ele vai inserir? Nesse módulo. Mas ele vai ter acesso direto ao cliente? Não. Ele vai inserir os dados numa façade, uma espécie de um DTO aqui. Essa façade recebe essa informação, repassa essa informação para esse cara aqui dentro e esse cara aqui dentro executa a operação. Legal? Da mesma forma que quando eu trabalhar com o meu checkout, o que vai acontecer? Ele vai mandar a gente realizar o pagamento.

**[11:18]** O que vai acontecer? Quando a gente for fazer o pagamento, opa, quando eu for realizar o pagamento, deixa eu colocar aqui, quando eu for realizar o pagamento, tá difícil hein, aqui, quando eu for realizar o pagamento, o checkout vai falar com esse cara e ele nunca vai saber existe um módulo que pode, por exemplo, fazer com que uma gateway use uma gateway ou outra de pagamento, ele não sabe direto se eu tô falando com uma gateway direto ou se eu tô falando com um módulo do sistema, porque eu só consigo ver a façade. Quando o checkout também acontecer, o que ele pode fazer? Eu aqui sendo o pago, ele pode mandar essa informação para essa façade para que essa façade aqui gere a nota fiscal.

**[12:12]** Quando eu mando essa informação para essa façade, eu não sei se eu tô gerando a nota fiscal de forma assíncrona ou assíncrona, porque quando eu mando para cá, pode ser que eu bote essa façade numa fila interna desse módulo para que esse módulo gere uma nota fiscal de forma assíncrona, ou eu posso gerar isso de forma assíncrona, legal? Então isso aí são opções, o grande ponto é que não é de responsabilidade do meu checkout emitir a nota, e para emitir a nota, quem sabe se isso vai ser gerado de forma assíncrona ou assíncrona, vai ser esse meu módulo, ele que vai definir a forma de trabalho O que esse cara sabe que ele precisa fazer é mandar a chamada diretamente para esse cara, e esse cara vai passar para esse, e aí acabou, aí esse cara que vai decidir como que ele vai fazer, legal?

**[13:12]** Então o que eu tô querendo dizer aqui para vocês, galera, é que a gente tem um desafio bem legal para a gente criar, obviamente nós vamos trabalhar de uma forma bem simplificada, evitando um monte de validação, somente para a gente conseguir entender como que a gente pode falar através dessas façades, através dessas chamadas, legal? E eu acredito que vai ser um processo bem divertido. Por outro lado, você deve estar se perguntando, mas como que o usuário final acessa a loja? Isso aí a gente vai falar no nosso próximo vídeo, beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [ContextMap](../m03-estrutura-do-projeto/f323-m03-a03-contextmap.md) · [Comunicação interna vs externa](../m03-estrutura-do-projeto/f323-m03-a05-comunicacao-interna-vs-externa.md) →
