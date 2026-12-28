---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 6
titulo: "Consistência eventual"
duracao: "07:24"
status: transcrita
conteudo_id: 7610
video_id: "4c97e6f9-4f05-4783-baf2-176591a6e04a"
temas: []
---

# Consistência eventual

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Service discovery](../m01-visao-geral/f329-m01-a05-service-discovery.md) · [Mensageria](../m01-visao-geral/f329-m01-a07-mensageria.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar sobre consistência eventual. Olha que nome bonito. O grande ponto é o seguinte galera, toda vez quando a gente está trabalhando com um único banco de dados, a gente consegue manter consistência desses dados. Por quê? Porque todas as transações que acabam acontecendo nele ali, de forma geral são atômicas. Muitos bancos de dados, inclusive bancos de dados relacionais. O que acontece com esses caras, eles mantêm essa integridade inclusive ali pra gente. O grande ponto é que quando a gente está trabalhando com microsserviços, eventualmente os dados eles têm que ser duplicados. É muito comum você ter duplicação de dados ou duplicação obviamente parcial dos dados.

**[00:49]** Pra quê? Pra que os microsserviços eles fiquem mais autônomos, pra que os microsserviços não utilizem o mesmo banco de dados, porque caso um microsserviço mudar a estrutura de um banco pode afetar a estrutura de outro microsserviço, porém tudo tem um ônus. Qual é o nosso problema? Como eu vou estar armazenando dados, por exemplo, em um banco de dados, o que vai acontecer pra eu fazer esse processo de replicação? Pode ser que por alguns milissegundos, ou por alguns segundos, ou por alguns minutos, esses dados não estejam totalmente sincronizados. E isso é o que a gente chama de consistência eventual. Então grande parte da comunicação entre os microsserviços que a gente vai trabalhar vai ser assíncrona.

**[01:37]** Então por exemplo, quando eu falar que um vídeo foi totalmente processado, não vai ser imediatamente que os dados vão ser mudados pra que aquele vídeo esteja pronto pra publicação. Por quê? Porque existe uma fila, existe todo um processo de comunicação assíncrona que faz com que os dados não estejam totalmente sincronizados exatamente naquele momento. Um outro ponto aí é o seguinte, é o que eu meio que falei já. Cada microsserviço nosso vai ter seu próprio banco de dados. E como esses bancos de dados eventualmente vão manter dados parcialmente, vamos dizer, sincronizados, obviamente que você vai ter por alguns segundos, ou por alguns milissegundos, esses dados desincronizados.

**[02:29]** Legal? E o que acontece? Essa é uma decisão um pouco complexa de você tomar. Eu vou dar um exemplo pra você. Imagina que você está trabalhando numa agência de viagens, e nessa agência de viagens, por exemplo, você vai fazer reservas em hotéis. Mas o que acontece? Na hora que você está fazendo uma reserva no hotel, está falando que aquele quarto está disponível. Mas na hora que você vai confirmar, já fala que não está mais disponível. Por quê? Porque como tem vários sistemas se comunicando, e esses dados vão se replicando em tudo quanto é local, eventualmente esses dados ficam inconsistentes. E aí, é uma decisão de negócio poder permitir que isso aconteça, ou não.

**[03:19]** Eu vou dar um exemplo, vamos imaginar que eu acabei de sacar um dinheiro na minha conta e mudou meu saldo. Se o meu saldo estiver inconsistente, por alguns segundos, pode ser que eu saque mais dinheiro do que eu tenha. Eu posso deixar isso acontecer? Não. Então, de alguma forma, eu tenho que manter consistência desses dados. Então perceba, porque muitas vezes, essa consistência de informações, essa consistência eventual que a gente acaba falando, ela vai depender muito do negócio e das decisões que cada empresa vai querer tomar. No nosso caso, não vai ter prejuízo. Por quê? Porque vai demorar um segundo a mais, um segundo a menos, alguns milissegundos, para os dados que a gente acabou de cadastrar de um vídeo, aparecerem diretamente ali no catálogo, por exemplo.

**[04:08]** Legal? Esse aqui é um ponto importante. Então a gente vai falar sobre duplicação de dados, então a gente vai poder persistir dados já existentes em outros microserviços. Então vai ser muito comum, por exemplo, eu cadastrar um novo vídeo, e esse vídeo, ele ser duplicado, e esses dados desse vídeo serem duplicados em um outro microserviço do catálogo. Então, por exemplo, a administração minha do catálogo tem um banco de dados onde eu cadastro os vídeos. Porém, o meu catálogo de vídeos, onde o usuário está navegando, usa um outro banco de dados. Esse banco de dados, ele está trabalhando, sei lá, com o Elasticsearch, é mais rápido para pesquisar, full-text, ele consegue buscar usando documentos. Esse cara aqui é mais relacional, então eu posso duplicar dados e utilizar bancos de dados diferentes para casos diferentes.

**[05:00]** Legal? Então isso é muito importante. Legal? Então, quanto mais bancos de dados por microserviço que você tiver, mais autônomo o seu microserviço vai funcionar. Legal? E outra coisa, galera, quando a gente fala de duplicação de dados ou duplicação parcial do dado, significa que você vai duplicar apenas aquilo que te interessa. Vou dar um exemplo. Vamos imaginar que eu estou em um e-commerce, e nesse e-commerce eu tenho os dados do produto. Eu tenho, por exemplo, o produto, o fornecedor, o peso, o tamanho, de qual centro de distribuição ele está disponível, a quantidade que ele tem em estoque, a pessoa que fez a compra interna na empresa, qual que é o fabricante, qual é o distribuidor do fabricante e quais os dados da nota fiscal daquele produto.

**[05:51]** Então perceba que num contexto onde eu gerencio realmente o produto, no departamento de compras, eu posso ter um monte de dados referentes ao produto, mas num catálogo de produtos, na hora que eu vou, por exemplo, deixar a pessoa comprar no meu e-commerce, às vezes eu preciso de produto, descrição, imagem, o peso e o preço. Perceba que eu não preciso de todos os dados, então eu duplico parcialmente os dados para exatamente para aquele contexto para a gente conseguir trabalhar. Legal? Então é muito importante para a gente conseguir trabalhar dessa forma. E como que a gente vai fazer essa replicação aí nesse nosso caso? A gente vai utilizar uma ferramenta chamada Kafka Connect, obviamente a gente vai trabalhar em conjunto com o Apache Kafka, que conforme os dados eles vão sendo persistidos na nossa base de administração do nosso catálogo de vídeos, automaticamente a gente replica esses dados num outro banco de dados que vai ser responsável para o catálogo, para a navegação no catálogo.

**[06:57]** Então essa duplicação a gente faz utilizando o nosso próprio Kafka Connect. Obviamente a gente poderia ter feito isso via fila, a gente poderia ter feito isso de várias formas, mas eu acho que vale a pena a gente colocar o Kafka Connect aqui para você ter uma experiência um pouco mais rica, inclusive a gente podendo trabalhar tanto com o RabbitMQ quanto com o Apache Kafka dentro do mesmo projeto. Maravilha? Então até o nosso próximo vídeo!

---

← [Service discovery](../m01-visao-geral/f329-m01-a05-service-discovery.md) · [Mensageria](../m01-visao-geral/f329-m01-a07-mensageria.md) →
