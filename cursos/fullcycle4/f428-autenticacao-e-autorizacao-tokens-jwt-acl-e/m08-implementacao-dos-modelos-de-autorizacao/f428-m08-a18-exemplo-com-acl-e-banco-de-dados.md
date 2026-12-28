---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 18
titulo: "Exemplo com ACL e banco de dados"
duracao: "11:16"
status: transcrita
conteudo_id: 15803
video_id: "2c257de2-0501-4377-a88f-7aa54e84bdf8"
temas: []
---

# Exemplo com ACL e banco de dados

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Mais testes com ABAC com restrições mais especificas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a17-mais-testes-com-abac-com-restricoes-mais.md) · [Acrescentando autorização no payload do JWT](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a19-acrescentando-autorizacao-no-payload-do-jwt.md) →

## Transcrição

**[00:00]** Para fechar o nosso arco dos modelos de autorização, nós vamos implementar, por último, a CL. Nós vimos que a CL, diferentemente dos outros, ela olha para um recurso específico. A gente pode estar falando de uma pasta ou de um arquivo, que não é o caso aqui do nosso sistema, que é uma API REST. um arquivo, que não é o caso aqui do nosso sistema que é uma API REST, mas nós podemos dizer que o próprio... cada endpoint da nossa aplicação pode ser considerado um recurso. a toa que a listagem de cursos, capturar um curso, enfim.

**[00:46]** Mas a gente já está usando essas permissões junto com as roles, e ainda adicionando o ABEK, contemplando tudo isso. Então, nesse caso aqui, a SEL estaria mais voltada para um recurso específico, no caso, o acesso de uma entidade de curso, de usuário, do professor em si. Então, a série aqui, ela completaria permitindo que um professor que não está relacionado com o curso, eu posso querer dar a concessão para ele poder acessar o curso e fazer o update. A gente não conseguiria fazer isso aqui diretamente, seria muito complicado, porque se eu quisesse fazer isso de forma dinâmica, como colocar aqui no meio do código, sabe, o ID do professor que vai ter acesso ao curso 1, porque se eu estou querendo dar a concessão, mas esse curso nem foi criado ainda, não seria viável, colocar aqui um id, e o teacherUserId ser igual a 10.

**[01:59]** Então, nesse caso da sede, ela se torna algo dinâmico. Então, nós podemos criar... lembra que nós não lidamos diretamente com roles? Faz total sentido, porque a permissão está diretamente com o sujeito, o subject, que é o próprio usuário. Então, guardando no banco de dados, eu posso conceder essas permissões específicas aos recursos, fazendo com que eu consiga conceder qualquer coisa, qualquer ação em cima de um recurso para qualquer usuário. Então, no caso aqui do SQLite, eu pedi para o TypeURL criar um campo JSON, que ele pode ser nu, o usuário pode não ter nenhuma permission específica, mas eu posso ter uma coleção de permissões.

**[02:53]** Então, essa instância de permissão vai ser o recurso que eu quero acessar, no caso, que é o course, a ação que eu quero fazer, se é get, se é update, qualquer outra coisa. Aí aqui vem as condições, a gente já está trabalhando ali com o formato do próprio castle, mas se eu tirasse o castle daqui, daria para poder trabalhar da mesma forma. E os atributos, se eu for considerar um update que só pode mexer a description, considero um update que só pode mexer a description, eu poderia passar aqui a description, mas de forma default, se eu estou definindo a permissão, pelo menos o resource e action são obrigatórios. Já condição e atributos, não. Enfim, eu teria aqui uma área para poder conceder essas permissões, às vezes cadastro para os usuários, eu não vou entrar nesses detalhes, que é a questão de fazer um CRUD, mas vamos supor que eu queira pegar esse professor 2, pois que eu já criei um curso, pelo menos ali eu vou pegar o professor 2 e conceder o acesso ao curso 1.

**[04:03]** Então nós vamos fazer essa simulação aqui com a própria fixture, aqui eu já tenho o curso 1. Então nós vamos fazer essa simulação aqui com a própria fixture. Aqui eu já tenho o curso 1. Ele é criado ali com a própria fixture. Na verdade dá até para fazer antes aqui, né? Depois que eu crio o professor 2, aqui eu coloco o professor2, aí se eu fizer aqui um teacher2.user permissions, aí eu quero colocar exatamente essas permissões aqui. Ele pode fazer o update do curso somente com a description para poder manter o mesmo padrão dos outros professores e o curso, o ID 1. Ele pode pegar o curso também com o ID 1 que não vai estar relacionado com ele.

