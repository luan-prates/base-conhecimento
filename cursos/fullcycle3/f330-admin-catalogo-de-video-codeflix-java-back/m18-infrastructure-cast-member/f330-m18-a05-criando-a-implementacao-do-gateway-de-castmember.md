---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 5
titulo: "Criando a implementação do gateway de castmember"
duracao: "04:39"
status: transcrita
conteudo_id: 9112
video_id: "44cb6a05-aa1f-4d85-8846-405babe78f03"
temas: []
---

# Criando a implementação do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Criando o jpa repository de castmember](../m18-infrastructure-cast-member/f330-m18-a04-criando-o-jpa-repository-de-castmember.md) · [Testes integrados do método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a06-testes-integrados-do-metodo-create-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai criar a implementação do nosso Gateway, o MySQL Gateway de Castmember. Então, bora lá. Aqui a gente já tem o Castmember e a gente tem o subpacote Persistence aqui direto. Então, eu vou dar um comando de N aqui para criar um novo arquivo, que ele vai se chamar CastmemberMySQLGateway. E como ele criou já aqui embaixo, eu vou ter que mover esse cara de arquivo. Então, vamos vir aqui com o botão direito, vamos procurar o refactor e aqui move class.

**[00:51]** Eu vou apenas pagar o package Persistence para ele mover para uma categoria acima. E é por isso que eu gosto de criar um arquivinho dummy antes de criar uma pasta embedada, uma pasta nested, uma pasta embaixo da outra, sem um arquivinho. Porque se você cria uma pasta embaixo da outra sem o arquivo, o intlj mostra colapsado. Com o arquivinho dummy, ele teria ficado um dummy aqui e depois era só a gente nomear. Mas é claro, não dá trabalho nenhum, também funciona do mesmo jeito. Então, já temos aqui o nosso arquivinho. Vamos colocá-lo aqui como um simples component. E ele vai implementar o CastmemberGateway. Então, vamos colocar aqui os métodos.

**[01:38]** A gente sabe que o nosso gateway precisa do CastmemberRepository e que precisa de um construtor. A gente está usando injeção via construtores. Então, vamos colocar aqui o final como tudo, porque a gente ainda não vai implementar nenhum método. A gente vai criar primeiros testes, a gente vai fazer o TDD e logo na sequência a gente vai criar a implementação. Mas, a gente já pode criar a classe test desse cara. Então, ele vai vir aqui para o TestInfrastructure. Para criar o teste, eu vou usar o próprio IntelliJ, colocando o cursor em cima do nome da classe.

**[02:25]** Option-Enter, para você, talvez seja Ctrl-Enter ou Alt-Enter para abrir essa parte de útils aqui do IntelliJ. E tem esse CreateTest. Então, eu vou dar o Enter aqui. Enter novamente. E ele já criou aqui certinho o meu CastmemberMySQLGatewayTest, dentro do Infrastructure, o Castmember corretamente. Beleza, aqui a gente vai trazer, aqui sim é o MySQLGatewayTest, bacana. Eu vou deixar a classe como public mesmo. A gente vai precisar, então, do nosso CastmemberMySQLGateway. Eu vou só colocar aqui o CastmemberMySQLGateway, auto-wired.

**[03:12]** E a gente vai precisar também do nosso Repository. Então, CastmemberRepository aqui. Beleza. A gente até pode criar um método testDependencies. Então, test e assertNotNull. Aqui o nosso CastmemberGateway e o nosso CastmemberRepository. E vamos deixar rodando. Enquanto executa esse teste, a gente precisa trazer também a parte de Fixture. Lembra que a gente fez aqui, para o Application, essa classezinha de Fixture?

**[04:00]** Eu vou copiá-la e colá-la aqui em Infrastructure, na caruda mesmo. Olha lá, o nosso teste já passou. Então, injetou corretamente. E o Fixture precisa do Faker. Então, eu vou trazer o Faker para cá também. Bacana. Agora eu vou atualizar o Gradle aqui em cima. Beleza, já importou o Fixture. A nossa classezinha já está pronta para começar a receber os TDDs e depois as implementações. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima.

---

← [Criando o jpa repository de castmember](../m18-infrastructure-cast-member/f330-m18-a04-criando-o-jpa-repository-de-castmember.md) · [Testes integrados do método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a06-testes-integrados-do-metodo-create-do-gateway-de.md) →
