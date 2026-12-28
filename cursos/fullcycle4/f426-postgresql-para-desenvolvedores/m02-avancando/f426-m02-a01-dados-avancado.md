---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 1
titulo: "Dados avançado"
duracao: "04:18"
status: transcrita
conteudo_id: 18692
video_id: "51553ddb-790f-447c-833c-ed436b085a87"
temas: []
---

# Dados avançado

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Diferenciais](../m01-conceitos-fundamentais/f426-m01-a11-diferenciais.md) · [Hands on 2](../m02-avancando/f426-m02-a02-hands-on-2.md) →

## Transcrição

**[00:00]** Então falando um pouco agora aqui dos tipos de dados avançados que o Postgres permite utilizar. É claro que ele suporta os tipos clássicos como Varchar, Int, claro que sim. Mas dominar esses tipos diferentes aqui reduz a complexidade do código e melhora consideravelmente a performance dependendo da sua aplicação. Eu vou dar alguns exemplos aqui. De tipos de dados. Claro que existem alguns outros. Mas esses aqui eu acho que são os principais para a gente. Vamos falar primeiro dos arrays. Em vez de criar uma tabela de ligação para algo simples. Vamos pensar aqui.

**[00:46]** Por exemplo, um produto. Você quer botar tags do produto. Se ele é lançamento. Se ele é novo. Alguma coisa assim. Em vez de você fazer uma tabela relacional, você pode pegar e criar uma coluna. Que é um array de texto, por exemplo. Text, abre e fecha... Chaves. Chaves não. Colchetes. E aí você pode, por exemplo, setar itens novos nesse array dentro de um update. Então você faz um update nessa coluna e coloca itens novos. Então fica mais fácil do que você criar colunas novas, por exemplo. Mas o que é importante falar dos arrays, por exemplo. Se você... Vai ter uma consulta frequente nesses elementos?

**[01:34]** Aí sim, talvez uma tabela tradicional faça mais sentido, porque se você tiver muitos itens no array e você vai consultar, você pode ter uma consulta que fica mais lenta, né? Então, aí depende muito da aplicação, tem que ter esse contraponto. Um outro tipo aqui é o Range Types. Ele permite que você modele intervalos de tempo ou números. Então, isso é interessante, por exemplo, se você precisar fazer controle de agendamento para executar outros processos ou controle de reserva, por exemplo. Os Range Types atendem muito bem essa necessidade. E um outro tipo aqui que eu acho que é importante, talvez o mais importante, é o JSONB. Ele permite... armazenar dados de maneira semi-estruturada. Aí a gente vai falar, pô, mas o que é armazenar dados semi-estruturados?

**[02:30]** É quase como se a gente estivesse falando do NoSQL. E é exatamente isso. O Postgres tem uma coisa que a gente chama de vantagem híbrida. É o NoSQL com a robustez do SQL. E o JSONB é o tipo de dado que... facilita e permite isso de ser feito. Eu acho que o Postgres é, eu não vou dizer que é o único, mas é um dos poucos bancos relacionais que faz isso de forma nativa, assim, e dá essa vantagem. Vamos dar um exemplo aqui. Você pode ter uma tabela de pedidos, que eu não estava falando antes, uma tabela de pedidos com colunas relacionais, né? É tradicional mesmo. O cliente...

**[03:17]** qual é o produto e tudo mais. E aí você tem uma coluna que é no estilo, no tipo JSONB, que é o detalhes do frete, por exemplo. Então você consegue ter uma tabela relacional. Estruturada com uma coluna que é semi-estruturada, que você consegue trabalhar com muito mais flexibilidade do que se fosse totalmente relacional. No próximo vídeo, eu vou fazer uma demonstração. Desses tipos avançados. A gente abre aqui o terminal, vamos criar uma tabela com esses tipos e a gente consegue entender um pouquinho melhor como eles funcionam. Mas essa vantagem híbrida é uma das coisas que fazem o Postgres também se destacar muito em relação a outros bancos.

**[04:09]** Certo? Então vamos aqui para a nossa segunda prática aqui do curso, falar um pouquinho desses tipos avançados. Até mais.

---

← [Diferenciais](../m01-conceitos-fundamentais/f426-m01-a11-diferenciais.md) · [Hands on 2](../m02-avancando/f426-m02-a02-hands-on-2.md) →
