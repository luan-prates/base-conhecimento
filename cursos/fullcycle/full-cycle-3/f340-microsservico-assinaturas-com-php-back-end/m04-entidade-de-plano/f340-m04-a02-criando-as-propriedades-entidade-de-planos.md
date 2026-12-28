---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Entidade de Plano"
aula: 2
titulo: "Criando as propriedades entidade de planos"
duracao: "07:09"
status: transcrita
conteudo_id: 12764
video_id: "384b1737-0048-4eea-9d3f-85a3bb7ac708"
temas: []
---

# Criando as propriedades entidade de planos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Entidade de Plano](f340-m04-entidade-de-plano.md)

← [Começando com a entidade plano](../m04-entidade-de-plano/f340-m04-a01-comecando-com-a-entidade-plano.md) · [Criando um objeto de valor uuid](../m04-entidade-de-plano/f340-m04-a03-criando-um-objeto-de-valor-uuid.md) →

## Transcrição

**[00:00]** Continuando aqui, o que a gente vai fazer agora é justamente continuar a modelagem da nossa entidade de plano. Aqui no construtor dela, a gente vai definir todas as propriedades que eu preciso para criar um plano. Então, public function constructor no nosso construtor, e eu vou declarar todas as propriedades dentro. Beleza. Aqui eu declaro elas como protegidas. Então, a gente vai ter, por enquanto, um id, que é do tipo string. Por ora eu vou tratar essa ideia com string, depois a gente vai tratar ele como um objeto de valor, assim como ele realmente é. Agora a gente tem também um nome e uma description. Então, a gente tem essas informações respeito ao plano.

**[00:50]** Se eventualmente o plano fosse null, ou seja, não fosse obrigatório passar um valor para ele, pois ele ia receber um null além de um string, ele poderia passar assim, o valor ser null. Beleza? Então, a gente tem uma entidade, por ora essa entidade está extremamente anêmica, um ponto que realmente não pode ser assim. Veja que o meu teste já falhou, tem que falhar. Por quê? Porque agora eu tenho que passar esses valores que eu estou obrigando ali. Então, eu tenho que passar agora o meu id, o id que eu vou passar um valor de 1, obviamente, depois a gente vai trabalhar com o id. Espera aí. Algo legal aqui, eu posso trabalhar já com parâmetros ambiados. Beleza? Vou passar aqui o name, só para parar de dar erro.

**[01:43]** E eu vou passar agora uma description. Descripção. Beleza, então veja que já parou de dar erro, mas eu não preciso testar isso, porque eu estaria testando a orientação a objetos, o próprio erro da linguagem em si, não o erro da linguagem, mas o erro da utilização da orientação a objetos. Beleza, então a gente já tem ele aqui pelo menos passando. Eu posso até rodar o teste aqui para encargo de consciência, ver que realmente está funcionando, vai estar. Enfim, está funcionando aqui bonitinho. E agora, o próximo passo que a gente pode fazer é justamente testar o acesso a essas propriedades. Depois a gente vai falar sobre o objeto de valor, comportamento, garantir que essa entidade nunca esteja em um estado inválido. Por exemplo, se eu vier aqui hoje e passar apenas dois caracteres para criar o nosso name, ele vai permitir algo que não é interessante, não faz sentido. Então, essa entidade tem que auto se validar, então toda vez que eu passo alguma coisa no construtor dela, ela precisa auto se validar para não ser anêmica, não ser simplesmente uma classe anêmica jogada aqui.

**[02:51]** Então agora eu vou testar o acesso a propriedades. Vou colocar o nome desse cara aqui. A gente tem que conseguir acessar todas as propriedades. Então eu pego o nosso plano, então quando eu acesso o id, o que vai dar erro é que ele tem que retornar justamente este valor. Veja, está dando erro ali. Se eu acesso o name, ele tem que retornar este valor. Isso é até importante para a gente ver que esse valor não foi violado. Por exemplo, se lá na nossa entidade, em algum momento eu faço um champer case para transformar todos os caracteres do título, no caso aqui do nome, para maiúsculo.

**[03:38]** Então eu parei errado, mudei o comportamento padrão. Agora com o teste eu garanto que esse valor não foi violado. Se eventualmente precisa ser mudado esse valor, a gente testaria aqui também. Beleza, aqui já está falhando, assim como tem que falhar. Se eu rodar, obviamente vai falhar e tem que falhar mesmo. Aqui está falhando. Uma das consequências são essas propriedades. Uma das formas de acessar essas propriedades aqui é eu vir aqui e trabalhar com os métodos mágicos. É uma alternativa. Por hora eu vou trabalhar com o método mágico diretamente aqui. Como que a gente faz isso? Eu faço um get public function get, que são os métodos mágicos do PHP.

**[04:31]** Aqui eu recebo um name, não vou passar nenhum tipo para ele, porque poderia ser o nome do próprio atributo que eu estou tentando pegar aqui, o atributo da classe. Pode ser um id, pode ser um name, pode ser um description. E agora aqui eu faço simplesmente um return name. Se eu, por exemplo, passei id, então estou pegando this id. Se eu passei name, this name. Aqui está de property. Mais coerente. Beleza? Então vejo que já para de dar erro. Se eu vir aqui agora. Passou. Maravilha. A gente já está fazendo aqui um TDD bem passo a passo.

**[05:18]** Outra alternativa interessante também é esse id aqui, ele me retorna sempre um string. Inclusive a gente tem que acessar também. Tem que validar se esses valores são string. Vamos ver aqui. Agora o que eu vou fazer? Eu quero acessar o id dessa forma. Ele tem que retornar o valor. Eu também posso verificar se esse valor é um string. Veja que está dando erro, porque a gente não criou esse acessor. public function. É um id que me retorna uma string com o valor do nosso id. Salvo aqui.

**[06:04]** E vai continuar passando. Esse aqui. Perfeito. Está passando certinho. A gente já criou aqui um que retorna um id para mim no formato string. Inclusive eu posso validar esses valores se eles realmente são string. Por exemplo, a gente pode criar aqui outras expectativas. Eu passo o meu id. E eu faço um public string. Para garantir que ele é string. É string mesmo. Nada outra do que conferir a documentação do patch. Passou. Beleza. Vou fazer para os outros também. Agora faço para o nosso id. Aí diz que eu garanto que o comportamento do método também é exatamente como eu espero. Não estou garantindo que o método realmente está retornando uma string.

**[06:52]** Pego o name. E aqui eu pego a nossa description. Foda aqui. Continua passando da mesma forma, assim como tem que ser. Isso aí. E bora continuar a modelagem da nossa entidade.

---

← [Começando com a entidade plano](../m04-entidade-de-plano/f340-m04-a01-comecando-com-a-entidade-plano.md) · [Criando um objeto de valor uuid](../m04-entidade-de-plano/f340-m04-a03-criando-um-objeto-de-valor-uuid.md) →
