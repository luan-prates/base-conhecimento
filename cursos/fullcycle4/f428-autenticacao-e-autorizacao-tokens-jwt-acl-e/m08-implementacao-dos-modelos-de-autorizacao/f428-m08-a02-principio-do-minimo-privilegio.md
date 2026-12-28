---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 2
titulo: "Principio do minimo privilegio"
duracao: "08:45"
status: transcrita
conteudo_id: 15787
video_id: "c902d6df-2b59-4394-bd71-df5c6b5c5952"
temas: []
---

# Principio do minimo privilegio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Contexto da mini aplicação de gestão de escolas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a01-contexto-da-mini-aplicacao-de-gestao-de-escolas.md) · [Padrões utilizados para verificar a autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a03-padroes-utilizados-para-verificar-a-autorizacao.md) →

## Transcrição

**[00:00]** Vamos começar a trabalhar nos nossos modelos de autorização? Então, a princípio, estou preocupado em apontar algumas ciladas que a gente começa a fazer na aplicação e começa a perder o controle dela. Nós já sabemos, a partir da última aula, que usuários agora tem uma relação com roles, mais de uma. Então, ele pode ser administrador, professor, estudante, ele pode ser as três se for necessário. Isso é muito comum em sistemas. E na parte da tipagem aqui do Express, eu tinha visto que ele não estava pegando a tipagem do user corretamente. Então eu consertei, porque agora está tudo em off-server, porque aí eu tenho o autocomplete justamente nessa parte que nós estamos aqui.

**[00:49]** Então eu tenho um recurso de criar cursos e dado as regras de negócio, administradores e professores podem criar esse curso, só estudantes que não. Então, é muito comum que nós partamos da negação. Então, eu verifico se, nesse caso, eu tenho que tomar cuidado, porque como ele tem a relação com mais de uma role, eu verifico se ele tem a role de estudante. E somente uma role significa que ele só tem essa role de estudante. Acesso negado. Então, eu acabei criando um erro personalizado apenas para que a gente possa tratá-lo como um erro 403, que seria recomendado em APIs REST.

**[01:44]** Deixa eu ver se a minha aplicação está rodando aqui. Então, eu acrescentei aqui também um login para aluno. Então, eu tenho o student1. Inclusive, eu até fiz aqui a captura de um serviço. E fiz aqui a configuração desse aluno. Então, eu posso fazer aqui o login com ele, tem aqui meu JWT, aí aqui embaixo, quando eu tentar criar esse curso, ele vai retornar lá o 403 forbidden, mensagem unauthorized, eu poderia colocar mais alguma outra coisa, isso aí são refinamentos. Agora vamos falar desse if aqui, esse inocente if que está aqui, que está funcionando, mas que a partir dele nós podemos ter aquele problema que eu falei lá no começo do curso, que uma autenticação e autorização não implementados pode levar não só a aplicação insegura, mas também degradar a aplicação.

**[02:46]** O princípio de CIF aqui está em pegar a role que não tem permissão de fazer a operação e verificar se o usuário tem somente aquela role. Então eu vejo se o usuário é estudante, só tem ela, então ele não pode fazer a operação. A gente está fazendo aqui o lançamento do erro com o next unauthorized. Por que isso aqui é ruim? Porque daqui a pouco, se eu tiver outros papéis, eu torno isso aqui inseguro. eu torno isso aqui inseguro. Se eu acabei de criar um papel de tutor, ver se a pessoa vai apoiar o aluno, vai sempre estar ligado ali com o curso, sempre quando eu criar um papel novo, eu vou ter que passar nos ifs para poder acrescentar também agora um novo papel.

**[03:48]** Então a gente pode pensar assim, essa forma aqui de olhar para permissão, se o usuário tem permissão ou não, eu estou liberando para todos o acesso e depois verificando quem não tem. Isso faz com que eu tenha que ficar refatorando um monte de lugares. Então, está vendo aqui o problemático que a gente teria que ter? E ainda mais imagina se uma aplicação dessa não tem testes automatizados. Aí sim teria brechas aqui enormes, né? Só acrescentar um papel poderia estar liberando partes do sistema que não deveriam estar liberadas. Por isso que é importante o princípio do mínimo privilégio.

**[04:40]** Esse princípio é usado não somente na programação, mas também em sistemas operacionais, em várias áreas da tecnologia. Por princípio, está tudo negado. Ninguém tem permissão de nada. E eu só libero o que é necessário imagina que você entra numa casa, você tem um tanto de portas, a princípio todas as portas estão fechadas aí somente as portas que são necessárias vão ser abertas para você dessa forma que está aqui é o contrário todas as portas estão abertas e na hora que você chega na porta, aí você tem que verificar se você tem permissão ou não para cada tipo de usuário.

**[05:52]** aqui, o que seria uma boa verificação seria analisar somente quem tem a permissão de fazer a execução. Então aqui no caso do includes eu consigo, eu tenho que passar apenas um elemento, então seria aqui admin ou teacher. Aí, eu vou negar isso aqui. Se o usuário não for nem admin e nem teacher, aí sim eu vou lançar meu erro. Vamos dar uma olhada para ver se isso deu certo? Então eu vou gerar um novo token de estudante. Quando ele tentar criar um curso.

**[06:47]** E aqui eu coloquei errado, faltou. Está vendo? Tínhamos uma porta aberta ainda. Então aqui agora na hora de tentar criar eu não consigo, mas se eu fizer o login com um admin e com o professor 1, aí eu posso trocar facilmente aqui, admin access token, vamos ver se a gente consegue fazer a criação, consegui fazer a criação, e aqui o teacher 1. Pronto. Aí nesse caso, se eu tiver um tutor A minha aplicação já está protegida Porque por princípio ela está negando Todo mundo, ela só está liberando Para os que estão Dentro desse if aqui Aí a questão de Colocar um if dessa forma nós vamos conversar Depois, mas o princípio do mínimo privilégio é um princípio crucial tá vendo? tipo, um if inofensivo poderia estragar aqui a nossa aplicação eu gosto de lembrar sempre do clean code do Uncle Bob que no prefácio do livro ele fala que você entra numa casa linda e maravilhosa, mas a sala, não sei se é a copa ou a sala de jantar, a mesa está bagunçada, a mesa estraga tudo.

**[08:16]** Então a gente pode pensar assim que só por essa autorização não estar confiável pode trazer descredibilidade para toda a minha aplicação. É isso que a gente está conversando aqui. Então, vamos sempre, independente da forma que a gente vai trabalhar, sempre se basear nesse princípio. Nega-se sempre e se habilita somente o que é necessário para os usuários.

---

← [Contexto da mini aplicação de gestão de escolas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a01-contexto-da-mini-aplicacao-de-gestao-de-escolas.md) · [Padrões utilizados para verificar a autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a03-padroes-utilizados-para-verificar-a-autorizacao.md) →
