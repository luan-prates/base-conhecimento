---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 2
titulo: "Criando pacote shared"
duracao: "10:11"
status: transcrita
conteudo_id: 8497
video_id: "a3589614-b831-4316-9d1c-dcfa3e7f7ba1"
temas: []
---

# Criando pacote shared

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Entendendo processo de codificação](../m04-iniciando-projeto-exemplo/f323-m04-a01-entendendo-processo-de-codificacao.md) · [Criando entidade Product](../m04-iniciando-projeto-exemplo/f323-m04-a03-criando-entidade-product.md) →

## Transcrição

**[00:00]** Bom pessoal, então agora aqui na tela do meu computador eu trouxe aqui pra gente a estrutura do projeto, vou deixar obviamente isso aqui num repositório pra você conseguir baixar, mas o que eu quero que você perceba é que nós estamos com dentro da pasta src com tudo em branco. Wesley, o que é esse monte de outros arquivos? Basicamente é o testconfig das configurações do TypeScript. Nós temos o package.json com tudo que a gente vai utilizar, então a gente vai trabalhar com testes, obviamente, a gente vai utilizar testes, a gente vai trabalhar com SWC, e as dependências a gente vai utilizar o SQLite e tudo mais. Então nada tão diferente do que a gente já viu em outros módulos pra gente começar um trabalho.

**[00:49]** Basicamente o que eu fiz aqui foi copiar as estruturas anteriores e colar aqui sem nenhum código pra gente começar a fazer essa parada do zero, tá bom? Outra coisa que eu, somente pra você saber, eu dei um npm install pra que a gente não perca tempo aqui em gerar os NodeModules e tudo mais, beleza? Então a partir de agora a gente vai começar a codificar e organizar a nossa estrutura. Primeira coisa que eu quero que você perceba é que independente de você estar no sistema monolítico ou não, eventualmente você sempre vai ter coisas compartilhadas entre diversas partes no sistema. E essa é a grande beleza, no final das contas, de você trabalhar com sistemas monolíticos, porque você consegue localmente aproveitar coisas de forma ampla pra sua aplicação entre todos os módulos de forma geral, legal?

**[01:47]** Então o que eu vou começar, pra onde que eu vou começar aqui? Eu vou criar uma pasta aqui, arroba shared, que são pontos aqui que a gente consegue compartilhar alguns pontos, tá? O que eu quero compartilhar nesse arroba shared aqui pra mim? Eu vou querer compartilhar algumas coisas que nós vamos utilizar em nível de domínio. Então eu vou colocar aqui, ó, domenio, e dentro desse meu domenio aqui eu vou criar alguns arquivinhos, tá? Uma coisa que eu vou criar aqui é referente às nossas entidades, tá? Então eu vou colocar aqui, ó, entity, e dentro dessa minha entity eu vou criar o que? Eu vou criar um aggregate root.

**[02:34]** Wesley, o que que é isso? Na realidade, isso aqui que eu vou criar, eu vou colocar assim, ó, aggregate root ponto interface ponto test, tá? Por que que eu tô colocando isso, Wesley? Na realidade, eu só tô querendo, no final dessas contas, marcar um ponto. É muito comum você ver profissionais de algumas áreas, galera de Java normalmente faz isso, mas principalmente galera de .NET. O que que você faz? Quando você identifica quem é o seu agregado pai, você quer explicitar de uma forma clara e mostrar que aquele cara é pai. E pra isso você acaba criando o que? Uma interface muito simples que simplesmente fala que você é um aggregate root.

**[03:22]** Então eu vou colocar export default interface aggregate root aqui pra mim. Simplesmente eu tô fazendo uma interface, ela é de marcação. Quando eu acessar a minha entidade e ela estiver implementando aggregate root, eu sei que aquela minha entidade é uma entidade root, né? Ela é o pai do meu agregado principal. Legal? Agora que a gente já tem isso, outra coisa que nós vamos fazer aqui em relação a isso, que vai ser criar, no final das contas, uma entidade base, tá? Então eu vou colocar base ponto entity ponto ts, e essa minha entidade, ela vai me ajudar com algumas coisas que todas as entidades vão ter aqui.

**[04:11]** O que é o ponto mais básico que toda entidade tem que ter? Id, legal? Isso é algo que toda entidade vai ter. E nesse nosso caso, outra coisa que eu vou colocar é o famoso created at e o nosso updated at. Legal? Porém, contudo, entretanto, todavia, a gente sabe que o id, tá? A gente não vai trabalhar com ele simplesmente do tipo string. Então eu vou dar um exemplo aqui pra você somente pra ficar claro. Eu vou colocar assim, export default class base entity aqui pra mim, opa, opa. E eu vou colocar agora aqui, private id, eu vou deixar string por enquanto.

