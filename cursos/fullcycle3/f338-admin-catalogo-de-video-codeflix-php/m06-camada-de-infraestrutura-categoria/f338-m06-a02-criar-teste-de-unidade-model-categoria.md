---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 2
titulo: "Criar teste de unidade model categoria"
duracao: "08:26"
status: transcrita
conteudo_id: 7725
video_id: "045fc55f-1c01-4615-ad6c-b9681748b612"
temas: []
---

# Criar teste de unidade model categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Criar model e migration de categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a01-criar-model-e-migration-de-categoria.md) · [Criando mais testes de unidade para model](../m06-camada-de-infraestrutura-categoria/f338-m06-a03-criando-mais-testes-de-unidade-para-model.md) →

## Transcrição

**[00:00]** O que a gente tem que fazer aqui agora? Eu podia ter feito antes, mas talvez ficaria confuso. A gente vai criar o nosso teste de unidade do nosso móvel. Vamos ver a gente criar uma nova implementação, um novo recurso, uma nova unidade no nosso projeto. Principalmente na nossa categoria. Porém, essa categoria aqui por si só está sem testes. Posso dar um teste de unidade para ela? Posso. O que é interessante no teste aqui, por exemplo? Eu quero validar que ela está implementando as trades que eu quero que implemente. Eu quero validar que o failable tenha todos os métodos, ou seja, todas as keys que eu preciso. O implementing eu tenho garantia que ele seja falso. O caching eu posso garantir isso também. Ou seja, tudo aquilo que eu quero obrigar que os móvels tenham, eu posso criar um teste de unidade para isso. Como nossos testes de unidade aqui serão bem semelhantes, como eu disse na última aula, eu vou fazer algo aqui que vai ser uma dinâmica bem interessante, que vai facilitar muito para a gente.

**[00:53]** Para evitar ao máximo duplicar um código. Vamos ao código de teste. Então aqui em nossos testes eu posso criar o teste manualmente, porém agora como eu estou dentro do Largo eu tenho mais poder de fogo. Então eu vou vim aqui no nosso terminal, se eu não encontro o J, abro um novo terminal para mim, e eu vou criar uma nova ClashTest. Ela é um teste de unidade, então ela vai ficar dentro de testes e unit, e é interessante colocar sem a mesma estrutura aqui do nosso projeto. Então eu vou criar aqui o nosso teste. Teste, ele vai ficar dentro de app, dentro de app nós temos o nosso móvel, vamos colocar móvels, e vamos criar o nosso categor, e eu vou colocar o suficiente unit, lembrando que o unit é opcional, mas é interessante para a gente saber que é um teste de unidade, e aqui eu passo o parâmetro "-unit", para criar o nosso teste do tipo unit.

**[01:50]** Teste criado com sucesso, você confira aqui, estou dentro de unit, dentro de app, móvels, ou seja, a mesma estrutura do nosso projeto, interessante isso. Basta um ctrl J, vou fazer o teste de forma manual aqui, e depois a gente faz para os demais. Só sobre o nosso móvel, o ideal é a gente ter feito o teste e feito o móvel para passar pelo teste, para seguir o ciclo de TDD, mas, nesse caso aqui em específico, o Mostragem não implementa o móvel, porque o próprio Laravel já criou o móvel para a gente, tudo certinho, então perceba que nesse caso aqui, seguir o TDD dessa forma talvez seria confuso. Então o que a gente vai fazer? Posso começar aqui para ver se está implementando todos os traits, e está colocando um trait aqui, e é bom que a gente já pegue isso agora.

**[02:38]** Vamos criar um teste chamado, por exemplo, ifUseTraits, então estou garantindo que está usando os traits. Então, eu vou criar aqui, por enquanto, um método chamado móvel, e ele vai me devolver um móvel, ou seja, todos os nossos móvels, vou escolher o modelo que está aqui, eles tendem este cara aqui, o modelo do eloquent, logo, todos os módulos são instâncias de módulos. Vou declarar aqui, mas depois a gente vai melhorar isso. Então, agora o que eu tenho que fazer? Este módulo aqui, ele simplesmente vai retornar um new, e agora aqui eu utilizo o módulo que eu quero trabalhar, por exemplo, categor.

