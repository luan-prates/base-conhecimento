---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 3
titulo: "Modelando a entidade categoria e testando"
duracao: "10:58"
status: transcrita
conteudo_id: 10811
video_id: "0fa0b78d-a13c-4356-911b-cc79e4aecd8b"
temas: []
---

# Modelando a entidade categoria e testando

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Comecando com tdd](../m05-domain-category/f339-m05-a02-comecando-com-tdd.md) · [Data de criação na entidade de categoria e tdd](../m05-domain-category/f339-m05-a04-data-de-criacao-na-entidade-de-categoria-e-tdd.md) →

## Transcrição

**[00:00]** Continuando então a nossa modelagem do domínio de categoria, o que a gente vai fazer agora? Volta aqui para os nossos testes, também nossos testes unitários aqui. Posso pescar para um flop também. Pega aqui a nossa classe. Nossa classe não, nosso arquivo, categória e unit test. Beleza, então a gente já testou o nome, mas o nome em si está errado. Por quê? Se a gente abrir aqui a nossa entidade categoria, veja que esse cara está público. Então essa entidade está bem anêmica. Isso é um erro gravíssimo, porque simplesmente é uma classe jogada com propriedades e atributos declarados aqui. Isso aqui para a gente não serve muito. Então o que eu tenho que fazer? Primeira coisa, mudo isso aqui para proteger. Isso aqui já vai quebrar o nosso teste. Nossa roda aqui quebrou e realmente tem que quebrar. Não vou deixar nenhum valor de full, porque eu vou obrigar a passar isso no momento que criar o objeto dessa classe.

**[00:49]** Isso é algo bem importante. Por quê? Como que a gente obriga isso? Vou criar o nosso construtor. Vou declarar a propriedade aqui dentro mesmo. E beleza. Isso aqui já obriga, no momento em que criar a nossa classe, a gente a informar o nome. Vou informar o nosso nome. Veja que aqui já está dando erro. Não tem que passar o nome. Vou passar um valor de test. Isso aqui já faz o nosso teste voltar a funcionar. Opa, não voltou a funcionar ainda. Por que não voltou a funcionar? Porque a gente não tem o nosso getter para acessar esse cara. O que eu poderia fazer? Poderia vir aqui e criar manualmente. Mas o PHP tem alguns truques para a gente fazer isso.

**[01:34]** Fazer isso aqui. public function getName ou simplesmente name retorno um string e aqui eu retorno um thisName isso aqui é super válido. Então, eu tento acessar aqui agora o atributo não tem acesso mais. Não tem que ter acesso mesmo. Porque ele é um atributo privado. Protegido, no caso. Mas eu acesso o nosso método ele me retorna o valor. Veja que não vai retornar NULL. Retorno novamente o nosso método. E ele tem que ser string. Já está validando o tipo. Ele garante não só que este valor foi inicializado.

**[02:22]** Ele é obrigatório ser inicializado. Mas também esse valor não é NULL e ele é um string. Como se eu quisesse validar sem inteiro. Poderia validar sem inteiro, se é um bolinha, etc. Volto aqui. Volto de novo. E passou. Veja só que o nosso processo de attd está indo bem certinho aqui. Bem passo a passo. Exatamente como tem que ser. Beleza. Então fiz isso. O que eu poderia fazer para não ter que fazer isso aqui toda vez? Uma entidade que vai ter centenas de propriedades. Seria algo bem verboso. Para isso a gente pode utilizar os métodos mágicos do PHP. E qual método mágico a gente pode utilizar aqui? No caso o GET.

**[03:10]** Aqui eu recebo o nome da propriedade. Então ele me devolve o NAME. Agora o que eu faço é simplesmente retorne um DIS um NAME. Se eu passar aqui TEST, ele vai tentar retornar o TEST. Se não existe o TEST, ele vai jogar um EXCEPTION. Então eu não vou passar o TIPO aqui porque as vezes eu estou retornando um string. Que é o caso aqui. As vezes eu vou estar retornando inteiro. As vezes eu vou estar retornando DATE e coisas do tipo. Agora eu posso voltar aqui. Dessa forma. Só para testar isso aqui. Teoricamente é para passar. E passou. Então eu consigo ter acesso a nossa propriedade. E se eu colocar uma nova propriedade? Por exemplo, vou criar um DESCRIPTION. Que também vai ser do tipo STRING. Então DESCRIPTION.

**[03:58]** Se eu tentar acessar ele. Já está dando erro porque o DESCRIPTION eu deixei ele como campo obrigatório. O DESCRIPTION não é obrigatório. Para me acertar ele como opcional, eu posso vir aqui e colocar um sinalzinho deixando ele como opcional. Posso até deixar um valor DEFAULT. De novo. E para a gente ter ok também. Eu vejo aqui que já voltou a funcionar. Eu venho aqui e continuo tudo passando. Sempre que cada teste, cada alteração no code fizer, eu coloco o teste para ver se está tudo ok. É mais um teste que eu estou fazendo nesse nome aqui. Eu vou pegar o nome e eu vou verificar se ele é igual a isso daqui. Por que? Porque eventualmente eu venho aqui e no construtor, eu pego o DESNAME e pego o próprio DESNAME e faço um CHOPPERCASE.

