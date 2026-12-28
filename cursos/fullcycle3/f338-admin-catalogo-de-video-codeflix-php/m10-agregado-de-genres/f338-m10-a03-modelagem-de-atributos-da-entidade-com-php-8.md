---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Agregado de genres"
aula: 3
titulo: "Modelagem de atributos da entidade com php 8"
duracao: "11:31"
status: transcrita
conteudo_id: 7929
video_id: "a441770a-a555-4a77-8606-6ef64233adc0"
temas: []
---

# Modelagem de atributos da entidade com php 8

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Agregado de genres](f338-m10-agregado-de-genres.md)

← [TDD e modelagem dos atributos da entidade](../m10-agregado-de-genres/f338-m10-a02-tdd-e-modelagem-dos-atributos-da-entidade.md) · [TDD e ativar desativar entidade de gênero](../m10-agregado-de-genres/f338-m10-a04-tdd-e-ativar-desativar-entidade-de-genero.md) →

## Transcrição

**[00:00]** Continuando aqui, então, vamos continuar a modelagem da nossa entidade de Genro. No Ctrl-B para fechar aqui, temos o nosso teste aberto e o nosso Genro aqui. Vamos testar primeiramente o ID. Então, quando eu passo aí, eu tenho que ver exatamente o ID que eu tenho aqui, e quando eu não passo, eu tenho que gerar um novo. Eu tenho que testar as duas possibilidades. Onde a gente tem o primeiro teste, onde eu estou testando, por exemplo, um update, onde eu já tenho esses dados, por exemplo, persistidos do banco. A gente não tem que pensar em banco ainda, mas, como eu estou passando o ID, então é porque esse ID, de alguma forma, já foi persistido. Então, simplesmente, eu peguei o ID que está no meu banco, por exemplo, e estou criando uma entidade já com esse ID existente. Como a gente sabe, uma entidade sempre tem um ID, e esse ID é o que diferencia essa entidade do nosso sistema.

**[00:50]** Os outros dados que são todos feitos para serem modificados, nome, desative, enfim, mas o ID não, o ID é único, porque ele identifica essa identidade, ou seja, ele identifica a nossa entidade. Beleza. Então, o que eu vou fazer a fim disso? Ah, certo. Impulse. Então, o que é que é esperado? É esperado que o valor do ID, que é o que eu vou testar agora, seja esse ID daqui, e o valor que nós temos, eu pego esse nosso gênero, e eu vou fazer gênero ID. Vai dar um erro, porque a gente não tem esse ID ainda. Veja que vai dar meio erro. Por quê? Porque aqui no nosso gênero, a gente precisa utilizar aquela trait.

**[01:37]** Exatamente. Aquela trait. Qual é o nome dela? Deixa eu pegar. Vou abrir aqui o nosso índice de categoria, que aí eu sei o nome da trait. Traits. Methods. MagicStraight. E tem justamente o nosso método mágico get, que pega a propriedade pelo nome dela. Que a gente fez lá na nossa entidade de categoria. Perfeito. Vou pegar o Ctrl-B de novo, para ficar mais fácil. Vou rodar esse teste, para ver o que vai acontecer. Vou rodar apenas essa class aqui, então Ctrl-Alt-R. E passou. Está certinho. Está ok. Está funcionando. Maravilha. Então, o próximo que eu vou verificar é o name. Deixa eu copiar aqui, para eu adiantar.

**[02:28]** SetEquals. O que é que é esperado? O new gênero. Nosso gênero. Name. Vou verificar o executive. Tem que ser um valor de true. Executive. E por último, o nosso createAt. Tem que ser igual a isso daqui. Então, a data atual. Na realidade, quando eu faço o dgiv aqui, ele vai criar uma nova data a partir do timestamp atual. Então, os segundos aqui vai ter uma diferença pequenininha, mas pode ser.

**[03:13]** Então, o que eu vou fazer? Eu vou armazenar esse data aqui. Aqui. Passo o date. Passo o date aqui. Eu verifico se o date. Mate. Um com o outro. Ctrl-Alt-R. E está passando certinho. Um teste, quatro assertions. Que são as quatro seções que a gente fez aqui. Maravilha. Agora, vamos testar um outro cenário. No caso aqui, a gente testou um cenário de update. Por exemplo, agora eu vou testar um de create. Vou copiar esse caso. Marquei set, teste, attributes, create. A gente está criando uma nova entidade.

**[04:02]** Então, quando eu estou criando uma nova entidade, de gênero. Eu não preciso passar o date, porque eu não tenho essa data. Que vai ser os dados que eu vou persistir. Eu simplesmente vou fazer gênero. Não vou passar o id. Vou passar a única informação que eu realmente preciso passar. Que é apenas o meu name. Que é a única informação realmente obrigatória. E agora o que a gente verifica? Eu vou verificar se ele gerou para mim o id. Poderia verificar se é um id válido. Mas não tem necessidade, porque quando a gente cria um... Eu faço esse aqui, um new gênero. Automaticamente ele vai criar o id para a gente. Que é o nosso objeto de valor. E ele auto se valida. Então, estou tranquilo em relação a isso. Vou fazer aqui um assert. Not empty. Então ele tem que gerar um id para mim.