**[05:13]** um que não vai estar relacionado com ele. Então olha que legal isso que... É como se eu tivesse concedendo acesso a uma pasta, a um arquivo. a parte aqui do define ability for porque na hora que eu for criar aqui o meu builder das habilidades eu não pego apenas as roles, eu pego permissions então eu estou considerando que permissions eu quero analisar primeiro porque são questões específicas e a precedência aqui ela ela tem influência na hora de verificar as regras. Então eu coloco dessa forma com esse OptionalChain porque o usuário pode não ter, então o forEach não vai ser executado. Aí eu pego todas as informações aqui e faço o can passando todas.

**[06:00]** Então eu já tenho o builder aqui, então diferente daqui que nós estamos usando essa permissions aqui, que é capturada ali do world permissions, aqui o can, que ele já vai fazendo armazenamento. Então eu consolido tudo, beleza. Então agora veja que uma vez que eu tenho o token sendo analisado aqui pelo Midware, ele vai fazer essa montagem agora usando banco de dados. Então vamos fazer o npm run dev. Eu tenho que só fazer um detalhe aqui que eu não posso esquecer, eu tenho que fazer o save. Eu tenho o userRepository aqui em cima.

**[06:52]** Vou pegar aqui o userRepository, aí aqui userRepository.save passando o usuário. Se eu não fizer isso aqui, não adianta testar. Eu só quero ver se ele está fazendo a transação corretamente aqui. Aqui ele criou o curso. Está aqui o update. Aí o campo JSON. Cadê o campo? Então ele está armazenando aqui no permission. Show de bola. Tem um detalhe que eu percebi aqui, que ele está fazendo a mudança do password, porque tem um gatilho.

**[07:43]** Antes de atualizar, ele vê se tem o password a gente até poderia corrigir isso aqui mas eu vou desativar esse comportamento por enquanto senão o password vai ficar mudando então isso vai ficar ali para o create agora vamos fazer aqui então o nosso teste eu vou criar um token para o admin para o professor 1 para o professor 1, para o professor 2. Então, uma vez que a gente tenha o curso com o ID número 1, na verdade, o ID número 1 já estava criado pela fixture, depois nós mudamos aqui para o 2. criado pela fixture, depois nós mudamos aqui para o 2, né? Então, se eu mudar aqui para 1, o professor não pode pegar o curso?

**[08:32]** Pode. Mas agora o professor 2 também pode? Aí, ó. Tá mudando aqui a data, né? Mudou os dados, aí parece que não teve nenhuma mudança. Então aqui eu vou deixar 2. Agora vem aqui 1, eu posso mudar esse curso com o professor 1, posso, e com 2 também posso. dois também possuem. E assim nós terminamos a parte aqui de modelos de autorização, mostrando que podemos trabalhar com vários modelos ao mesmo tempo. Nós enxergamos as vantagens e desvantagens de cada um. O Orbeck foi o primeiro ali que é mais engessado, mas que é fácil de implementar também mostrando as permissões e as roles, fazendo relacionamento entre elas, torna bem fácil fazer uma autorização.

**[09:31]** Assim, o ABEK é bem mais abrangente e complexo, inclusive o ABEK a gente poderia até fazer de forma dinâmica, na verdade dá para fazer tudo de forma dinâmica, agora só tome cuidado, porque quando você vai carregar essas informações sempre de forma dinâmica, na verdade dá pra fazer tudo de forma dinâmica, agora só tome cuidado porque quando você vai carregar essas informações sempre de forma dinâmica, você tem que pensar como isso vai onerar o seu software, porque vai ser um custo agregado em toda operação, toda chamada que for feita então seria interessante trabalhar com cache pra não ficar montando isso toda hora. Tem várias coisas que poderiam ser feitas. Então, eu já quero deixar esse alerta aí também. No caso da CL, para poder fazer essas permissões específicas. Isso aqui agora permite que a gente crie uma autorização muito abrangente.

**[10:22]** Dá para poder construir esse sistema e outros sistemas dessa forma muito bem. Então, a questão é, use esses conceitos na sua linguagem, se não for o próprio JavaScript. Você consegue trabalhar, sim, com esses mesmos conceitos. O importante é você entender a teoria. Você vai encontrar em outras linguagens, às vezes, a definição disso aqui, através até de um outro arquivo, que não é o arquivo da sua linguagem, você tem arquivos txt e outros arquivos também que podem ser definidos, aí a sua biblioteca, o formular que vai ler, enfim. até que eu formei o que vai ler, enfim. Para fechar, nós vamos só agregar isso no token e ir montando o arco com o que a gente lidaria com essa autorização disponibilizando ela no payload.

---

← [Mais testes com ABAC com restrições mais especificas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a17-mais-testes-com-abac-com-restricoes-mais.md) · [Acrescentando autorização no payload do JWT](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a19-acrescentando-autorizacao-no-payload-do-jwt.md) →
