---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 8
titulo: "Criando mapeamento das roles e permissões usando RBAC"
duracao: "10:56"
status: transcrita
conteudo_id: 15793
video_id: "46741491-306f-4620-9e5e-a1ae02238d9f"
temas: []
---

# Criando mapeamento das roles e permissões usando RBAC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Primeiro exemplo com CASL](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a07-primeiro-exemplo-com-casl.md) · [Testando autorização usando RBAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a09-testando-autorizacao-usando-rbac.md) →

## Transcrição

**[00:00]** Agora nós vamos montar a configuração de permissões para poder trabalhar com o primeiro modelo mais básico, que vai ser o RERBEC. Então aqui na parte do off-server, acho que poderia ser aqui, nós vamos criar um arquivo de permissões. Vou chamar de permissions.ts. Então nós vamos definir duas categorias de dados aqui. As ações que eu posso executar, que é criar, atualizar, excluir, aprovar, esse tipo de coisa. E apesar da biblioteca chamar de subjectss que vai contra o que a gente aprendeu, que Subjects acaba sendo usuário, eu vou me referir isso aos recursos. Então nós vamos definir os recursos e as ações.

**[01:00]** Então eu já tenho aqui uma lista do que a gente vai precisar para a nossa aplicação. Das ações presentes, eu tenho um Manage que eu posso incorporar, eu tenho a permissão de executar todas as outras, isso aqui vai ser ligado ali ao admin ou uma permissão mais, um papel de usuário mais gerencial, e tenho os subjects tá, eu vou chamar isso aqui de eu não quero colocar subjetos Nós vamos colocar de resources Que são os recursos Então eu posso acessar User, usuário, curso Esse sconte aqui é apenas uma configuração Do TypeScript Para que eu possa ter uma tipagem com os próprios nomes E não seja que um String Array.

**[01:49]** Aí, a partir disso, isso aqui também poderia estar presente no Enum, enfim, tem várias formas de organizar, eu não quero entrar em detalhes na linguagem de programação. Aí eu vou criar aqui um tipo chamado de AppAbility. Aí aqui onde está os objetos eu vou criar aqui um tipo chamado de AppAbilities. Aí aqui onde está o Subject eu vou passar Resources, e esse ForcedSubject eu vou importar aqui em Sim. Esse AppAbilities aqui é justamente para que a gente tenha a tipagem das habilidades do usuário. Isso aqui com o TypeScript é um pouco difícil de ler, tem muitos símbolos e etc., mas o que ele está fazendo aqui é o seguinte, ele está pegando aqui o tipo de actions, que são as ações que eu posso fazer, colocando nesse array, e os resources também.

**[02:49]** O que a gente vai acabar tendo aqui vai ser uma coleção das habilidades, né? Então, eu tenho, por exemplo, get, eu posso fazer um get course, ou read, né? Como que a gente tá? É, a gente colocou get ali em cima. Como que a gente tá? É, a gente colocou get ali em cima. Então, isso aqui é só pra definir que eu estou separando as duas estruturas, aí eu tenho esse tipo. Aí eu vou criar esse cara, eu vou exportar, que vai ser o app ability, ele vai ser o Mongo ability. ele vai ser um Mongo ability lembra do que eu falei para não se importar com a questão de Mongo que é apenas a tipagem, a gente não vai usar Mongo TB nenhum aí eu defini aqui o meu tipo que vai servir para que a gente trabalhe fortemente tipado aqui e não tenha problemas tá lembra do que a gente fez na aula passada de criar aquele permissions aqui?

**[03:48]** Vou passar ele para cá agora. Aqui eu vou chamar de role permissions. Então aqui eu vou ter as minhas permissões. Permissões. Eu tenho que lembrar que na minha entidade de usuário, as roles estão definidas com a primeira letra em maiúsculo, não minúsculo como está aqui. Então, eu vou passar aqui para admin e aqui para teacher. E tem o student também. e tem o student também. Então a gente aprendeu que o urlback é justamente listar relacionar os papéis com as permissões.

