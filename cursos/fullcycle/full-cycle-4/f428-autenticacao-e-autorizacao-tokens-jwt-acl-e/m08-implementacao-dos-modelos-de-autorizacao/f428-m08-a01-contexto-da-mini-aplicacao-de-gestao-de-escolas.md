---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 1
titulo: "Contexto da mini aplicação de gestão de escolas"
duracao: "07:02"
status: transcrita
conteudo_id: 15786
video_id: "7a09b2a5-0c3c-42b3-bc59-05baf8542b4e"
temas: []
---

# Contexto da mini aplicação de gestão de escolas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [O que é ABAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a05-o-que-e-abac.md) · [Principio do minimo privilegio](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a02-principio-do-minimo-privilegio.md) →

## Transcrição

**[00:00]** Para que a gente possa trabalhar com os modelos de autorização aqui no código, nós vamos tornar essa aplicação uma aplicação de gestão de escolas, porque aí nós vamos ter usuários diferentes, e aí vai dar para poder colocar a autorização nivelada por esses tipos de usuários e fazer outras coisas. Então, aqui no off-server, a parte de entidades, eu acrescentei mais essas entidades aqui. Então, agora eu tenho, obviamente, a gestão de escolas, eu tenho o curso com o nome, o código do curso, descrição, crédito, semestre. Todo o curso tem relação com o professor e tem os alunos que estão matriculados. Aí tem os alunos, então o aluno tem a relação com o usuário E aqui é importante ver que nós estamos deixando a tabela de usuário voltada mais para a questão de autenticação e autorização E o student aqui seria para que a gente tivesse a... quem é estudante, tudo que tiver relação com o estudante vai para esse model e não fica acionando diretamente o usuário. Aí tem aqui as matrículas, a matrícula dos cursos que ele está fazendo.

**[01:27]** Aí tem a tabela pivô, Student Course, que vai ter a chave estrangeira para os dois. Aí tem a data que fez a matrícula, se ela está ativa, completada, ou se ela foi dropada, por algum motivo ela não está funcionando mais. Tem aqui o Final Grade. Enfim, e tem o professor também que tem relação com o usuário. E aqui utilizando toda a questão do type url, que não importa essa modelagem, eu só preciso que você entenda sobre a regra de negócio que nós temos aqui. Então nós temos a princípio, dois tipos de usuário e a questão do curso em si. Nós vamos ter aqui quem pode ver o curso e quem não pode, pode ter a questão de edição do curso, enfim.

**[02:16]** Já a tabela de usuário vai sofrer uma mudança. O primeiro modelo que nós vamos trabalhar vai ser o R-Back, que é baseado nos papéis que o usuário tem dentro do sistema. Então aqui eu tenho um enum para tratar essas roles. Então eu tenho aqui um array que eu posso colocar todas as roles desse usuário no sistema, ou uma role só. Eu poderia ter apenas uma role específica, como eu posso ter várias, isso depende muito do sistema. Aí eu tenho os serviços para que eu possa cadastrar curso e fazer todas as operações específicas.

**[03:09]** Eu não quero me concentrar muito nesse ponto, mas vamos só dar uma olhada aqui, por exemplo, no curso em si. Eu tenho ali o método de criação do curso, de pegar todos, pegar um. criação do curso, de pegar todos, pegar um, aí está usando o repositório do type.orm, a gente vai vendo mais desse código durante as próximas aulas. No caso do usuário, que é muito importante, vai mudar a questão das roles, então na hora que eu estou criando um usuário eu tenho que passar quais são as roles dele, então ele vai ser criado com essas roles. No caso do update, eu não sou obrigado a passar, eu posso atualizar somente os campos que eu quero.

**[03:57]** Aí desses serviços nós temos aquela mesma lógica, embaixo aqui tem aquela factor que vai fazer a criação, e aí o roteamento para cada um deles, a gente vai vendo também isso durante as aulas, então tem aqui toda a gente só teve a mudança em relação as roles mesmo. Então aqui inclusive tem até que colocar roles passado para cá. Aqui no create acho que eu tinha colocado esse aqui é o patch, o post está aqui, beleza.

**[04:54]** Aí lá no app.ts tem aquele roteamento eu só importei as rotas, então o main não cresceu. Na parte de database, como entre os novos modos tem que ser declarado e exportado também os repositórios conforme estava sendo feito antes. E aqui na parte de fixture, eu acrescentei a criação agora de um usuário administrador, que nós vamos ter um usuário desse tipo, um professor, na verdade dois professores, que depois a gente vai trabalhar com se um tem permissão em cima das coisas do outro. Então aqui já fica interessante para que a gente possa trabalhar. Também acrescentei aqui um arquivo de HTTP.

**[05:40]** Então tem um API courses, estou rodando aqui a minha aplicação, então posso fazer um login com alguns tipos de usuário, por exemplo, com o admin, ele vai gerar lá o JWT. Posso fazer o login com o professor1, aí tem aquelas variáveis que armazenam os tokens, aí tem o professor2 também que eu faço o login com ele. aí tem o professor2 também que eu faço login com ele aí tem a rota de protected, aí está, refresh token, eu posso criar um curso pegar um curso atualizar um curso enfim, temos aqui algumas operações básicas para que a gente possa brincar como também nós temos alguns testes aqui para os novos serviços, nós podemos rodar o comando npm run test, poder fazer a execução, se você quiser brincar com os testes do Node Test Runner, agora são muitos testes, é interessante também para poder consolidar o seu aprendizado.

**[06:44]** é interessante também para poder consolidar o seu aprendizado. Vou ter um comando aqui, até acrescentei aspas para ele poder pegar esse pattern aqui e encontrar todos os testes. Então nós temos toda essa aplicação, nós vamos construindo todo o nosso cenário de autorização com base nas regras de negócio necessárias.

---

← [O que é ABAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a05-o-que-e-abac.md) · [Principio do minimo privilegio](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a02-principio-do-minimo-privilegio.md) →
