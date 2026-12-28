---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cast Member - Entidade"
aula: 4
titulo: "Repositório de Cast Member"
duracao: "08:21"
status: transcrita
conteudo_id: 11860
video_id: "56f116a4-7a1f-4d49-a5f6-873718f53f3c"
temas: []
---

# Repositório de Cast Member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cast Member - Entidade](f344-m14-cast-member-entidade.md)

← [Domínio de CastMember](../m14-cast-member-entidade/f344-m14-a03-dominio-de-castmember.md) · [Use cases de Cast Member](../m14-cast-member-entidade/f344-m14-a05-use-cases-de-cast-member.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando essa saga aqui no nosso Code Suite, estou se adivinhando do catálogo. Agora que nós estamos construindo aqui o Cast Member, que é o escopo ali da nossa próxima fase de projetos que vocês têm que fazer, a gente vai ver a implementação ali do repositório. Lembrando que eu falei na aula passada, tente fazer a sua implementação, mandar para a gente poder corrigir. Você vai evoluir muito em Clean Architecture, em Domain Drain Design, e depois você pode aplicar o que eu passei aqui. Então, bora ver aqui a questão do repositório. Nós já vimos na aula passada que, com o filtro mais personalizado, a gente já quer criar um Cast Member Search Patterns com o type, que vai ser o objeto de valor, aí vai ficar mais fácil para o repositório poder trabalhar.

**[00:55]** Então, no repositório em memória, nós vamos ter aqui um filtro com duas cláusulas. Eu fiz essas duas constantes aqui para poder fazer uma análise, porque se eu passar as duas informações, eu tenho que filtrar se contém um name e se é daquele type específico. Então, no repositório em memória, a gente faz aquela mesma análise da categoria, e o type nós analisamos com o equals. Então, o equals aqui nos ajuda bastante, porque eu vou olhar se o item que está ali no meu repositório é igual ao que eu quero filtrar, se é um diretor ou se é um ator, que o igual e etc. geraria vários problemas.

**[01:49]** Então, a gente tem aqui o caso que se eu tiver o name e o type, que eles não são obrigatórios, então, para poder fazer aqui o filtro, eu vou ter que ter um contain names e um rest type. Caso eu tenha apenas o filter name, então, tem que ter somente o contains name, e caso contrário, a gente vai ter ali o type, então, tem que ter um rest type. Do apply sort, não tem nada de diferente, e para o caso do SQLite, nós temos aqui a migração, então, tabela de cast members, com o id ali da mesma forma de categoria, e aqui o type correspondente aos tipos.

**[02:38]** Posso usar um small int que é 16 bits, é muito grande. Uma outra opção também seria usar os bancos de dados, tem enum, mas enum às vezes é meio controvérsio em ORMs, porque às vezes ele tem suporte para enum, para o MySQL, ele não tem SQLite, aí na hora que você vai usar SQLite para testes, você vai ficar fazendo um monte de coisas, mas a gente teria outras opções também. Inclusive, eu estou até vendo que o allow nook aqui é falso, foi bom que eu vi isso, porque se você encontrar algum errinho aí no meio do código, também pode fazer uma PR lá para o repositório. No caso da implementação, nós temos... aqui uma implementação bem parecida, vamos olhar o mapper primeiro, a gente tem aqui o mapper, eu tenho que tomar cuidado na hora de pegar e converter para a entidade, tem o model, tem que gerar o objeto de valor.

**[03:45]** Então, aqui eu estou gerando o objeto de valor e o type é aqui em cima. Então, se eu for usar o type aqui em cima, o type é aqui em cima. Com esse header, me permite que eu rastreie o erro sem que eu tenha que ficar fazendo o try-catch e aí eu gera a minha entidade, se caso eu tenha o erro do castMember ou eu tenha algum outro erro, eu lanço um load anti-erro, que a gente pode tratar em camadas mais exteriores do nest. Em questão aqui do repositório, o que a gente vai ter de diferente...

**[04:39]** na verdade, a gente tem um método aqui para poder fazer um... aqui eu não tenho um método ainda para poder converter para a model, para a model a gente está passando os dados aqui com o toJStore já é mais que suficiente. Então, tem um insert, aqui não tem diferença nenhuma, uma coisa que eu acabei fazendo, a gente vai precisar disso depois, e isso aqui é muito comum também em repositórios, eu posso ter métodos às vezes para poder buscar, eu quero pesquisar... o agregado baseado nos IDs e trazer, eu tenho quatro IDs que eu quero trazer esses agregados. Então, eu faço um in aqui, é isso que eu estou fazendo, e aí eu retorno essa listinha de agregados, e aqui eu estou fazendo uma lógica para poder ver se...

**[05:36]** uma faixa de IDs existe lá no banco de dados. Então, eu passo ali uma faixa de IDs, de Cast Member IDs, isso aqui também está já implementado na categoria. Aí a gente recebe aqui, se eu tiver... se eu não tiver na verdade algo no array, eu vou retornar um erro ali, que o argumento é inválido, então eu tenho também esse erro personalizado aqui que eu acabei acrescentando junto lá com o Not Found, que é um erro muito comum de argumento inválido, os IDs ali precisam ser pelo menos um array com pelo menos um elemento, e aí nós vamos tentar fazer a consulta do que foi passado, e aí a gente faz ali um método para poder pegar diretamente o valor.

**[06:22]** O meu intuito é retornar aqui os que eu encontrei e os que eu não encontrei, porque quem pegar isso aqui sabe, se Not Exists retornar vazio, significa que eu encontrei todos. Enfim, então aqui a gente faz a lógica para ver quais foram encontrados, e aqui quais não foram encontrados, para justamente fazer o retorno. No caso do update da exclusão, a gente não tem diferença, inclusive eu até fiz aqui a otimização para poder fazer o update direto sem ter que consultar, aí a gente tem o número de linhas afetadas, se o número de linhas afetadas for...

**[07:10]** aqui eu poderia colocar igual a zero, então é Not Found, mesma coisa para a exclusão, mas aqui na hora de fazer o search, aí é um pouquinho mais específico, porque aí eu tenho que verificar, ah, eu tenho o filter, e eu tenho algo no name e tenho algo no type, isso aqui é por questão de segurança, se eu tiver algo no name, a gente vai fazer um where like, então eu tenho uma constante aqui para poder concatenar. Ah, eu tenho algo no type, então eu vou pegar o valor correspondente ao enum, porque eu tenho aqui o objeto de valor nessa variável e o valor dela, então eu coloco aqui type é igual ao valor, aí a gente acaba acrescentando aqui no where. Se eu tiver alguma coisa no filtro, então eu sei que o where vai ter alguma coisa, passo ele para cá, o restante vai ser igual conforme o que a gente fez.

**[08:07]** Então, tem algumas especificidades aqui, principalmente a questão do objeto de valor, que mudam um pouquinho como que a gente vai trabalhar e também os testes já estão disponíveis para vocês também, pessoal. Então, vamos evoluir a nossa saga, é isso aí e até a próxima.

---

← [Domínio de CastMember](../m14-cast-member-entidade/f344-m14-a03-dominio-de-castmember.md) · [Use cases de Cast Member](../m14-cast-member-entidade/f344-m14-a05-use-cases-de-cast-member.md) →
