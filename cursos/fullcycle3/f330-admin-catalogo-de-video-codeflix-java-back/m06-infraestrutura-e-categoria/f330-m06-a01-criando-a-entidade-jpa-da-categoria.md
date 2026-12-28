---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 1
titulo: "Criando a entidade jpa da categoria"
duracao: "09:55"
status: transcrita
conteudo_id: 8416
video_id: "edfa15c3-0137-417c-ae6b-6b3f3958f946"
temas: []
---

# Criando a entidade jpa da categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Gerenciando migrations do banco de dados com flyway](../m05-springboot-e-configuracoes/f330-m05-a09-gerenciando-migrations-do-banco-de-dados-com.md) · [Criando as migrations da entidade categoria](../m06-infraestrutura-e-categoria/f330-m06-a02-criando-as-migrations-da-entidade-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai finalmente começar a colocar mais a mão na massa, do ponto de vista de aplicação e camada de persistência. E a gente vai configurar a entidade JPA, que é a entidade, objeto, a classe que o nosso ORM, Object Relational, que é o Hybrid, vai utilizar para que ele configure, se conecte e manipule essa nossa entidade e persista ela no banco de dados. Então, bora lá, vamos abrir aqui Infrastructure, dentro de main, Java, aqui na parte de infraestrutura, deixa eu expandir aqui, a gente vai criar um novo pacote, chamado Category, e aí a gente vai criar um novo cara aqui que é Persistence.

**[00:57]** Beleza, dentro de Persistence, a gente vai criar uma classe chamada CategoryJPAEntity. Por que eu estou colocando o JPAEntity? Para não confundir com a entidade de categoria. Então, isso aqui vai ficar bem claro, que é o JPAEntity, de Entity Framework, que é a ideia do JPA. E o que a gente vai colocar aqui? Então, a gente vai colocar o arroba Table, essa anotação diz qual o nome da nossa tabela, que vai ser Category. O arroba Entity, que é muito importante, que é a anotação que diz que é uma entidade, JPA, uma entidade que vai ser utilizada para persistência.

**[01:53]** E é isso. Agora, o que a gente vai declarar de atributo? Então, vamos começar pelo primeiro string id. A gente vai utilizar string, e não o id direto, por conta da legibilidade de como isso fica armazenado no banco. Então, vamos utilizar como string, e esse cara vai ter o arroba id. Isso aqui é muito importante, para dizer que esse atributo é o que vai ser utilizado como atributo identificador do id dessa nossa entidade. Beleza, o que mais que a gente vai ter? Então, a gente vai ter string name, tudo que a gente tem na entidade de categoria, a gente vai ter aqui, vamos colocar o arroba Column, para dizer qual que é essa coluna.

**[02:42]** A gente vai falar que o nome dela é name, e ela tem um length de 255, que já é padrão, a gente até pode ofuscar esse cara, já fica entendido que é 255. Então, remove redundant parameter, ele é redundante, mas eu coloquei só para mostrar para vocês. Então, private string description, então esse aqui é um novo cara, vai ter a mesma coluna, só que aqui o length vai ser maior, aqui ele vai até 4000, que normalmente é o máximo de uma descrição. E esse cara pode sim ser nullable.

**[03:28]** Ok, agora a gente vai ter o nosso private boolean active, então, arroba column active, e ele é nullable false. Beleza, agora vem a parte de private instance, que são as datas, então, created at, e eles vão ter o arroba column, o name, created at, e é importante que a gente coloque como nullable false, e o mais importante é o column definition. Deixa eu colar isso aqui para vocês enxergarem melhor. O column definition, a gente vai colocar que o tipo deles é date time, e é importante isso aqui, que é a especificação de segundos que essa nossa data vai ter, e a gente está falando que ele vai ter até microsegundos, então até 6 casos depois dos segundos a gente vai armazenar.

**[04:35]** Beleza, é a precisão. Bom, agora eu vou copiar esse cara aqui, que a gente vai colocar para o updated at, deixa eu renomear, e a gente vai colocar aqui o último que é o deleted at. Ok, e esse aqui a gente vai tirar, porque esse aqui pode ser nulo. Beleza, o que mais que a gente precisa aqui? Bom, a gente vai precisar, eu vou apertar o comando de N, e vou gerar os getters and setters para tudo, quer dizer, na verdade, vamos gerar os getters e setters para tudo. Isso aqui é um pojo, então eventualmente o Hibernate vai utilizar os setters. Eu vou criar um construtor cheio de parâmetros, só que eu vou deixá-lo privado, e vou criar um construtor público vazio.

**[05:41]** E aí eu vou criar agora aqui os métodos importantes, que são os factory methods, então public static category jpa entity, o método vai se chamar from, e aí a gente vai receber um categoria, que é o nosso agregado, a category. Então a gente vai converter uma categoria agregado para uma entidade jpa, que a gente vai utilizar na implementação do nosso gateway. Então agora aqui a gente tem todos os caras, vamos quebrar a linha aqui nesse construtor e ir colocando o final em tudo, seguindo a boa prática.

**[06:44]** Beleza, final, final, quebramos uma linha aqui, ok. E a gente pode justamente criar o caminho inverso também, criamos esse factory method e agora a gente cria o caminho inverso, que é category to domain, ou melhor, to agregate. E é basicamente new category. Ah tá, aqui a gente precisa criar um novo construtor para a categoria recebendo todos esses parâmetros aqui, que é basicamente o caminho inverso. Tá, então eu copiei a qualidade de cima para eu editar em massa aqui no IDE, no entidade j, é basicamente CTRL G pra mim, então vou apertar CTRL G aqui, ele vai selecionar tudo e eu vou apagar.

**[07:40]** Aqui eu vou criar um category id.fromString, name, description, ok, ok, ok, só que como esse cara ainda não tem, eu vou criar um category if com todos esses parâmetros aqui. Beleza, e eu vou copiar basicamente isso aqui, retornar aqui, from, e aí o que eu vou utilizar, final, vamos aqui, quebrar uma linha, endid, final, final, quebra uma linha, final, quebra uma linha, final, quebra uma linha, final, ok.

**[08:29]** Agora a gente utiliza anid, e aqui eu vou fazer o mesmo truquezinho de selecionar massivo, tirar e passar o active aqui pra frente. Legal, e o que eu vou fazer aqui, esse cara aqui eu não preciso mais, esse cara aqui eu posso só chamar o próprio if, então eu reutilizo de um método o outro, e eu até posso colocar aqui em cima, declará-lo antes. Beleza, aqui a gente vai funcionar, vamos subir a nossa aplicação pra ver se ainda está tudo subindo, a gente até pode rodar todos os testes, e ok, ela subiu perfeitamente, vamos rodar aqui todos os testes para garantir que nada quebrou.

**[09:23]** E na aula de hoje é isso, a gente criou então a nossa entidade JPA, na próxima aula a gente vai criar o migration pra essa nossa entidade, e depois começar a criar a implementação do nosso gateway e os repositores que a gente vai utilizar pra se conectar com o banco de dados. Combinado? Todos os testes passaram, e agora a gente já tem a nossa entidade JPA. Então espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Gerenciando migrations do banco de dados com flyway](../m05-springboot-e-configuracoes/f330-m05-a09-gerenciando-migrations-do-banco-de-dados-com.md) · [Criando as migrations da entidade categoria](../m06-infraestrutura-e-categoria/f330-m06-a02-criando-as-migrations-da-entidade-categoria.md) →
