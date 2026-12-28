---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 8
titulo: "Sobre objetos de valores"
duracao: "10:34"
status: transcrita
conteudo_id: 11482
video_id: "c7e83261-f77b-4f32-bdd0-aa96dbb71ec8"
temas: []
---

# Sobre objetos de valores

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Dicas de extensões do VSCode para rodar os testes](../m04-categoria-entidade/f344-m04-a07-dicas-de-extensoes-do-vscode-para-rodar-os-testes.md) · [Abstração de objetos de valores](../m04-categoria-entidade/f344-m04-a09-abstracao-de-objetos-de-valores.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuando a nossa saga aqui no CodeSix, sejam bem-vindos ao catálogo. Vamos agora pensar ali em como que a gente vai manusear o nosso Category ID, que é a identificação da nossa entidade que nós não fizemos nada ainda. Nós já conversamos aqui que nós vamos trabalhar com o UIDs para poder gerar o ID ali da entidade. E o Node tem até, já depois da versão 16, lá do pacote Crypto, eu posso gerar UIDs. E aí, como que a gente faz para poder gerar esses IDs? A gente tem que pensar a médio e longo prazo se isso está realmente usável, e a gente vai falar justamente sobre os objetos de valores que vão nos ajudar a abstrair esse comportamento desse tipo de ID.

**[00:46]** Então, vindo aqui para a nossa aplicação, para a gente poder entender o contexto, enquanto a entidade, eu quero ter uma identidade para poder diferenciar essa categoria de UID dessa categoria de outras. Todos os outros campos podem mudar ao longo do tempo, só a identidade que não. Então, a gente tem esse rastreamento. Eu tenho outro tipo de dado que eu quero lhe dar, que são informações que não têm uma identidade única, que são apenas valores. A gente já trabalha com valores na programação desde quando a gente aprende. Então, a String é um valor, um número é um valor, um boleão é um valor, uma data é um valor. Então, nesse caso aqui, ao invés de a gente ficar colocando lógica, gerando esse UID aqui e tudo mais, porque não é só gerar o UID, eu tenho a validação, ver se ele está correto.

**[01:44]** Quando eu estiver pegando, às vezes o usuário fornece essa identificação por algum motivo, não que seja o caso do UID, porque ele vai ser sempre gerado aqui, mas a gente tem que fazer uma validação disso. Então, eu tenho que pegar esse valor e ver se ele está ok. Se eu colocar esse comportamento dentro dessa entidade, acabo jogando também muita responsabilidade nela. Então, os objetos de valores são esses objetos que vão armazenar um valor específico, fazendo validações necessárias, mas aí ele tem uma diferença bem clássica em relação à entidade. Os objetos de valores são livres de efeitos colaterais.

**[02:33]** Se você quiser anotar isso, isso aqui é um comportamento primordial. Eles são também imutáveis. Eles vão trabalhar com o conceito de imutabilidade. Vamos pegar aqui um exemplo de um CPF. Tá? Então, eu tenho ali os valores que eu vou receber, deixando o Copilot administrar aqui para mim. Vamos supor que eu recebesse... Aqui eu poderia, talvez, receber no create. Aqui. Vou colocar que eu vou receber um CPF, é só um exemplo. Vou receber ele como string, porque eu administro a criação da classe dentro do próprio create, tornando mais fácil o uso.

**[03:22]** Então, aqui dentro, a gente faz um CPF igual a new CPF, passando a propriedade. Aí eu passo esse CPF para cá. Melhor que vai ser CPF e o restante das propriedades. Então, vai armazenar ali o meu CPF. Acho que o CPF ficou ruim. Deixa eu pegar uma informação aqui diferente. Vou pegar a data de nascimento. Toda informação que eu estou imaginando é informação que não vai mudar lá na entidade. Então, vou colocar aqui um birthdate. Aqui eu recebo o birthdate e aqui também.

**[04:08]** Só para não ter um erro ali, beleza. Aqui também, birthdate. Então, passei para cá. Dentro desse objeto de valor, eu tenho aqui a validação, se eu estou passando ali o valor que é uma data, se a data está criada ou não, tem essa possibilidade de fazer essa mudança de data de nascimento.

**[04:59]** Vamos falar do sistema de cartório. Qual seria a nossa primeira intenção? Isso já está embutido da forma que a gente já trabalha com os ORMs. Vou pegar, então, o birthdate, eu tenho aqui o valor, que é o valor que eu estou guardando. Vou pegar o valor e colocar... Vou colocar o novo valor ali de nascimento. Isso aqui está errado. O objeto de valor representa um valor. Quando você faz um category name igual a novo nome, se você fizer uma alteração, você faz alguma alteração no valor já existente?

**[05:44]** Não, você substitui o valor por completo, como a gente está fazendo aqui. Então, a ideia do objeto de valor é sempre gerar um novo valor quando você tem que fazer a substituição, porque aí a gente sempre trabalha com essa imutabilidade, porque uma vez que eu gerei o objeto de valor, ele vai ficar com aquele valor e não vai mudar mais. Então, na verdade, se eu tiver uma mudança, a gente vai passar um novo birthdate aqui. A gente vai armazenar um novo. Dessa forma, a gente garante a imutabilidade e também os efeitos colaterais. Os efeitos colaterais são justamente os comandos da entidade que causam esses efeitos colaterais, porque eu tenho as propriedades se modificando enquanto a instância está ativa.

**[06:35]** Como eu gero esse objeto e não posso alterá-lo, fica até mais fácil para poder testar. Eu sei que não tem esses efeitos colaterais. Criou, acabou. Ah, mas... E se eu, às vezes, querer gerar um novo objeto de valor, usando uma parte do próprio objeto de valor? Às vezes, eu posso ter um objeto de valor que aqui eu tenho a propriedade 1 e propriedade 2. Então, a gente vai ter um objeto dentro de VALUE que posso armazenar qualquer coisa dentro do objeto de valor. Mas aí, quando eu for alterar esse carinha aqui, na verdade, eu quero só alterar o valor 2 aqui.

**[07:27]** Vamos supor que eu tenha uma operação que o valor 1 é preservado, só quero usar o valor 1 enquanto o 2 é alterado. Então, eu poderia criar aqui um método estático XPTO, que eu receba essa propriedade 2. Então, aqui a gente vai retornar exatamente isso aqui. Eu retorno. Na verdade, não seria o método estático, seria o método comum, para que eu possa fazer aqui um DISPROP 1, que vai preservar... e o valor que eu passei aqui.

**[08:13]** Então, ele está gerando um novo objeto usando as mesmas informações. Então, fazendo o comportamento que é muito habitual e muito comum fazer isso aqui em linguagens funcionais. Então, veja, não tem nenhuma alteração. Aquele valor é valor definitivo, pronto, acabou. Isso facilita demais para que você debugue, teste tudo isso. Você sabe que não vai ter transformações ali que vão ter consequências. Então, são esses dois tipos de comportamento. Então, uma entidade pode ter objetos de valores. Eu posso ter um NAME como um objeto de valor. Às vezes, até para poder lidar com o nome completo. O nome completo é dividido entre o nome convencional, o nome do meio, e o sobrenome.

**[09:08]** Então, em vez de usar o nome aqui, eu usaria NAME. Inclusive, o Vernon fala que objeto de valor é o recurso do DDD, da parte tática, mais subestimado. O pessoal dá muito valor para a entidade. E ele diz assim, eu concordo com ele, que se você, às vezes, se dedicar mais a gerar objetos de valores, você acaba gerando mais qualidade para a sua aplicação, porque você pega aquelas regrinhas ali em relação àquele valor e tira ela das entidades, tornando aquilo reusável. Então, você tem a situação de criar objetos de valor para poder descrever melhor aquele valor que você está querendo manter. Também para poder retirar a responsabilidade da entidade, para reusar entre entidades diferentes.

**[09:56]** Então, basicamente, é uma classe que mantém essas duas regras. Eu tenho que desfazer tudo isso aqui para que depois eu não tenha nenhum problema com os meus testes. Mas o bom de estar trabalhando com testes é que a gente sempre vai garantir que está ok. Então, deixa eu tirar isso aqui também. E a gente vai aprendendo mais sobre objetos de valores durante o curso. Eu vou até rodar novamente o npm run test com o modo watch. Está tudo ok. Maravilha, pessoal. Então, vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Dicas de extensões do VSCode para rodar os testes](../m04-categoria-entidade/f344-m04-a07-dicas-de-extensoes-do-vscode-para-rodar-os-testes.md) · [Abstração de objetos de valores](../m04-categoria-entidade/f344-m04-a09-abstracao-de-objetos-de-valores.md) →
