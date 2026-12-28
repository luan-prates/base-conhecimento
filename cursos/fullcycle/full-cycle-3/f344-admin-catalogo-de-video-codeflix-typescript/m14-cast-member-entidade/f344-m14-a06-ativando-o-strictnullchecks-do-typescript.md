---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cast Member - Entidade"
aula: 6
titulo: "Ativando o strictNullChecks do TypeScript"
duracao: "06:45"
status: transcrita
conteudo_id: 11862
video_id: "bae66be1-c23b-4332-b7e8-b74fc2753248"
temas: []
---

# Ativando o strictNullChecks do TypeScript

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cast Member - Entidade](f344-m14-cast-member-entidade.md)

← [Use cases de Cast Member](../m14-cast-member-entidade/f344-m14-a05-use-cases-de-cast-member.md) · [Either monad](../m14-cast-member-entidade/f344-m14-a07-either-monad.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando a nossa saga aqui no nosso CodeFlips, nosso admin do catálogo, antes de a gente continuar, eu fiz uma mudança aqui na aplicação para poder melhorar mais ainda a captura de erros que são muito comuns em aplicações de JavaScript. Lá para trás, nas aulas, nós desabilitamos aquela verificação do NULL, aquele strict NULL checks, e o NERSC também já vem com isso desabilitado. E quando a gente tem essa instrução ali no tsconfig.json desabilitada, toda vez que eu tiver uma variável que ela pode ser NULL undefined, a gente não vai saber, incentivando que você continue manipulando aquela variável e podendo acontecer um erro ali que você está acessando alguma coisa de undefined.

**[00:51]** Pode ser tanto uma função quanto uma propriedade, uma função quanto uma propriedade. Então, vamos aqui para o VSCode, para a gente poder ver essa questão. A gente pode pegar como exemplo o próprio repositório de categoria. Vamos pegar aqui o repositório e colize. A gente tem lá o findById, não tem? O findById, nós podemos ter a categoria OU NULL. Então, quando eu tenho o strict NULL checks igual a falso, ele descarta. Quando você declara uma variável também, você pode ter ali um NULL, por exemplo.

**[01:44]** Isso aqui pode ser um número OU NULL. Ele vai descartar sempre. E isso é um problema. Ele vai deixar de avisar isso aqui. Na verdade, aqui ele está avisando somente porque eu não usei a variável. Mas toda vez que você tentar fazer alguma coisa assim, a gente não vai ter o aviso aqui. O aviso aqui é porque eu tenho a inferência, porque o tipo é 1. Então, acaba que ele sabe que não é NULL. Mas vamos supor que isso aqui seja um parâmetro ou um retorno. Com aquilo lá desabilitado, a gente não sabe.

**[02:32]** Então, seria um perigo, porque eu tenho o findById e poderia estar manipulando uma entidade que, na verdade, seja NULL. Então, ao fazer essa mudança aqui, o modo strict do TypeScript, nós estamos, na verdade, tem esse aqui e não tem... Na verdade, eu posso até fazer assim. Porque como a gente quer habilitar tudo, o strict true habilita tudo. Vamos ver se vai quebrar alguma coisa. Tem ainda... Na verdade, tem um ainda que a gente está utilizando, que é esse, né?

**[03:20]** Esse aqui, o noImplicitAny. A nossa intenção sempre é manter o TypeScript sem as mensagenzinhas. Então, essa aqui é muito importante. Eu não gosto de trabalhar aplicações TypeScripts, com isso aqui desabilitado. O N acaba sendo importante ali, porque muitas vezes você vai trabalhar com a variável sem definição de tipo, às vezes tem em ligues também. Então, isso aqui acaba acarretando uma certa interoperabilidade, principalmente com bibliotecas.

**[04:07]** Então, ao fazer essa mudança, não tem mais nenhum erro aqui. Vamos pegar como exemplo, onde tem um findById. O histórico do commit está aí com todas as modificações que eu fiz. Aqui tem um caso. Quando eu faço um findById agora, se eu não uso a exclamação, ele vai falar que a entidade possivelmente, ou melhor, pode ser possivelmente nu. Então, esse parâmetro aqui, que é o assertionNull, na verdade, você está falando assim para o TypeScript, olha, eu me garanto, não faça nenhuma verificação aqui, só simplesmente ignore.

**[04:59]** A gente está garantindo que vai ter algum valor para a nossa conta em risco. Cuidado para não confundir com a interrogação, que é o Optional Chaining. O Optional Chaining acaba tendo diferença na hora da compilação, porque se eu coloco assim, então o TypeScript vai fazer aqui uma expressão lógica para poder garantir que não tenha o erro aqui, que ele só vai fazer algo do tipo. Aí depois ele encabeça aqui o Cast Member, porque ele só vai chegar aqui se essa primeira expressão for verdadeira.

**[05:44]** Então, cuidado para não confundir. Isso aqui é quando a gente precisa acessar várias propriedades ali, a gente não tem certeza se elas vão existir, mas se resultar um undefined disso, a gente vai lidar com esse valor. Aqui eu tenho certeza que ele vai consultar, e se caso não consultar também, vai dar um erro no teste. Então, cabe muito bem o uso aqui desse Association Rule. Então, faça essa mudança, até eu acho um bom exercício para que você vá se especializando mais com o TypeScript, faça essa mudança, roda o tsc.noemit para ele não fazer a compilação, e ele vai avisar, dar o alerta em vários arquivos, vá modificando, vai trabalhando com os testes.

**[06:34]** Isso é um bom exercício para que a gente continue a evoluir com o Node, com o TypeScript e tudo mais. Então, pessoal, vamos continuar nossa saga. É isso aí, e até a próxima.

---

← [Use cases de Cast Member](../m14-cast-member-entidade/f344-m14-a05-use-cases-de-cast-member.md) · [Either monad](../m14-cast-member-entidade/f344-m14-a07-either-monad.md) →
