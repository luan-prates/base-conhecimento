---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 14
titulo: "Aplicando validação nas operações de categoria"
duracao: "11:30"
status: transcrita
conteudo_id: 11488
video_id: "79fe3b7b-9774-4c25-b12a-8b57b5337c92"
temas: []
---

# Aplicando validação nas operações de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Criando classe de validação para categoria](../m04-categoria-entidade/f344-m04-a13-criando-classe-de-validacao-para-categoria.md) · [Lancando exceção na invalidação da categoria](../m04-categoria-entidade/f344-m04-a15-lancando-excecao-na-invalidacao-da-categoria.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continua a nossa saga aqui no nosso CodeFlix, nossa admin do catálogo. Na última aula, nós criamos ali a nossa classe que vai abstrair as validações. A gente não chegou a utilizar ainda, a gente vai utilizar junto aqui. A gente precisa agora integrar aquela validação que nós criamos no método validate dentro da entidade para poder estar nos comandos que essa entidade tem. Todo comando que tem uma mudança no estado dessa entidade, eu preciso fazer essa validação. Então, vamos fazer isso aqui. A gente vai pegar a nossa entidade, tem um método validate que vai criar a instância aqui da validação e vai usar as regras aqui para poder passar para o método validate, ele formata os erros tudo bonitinho e tal.

**[00:49]** Então, como vai funcionar aqui dentro da nossa entidade? Toda vez que a gente executar alguma coisa, como eu já falei, nós vamos fazer uma validação. Então, vamos pegar aqui um caso de um método estático, que é a factory method. Como esse método de validação é estático, a gente vai ter que chamar depois. Então, eu pego a instância, não esquece de retornar essa instância e a gente faz um category validate passando a categoria. Então, olha só, esse método vai ser executado e eu vou validar. E o legal de trabalhar com essa classe que ela está validando o estado inteiro, eu já valido tudo, a gente não fica validando as coisas pela metade. Não, se eu tive um primeiro erro de validação, eu já estouro.

**[01:38]** Isso aqui faz a gente ser eficiente também, porque se você valida todos esses dados, você já retorna uma resposta mais completa também para quem está consumindo a sua aplicação, seja ele quem for. Então, a mesma coisa, a gente vai fazer aqui o change name para descrição. O activate e deactivate, a gente não tem uma informação sendo recebido, um input de dado. Então, não tem necessidade de a gente fazer essa validação. Então, aqui vai ser this, todo método que faz parte do objeto que não é estático, vai ser this. No construtor, eu valido? Não. No construtor, eu não valido, porque nessa construção que a gente está fazendo aqui desse objeto, a única forma de a gente vai habilitar que vai acessar diretamente esse construtor vai ser pelo banco de dados.

**[02:33]** A gente pode até fazer uma validação no momento de pegar os dados do banco de dados e jogar para a entidade, mas justamente porque esse validate fica separado, eu uso o construtor para hidratar essa entidade e valido eles depois. Agora, a gente vai ter que rever os nossos testes, a gente precisa ver se está ok, se não quebrou. E tem um erro de sintaxe aqui por causa dos nossos decorators. O que está acontecendo aqui é o seguinte, a gente fez a mudança de habilitar o recurso de decorators em TypeScript, mas o SWC, a gente não criou ainda um arquivo para informar como que ele vai trabalhar com essa compilação.

**[03:35]** Então, ele precisa saber também que está sendo usado decorators. A gente vai chegar aqui, criar o SWCRC, que é a configuração, aí a gente vai colocar aqui o JSC, e aí tem a configuração de transform, e a gente vai habilitar duas coisas. O legacy decorator igual a true, e decorator, na verdade ele colocou, ele está pegando lá do TypeScript, na verdade é decorators, metadata igual a true também. Acho que isso aqui já é suficiente, a gente pode passar também, na verdade não é suficiente, não tem que passar o parser, a gente pode colocar aqui que a sintaxe é TypeScript e que o decorators é igual a true também.

**[04:39]** Isso aqui ele vai compilar de um modo diferente habilitando as propostas de decorators. Vamos rodar aqui novamente, e ele está ainda cheando por conta de alguma coisa, será que eu fiz alguma coisa de errado aqui? Está falando que o meu JSON inválido, né? Será que eu fiz alguma coisa a mais que eu não devia? Eu coloquei o transform, JSC, decorator por fora, nenhuma vírgula aqui, tem alguma coisa que eu comi bola. Na verdade, eu tinha esquecido um S aqui, é decorator metadata, agora os testes estão passando.

