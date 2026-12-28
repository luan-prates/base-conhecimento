---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 3
titulo: "Desacoplando repositórios com interface"
duracao: "04:30"
status: transcrita
conteudo_id: 15011
video_id: "548bc866-fe79-4e98-aee3-b486005e3ffd"
temas: []
---

# Desacoplando repositórios com interface

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Iniciando camada com repositório fake](../m04-testando-outras-camadas/f410-m04-a02-iniciando-camada-com-repositorio-fake.md) · [Triangulando teste salvando novo registro](../m04-testando-outras-camadas/f410-m04-a04-triangulando-teste-salvando-novo-registro.md) →

## Transcrição

**[00:00]** bom pessoal, seguinte a gente conseguiu botar esse cara aqui pra rodar mas novamente, lembra a ideia do do TDD, a gente faz refator, a gente já mexeu um pouco mas está muito claro que nós temos um problema gigante de acoplamento aqui dentro porque nesse momento nosso user service ele só funciona com esse fake user repository, se eu quiser trocar essa classe para um banco de dados ou qualquer coisa, eu vou ter um problema gigante aqui nesse nosso caso. Então, por conta disso, o que nós podemos fazer aqui nesse nosso caso? Eu acredito que o que fica o mais simples possível nesse nosso caso é o que?

**[00:45]** Nós podemos criar uma abstração, ou seja, uma classe específica do nosso repositório, ou seja, uma interface desse nosso repositório de usuário que vai nos ajudar a definir esses contratos. Então, aqui dentro do meu domínio, como a minha entidade está sendo criada aqui dentro e a minha entidade que sabe o que tem no meu usuário, aqui eu vou determinar nela o que a gente vai poder fazer. Eu vou criar uma pasta aqui chamada repositories, só pra gente saber aqui que tem os nossos contratos dos nossos repositórios, tá?

**[01:32]** Repositories. E aqui dentro desse cara, eu vou criar o meu user repository .ts e esse meu user repository, ele, basicamente ele vai implementar esses métodos que a gente estava tendo aqui, que é o find e o save no final das contas então eu vou fazer o seguinte, olha só export interface userRepository e aqui eu vou ter um método save que recebe um user do tipo user, e ele vai retornar uma promise do quê? Uma promise de user ou null aqui para mim. E ele vai ter um find by id que recebe uma string e um promise e um null aqui pra mim.

**[02:26]** Beleza? Então, na realidade, tô errado, né? Aqui é void mesmo. Porque eu só tô salvando. Beleza? Então, aqui eu tenho já agora uma definição do que é um repositório. Então, o que significa? Que no meu user service aqui, eu não preciso mais passar um fake repository. Eu posso passar aqui um em um user service aqui, eu não preciso mais passar um fake repository. Eu posso passar aqui um user repository aqui agora. Tá? Vou tirar o meu fake repository daqui. E a minha aplicação está funcionando da mesma forma. Por quê? Porque simplesmente esse cara que eu estou passando aqui, ele pode ser qualquer tipo de repositório. Pode ser um repositório que realmente eu estou acessando o banco, pode ser um repositório fake, pode ser o que for nesse momento.

**[03:12]** Mas agora eu não tenho mais esse tipo de problema, porque esse acoplamento, para mim, agora, ele não existe mais, porque eu realmente estou conseguindo trabalhar aqui com uma classe. Então, quando eu chego aqui nos meus testes, tá? Não vai mudar absolutamente nada, mas eu sei que quando eu passo o meu fake repository aqui, o meu fake repository ele tem que fazer o quê? Ele tem que implementar aquele meu user repository, para ele poder funcionar aqui. Ele implementando esse cara, eu estou feliz, porque eu sei que o TypeScript ele vai me deixar, tá? Então é basicamente isso que a gente tá fazendo, e agora eu não tenho problema nenhum pra continuar agora aqui os meus testes. No próximo vídeo, o que que a gente vai fazer?

**[03:58]** Nós vamos simplesmente fazer um pra gente poder salvar, criar um novo usuário ali no nosso repositório, ou seja, em algum lugar da nossa aplicação. Nesse nosso caso aqui, a gente simplesmente está falando de um repositório fake. Mas, novamente, entenda, o que eu estou querendo testar aqui não é a persistência. O que eu estou testando aqui no final é essa linha aqui. Isso aqui é o mais importante de tudo, galera. Beleza? Então,

---

← [Iniciando camada com repositório fake](../m04-testando-outras-camadas/f410-m04-a02-iniciando-camada-com-repositorio-fake.md) · [Triangulando teste salvando novo registro](../m04-testando-outras-camadas/f410-m04-a04-triangulando-teste-salvando-novo-registro.md) →
