---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "OCP"
aula: 3
titulo: "Repositorio de Strategies"
duracao: "06:32"
status: transcrita
conteudo_id: 15428
video_id: "e2b36717-bd49-4a75-8fa1-1947d9185517"
temas: []
---

# Repositorio de Strategies

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [OCP](f413-m04-ocp.md)

← [Trabalhando com Strategy pattern](../m04-ocp/f413-m04-a02-trabalhando-com-strategy-pattern.md) · [OCP com Strategy e Factory Method](../m04-ocp/f413-m04-a04-ocp-com-strategy-e-factory-method.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou, né? Eu apresentei e mostrei aqui para vocês o strategy pattern, mas agora a gente vai fazer algo bem similar, inclusive com strategy, mas vai ser de uma forma um pouquinho mais modular ainda, onde eu posso adicionar em determinado componente diversas estratégias para as coisas ficarem um pouquinho mais simples. Então, vamos imaginar o seguinte, nós temos uma função, uma classe de validar, e aqui ele dá um validate. Esse validate a gente vai passar o tipo do campo e o valor do campo, e ele vai retornar se é válido ou não. Por exemplo, se o tipo for e-mail, ele faz essa validação. Se o tipo for telefmail, ele faz essa validação. Se o tipo for telefone, ele faz essa validação e, obviamente, se não, ele vai retornar false de qualquer forma.

**[00:52]** Então, aqui de cara, já dá pra perceber que o princípio aberto e fechado tá sendo violado e que aquela pegada que a gente fez com o strategy também daria pra resolver. que a gente fez com o strategy também daria para resolver. E a gente vai resolver o trabalhando com o strategy, mas a gente vai fazer algo um pouquinho diferente somente para você ver as possibilidades. Então é o seguinte, nesse arquivo com a resolução, você vai perceber que eu tenho um validation strategy, onde ele tem o validate e retorna true ou false, que era o que a gente estava fazendo. Agora, eu tenho o meu email validator, que é um validator strategy, que faz a validação. Muito parecido com o exemplo que a gente acabou de ver no vídeo anterior. Mesma coisa com o phone validator, onde eu passo, implemento uma strategy e ele faz a validação aqui minha do telefone.

**[01:41]** Porém, agora, o que eu vou fazer é um repositório de estratégias. Ou seja, um local onde eu cadastro diversas estratégias e baseado nessas estratégias eu consigo trabalhar. Como assim? Olha só que interessante. Nesse meu ClassValidator, eu tô criando aqui um objeto, tá? e esse meu objeto aqui ele tem duas coisas um mapeamento que nesse caso é uma string e eu tenho aqui a minha estratégia por que que eu estou dizendo isso? porque dessa forma eu tenho como se fosse uma hash table pra fazer com que esse nome defina qual a estratégia que eu vou trabalhar. Então, o que eu fiz aqui? Eu adicionei um addStrategy onde eu passo o nome de um campo e a estratégia que eu tenho. E aqui basicamente é esse mapeamento que eu fiz. Legal?

**[02:42]** E agora, o que eu faço aqui? Eu criei o meu método de validar. Então, eu passo o nome do meu campo e eu passo o valor daquilo que eu quero validar. Por exemplo, eu passo e-mail e aqui eu passo o e-mail que eu quero validar. E agora, o que ele vai fazer? Ele vai fazer o seguinte, ele vai buscar o tipo da estratégia que eu vou trabalhar, que nesse caso, por exemplo, é e-mail. E ele vai verificar. Se esse tipo não constar aqui nesse meu validador, o que vai acontecer? Vai falar que eu não encontrei nenhum validador para fazer isso. Se não, aqui no meu caso, ele vai validar aquela minha estratégia. Então, isso também é uma outra forma de eu trabalhar com o princípio aberto e fechado. Eu, ao invés de sair o tempo todo dando new, que nem a gente fez no exemplo anterior, para colocar uma estratégia nova, eu posso simplesmente adicionar todas as estratégias que eu quero trabalhar numa classe de validação e depois ainda ter aquele efeito onde eu digito o tipo de validador que eu quero, para eu não ter que ficar instanciando aquilo toda hora.

**[03:54]** Por exemplo, crio um validador e adiciono uma strategy chamada email, que vai ser um email validator. Aí eu adiciono uma outra estratégia, que é phone, onde eu tenho o phone validator. Aí toda vez que eu quiser validar, eu dou um validator, ponto validate, falo que eu quero validar um e-mail e esse é meu e-mail. Mesma coisa com o phone. Eu peço pra ele validar o telefone aqui pra mim. Então se você perceber, eu ainda tenho o mesmo efeito que eu tinha nesse primeiro exemplo que eu tava trabalhando aqui, ó. Né? Onde eu passo o tipo daquilo que eu quero trabalhar. Se você perceber, né? Se eu pegar nesse último exemplo aqui, eu também tenho o tipo daquilo que eu quero fazer. Legal?

**[04:42]** Ou seja, eu posso nesse formato de trabalho, poder escrever qual é o tipo de campo de validador que eu quero trabalhar, e nesse momento ele utiliza esse validador para isso. Então, essa que é a grande sacada, vamos dizer aqui, nesses casos, quando eu preciso informar. Então, isso aqui eu crio em tempo de execução e faço as validações. Dependendo da situação, eu não preciso de todas as estratégias possíveis para um validador, né? E eu não tenho que ficar instanciando um objeto o tempo inteiro. Então, vamos imaginar que numa parte do meu sistema, onde eu quero colocar os validadores que eu quero trabalhar, eu crio o validador que eu quero trabalhar, né? Eu crio o validador, instancio tudo e fico utilizando esse objeto para o resto da minha aplicação de forma totalmente transparente para que quem vai utilizar esse meu validador não tenha que se preocupar qual é a estratégia que está sendo utilizada.

**[05:40]** Basta ele saber esse alias que ele vai conseguir utilizar normalmente. Então, de uma forma geral, é uma outra forma e uma abordagem pra você trabalhar com o princípio de aberto e fechado, né? Então, essa que é a grande pegada e eu acho que ajuda bastante dependendo do que você quer trabalhar, tá? Tem muita gente que eventualmente não vai gostar porque isso é muito variável, né? E ele não consegue garantir, vamos dizer assim, um nome em específico. Então, trabalhando sempre com um objeto concreto vai dar mais tranquilidade para o que você vai trabalhar. Mas aqui é uma forma de você dar uma variação para que você não tenha que ficar estanciando isso o tempo inteiro. Então está aqui mais uma forma, mais uma variação daqu, pra que você não tenha que ficar instanciando isso o tempo inteiro então tá aqui mais uma forma, né mais uma variação daquilo que pode te ajudar, então vamos nessa pro nosso próximo vídeo

---

← [Trabalhando com Strategy pattern](../m04-ocp/f413-m04-a02-trabalhando-com-strategy-pattern.md) · [OCP com Strategy e Factory Method](../m04-ocp/f413-m04-a04-ocp-com-strategy-e-factory-method.md) →
