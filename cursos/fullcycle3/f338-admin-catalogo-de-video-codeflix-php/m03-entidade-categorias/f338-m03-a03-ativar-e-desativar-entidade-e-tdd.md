---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade categorias"
aula: 3
titulo: "Ativar e desativar entidade e TDD"
duracao: "08:40"
status: transcrita
conteudo_id: 7509
video_id: "372eedf3-0b24-4af5-bbb4-347cc7e00e45"
temas: []
---

# Ativar e desativar entidade e TDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade categorias](f338-m03-entidade-categorias.md)

← [Iniciando o ciclo de TDD entidade de categorias](../m03-entidade-categorias/f338-m03-a02-iniciando-o-ciclo-de-tdd-entidade-de-categorias.md) · [Update na entidade categoria](../m03-entidade-categorias/f338-m03-a04-update-na-entidade-categoria.md) →

## Transcrição

**[00:00]** então vamos continuar aqui trabalhando nossa entidade categoria tem mais algumas coisas que a gente tem que fazer nela como por exemplo o nosso ativo e desativo veja que a gente tem uma propriedade em categoria, se eu abrir ela aqui, ctrl p esqueci por ela, nós temos aqui este ativo e o que a gente pode implementar de action neste cara? a gente pode por exemplo, não só pode, mas como devimos, é importante fazer isso ele é criar métodos para alterar este valor, já que é algo que pode ser manipulado ou seja, ativo, posso ativar, posso desativar e coisas do tipo antes de fazer a nossa implementação real aqui, nós vamos primeiramente fazer o teste, fazer o teste falhar e depois voltar aqui e implementar essa nossa feature, ou seja, essa implementação, então vamos abrir o nosso teste teste de unidade, domain, nossa entidade, categoria de teste vamos criar aqui um new test, chamado por exemplo de teste active nem vou falar que é active class, já que está dentro de uma unidade de teste de categoria então não faz sentido, se você olhar lá os princípios do próprio livro o clean code, ele fala que este be redundância, a gente tem muito vício de fazer isso, certo?

**[01:17]** active, ok, activate, e o objetivo é ativar nós vamos testar se ativou então o que eu vou fazer? antes disso, eu só vou mudar uma coisinha que está me incomodando, e se eu abrir aqui a nossa entidade não vou ver, fica apenas com o nosso teste e a entidade aberta aqui é o que a gente precisa por enquanto, nossa entidade aqui este name, para mim não tem que passar ele como parâmetro eu vou deixar ele já com o valor default, aí eu não preciso passar o ID aqui aí a gente está criando aqui uma categoria real, assim tem que ser eu vou dar o teste aqui para ver se está tudo ok, vai estar tudo ok, não quebrou nada, de garanto ok, então vamos testar agora o ativar então eu vou criar aqui uma nova instância de categoria dessa forma, vou passar o nome, a descrição não precisa o adjetivo também não, vou passar apenas o name você pode passar outras coisas? posso, mas aqui em cima tem o nosso teste dos atributos dessa categoria então está tranquilo, ok, então o que nós vamos ter aqui de teste? qual que é o valor default de ativo? tem que ser o default, tem que ser true vamos ver, eu não passei o valor, então o valor default tem que ser ativo primeira coisa, vou fazer um assert true e eu espero que a propriedade executive seja o atrue, estamos querendo bastante passar e o que eu vou ter lá na nossa categoria? eu vou ter um método que vai mudar esse valor para, por exemplo, falso

**[02:58]** então o que eu vou fazer? faço categoria, vou chamar esse método por exemplo, activate também passo o valor que estava falso para true veja que deu um erro porque não existe esse método, está ok, assim é um ciclo de TDD mas o que eu vou fazer? até mesmo para esse teste ficar diferente, ou seja, para a gente conseguir testar antes ou depois, se realmente está mudando, eu vou passar aqui o nosso executive com o valor default falso, então só vai passar nessa seção que a gente está fazendo aqui, se for falso aí depois que eu ativo, o valor tem que ser true agora tem que ser true eu poderia mudar isso aqui, passar um assert true veja que eu mudei o teste anterior, mas eu vou deixar aqui para a gente ter parâmetros diferentes de comparação veja, eu criei uma categoria, passando o executive com o valor default falso então o valor tem que ser falso então o valor tem que ser falso, chamo o método ativo aí tem que passar o valor para true, então teste está ok vou dar um CTRL J, obviamente não vai passar e não tem que passar mesmo, falhou, perfeito vamos agora implementar este método aqui o activate

**[04:38]** vou vir aqui vou copiar daqui para não ter erro o retorno dele é void, você pode especificar isso indicar que não vai ter nenhum retorno e qual que é o objetivo dele ele vai pegar a propriedade, executive executive e vai passar para true, perfeito então agora se eu não encontro o J no terminal, roda de novo o nosso teste não está passando ainda, vamos ver por que está colocando aqui a propriedade executive not found não encontrou essa propriedade vamos ver se estourou aquela nossa 7 da nossa upgrade executive, vamos ver se eu peguei o nome da propriedade certo executive ok na realidade essa propriedade existe sim, vou dar um CTRL J para ver direitinho, veja que executive existe aqui o teste está certo, então só pode ter ficado algo batido aqui estou verificando se a propriedade

**[06:20]** sempre esqueço isso agora sim de certa forma foi o próprio teste que pega este se a gente tivesse simplesmente implementado até pegar este e quando você erra algo aqui no nosso domínio, na entidade para depois descobrir isso, ou seja, para depois alterar isso, o trabalho é gigantesco então é melhor descobrir agora com testes, por isso o teste é bem importante roda de novo e passou, perfeito fizemos essa correção aqui vou fazer para o nosso upgrade ativo, ou seja, da mesma forma que eu tenho um método que passa a propriedade para TRUE, eu tenho que passar para FALSE ou seja, desabilita você pode deixar mais junto se quiser agora vou deixar ele criar com valor agora ele vai desabilitar vou deixar ele criar com o valor de TRUE vamos ver que está cercando todas as possibilidades vou desabilitar e depois que eu desabilitar o valor tem que ser FALSE perfeito então está dando erro, obviamente, porque não existe...

**[07:56]** você pode usar a etapa WTD vamos lá implementar posso duplificar esse método aqui e aqui eu implemento o nosso disable que vai desabilitar uma categoria ele vai pegar aqui e passar para FALSE perfeito mando lá e está lá, passou pela nossa estratégia fez todo o nosso ciclo de TDD fez o teste, fez a implementação, passou pelo teste, pegamos os bugs do nosso código e aqui, no final, passou bora para a próxima aula

---

← [Iniciando o ciclo de TDD entidade de categorias](../m03-entidade-categorias/f338-m03-a02-iniciando-o-ciclo-de-tdd-entidade-de-categorias.md) · [Update na entidade categoria](../m03-entidade-categorias/f338-m03-a04-update-na-entidade-categoria.md) →
