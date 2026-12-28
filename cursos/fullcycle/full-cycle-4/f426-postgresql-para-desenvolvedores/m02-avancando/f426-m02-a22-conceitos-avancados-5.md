---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 22
titulo: "Conceitos avançados 5"
duracao: "15:41"
status: transcrita
conteudo_id: 18708
video_id: "faafd281-de6b-421d-9e72-bc67afbe5778"
temas: []
---

# Conceitos avançados 5

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Conceitos avançados 4](../m02-avancando/f426-m02-a21-conceitos-avancados-4.md) · [Conclusão](../m02-avancando/f426-m02-a23-conclusao.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos falar de mais um tema aqui de auditoria, né? Auditoria é muito... Principalmente empresas maiores ou na verdade qualquer empresa, Mas você tem processos de auditoria recorrentes, né? Então vamos imaginar assim, você trabalha aí no setor financeiro, tá? E aí na sexta-feira tem uma alteração em um dos clientes lá que tem o saldo alterado. Exemplo bem simples, só para a gente ter uma ideia. Aí na segunda passa a auditoria e aí você precisa informar quem alterou o saldo, quando alterou o saldo, qual que era o valor antes da alteração. E se você não tem isso armazenado em lugar nenhum, como que você vai saber? Você não tem como rastrear isso depois que o update é feito.

**[00:52]** Isso eu dei um exemplo financeiro aqui, mas é para qualquer coisa, ERP, saúde, e-commerce, qualquer sistema. Quando você está em uma empresa, ela requer, ela precisa de rastreabilidade. Muitas vezes, os desenvolvedores resolvem isso no back-end. Criar uma tabela de log, aí depois do update, o back-end insere o registro nessa tabela de auditoria. Mas e se essa transação falhar? E se sua aplicação parar no meio do caminho? Você fez o update e ela quebra e ela não insere o log? Não sei. E se alguém fizer uma alteração direta em produção no banco de dados? Seu log do back-end não vai capturar isso, né? Então, assim, se o dado for crítico ou se você tiver necessidade, você precisa ter isso estruturado, você precisa ter isso de uma maneira...

**[01:51]** Conciso e coerente, o mais recomendado é que o lugar de auditoria seja o mais próximo do dado possível. Então, se o dado é crítico e está no banco, o legal é que a auditoria seja possível de ser feita no próprio banco. Certo? E aí, o Postgres tem uma linguagem que é o PL, PG, SQL, assim. É uma linguagem procedural dentro do Postgres que permite escrever lógica, if, loop, variável, tratamento de erro, etc e tal. Você coloca isso dentro de uma função no banco e aí você pode usar essa função, por exemplo, dentro de uma trigger.

**[02:44]** Então, depois que você fala para o banco assim, sempre que eu acontecer um update, você executa essa função. Então, você faz uma trigger que chama uma função. A Trigger, acho que a gente falou, é legal vocês saberem, né? Ela tem vários gatilhos automáticos, né? Before Insert, After Insert, Before Update, After Update, assim vai. Você pode disparar a Trigger para cada linha ou você pode disparar a Trigger para cada comando, né? Então, vamos fazer aqui um exemplo, um sistema de auditoria automático aqui, só para vocês terem... Uma ideia do que eu estou falando. Vamos criar uma tabelinha para a gente brincar. Create table.

**[03:33]** Auditoria log. Então o log. Ela vai ter o id. Serial primary key. Ela vai ter uma tabela. Uma coluna tabela. Que é texto. Uma coluna operação que é texto. O valor antigo. Que vai ser o JSONB. O valor novo, que também vai ser um JSONB, data, operação, operação, que vai ser um time-stream, como default, né?

**[04:29]** Bom, create table, auditoria log, que vai ter um id, que é um serial primary key, uma tabela, que é um text, uma operação que é o text, o valor antigo que é um JSONB, o valor novo que é um JSONB e a data da operação que é um timestamp e que tem um default que é o timestamp atual. Eu tô usando o JSONB aqui pra guardar a linha inteira, né? Pra dar flexibilidade aqui. É só pra vocês entenderem um exemplo aqui, né? E aí, vamos lá. Vamos criar essa tabela. Quando a gente usa trigger de update, Existem duas variáveis no update, que é o old e o new.

**[05:21]** Old, literalmente assim, old e new. Essas são variáveis que armazenam a linha antes da alteração e a linha depois da alteração. Então a gente consegue criar, usar essas variáveis para armazenar tanto o valor antigo quanto o valor depois. Vamos criar aqui uma função de auditoria. Então a gente cria assim, vamos lá. Create or replace function. E aí a minha função vai ser a log auditoria. Então vamos lá. Ela returns trigger. Yes. Begin.

**[06:13]** Não é trigger, é trigger. Então vamos criar a função log auditoria. Ela begin com insert into. auditoria log, que é a tabela que a gente criou, ela vai inserir na tabela, a operação, o valor antigo e o valor novo. Vai inserir tudo isso. E de onde ela vai pegar esses valores, né? Quais serão os valores? Os valores serão o tg table name, opa, tg op to Vamos lá. Então a gente está criando a função aqui.

**[07:45]** Create a trigger function Log Auditoria. Certo? E ela vai retornar a trigger como? Aí eu vou começar aqui a inserir a minha trigger. Não, desculpa, vou inserir aqui como ela vai retornar. Ela vai dar o begin insert, na auditoria log, vai inserir o tgtableName. O tgtableName é o nome da tabela que disparou. O tgop é o tipo da operação. O toJsonB é uma função que transforma a linha em JSON. E aí o old e o new que a gente comentou. E aí o return new aqui é obrigatório em triggers, né? Principalmente triggers before update. Então a gente vai criar.

**[08:31]** A gente criou a nossa função. Beleza, agora que a gente criou a função, a gente tem que criar a trigger. Então vamos dar um create trigger. Vai chamar trigger Auditoria Produto. Certo? Trigger Auditoria Produto. A gente tem a tabela de produtos, eu não me lembro como... Vou só para ver se a tabela está criada ou se eu deletei. Vou criar a tabela de produtos. Ela vai ter um id que é um serial.

**[09:34]** Ela vai ter um id que é um serial. E ela vai ter o nome, que é o texto. E ela vai ter o preço, valor. Que é o numérico. Certo? Vamos criar essa tabela. E agora vamos mudar o nome. Inserir no nome produtos. Auditoria. Vamos colocar aqui o nome e o valor. Aí a gente vai colocar aqui celular. Valor. 2.000. Beleza.

**[10:37]** Beleza. Agora a gente consegue fazer. Então a gente tem que criar a trigger. Vamos lá. Create Trigger. E aí o nome vai ser Trigger Auditoria Produtos. After Update on Produtos Auditoria. Auditoria, que é a tabela que a gente vai ver, para cada linha executa a função log auditoria que a gente criou. Vamos lá. Sempre que o update acontecer na tabela produtos auditoria, ele vai executar a função que a gente criou. O que está errado aqui? Promit.

**[11:36]** Não é from each row. É for each row. Para cada uma. E agora eu escrevi o que? Punch. Tá escrevendo tudo errado, né, pessoal? Se escrever certo, funciona. Dizem aí. Tá criada a trigger. Beleza. Então agora a gente tem uma função e a gente tem a trigger associada à nossa tabela. A gente colocou aqui que essa trigger vai ser executada a cada update. Depois de cada update. E ela vai executar as funções. Então vamos fazer um teste aqui. Vamos fazer o update então. Update. É. Produto. Produtos auditoria né. Produtos. Auditoria. É.

**[12:27]** E vamos setar o valor. Igual a 4.500. Não. 4.500. De igual a 1. Certo. O update está feito. Vamos. Fazer um select, asterisco, então, produtos. Só para a gente ver o update. Produtos, auditoria, auditoria. Atualizou para 4500. E a nossa tabela de log? Auditoria log, que a gente criou antes. Auditoria log. Olha aí, hein? Então, eu não precisei mudar nenhuma linha no Mac End.

**[13:18]** E agora o banco de dados se vigia sozinho. Qualquer alteração. De onde for, vai gerar um rastro. Então a gente sabe que teve uma alteração na tabela produtos auditoria, foi um update, o valor anterior era esse, e o valor novo é esse, e quando ela foi operada. Então é assim, isso é auditoria de verdade, isso é auditoria real, e é de um jeito muito elegante que foi feito. Então pensa assim, toda vez que essa tabela for atualizada... Isso vai ser gerado. E a gente pode criar triggers para outras coisas. Toda vez que tiver um insert, toda vez que tiver um delete. E aí você vai começar a acumular esses logs aqui e vai ter rastreabilidade de tudo que for executado dentro do seu banco de dados com o nível de detalhamento e granularidade que você preferir necessitar.

**[14:10]** Então assim, o que a gente consegue ver aqui? A gente consegue colocar o que a gente viu aqui. Que a gente consegue colocar lógica dentro do banco de dados. A gente tem o PL, PL/pgSQL, que é a linguagem que a gente consegue colocar lógica aqui dentro. A gente viu que as triggers conseguem chamar funções. E aí a gente conseguiu aqui, de exemplo, construir um sistema de auditoria automático. Isso aqui é o que diferencia o CRUD de um sistema corporativo complexo, pessoal. Quando você trabalha em empresas grandes, não necessariamente empresas grandes, mas quando você trabalha em empresas de software, não adianta você fazer só um crudzinho, geralmente isso não atende às especificações.

**[14:58]** Então a gente viu aqui um problema real de mercado, e não depende do seu back-end se ele falhasse, se a sua lógica estiver com algum problema. A gente viu linguagem procedural no banco. A gente viu aqui o old e o new, que são variáveis que têm aqui os valores de um update. Então, é muito importante, muito legal ver tudo isso que a gente consegue fazer dentro do próprio Postgres, dentro do banco de dados. Certo? Então, aqui mais um exemplo de um conceito um pouco mais avançado, mas que mostra aqui toda a capacidade que a ferramenta oferece. Certo? Bons estudos, então, pessoal. E até a próxima.

---

← [Conceitos avançados 4](../m02-avancando/f426-m02-a21-conceitos-avancados-4.md) · [Conclusão](../m02-avancando/f426-m02-a23-conclusao.md) →