**[04:35]** Então no caso de um admin, eu poderia gerenciar tudo. Essa configuração aqui já está feita. Para o teacher, depois nós vamos ver essa questão aqui de dados serem passados, mas ele pode fazer um get do curso, ele pode criar um curso também. Até que criação de curso, vamos deixar sem, deixar somente o administrador criar curso, ele pode pegar e atualizar um curso. Já o student, ele pode pegar um curso também. A gente não precisa colocar a listagem de cursos aqui porque sempre vai estar lá relacionada com o ID na hora de fazer a consulta no banco, né? Então a gente teria isso aqui. Ele vai ficar chiando comigo, falando que tudo que eu estou trabalhando aqui é N, então eu vou definir aqui uma tipagem.

**[05:40]** Isso aqui vai ser um objeto, obviamente chave valor como a gente já viu. Aí aqui eu passo as roles lá do usuário isso aqui vai ser um objeto, obviamente chave-valor como a gente já viu, aí aqui eu passo as roles lá do usuário, como as chaves do objeto, e aqui eu vou definir um define permissions. Aí aqui em cima eu vou criar esse cara chamado define permissions, que vai ser uma função em que eu tenho o usuário como primeiro parâmetro e o builder como segundo, como a gente viu na última aula. E aqui nós passamos o ability builder com o app ability que está criado aqui em cima. Então, o que está faltando aqui?

**[06:31]** Ponto e vírgula. Agora ele não deu mais erro. Eu tenho a tipagem. O que eu tenho aqui é o user e o can. É justamente o add rule lá do builder. Eu tenho esse app ability aqui. É porque na hora que eu for passar as informações, ele já tem a tipagem de tudo aqui, por isso que é importante fazer essa tipagem, certo? Então, eu já criei aqui as minhas permissões, já dá para a gente poder brincar bastante com isso aqui. Agora eu vou exportar justamente o que eu tinha feito na última aula. Vai ser esse defineAbilityFor.

**[07:16]** Então eu recebo aqui a instância do usuário para que eu possa definir a minha permissão. Aqui a gente acaba devolvendo o app.ability que é esse camaradinho aqui. Então, a primeira coisa, criei o meu builder. Aí eu tenho que lembrar que, diferente do que está aqui, que eu pego a role específica do usuário, o usuário tem múltiplas roles. Então, para cada role que o usuário tiver, eu vou fazer um for it, e aí eu pego aqui as permissions partir de role, permissions role. Então, eu vou pegar ou esse quem aqui, ou esses dois, ou esse aqui.

**[08:08]** Obviamente, pode ter mais de um, então ele vai pegando. E aí, a partir dessas permissions, eu tenho que tomar cuidado aqui só por uma questão, porque às vezes eu posso ter adicionado uma role no usuário, por exemplo, uma role no usuário, por exemplo, uma role XPTO, mas essa role ainda não está mapeada aqui. Então, eu não posso ser inocente de achar que está tudo certo. Eu tenho que fazer uma verificação. Eu vou olhar se o tipo das permissões é uma função, porque cada um desses aqui é uma função. Beleza. das permissões é uma função, porque cada um desses aqui é uma função beleza, então nós vamos chamar esse permissions passando o usuário e passando o builder caso contrário, aí eu posso lançar aqui um troll new error envalhe permissions ali para a rule específica, depois fazer um tratamento disso, enfim e aí eu fecho aqui o meu forEach peraí aqui fechei, o que ele está achando aqui comigo ainda esse aqui está fechado.

**[09:26]** Lá, esse aqui é o return return vamos colocar, na verdade esse carinha aqui tem que fazer uma conversão create ability, que ele tem que importar lá em cima passando o app ability que é um casting que a gente está fazendo, resolver o problema mas tem alguma coisa ainda aqui. Ele chegou no define.

**[10:19]** Ah, tá. Eu preciso falar que isso aqui retorna nada, porque eu estou definindo uma função, né? Essa função que a gente tem aqui não está retornando nada, só recebe o can. A gente pode usar as informações do usuário, enfim, pronto. Agora tem que deixar tudo alinhado aqui. Então na hora que eu for chamar as permissões do usuário, em qualquer lugar que eu quiser montar, a qualquer momento, é só passar a instância do usuário, ele vai criar o builder e devolve para mim as habilidades, como nós fizemos no primeiro exemplo, uma vez tendo a ability na mão, eu posso checar qualquer coisa.

---

← [Primeiro exemplo com CASL](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a07-primeiro-exemplo-com-casl.md) · [Testando autorização usando RBAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a09-testando-autorizacao-usando-rbac.md) →
