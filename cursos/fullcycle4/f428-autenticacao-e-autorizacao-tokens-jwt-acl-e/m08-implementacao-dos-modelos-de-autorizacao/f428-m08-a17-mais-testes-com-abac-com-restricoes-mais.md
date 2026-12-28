---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 17
titulo: "Mais testes com ABAC com restrições mais especificas"
duracao: "06:45"
status: transcrita
conteudo_id: 15802
video_id: "58835c3f-e7a7-4fa8-85b2-9311624d2d26"
temas: []
---

# Mais testes com ABAC com restrições mais especificas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [ABAC e restrições de campos em criação e atualização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a16-abac-e-restricoes-de-campos-em-criacao-e.md) · [Exemplo com ACL e banco de dados](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a18-exemplo-com-acl-e-banco-de-dados.md) →

## Transcrição

**[00:00]** E para fechar aqui a questão com o ABEQ, faltou a regra em cima do estudante, porque o estudante só pode ver ali o curso que ele está matriculado. Então, olha que legal essa regra que nós adicionamos aqui. Eu estou considerando a matrícula que vai ter o estudante mais o ID do usuário dele. No curso nós temos a matrícula com uma tabela pivô que tem a data da matrícula, o curso e o estudante. Então eu acesso o estudante que tem o user que vai ter o ID. E como está feito aqui com o type urm castle, quer ver, eu poderia estar carregando todas as matrículas para poder fazer essa verificação.

**[00:59]** Esse enrollment pela primeira vez aqui, ele é um array array mas a gente só vai carregar o estudante relacionado, por conta ali da carry que é montada, então nós temos que tomar esse cuidado porque senão isso vai ter um custo muito alto, não vai valer a pena imagina, você tem aí 300 matrículas sendo carregadas sempre para a memória, com vários usuários acessando, enfim, aí é assim que começa a degradação do software, e também eu quero ter uma regra em que eu só quero liberar o acesso se caso a matrícula dele estiver ativa, então aqui eu já mato isso na verdade se a matrícula dele estiver ativa então aqui eu já mato isso na verdade se a matrícula dele não estiver ativa até que ele não conseguiria fazer o login mas as vezes a matrícula pode não estar ativa e ele loga ali pra poder fazer alguma outra questão administrativa ainda, sei lá, ele já terminou o curso.

**[02:10]** Então, eu posso adicionar quantas regras eu quiser. O interessante é que a gente vai ver isso agora na prática ao fazer o acesso do curso. Então, eu tenho aqui o admin, pelo menos vou poder criar, aí tem o estudante, aqui tem o estud o Student 1. Curso não encontrado. Agora aqui tem um detalhe que eu não criei a matrícula.

**[03:03]** Eu teria que ter alguma coisa para poder adicionar a matrícula. Aí eu vou ter que adicionar um curso aqui. Aí eu vou ter que fazer alguma coisa para poder testar. Então, eu tenho que criar o curso aqui e criar uma matrícula pelo menos então aqui em cima é... course repository não precisa, a gente pode pegar o student course repository então ele já criou o curso vamos criar o student course, fazendo dessa forma. Então aqui, se eu deixar dessa forma, ele vai afetar o meu HTTP, porque sempre a gente está usando aqui o id 1, então vou passar ele para 2, porque se eu quiser continuar o teste, na hora que eu fizer a brincadeira, porque se eu quiser continuar o teste, na hora que eu fizer a brincadeira, eu posso.

**[04:39]** Mas aí eu vou duplicar isso aqui para poder passar um buscar curso do estudante. Então, esse aqui pode ficar com o teacher 1, porque aí fica fácil para poder fazer o teste Então eu tenho que ver agora se eu não quebrei nada Ok, então vamos lá, vou logar aqui de novo Com o admin, com o student 1 Então agora se eu tentar Acessar aqui, curso não encontrado. Ele tentou... E a matrícula... Ah, olha só, a matrícula aqui está com o active e eu não coloquei, tá vendo que a restrição está mantendo?

**[05:27]** Tenho que passar aqui também o status, acredito que seja active e tudo mais. Pronto. Ah, esqueci também, né? Claro. Ele está tentando fazer a busca, não daria certo, mas eu tenho que fazer o save, porque o create, ele só cria a instância. Então, pronto. E agora vamos tentar o acesso, conseguiu o acesso. E o mais importante é a busca. Ele vai buscar pela, ele pegou a matrícula, o StudentUser com a id 4, onde a matrícula tem que estar ativa e o curso é 1.

**[06:13]** Então eu acrescentei essa regra lá e não tive que mudar uma linha de código na busca do curso. Não tive que mudar nada. Isso aqui vai contemplar todos os cenários. é assim que a gente deve organizar a autorização eu não estou falando que nunca vai mudar alguma coisa aqui mas a gente tem que minimizar ao máximo orientados a permissão, que eu quero pegar o curso e esconder esses detalhes ainda mais agora que a gente está na camada de serviço

---

← [ABAC e restrições de campos em criação e atualização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a16-abac-e-restricoes-de-campos-em-criacao-e.md) · [Exemplo com ACL e banco de dados](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a18-exemplo-com-acl-e-banco-de-dados.md) →
