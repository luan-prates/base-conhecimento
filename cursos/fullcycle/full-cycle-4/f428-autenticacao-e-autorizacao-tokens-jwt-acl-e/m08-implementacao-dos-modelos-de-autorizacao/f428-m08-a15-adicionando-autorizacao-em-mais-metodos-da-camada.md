---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 15
titulo: "Adicionando autorização em mais métodos da camada de serviço"
duracao: "10:22"
status: transcrita
conteudo_id: 15800
video_id: "d9f49239-22e2-49ba-b9af-958871150741"
temas: []
---

# Adicionando autorização em mais métodos da camada de serviço

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Primeiro teste com ABAC na camada de serviços](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a14-primeiro-teste-com-abac-na-camada-de-servicos.md) · [ABAC e restrições de campos em criação e atualização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a16-abac-e-restricoes-de-campos-em-criacao-e.md) →

## Transcrição

**[00:00]** Vamos implementar a autorização no método update, também depois eu quero fazer no create, que vai ser muito simples. Então, voltando lá para refrescar nossa memória, somente cursos que estão relacionados com o usuário do professor, que o professor pode fazer essa edição. Nós vamos usar a mesma estratégia do findById. Nós vamos usar a mesma estratégia do FindById. Então, a primeira coisa, eu quero pegar a habilidade e verificar se o usuário tem essa habilidade de update em vez do get, que eu já descarto. Também eu quero um método flexível, que eu não sou obrigado a passar essa habilidade, que torna esse método aqui usado em vários contextos.

**[00:51]** Então, se eu não tenho essa habilidade logo de cara, eu já descarto. Agora, a nossa busca aqui não vai ser mais com o findById, eu até poderia fazer com o findById, mas quando ele vai usar o ifability, ele está focado no get. Na verdade, o que eu vou fazer ali é pegar essa consulta, substituir por essa aqui, então eu tenho a habilidade aqui em cima, provavelmente ele está mostrando aqui porque eu posso não ter, né?

**[01:45]** diferenciamento disso aqui nós vamos ter que verificar se eu tiver a habilidade eu consulto exatamente dessa forma caso contrário nós podemos utilizar o findById passando o id então eu uso o método aqui da minha camada de serviço ou faço aqui passando o ID. Então eu uso o método aqui da minha camada de serviço, ou faço aqui passando o update. Ele vai consultar esse curso baseado, ele vai tentar extrair. Algo que é importante de lembrar, se eu for um admin, ele vai tentar extrair as regras de um update com o course, não tem. Então a consulta vai ser dire um update com o course, não tem. Então a consulta vai ser direta aqui com o course ID.

**[02:37]** Caso eu não tenha esse curso, não consiga consultar, vai ser o not found. Então olha que interessante as variações que nós temos aqui agora. Se eu não tiver a permissão de update, aqui vai retornar o 403. Caso eu tenha a permissão de update, ele vai passar aqui desse if e vai fazer a consulta. Aí seria um professor tentando acessar um curso que ele não tem, ou um usuário tentando acessar o curso que ele não deveria ter acesso. Então vai ser null e vai retornar um 404 como aconteceu no que a gente fez na aula anterior. O restante aqui é a mesma coisa. Agora, ele está achando aqui exatamente por conta que a gente esqueceu, ah, tem dois awaits aqui.

**[03:30]** esqueceu, ah, tem dois awaits aqui, se não, ele não vai conseguir terminar o procedimento, show de bola. Vamos lá para as rotas do curso, então no método path de atualização, nós vamos precisar passar aqui a habilidade. Eu posso passar direto aqui a habilidade, vai ser Hackability. Pronto. Então, já estou rodando a minha aplicação, nós já podemos fazer o nosso teste aqui com o API Course. Professor 1 e Professor 2. O administrativo precisa porque só ele pode criar os cursos. Então, eu consigo criar um curso. O Professor 1 consegue acessar o curso, mas o professor vai receber um 404, um curso não encontrado.