**[04:59]** Eu vou colocar private created at e private updated at, e aqui no construtor eu vou falar que eu posso passar o id ou não. Legal? Basicamente, é isso aqui que eu tô querendo colocar. O grande ponto agora é que eu vou criar alguns métodos que vão me ajudar em relação a isso. Um, get id, tá? Então eu vou colocar get id, onde ele vai me retornar o meu id. Vou colocar aqui o meu get created at pra eu conseguir pegar o meu created at. Eu vou ter o meu get updated at, que ele vai retornar o meu updated at. Outra coisa que eu vou precisar é o meu set updated at, por quê? Porque muitas vezes eu vou realizar operações, e quando eu realizar essa operação eu quero mudar o updated at ali pra mim, legal?

**[05:50]** Então com isso aqui, nós já temos essa estrutura inicial. Porém lembra que eu falei aqui pra você? Toda vez que a gente vai trabalhar com tipos, é o mais interessante possível que a gente não trabalhe necessariamente com tipos primitivos. É interessante você trabalhar com um tipo que gera alguma representatividade, vamos dizer assim, sobre aquilo que você tá criando. Por exemplo, o id. O que é o id? É só uma string? Não, o id é um id. É o cara que representa. E ele pode representar de diversas formas, como um número, como um texto, como um uuid. E nesse nosso caso a gente vai trabalhar com o uuid. Então o que eu vou fazer aqui?

**[06:36]** Dentro desse meu domínio aqui, eu vou criar uma pasta chamada de velho object, legal? E dentro dessa minha pasta velho object, adivinha que velho object que eu vou colocar aqui? Eu vou colocar o meu id. Mas antes disso eu também quero colocar uma interface de marcação pra dizer que aquele cara é um velho object. Então eu vou fazer o seguinte, eu vou colocar velho object.interface.ts. E esse cara aqui, essa interface, simplesmente vai ser que nem a gente fez com agregate root. Export, default, interface, e eu vou falar que esse cara é um velho object. Acabou aqui pra mim.

**[07:22]** Então, toda vez que eu for trabalhar, eu vou falar que esse cara é um velho object. E agora eu vou criar o meu velho object, que é o meu id.velho-object.ts, legal? E o que vai ter nesse meu id no final das contas, galera? Eu vou criar um export default class id, e eu vou colocar que esse id, ele implementa o velho object aqui pra mim. Onde eu recebo no construtor um id, e eu posso pegar o id aqui fora pra mim.

**[08:09]** Lembrando que um velho object, o velho object quando a gente está trabalhando com ele, o que acontece, você não pode alterar o valor depois da criação, legal? Ou seja, eu não posso trabalhar. Agora, trabalhar dessa forma aqui também não ia gerar muita diferença. Então o que eu quero fazer? Eu quero trabalhar com o uuid. Então o que eu vou fazer? Eu vou dar aqui um import v4 as uuid v4 from uuid, e agora o que eu vou fazer? Eu vou falar que esse cara pode receber uma string, legal? Mas se essa string estiver em branco, o que ele vai fazer?

**[08:55]** Ele vai gerar um uuid aqui pra mim. Então toda vez que eu der apenas um new id, ele vai gerar um uuid. Toda vez que eu der um new id e passar uma string, ele vai falar que essa string é o id que a gente está trabalhando, legal? Então com isso, galera, o que a gente fez? A gente conseguiu ter uma base bem bacana pra ficar bem simples pra gente conseguir trabalhar. E, finalmente, nesse meu base entity agora aqui, a coisa vai mudar, porque no meu base entity, se o cara passar um id, eu vou falar que esse id agora é do value object, legal? E eu vou falar que esse id aqui é um id aqui também pra mim. E eu vou falar que esse return string vai retornar um id aqui pra mim, legal?

**[09:48]** Então agora as coisas vão ficar um pouquinho mais simples, legal? Criamos agora, pessoal, o nosso pacote compartilhado. E com esse pacote que a gente tem compartilhado aqui, a gente já vai começar a desenvolver o nosso módulo nos nossos próximos vídeos. Beleza? Um grande abraço pra você e até o nosso próximo vídeo. Tchau, tchau.

---

← [Entendendo processo de codificação](../m04-iniciando-projeto-exemplo/f323-m04-a01-entendendo-processo-de-codificacao.md) · [Criando entidade Product](../m04-iniciando-projeto-exemplo/f323-m04-a03-criando-entidade-product.md) →
