---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Padrões criacionais"
aula: 8
titulo: "Builder"
duracao: "07:09"
status: transcrita
conteudo_id: 15621
video_id: "d9ed5ed3-1790-467d-a99e-b510c7abc784"
temas: []
---

# Builder

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Padrões criacionais](f414-m02-padroes-criacionais.md)

← [Implementação com FactoryMethod e cuidados](../m02-padroes-criacionais/f414-m02-a07-implementacao-com-factorymethod-e-cuidados.md) · [Entendendo componentes](../m02-padroes-criacionais/f414-m02-a09-entendendo-componentes.md) →

## Transcrição

**[00:00]** E agora, pessoal, a gente vai para mais um padrão criacional do Gang of Four, tá? E esse padrão, ele é muito interessante, muito útil, muito utilizado e realmente vale a pena você entender como é que ele funciona. Esse padrão, ele é chamado de Builder, tá? E normalmente esse padrão ele grita pra você utilizá-lo dependendo da situação. Você consegue perceber claramente um código onde você tá precisando realmente ter um builder pra você trabalhar. Então é o seguinte, toda vez que você vê uma classe que tiver construtores com muitos parâmetros, né? Ou que você tem uma ordem de criação ou de configuração dessametros, né? Ou que você tem uma ordem de criação ou de configuração dessa classe, né?

**[00:49]** Ou que existem algumas configurações que não são possíveis você fazer, tá? E quando fica muito difícil de você entender o processo de criação de um objeto, normalmente você vai usar o builder. E quando eu falo, por exemplo, ordem obrigatória de inicialização ou configurações parciais impossíveis, o que eu estou querendo dizer? Vamos imaginar que eu vou criar um objeto, e na hora que eu vou criar um objeto, eu vou chamar uma chamada para aplicar um desconto. Mas se eu não tiver o valor total daquilo que eu vou aplicar o desconto, eu não posso fazer a criação daquele objeto, ou fazer a execução daquele método, por exemplo. Porque eu tenho dependências para que eu consiga fazer chamadas e a configuração daquele objeto ali para frente.

**[01:38]** Ou, às vezes, eu tenho tantas opções e tantos parâmetros, mas que essas opções, se elas forem combinadas de forma inválidas, ou que não façam sentido, ainda assim a configuração inicial do objeto vai dar errado. Como assim? Vamos imaginar que eu falo que a forma de pagamento na hora de eu criar um payment processor, por exemplo, é cartão de crédito, e eu passo como parâmetro a chave do Pix. Então, o que acontece nesse caso? Eu configurei o objeto, mas não faz sentido a inicialização dele, porque eu estou passando uma chave de um método de pagamento que eu não vou usar e eu estou passando um método de pagamento sem os dados que eu preciso, que são os dados do cartão.

**[02:26]** Então, às vezes, você tem situações que, para criar um objeto, você precisa setar configurações para ele fazer sentido. E quando você tem muitas possibilidades, fica mais difícil você fazer isso. O builder, ele promete exatamente isso e ele cumpre, porém, ele também tem nuances Que poucas pessoas conhecem Principalmente em relação a essas dependências Então o builder Ele permite a gente construir Objetos complexos passo a passo Separando o processo De construção Até a gente chegar no resultado final Que a gente quer Então como que a gente faz isso? A gente cria uma classe builder separada que apenas encapsula para a gente a construção do objeto.

**[03:13]** E aí, baseado nessa classe, eu consigo fazer com que ela permita as configurações dela com diversas características, com diversos tipos de chamadas de forma independente. E depois disso, eu consigo retornar o objeto final com diversas características, com diversos tipos de chamadas de forma independente. E depois disso, eu consigo retornar o objeto final apenas quando eu tiver tudo aquilo configurado que eu precisar. Legal? Então, tem vários exemplos de casos de uso. Imagina que eu vou criar um objeto com um monte de configuração. Builder, normalmente, é uma ótima pedida. Ou eu vou criar também objetos imutáveis com muitos campos opcionais. Então, às vezes eu estou criando um objeto, mas eu também tenho um monte de campo que não são obrigatórios, certo? Mas que naquela situação eu preciso utilizá-los. Então, começa a ficar muito ruim. Eu dou um new no objeto, depois eu vou lá pra frente e seto mais um parâmetro, seto outro parâmetro, não o builder ele já deixa empacotadinho aquele tipo de objeto com toda a parametrização que você precisa tá, um exemplo muito claro, tá, da utilização de builder, é quando você tá trabalhando com alguns ORMs pra criar queries SQL, eu não sei se você já percebeu, mas às vezes você vai criar algo que fica query.formadeseleção.where.order.like.offset.isso.aquilo.

**[04:42]** Então, se você já passou por algum sistema que faz esse tipo de configuração, provavelmente esse tipo de configuração ele vem através do builder, onde você vai construindo aquele seu objeto final até você ter, nesse caso, a sua query SQL pronta do jeito que você quer. Então, esse normalmente é um exemplo bem clássico da utilização de builder para você poder tangibilizar. Fechou? Novamente, galera, não saia utilizando o builder pra tudo. Se você não tem um objeto muito complexo ou se você não tem um objeto que tem muitas configurações e parâmetros, dependendo da situação, não vale a pena você trabalhar com builder. Então, novamente, o Builder ele grita pra você quando ele quer ser usado, quando você precisa utilizar e é muito claro quando você tem muita opção. Você tem muito parâmetro e essas opções combinadas, elas acabam trabalhando de uma forma um pouco diferente, tá? Agora, uma outra coisa que você tem que entender é que o Builder, ele tem algo que é um pouquinho diferente do que necessariamente o Builder que todo mundo conhece.

**[05:49]** Como assim? O que eu estou querendo dizer? O Builder padrão, que vai criando e vai concatenando as informações, a gente vai ver isso na prática, ele basicamente, ele vai setando parâmetros no seu sistema. Mas, novamente, eventualmente você precisa de regras e ordem que aquelas configurações elas tenham que ser setadas. E quando você precisa disso, você precisa de mais um orquestrador no meio do caminho, que normalmente a gente chama ele de director. E é esse cara que raramente eu vejo as pessoas falarem e muitos desenvolvedores que trabalham com Builder a vida inteira, não sabem desse camarada e faz com que o desenvolvedor ou a pessoa que vai utilizar aquele Builder, acabe fazendo com que aquele objeto ele seja inicializado de forma errada porque ele não teve uma coordenação.

**[06:47]** Então é por isso que você tem que tomar muito cuidado e ter que ter conhecimento profundo na hora de você for trabalhar com qualquer pattern. E é por isso que você não pode aprender o builder pela metade e a gente vai ver em seguida um exemplo de um builder mais clássico e exemplos com builder utilizando directors. Beleza? Então vamos nessa no próximo vídeo ver um pouco de código.

---

← [Implementação com FactoryMethod e cuidados](../m02-padroes-criacionais/f414-m02-a07-implementacao-com-factorymethod-e-cuidados.md) · [Entendendo componentes](../m02-padroes-criacionais/f414-m02-a09-entendendo-componentes.md) →