**[03:32]** É isso. Agora nós temos aqui o nosso módulo, e qual que é o teste que eu vou fazer? Como eu quero verificar se está implementando esses traits, eu posso fazer a verificação da seguinte forma. Aqui eu utilizo o class Uses, essa função aqui do PHP, que me permite verificar se a classe está usando os meus traits, e neste cara aqui, veja que eu posso passar um objeto, um string. Então, agora aqui eu passo um objeto, ou seja, uma instância da nossa classe que eu quero verificar. Onde a gente tem isso? Temos aqui, centralizado. O que eu passo aqui é um new categor.

**[04:17]** Mas, como eu já tenho isso aqui, eu vou simplesmente fazer um dismodel, que dá na mesma. Este class Uses vai mostrar todas as traits que essa classe está utilizando. Você pode estar fazendo um debug aqui. Agora o bom do lado é que a gente pode fazer isto aqui, um dump. Você tem mais opções. Agora o nosso poder de fogo aqui está maior. Lembra dos atalhos? Ctrl-R, ele já testa aqui, já abriu o sessão para mim. Aqui o nosso debug, perfeito. Maravilha, exatamente como a gente precisa. Posso até fechar aqui. Legal? Aqui vai mostrar todas as traits que ela está implementando. E... Aqui é o que eu vou fazer.

**[05:03]** Vou deixar isto aqui, porque a gente vai precisar disto. Traits, ou seja, as traits que a classe está utilizando. Traits User. E quais traits agora eu vou passar aqui, que a gente precisa estar usando. Então, eu vou passar aqui. Traits Need. Quais traits que eu preciso? Um array com todas as traits. Já que a classe usa no retorner, se ela especifica aqui no retorner, é justamente um array. Um array ou falso, caso não implemente as traits. Então, quais traits que eu quero que o meu módulo utilize? Eu quero que eu utilize esta hash vector. Importante. Vou importá-la aqui. Escolho de onde eu vou conseguir importar. Não tem problema, eu pego aqui. A placa precisa deste cara.

**[05:53]** Então. O que mais? Vou falar que eu preciso também daquela SoftElite. Veja que ela não está implementando isto, é a palavra da erro. Então, SoftElite. SoftElite. Ou seja, tem que implementar estas caras aqui. Então, agora eu vou fazer um assertTrue se faço um assertEquals. Tem que ser igual. Então, precisa.

**[06:38]** É esperado estas traits. E foi implementado estas. Então, neste caso aqui não é para passar. Ctrl-Alt-R. Não passou. Veja que não passou. Então, é um erro, acredito também. Já estou falando o que estou esperando e o que é que tem. Então, está errado. Então, o que é que a gente vai fazer? Nossa implementação está errada. Ou seja, no ciclo de TDD, o nosso teste falhou. Vem aqui agora e fala. Você vai utilizar também a trait SoftElite. Cuidado na hora de importar. Para importar a trait correta. Perfeito? Ok. Óbvio de novo. Ctrl-Alt-R.

**[07:24]** Ainda não está passando. Não sei porquê. Está aqui o esperado. Deixa eu ver aqui. Talvez a implementação esteja errada. Deixa eu ver. Assim, já sei porquê. Aqui, ó. Se a classe usa, ele me retorna a implementação da classe e tudo mais. Então, eu preciso das keys deste cara. Porque veja, eu tenho aqui a key e este aqui é o value. Então, eu preciso do array keys deste cara. Array keys. Agora sim. Você pode fazer aqui um bump disso para ver o que tinha antes e depois. É interessante isso. Alt-Shift-R. E, voilá.

**[08:09]** Passou certinho. Veja. E. E, por hora, é isso. Eu vou pausar este teste aqui. Depois a gente continua fazendo mais testes. Porque tem outros pontos, como auditions e unify. E para esta aula não ficar tão longa, a gente trabalha nos testes na próxima aula.

---

← [Criar model e migration de categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a01-criar-model-e-migration-de-categoria.md) · [Criando mais testes de unidade para model](../m06-camada-de-infraestrutura-categoria/f338-m06-a03-criando-mais-testes-de-unidade-para-model.md) →