**[04:50]** Ou seja, a nossa classe mudou o comportamento do valor. Então, isso já daria erro. Ou eu concatendo aqui no final um ponto. Qualquer coisa. Só para a gente ver que isso daqui já está errado. Ou seja, a nossa classe violou esse valor. Então, com esse TOB eu consigo validar que esse valor é exatamente como ele foi inserido no construtor. Então, esse valor não foi violado em momento algum. Volto aqui. Veja que já falhou. Porque aqui eu estou esperando um teste e recebi um teste ponto. Legal. Então, o nosso teste aqui já está garantindo mais uma coisa importante. Eu removo isso aqui. Volto aqui. Pronto. Agora eu garanti através do teste o comportamento da nossa classe. E é assim que tem que ser. Vamos acessar aqui a nossa DESCRIPTION. Eu não testei ele.

**[05:36]** Vamos aqui. NOSSA DESCRIPTION. Então, eu pego agora a nossa categoria DESCRIPTION. Nossa DESCRIPTION tem que ser NULL. Por que? Porque eu não sei nenhum valor. Vamos acessar o arroto de novo. Vai lá. Está passando. Beleza. E se eu criar uma nova categoria? Vem aqui agora. Criou uma nova categoria. Posso fazer aqui sem problema algum. Dentro do mesmo teste. Vamos chamar aqui de CATEGORY. Então, cria essa variável local dentro desse próprio teste aqui. Passando apenas o NAME e eu vou passar também nesse caso a DESCRIPTION. Então, na DESCRIPTION eu vou inserir um DESC. Qualquer texto. Agora, nesse teste aqui Nesse teste daqui.

**[06:24]** Onde eu pego esse objeto de categoria. Esse daqui. Passando a nossa DESCRIPTION. Ele não pode ser NULL. Porque eu passei um valor. NULL. E o valor. Eu vou verificar também se o valor do nosso DESCRIPTION também não foi violado. É sempre importante. Quanto mais coisas você cerca no seu teste, melhor. Então, eu vou verificar se o valor continua o original. Vou verificar se o valor continua esse DESC. Volto aqui de novo. E continua passando. Então, o nosso círculo aqui está certinho. O que mais que a gente tem aqui na nossa categoria? A gente vai usar a descrição do ID para definir que esse cara aqui realmente é uma entidade. Porque a entidade, a característica dela é que ela tem um ID. Com isso que eu consigo registrar essa entidade depois.

**[07:10]** A gente vai ver sobre isso, porque eu não vou simplesmente passar o ID como string. Eu não vou trabalhar com tipos primitivos. Eu vou utilizar um objeto de valor. Que é algo bem importante. Então, o que mais a gente tem aqui? Nós temos um isActive. Ele vai ser do tipo boolean. Esse cara é do tipo boolean. E o nome desse cara é isActive. E o valor default é true. Então, por default, ele vai estar true. Então, a gente tem que testar isso aqui também. Então, nesse primeiro teste aqui, eu vou pegar o nosso isActive. Vou pegar o nosso isActive. E ele precisa ser true. Simples assim. Porque o valor é default. Nesse segundo caso aqui, vamos rodar isso para S primeiro. Passou normal.

**[07:58]** Nesse segundo caso aqui, eu vou pegar o nosso isActive. E eu vou passar o valor dele de false. Vamos ver que ele já mudou. Então, se eu verifico se o valor dele é true, como eu fiz aqui, já tem que dar uma certa. Mas, eu verifico se ele é false. Don't you be false. False. E ele já tem que passar porque está com o valor false. Então, vou pegar aqui de novo. Opa, falhou. Vamos ver por que. False. Ainda não passou. Vamos ver por que. O valor está true. Está passando.

**[08:52]** O que eu vou fazer? Vou verificar se ele é to be false. Passo o valor direto. Ainda não passou. Eu também vou verificar se ele é boolean. O boolean não dá erro aqui para a gente ver. Ainda não passou. Don't you be false. IsActive. Vamos comentar esse cara aqui para ver. O segundo passou. Ainda é um valor booleano. E o valor aqui tem que ser false. IsActive, false.

**[09:42]** Estou fazendo um descategório. Vou pegar este aqui. Agora sim estou pegando certo. Até o nosso false funcionar. Agora sim. Veja aqui. A gente testou nossa description. A gente testou essa propriedade. A gente testou também o tipo. Esse tipo é importante porque o nosso teste garante um tipo. Se um dia, eventualmente, entra um novo dev na equipe e vem aqui. Esse cara agora vai ser string. Isso aqui quebra todo o nosso projeto. Ele consegue distinguir um verdadeiro e um zero falso.

**[10:28]** A class em si não acusa nenhum erro. Mas o nosso teste ele vai falar. Espero que esse valor seja true. E eu espero que seja do tipo boolean. Então se não atender isso, não atender nosso teste isso aqui está errado. Essa lógica onde você mudou totalmente a característica da entidade que vai quebrar muita coisa para baixo, ela está totalmente errada. Então o nosso teste garante exatamente a tipagem também da nossa class. Bora para a nossa próxima aula.

---

← [Comecando com tdd](../m05-domain-category/f339-m05-a02-comecando-com-tdd.md) · [Data de criação na entidade de categoria e tdd](../m05-domain-category/f339-m05-a04-data-de-criacao-na-entidade-de-categoria-e-tdd.md) →
