---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Padrões criacionais"
aula: 2
titulo: "Desenvolvendo sistema de Cache"
duracao: "10:03"
status: transcrita
conteudo_id: 15570
video_id: "5a273607-5524-4839-a2b6-2f3e51006dbe"
temas: []
---

# Desenvolvendo sistema de Cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Padrões criacionais](f414-m02-padroes-criacionais.md)

← [Fundamentos do Singleton](../m02-padroes-criacionais/f414-m02-a01-fundamentos-do-singleton.md) · [Problemas e controversias do Singleton](../m02-padroes-criacionais/f414-m02-a03-problemas-e-controversias-do-singleton.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos aqui a um exemplo um pouco mais prático sobre Singleton Eu acho que fazer e codar um exemplo dele é bem importante Porque ele é um pouco controverso em alguns aspectos E a gente vai falar sobre isso depois, tá? Então a nossa ideia, né? Eu tinha falado sobre cache Então vamos criar rapidamente um exemplo aqui Vamos imaginar que eu vou criar aqui uma pasta chamada cache Dentro dessa minha pasta chamada cache, eu vou criar uma classe chamada de regular cache. Só para a gente saber que é uma forma comum de a gente trabalhar com cache. Uma classe simples sem usar nenhum singleton ou qualquer coisa desse tipo. Então, eu vou dar aqui um export class regular cache aqui para mim, e eu vou criar um método, um método uma propriedade aqui chamada cache onde ela vai ser um map de string e pode ser o valor aqui, pode ser n aqui pra mim, beleza?

**[00:59]** Então criei esse meu objeto vou criar um constructor aqui pra mim, e esse meu const, vou criar um constructor aqui para mim, e esse meu construtor, ele simplesmente vai falar aqui, cache é igual new map, e aqui eu vou falar que é uma string, e aqui eu vou falar que é n, aqui também para mim, e no final das contas, eu não posso esquecer que isso aqui é genérico, e isso aqui também é genérico, essa minha propriedade aqui, então eu tenho new map de string aqui pra mim vamos nessa só vou ajustar aqui e beleza, então eu tenho o meu o meu cache aqui criado, e agora eu vou fazer uma coisa básica aqui um set, um cache basicamente a gente passa um valor, uma chave e um valor.

**[01:48]** Basicamente é isso que a gente faz. E daí eu vou pegar um get, que ele traz a mesma coisa, vou colocar um res aqui para verificar se ele tem uma determinada aqui, e vou criar um método aqui, clear, vou chamar de clear que fica melhor, e esse clear aqui, ele não retorna nada e ele simplesmente vai dar um cache clear aqui pra mim então, aqui é onde eu tenho a minha classe de cache, beleza? mas agora, olha só que interessante, eu vou criar aqui pra mim, um index.ts beleza? e nesse meu index o que eu vou fazer, no final das contas? Eu vou criar uma constante aqui de regular cache 1 é igual a new regular cache aqui para mim.

**[02:43]** Beleza? Vou criar uma versão 2 e eu vou dar um regular cache.1.7 e eu vou colocar assim, só pra deixar mais simples, eu vou colocar user é igual a João beleza? e agora eu vou dar um console.log cache regular 1 e eu vou colocar, dar um console.log, cache regular 1, e eu vou colocar dar um console.log, regular cache 2 aqui para mim. Então, em tese, o que eu tenho que ter aqui nesse momento é o quê? O 1, eu vou ter o João aqui comigo, beleza? O 2, no final das contas, em tese, a gente não tem o João, porque a gente nem conseguiu dar o 7.

**[03:29]** Eu acho que isso aqui é bem claro para qualquer pessoa que entende de orientação a objetos, tá? Se eu der um npx, ts node, singleton, index.ts, provavelmente a gente vai ter esse resultado mesmo. Isso aqui está acontecendo porque eu tenho uma inconsistência de estado, porque eu consegui criar duas instâncias aqui do meu cache. Então, somente para a gente deixar claro o problema que a gente tem. Agora, nós vamos criar aqui um singleton cache, só para deixar claro o nome das classes que a gente vai trabalhar. Então, nesse caso aqui, o que eu vou fazer? Eu vou pegar o meu regular cache, vou colar aqui, vou chamar o nome da minha classe aqui, singleton cache, mas agora, o que eu vou fazer?

**[04:17]** Eu vou fazer com que esse meu cara aqui, essa minha variável, ela seja aqui, essa minha constante, essa minha constante não, essa minha propriedade, ela seja estática aqui, essa minha variável, ela seja aqui, essa minha constante, essa minha constante não, essa minha propriedade, ela seja estática aqui pra mim, e eu vou chamar ela de instance aqui pra mim também, porque vai ficar mais legível pra eu colocar. E aqui eu vou chamá-la de singleton cache, ou seja, ela tem que ser, essa propriedade tem que ser uma instância dela mesma, da minha própria classe. Ou é isso, ou ela vai ser null aqui para mim. E por padrão, inicialmente, ela vai ser null. E agora eu tenho aquele meu mapa, eu acabei apagando, né? Do meu cache aqui para mim, que vai ser um map de string n que a gente tem.

**[05:06]** E o meu construtor agora aqui, eu vou dar um private nele porque daí pra não sair dando new e aqui, o que vai acontecer simplesmente, eu vou dar um new map string inicializando esse meu objeto ou seja, eu vou inicializar esse meu cara aqui maravilha? agora que eu fiz isso, eu vou inicializar esse meu cara aqui. Maravilha? Agora que eu fiz isso, eu vou manter todos os métodos que eu tenho do meu cache, mas eu vou fazer a implementação de um novo método, que é um método chamado de getInstance, que é uma convenção, um nome bem comum. Normalmente, quando você vê qualquer tipo de código que tem um getInstance, provavelmente a chance de você estar utilizando o pattern singleton é muito grande. Se você estiver usando uma biblioteca que tem um get instance, provavelmente está utilizando o singleton.

**[05:54]** E agora, o que eu vou fazer? Eu vou dar um public static, get instance de singleton. Mas agora vem a grande coisa. Eu vou fazer assim, if not singleton cache instance o que ele vai fazer? ele vai criar uma nova instância, e ele consegue criar uma nova instância mesmo com o construtor privado, porque ele está dentro da própria classe então ele consegue criar uma nova instância e quando ele faz essa nova instância o que vai acontecer? ele está criando um novo objeto. Agora, caso ele não seja nu, caso ele não seja vazio, significa que uma instância já foi criada no passado. E se já foi criada no passado, ele não precisa recriar. Então, ele apenas retorna essa instância. Então, é basicamente isso que está acontecendo nesse caso aqui com o nosso singleton. Então, isso aqui é a implementação clara de um singleton.

**[06:52]** Você tem uma instância, uma propriedade que garante onde a instância vai ficar criada, instanciada. Você tem um construtor privado e você tem um método que verifica se a instância foi criada, se ela não foi, ela cria. Caso ela já tenha sido criada no passado, você apenas retorna ela aqui pra gente. E agora, o que que acontece? Eu vou aqui voltar pro meu index, né, no meu... do meu TS, né, do meu TypeScript, e eu vou fazer o seguinte. Agora, eu vou, nesse momento, fazer o seguinte. Eu vou criar aqui um const singleton cache1 que vai ser igual a...

**[07:39]** Vou fazer o seguinte. singleton cache getInstance aqui para mim. Então, o que eu estou fazendo aqui nesse momento? Perceba que eu não estou dando mais um new. Eu nem consigo mais dar um new. O que eu consigo fazer agora é dar um Get Instance. E pela primeira vez, o que vai acontecer no final das contas? Ele vai criar uma instância. Agora eu vou fazer a mesma coisa com o cache2 e agora, aqui embaixo eu vou fazer o mesmo exemplo do João que a gente fez antes, tá? Ou seja, vou dar um singleton 1 set user João e aqui embaixo eu vou dar um console.log no get users João e vou fazer esse mesmo console.log com objeto diferente. Então, aqui, a gente usou objetos diferentes e aqui a gente teve o undefined.

**[08:30]** Aqui, como nós estamos usando o padrão singleton, mesmo que eu esteja com variáveis diferentes, o apontamento na memória aqui pra mim vai ser pra mesma instância. Então, eu devo retornar o João aqui pra mim. Somente para a gente ter uma leitura um pouco melhor de tudo isso, eu vou colocar aqui um console.log e eu vou colocar a demonstração sem singleton. Beleza? Ou seja, com o regular cache. Deixa eu colocar uns aqui para a gente. Fica bem bonitinho. Maravilha? E aqui embaixo, eu vou fazer a mesma coisa, demonstração com o singleton, com o singleton cache.

**[09:24]** Então, vamos rodar agora aqui. E olha só, sem o singleton, com o regular cache, eu tenho o João e o undefined. Agora, com o singleton, eu tenho o João e o João aqui para mim. Então isso aqui já funcionou simplesmente por um único caso, porque eu estou dando um get instance e eu estou pegando exatamente a mesma classe. Fechou? Então era essa a ideia que eu queria trazer do Singleton. No próximo vídeo eu vou trazer o ponto aí controverso que realmente ele é preocupante por isso que a gente acaba usando outros padrões em algumas vezes. Então vamos nessa.

---

← [Fundamentos do Singleton](../m02-padroes-criacionais/f414-m02-a01-fundamentos-do-singleton.md) · [Problemas e controversias do Singleton](../m02-padroes-criacionais/f414-m02-a03-problemas-e-controversias-do-singleton.md) →