**[05:30]** E aqui tem um comportamento, uma decisão interessante em relação a como a gente vai lidar com esses testes. Vamos discutir uma coisa em relação, a gente ainda vai brincar aqui com essa validação, mas aqui nessa aula eu quero pegar aqui o nosso teste do construtor e também das outras coisas. Uma vez agora que eu acrescentei essa validação, acaba que esses testes estão testando ali aquela parte de validação, mas a gente não tem certeza se de fato o método validate está sendo chamado nos lugares. E aqui entra mais uma vez a dinâmica de um teste de unidade, a gente precisa garantir que isso esteja sendo feito.

**[06:21]** Então, nós podemos usar aqui uma abordagem diferente, eu vou usar o beforeEach, que é executado antes de cada teste. Eu chamo lá o meu category validate, e aqui eu não quero quebrar o meu comportamento, na verdade eu poderia chamar aqui o... colocar uma variável aqui em cima, que vai ser o let validateSpy, aí é que a gente usa o JestSpyOn, porque eu quero que ele resete os dados do mock a cada teste, ou seja, o número de invocações, o que foi passado.

**[07:22]** Então, dessa forma aqui, vamos pegar o caso construtor não, porque o construtor não está envolvido, não está envolvido, mas a gente pode chegar aqui e falar se o nosso validateSpy foi chamado uma vez. Aí aqui ele vai chiar, porque esse cara é um N, eu posso tipar ele aqui, mas acho que é problema da tipagem. Porque ela vai ter muitas propriedades aqui, acho que não vai valer a pena. Então, aqui vamos colocar um N.

**[08:19]** E aí, olha só, a gente garantiu que foi chamado duas vezes. Ah, e se eu colocar duas? Acho que vai quebrar, né? Vamos fazer a execução aqui novamente. Número de chamadas, uma só. Então, vamos pegar agora o caso de um outro create. Aqui tem que ser chamado uma vez também, a gente pode ir espalhando isso. Como o beforeEach executa cada teste aqui, e o mock está sendo criado aqui dentro, ele vai fazer o reset para a gente sempre ver se está chamando uma vez só. Vindo aqui para baixo, o category aí de não, mas é que é no change. Eu posso criar a categoria com o create, e aí eu sei que ao final ele tem que ser chamado duas, porque ele vai chamar o validate aqui no create e no change name também, a mesma coisa, para a descrição.

**[09:20]** Então, esse comportamento de a gente estar garantindo essa chamada do validate, faz também a segurança aqui no active e no disable não, faz uma segurança para a gente, se alguém quicar isso daqui, o teste está garantido, esse quicar do teste também não tem jeito. Mas esses comportamentos que a gente vai adicionando nos testes, que é para te dar uma rasteira depois, é o que a gente deve fazer também. O teste, ele deve garantir ali o comportamento que tem que ser, de certa forma, também evitando que alguém mexa no código e ele garanta que vai dar erro, se alguém fizer alguma coisa que não devia no código. Então, aqui a gente já está testando, a gente já sabe que está ok, que não lançou nenhum erro, porque ele vai estourar um erro, a gente vai ver isso na próxima aula, mas na próxima aula a gente vai se preocupar mais com os erros de validação do que com se está válido ou não, que a gente já viu aqui que a validação a princípio está ok.

**[10:22]** Se eu tentar passar, por exemplo, um NULL para cá, ele vai dar um erro de validação aqui. Na verdade, eu acho que eu passei no lugar errado. Não, eu passei no lugar certo. Ele chamou aqui o validate, aparentemente a validação não aconteceu com sucesso, a gente viu que o método validate está sendo chamado, e que ele deveria dar um erro. Então, isso a gente vai verificar na próxima aula, está vendo? Não significa necessariamente que isso aqui foi executado, porque aqui tem muita coisa acontecendo, eu tenho a criação do validador e a validação.

**[11:12]** Então, verificar se os erros acontecem quando eu passo informações inválidas é crucial, é o teste que está faltando para a gente poder garantir esse comportamento. Então, aqui seria move também para a gente não quebrar esse teste. Então, pessoal, vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Criando classe de validação para categoria](../m04-categoria-entidade/f344-m04-a13-criando-classe-de-validacao-para-categoria.md) · [Lancando exceção na invalidação da categoria](../m04-categoria-entidade/f344-m04-a15-lancando-excecao-na-invalidacao-da-categoria.md) →