**[04:54]** Vou atualizar um bumper nesse id. Para ver o que tem nesse value. O nome está ok. Estou verificando o nome. O equível. Estou verificando se acertou, porque é o valor de full. Nesse outro caso aqui, a gente pode até converter. Eu passo aqui para false. Não vai falhar o nosso teste. Pelo menos não deve. Embora a gente vai ter testes específicos para validar. Esse nosso cara aqui. Que é o nosso executive. E por último, o nosso creator também. Eu vou verificar se o nome está vazio. Se realmente erou. Vamos ver o resultado do teste. Opa, alguma coisa não passou. Vou aumentar aqui para ver. É importante a gente ler esses erros. Para saber exatamente o que está acontecendo.

**[05:40]** Veja aqui. Lá no nosso construtor. Ele está esperando um argumento chamado id. E ele não foi passado. A gente definiu o valor dele de no. Vamos abrir ele. Como eu defini o valor de no. Eu precisaria passar aqui. Não ficaria tão legal. id. No. Nesse caso ele vai gerar um novo id para mim. Tá certo. Vai dar um erro aqui no nosso creator. No. Veja que essa abordagem ficou estranha. E de certa forma eu estou brigando a passar esses valores como no. Vou rodar que o teste no passou. Mas eu não quero dessa forma. Funcionou. O que a gente pode fazer? Eu posso receber aqui.

**[06:26]** Um string mesmo. String vazia. Agora vai dar erro porque também precisa passar um tipo no. Então vou mudar de tipo. Que eu possa receber um id ou um string. Aqui no caso é um string vazio. E se eu receber um string no caso. Eu vou então. Ou seja. Se o valor for igual a string. Nesse caso. Como é string. Vou mudar a lógica aqui. Se for string. Eu vou gerar um novo id. Caso contrário. Eu simplesmente. Receba o que ele tem. Porque ele já é um tipo id. Não é funcional. Tem que verificar o mesmo tipo. Se o id for. Igual a vazio.

**[07:12]** Que é o valor de full. Mais ou menos como a gente fez aqui no nosso. De categoria. Essa é a mesma lógica. Se o valor for igual a vazio. Eu gero um novo. Caso contrário. Então que se o valor. For igual a vazio. Só para ficar mais fácil. Pra gente seguir a mesma linha. Só que nesse caso aqui. Eu não preciso converter ele. Porque ele já é o tipo. Ele é o tipo id. Que eu vou receber. Certo. Caso contrário eu gero um novo.

**[07:58]** E o mesmo eu vou fazer aqui no nosso createAt. Ou seja. Se informou o createAt. Ele já é do tipo dateTime. Então logo a nossa variável vai receber. O tipo dela realmente é caso contrário. A gente gera uma nova data. Então new. É isso. Vou botar aqui. Ainda não passou. Mas porque agora a gente está passando um new. Porque a gente está passando um new. Que eu não preciso passar. Ele já me dá todos os dados.

**[08:46]** Ou seja da nossa entidade. Que posteriormente a gente vai persistir no banco. Agora está dando um novo erro. Mas não é um erro em si. Veja aqui. É importante a gente ler as mensagens. Porque o nosso id foi declarado antes. No caso é o name. Então o que a gente faz? É só mudar a ordem. E está passando agora certinho. Maravilha. Está exatamente como eu quero. Ele gerou o id para a gente. Trouxe aqui o status. E criou uma data para a gente. Perfeito. Exatamente como tem que ser. A ideia dela é basicamente.

**[09:32]** A gente dar uma enxugada aqui no nosso January. Nossa entidade de January. Vamos olhar aqui para os tipos especificamente. Se a gente explorar mais. No caso aqui o PHP8. O que ele oferece para a gente. Dá para a gente dar uma melhorada bem interessante aqui. Vamos começar então. Aqui pelo nosso id. Infelizmente ou felizmente. Vou ter o PHP não informado sobre isso. O PHP não me permite. Deixar ele antes. Seria mais interessante para aplicar mais visualmente. A estrutura como vai ser no banco de dados. Isso é a minha opinião. Vou pegar um ctrl-z aqui. Deixar o combo PHP manda. O que a gente pode fazer? Ao invés de deixar aqui passando o string. Eu vou falar que vou permitir apenas o id. Só que nesse caso aqui sempre vai ser obrigado a transformar o id.

**[10:18]** E vou deixar o valor de full de null. Mas para não deixar. Apenas com id ou tipo opcional. Ou seja, null. Eu deixo este parâmetro como opcional. Assim. É uma nomenclatura um pouco diferente. Mas vai resolver para a gente deixar um pouco menos verboso. Eu não vou permitir um tipo string. E vai evitar problemas depois. Eu estou falando ou é tipo null. Quando for null eu vou gerar um novo id. A mesma coisa para a propriedade datetime. Ou é o tipo id ou tipo datetime. Não estou dando imagem para possíveis erros. Não estou deixando a modelagem ainda mais rica. Aqui. Agora eu posso dar um enxugado. Se o tipo for do tipo. Ou seja, se o valor for diferente de null. Que no caso vai ser do tipo id. Ou é tipo id.

**[11:04]** Beleza? Então já atribuímos o nosso variável id. Caso o contrário seja o novo. E o mesmo é para o nosso createAt. Então se passou um createAt. Beleza? Aceita ele. Caso o contrário. Gera um novo datetime. Então volta aqui para o nosso teste. Entra o outR e está passando certinho. Continua funcionando a mesma forma. Porém agora veja que ficou muito, muito mais enxuto. E é assim que tem que ser.

---

← [TDD e modelagem dos atributos da entidade](../m10-agregado-de-genres/f338-m10-a02-tdd-e-modelagem-dos-atributos-da-entidade.md) · [TDD e ativar desativar entidade de gênero](../m10-agregado-de-genres/f338-m10-a04-tdd-e-ativar-desativar-entidade-de-genero.md) →