**[04:28]** Agora, se eu tentar atualizar o curso com o Professor 2, ele vai mostrar um Course not found. Na verdade o que faltou aqui é a tradução. Ou eu estou cuspindo o erro? Ah, estou fazendo aqui um... O curso não encontrado, não é isso que seria? Apen apenas uma correção da questão do eu. Então não consigo fazer, agora se eu tiver com o professor 2, aí eu consigo fazer a atualização. Com admin, será que eu consigo? Eu tenho que conseguir. O token já expirou aí consegui fazer a atualização vamos pegar aqui o caso do professor 2 pra ver a carry como que está sendo gerada então eu vou fazer aqui a chamada ele vai, ah, também token, deixa eu fazer aqui a chamada, ele vai... Ah, também, estou aqui...

**[05:25]** Deixa eu fazer o login com todos eles. Esse token está valendo apenas um minuto, por isso que ele está expirando rápido. Então, deu um course northbound. Olha só, ele vai tentar pegar o curso com o ID do usuário 3 e com o course 1. Não consigo, né? Então, aqui, dessa forma que nós estamos organizando é interessante, porque eu poderia ter uma outra forma de fazer, pegando, fazendo a consulta inteiramente apenas com o id e fazendo o ability can,ando o update e a instância do curso, mas é justamente a questão que eu vou ter que carregar o curso com teacher e usuário pra que o Kessel consiga fazer a análise então o ponto é ficar mantendo essas consultas. A forma que a gente criou aqui fez o uso genérico, ele analisa se tem o update, vai ter, aí depois a consulta que vai terminar o nosso arco aqui, então acaba se otimizando. Mas em determinados cenários, a gente vai acabar com objetos mais simples, eu posso passar o objeto diretamente aqui, que seria uma outra opção.

**[06:47]** Então, é importante saber utilizar a ferramenta. Então, vamos fazer aqui a implementação também para o Create, para já ficar tudo protegido aqui na camada de serviço. Então, eu passo para cá, Então eu passo pra cá e o option, o ability, vai ser o próximo parâmetro aqui. Então aqui é create course. Pronto. Então vamos aqui para as nossas rotas. A gente não precisa mais desse midor aqui. No patch não tinha colocado nada, na exclusão também não.

**[07:36]** Nas outras rotas também não. Então, essa questão, veja que é interessante. Nós estamos jogando isso para a camada de serviço estar mais perto das regras de negócio como eu tinha falado deixou de ser uma tarefa apenas ortogonal e ela é essencial agora justamente porque ela precisa de mais informações e o que nós temos que entender mais ainda com o ABEQ é que nós utilizamos apenas uma informação na verdade nós estamos utilizando duas a gente tem que sempre lembrar disso nesse contexto aqui. Eu estou utilizando o role e o id do usuário, são os dois atributos para poder consolidar. Então, dentro do contexto do ABEQ, a role é um atributo.

**[08:30]** Dentro do ABEQ, a role é um pilar que se tem ali. Portanto, nós podemos analisar muito mais informações para poder definir se o usuário tem acesso ou não a alguma coisa. A gente pode pegar um outro exemplo que vai ficar bem legal de entender como que isso pode ser bem complexo. Eu estou em um sistema de hospital e somente médicos em atendimento podem ver os prontuários. Em atendimento, pode ser que ele tenha que estar dentro do hospital, mas ele pode estar, às vezes, no home office fazendo atendimento online. Então, eu teria uma regra aqui de get prontuário, onde o ID do usuário do médico é igual o id ali relacionado com o prontuário, mas eu teria que analisar alguma outra coisa que me dissesse se o médico está em atendimento ou não.

**[09:17]** Aqui nós estamos focando sempre na role, mas o Castle permite isso, eu posso criar aqui regras mais complexas para poder fazer análise de múltiplas coisas ao mesmo tempo consolidando essa regra. Mas veja, quando a gente organiza as coisas dessa forma aqui, faz com que essas regras mudem nesse lugar, não afetando o restante do nosso software. Porque quanto mais você tiver que mudar por conta da autorização, você está aumentando o risco de erros. Você está mudando essas linhas aqui, às vezes se muda alguma outra coisa que aquela operação de negócio deixa de funcionar trazendo um prejuízo para a empresa.

**[10:12]** Então, a gente tem que ficar muito atento a essa questão do wayback. É algo que é muito flexível, mas tem que ser bem configurado também,

---

← [Primeiro teste com ABAC na camada de serviços](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a14-primeiro-teste-com-abac-na-camada-de-servicos.md) · [ABAC e restrições de campos em criação e atualização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a16-abac-e-restricoes-de-campos-em-criacao-e.md) →
