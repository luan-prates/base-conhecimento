---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DDL"
aula: 4
titulo: "Constraints"
duracao: "06:10"
status: transcrita
conteudo_id: 19054
video_id: "14a7cc80-0569-4ac4-a268-315cc52d0baa"
temas: []
---

# Constraints

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DDL](f427-m03-ddl.md)

← [Criando e Deletando Tabelas](../m03-ddl/f427-m03-a03-criando-e-deletando-tabelas.md) · [Escolhendo Os Tipos Corretos](../m03-ddl/f427-m03-a05-escolhendo-os-tipos-corretos.md) →

## Transcrição

**[00:00]** Um detalhe interessante aqui, nesse caso a gente está fazendo todos os nossos exemplos num único arquivo SQL, mas você pode, por exemplo, criar vários arquivos SQL, separar e ordená -los por timestamp, que seria a data, o ano, mês, dia, hora, minuto e segundo, e você define a ordem que eles devem ser criados, porque às vezes uma tabela faz referência de outra, precisa de outra tabela que foi criada anteriormente, então você define essa sequência de passos e você criaria todo o seu DML, de forma bem declarada. Esse é o DDL de forma totalmente declarada e estruturada e organizada, obviamente, porque esse arquivo pode ser que ele fique bem grande. Eu vou agora, para melhorar nossos exemplos, jogar isso aqui para baixo, eu vou falar agora sobre constraints.

**[00:49]** Então, a gente já teve uma constraint aqui, que é justamente o nosso primary key, que é uma constraint, que são restrições, onde a gente define restrições dessa tabela. dessa coluna, então essa coluna ela é uma primary key, ou seja, se eu tentar eventualmente colocar, por exemplo, dois usuários com as desiguais, ele não vai aceitar, porque ela é uma primary key, então isso é uma verificação que o próprio banco vai validar. Então se eu for colocar o usuário customer1 e customer1 novamente, tendo isso aí, ele não aceita e não deve aceitar mesmo. Então isso que é um constraint, são restrições que você coloca no teu banco. Outra constraint que a gente pode utilizar é o Not Null, por exemplo. Eu vou falar aqui que o nosso name é Not Null. Tem que preencher ele.

**[01:37]** Para o e -mail, olha que interessante. Você coloca, define o tamanho dele aqui, a coluna e -mail, o tipo dela, a quantidade de caracteres, e eu falo que ele é único. Então, se eu tentar colocar dois usuários, dois customers, com o mesmo e -mail, ele não vai aceitar. Então, você quer uma outra constraint também. Muito importante. Outra que eu posso colocar também, por exemplo, age, de idade. Eu vou falar que ele é inch, por exemplo. E eu faço um check. Esse check aqui é outra constraint. Então, eu tenho que falar que a idade aqui tem que ser maior do que zero. Maior ou igual a zero. Então, ele faz um check. Se eu tentar inserir uma idade negativa, ele não vai aceitar. Isso o próprio banco, no momento de você persistir ou alterar esse registro, ele não aceita. Ele faz essa verificação.

**[02:23]** Outra constraint que a gente tem também seria, por exemplo, o default. Então, um default. O que eu posso colocar, por exemplo? Imagina que você tem um sistema que... você valida se o usuário está ativo ou não. Então, você teria um valor para ver se está ativo ou inativo. Então, status, por exemplo, pode chamar ele. Pode ser do tipo enum, beleza? Aqui um exemplo bem interessante. Eu tinha até pensado qual que eu vou achar, mas assim fica melhor. Então, enum. Os valores que eu posso colocar quando a gente tem um coluno do tipo enum é apenas ativo, Apenas os valores que eu defini aqui. Nesse caso, Apenas ativo e inativo. E o valor padrão. Reativo. Então, se eu tentar persistir um customer sem definir o valor de status, por padrão, ele vai assumir o valor de ativo.

**[03:09]** Beleza. Isso aqui está ótimo. Excelente. Beleza? Outra constraint que a gente tem também. Então, a gente já viu aqui a primary key, a gente já viu o not null, o unique, o check e o default. Outra que a gente tem também, que é muito comum, é justamente uma foreign key. Então, por exemplo, a gente tem o nosso customer aqui, eu posso ter uma tabela para representar o país dele ou as vendas desse customer. Então, eu vou criar uma tabela aqui em cima, chamada, por exemplo, create table, sei lá, country. Bem simples, beleza? Então, id, primary key. Eu vou colocar esses carinhas aqui, algo que é legal também, você coloca como auto-increment. Por quê? Quando você coloca como auto-increment, o próprio banco vai persistir esse valor de forma incremental. Então, o usuário, a primeira vez que eu inseri 1, a segunda coloca 2, 3. Então, o próprio banco faz esse auto-increment para você.

**[04:10]** Tem muitos casos que isso faz sentido, outros não. A gente pode discutir isso depois. Mas é muito comum você ter o seu auto-increment aqui. Então, beleza. Então, a gente tem a nossa tabela countries. E como essa tabela aqui é mais forte no sentido de eu não tenho, por exemplo... um país e um país pertence a um usuário, a um customer, um cliente. Não, a gente tem um país e esse país tem vários clientes. Então, logo, a nossa tabela mais fraca nessa relação aqui, depois eu vou falar mais sobre isso, é a tabela de customers. E eu posso criar uma restrição. Então, por exemplo, se eu tentar inserir esse cliente, persistir ele, ou seja, persistir e alterar em um país que não existe, para ele não aceitar. Como que eu faço isso para não depender de código, nenhuma verificação de código? Ter uma constraint, uma restrição para garantir isso, bem fácil.

**[04:57]** Eu posso vir aqui e definir, além de tudo isso, posso definir aqui o nosso counter ID, uma coluna counter ID, e eu vou falar que ele é uma chave estrangeira, então foreign key, vai com a nossa counter ID, vou colocar um pouco aqui abaixo, ela faz referência à tabela counters à coluna ID, então ele está ligando a esse valor daqui, então se eu existir um país 1, Country 1, então eu não posso, de forma alguma, inserir um Customer 2, com Country ID 2, porque ele vai verificar se esse valor existe ou não. Tem outras questões que a gente pode ver aqui depois, que é, por exemplo, um Update Cascade, se eu altero o ID lá do Country, ele atualiza aqui também, se eu faço, por exemplo, um Update Cascade, se eu deleter um país, todos os usuários, todos os Customers ligados a esse país também seriam deletados, são coisas que a gente vai discutir com o tempo, se faz sentido ou não.

**[05:50]** Eu vou deixar bem claro sobre os riscos, beleza? Esse é o tema que eu acabei adiantando. Mais de forma geral, esses aqui são justamente os nossos defaults, ou seja, são nossos constraints padrões. São todas essas que a gente acabou discutindo nessa aula aqui, beleza?

---

← [Criando e Deletando Tabelas](../m03-ddl/f427-m03-a03-criando-e-deletando-tabelas.md) · [Escolhendo Os Tipos Corretos](../m03-ddl/f427-m03-a05-escolhendo-os-tipos-corretos.md) →
