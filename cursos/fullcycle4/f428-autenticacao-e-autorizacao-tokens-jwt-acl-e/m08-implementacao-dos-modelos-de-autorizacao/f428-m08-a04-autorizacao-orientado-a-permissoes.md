---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 4
titulo: "Autorização orientado a permissões"
duracao: "09:25"
status: transcrita
conteudo_id: 15789
video_id: "28ad29a4-4e3a-419c-9ca8-631a23fc636a"
temas: []
---

# Autorização orientado a permissões

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Padrões utilizados para verificar a autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a03-padroes-utilizados-para-verificar-a-autorizacao.md) · [As duas formas de trabalhar com decorators](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a05-as-duas-formas-de-trabalhar-com-decorators.md) →

## Transcrição

**[00:00]** Na última aula nós falamos sobre padrões para nos ajudar a verificar a autorização, mas mesmo utilizando esses padrões, ainda assim nós podemos estar fazendo de uma forma burocrática que vai fazer com que a refatoração também depois se torne complicada. Olhando para esse cenário aqui do Express, ou se eu estivesse utilizando também o Midr, como nós falamos na última aula, eu falei que o JavaScript não suporta Midr dessa forma, teria que mudar aqui para a orientação objeto mas se eu tivesse algo de roles aqui em cima com as roles admin e teacher isso aqui não é legal, se você quer manter a sua aplicação sustentável para as mudanças, e com certeza essas mudanças de autorização vão acontecer, porque nós estamos sempre olhando a permissão baseada no papel, somente para o papel.

**[00:58]** Eu sei que a permissão envolvida nisso aqui é criar o curso, mas eu estou olhando diretamente para o papel. Imagina que daqui a pouco eu tenha que acrescentar mais roles aqui e se está mudando a permissão a criação de curso pode mudar em outros lugares aqui do curso, em outros lugares da minha aplicação, então eu estou aumentando o número de lugares que tem que se mudar, aumentando a chance de brechas de segurança. Então ao invés de se trabalhar olhando o papel, eu poderia verificar o privilégio, qual é a tarefa em específico.

**[01:49]** Então, na verdade, eu não quero verificar se ele tem a role específica, eu quero verificar se ele tem a permissão de criar o curso. o curso. Então, o que a gente poderia fazer aqui no caso de um decorator específico, a gente poderia colocar um permission decorator. Eu estou colocando decorator, na verdade só para diferenciar que eu tenho o roles decorator e o roles middle, até eu não comentei isso na aula anterior, eu poderia ter apenas o nome sem esse prefixo aqui no final, mas eu poderia ter aqui um function permission decorator poderia ter até várias permissões, mas enfim eu teria aqui o código ou as regras para poder fazer a verificação eu teria o permission midor também e aqui há as regras PermissionMiddle também.

**[03:09]** E aqui há as regras. Mas aí aqui eu recebo então a permissão. E recebo a permissão. Certo? Então agora, na hora de fazer a verificação, eu coloco aqui permission, coloquei export, vou colocar export nos dois, permission midor, vai aqui. Nós podemos criar também constantes ou algo assim, mas poderia ser apenas um createCourse aqui.

**[03:58]** Ele está dando erro porque eu não terminei de fazer a implementação, ele precisa devolver aquela função como nós vimos na última aula aqui, que o middle precisa devolver esse tipo de função. Mas olha só, o ponto é que a gente entenda o design aqui da nossa escolha. Independente se vai ser admin, obviamente o admin vai ter permissões, o professor daqui a pouco, uma outra pessoa também, pode, sei lá, um gerente dos cursos, pode fazer a criação, não vai ter a mudança no meu código, vai ter a mudança em um lugar centralizado, que vai ficar muito mais fácil de gerenciar.

**[04:51]** E talvez essa relação das roles com as permissões poderia também estar cadastrada no banco de dados. Aí a mudança é somente lá. Entende como que isso muda totalmente as regras do jogo? Eu implementei como que seria agora com essas permissions. Não vai ser esse exemplo que a gente vai usar no curso, nós vamos ir bem mais além que isso, mas se eu tivesse que declarar essas permissões no código, a gente teria tipo um mapa role permissions. Então, o professor pode criar curso, atualizar curso, fazer outras coisas. Outras roles teriam outras permissões. O admin aqui eu não preciso especificar, porque ele teria todas as permissões específicas, ou talvez eu até poderia colocar que ele tenha a permissão aqui de all, alguma coisa assim pra não ter que me preocupar com a role específica, mas na hora que eu trabalho, por exemplo, aqui com um midder, eu pego as roles e extraio todas as permissions que eu tenho. Poderia até aplicar aqui algum código pra não pegar as permissões de forma duplicada.

**[06:33]** Se eu tenho... se roles include admin, então ok, está tudo bem. Aqui no decorator também é a mesma coisa. Eu vou trabalhar com aquele all, ver se eu tenho permissão all. Essa questão aqui, eu verifico ali se eu tenho permissão, caso contrário eu já retorno aqui o erro. Então o papel me serve para poder ter esse relacionamento com as permissões, mas tudo está declarado aqui. Qualquer mudança eu tenho que só mexer exatamente em um lugar, nesse arquivo de authorization patterns. Então vamos ver se isso aqui deu certo. nesse arquivo de authorization patterns. Então, vamos ver se isso aqui deu certo. Deixa eu rodar aqui a aplicação. Aí vamos fazer um login com o estudante.

**[07:21]** Aqui, student. E aqui embaixo, tenta fazer a criação, estou desautorizado, e agora com o admin e com o professor, já faço o login aqui, porque eu já tenho as duas variáveis para poder brincar, então, em primeiro lugar, o teacher1, consegui fazer a criação e o admin. Fiz aqui a minha nova criação. Então, esses detalhes aqui, quando a gente pensa, parecem inofensivos, mas essa escolha de design, ela afeta totalmente o código. Isso aqui não vai mudar. Você tem a permissão de criar curso.

**[08:16]** Então, isso aqui seria o mínimo para que a gente possa trabalhar. Se for o caso decorator, permission decorator passando a permissão. O que a gente vai fazer agora é fazer uma implementação bacana para ver o urlback, o acl e o eback funcionando, a gente vai no final das contas, fazer a combinação de todos eles e sair espalhando isso pelo nosso código. Mas até aqui já fica essas lições. Se você está fazendo assim, se você tem aplicações na sua empresa que está dessa forma, já pense em fazer as mudanças.

**[09:01]** Talvez isso aqui já tenha lhe aberto a cabeça que é esses conhecimentos que faltavam pense em fazer as mudanças, talvez isso aqui já tenha lhe aberto a cabeça, que é esses conhecimentos que faltavam para que você não fique mais com medo de fazer essas mudanças, porque, acredite, tem muita, muita aplicação que trabalha com esses erros básicos de autorização que nós vimos aqui nas últimas aulas.

---

← [Padrões utilizados para verificar a autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a03-padroes-utilizados-para-verificar-a-autorizacao.md) · [As duas formas de trabalhar com decorators](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a05-as-duas-formas-de-trabalhar-com-decorators.md) →
