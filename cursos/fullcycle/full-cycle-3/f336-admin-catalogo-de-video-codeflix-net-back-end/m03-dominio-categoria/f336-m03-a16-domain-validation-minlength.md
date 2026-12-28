---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Categoria"
aula: 16
titulo: "Domain Validation: MinLength"
duracao: "16:58"
status: transcrita
conteudo_id: 7671
video_id: "72b80441-d1ed-482c-86be-0224f9f49138"
temas: []
---

# Domain Validation: MinLength

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Categoria](f336-m03-dominio-categoria.md)

← [Domain Validation: NotNullOrEmpty](../m03-dominio-categoria/f336-m03-a15-domain-validation-notnullorempty.md) · [Domain Validation: MaxLength](../m03-dominio-categoria/f336-m03-a17-domain-validation-maxlength.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. Bom, nas últimas aulas a gente estava aí, estamos, né, construindo o Domain Validation. A gente já construiu a parte do Not Null, a parte do Not Null or Empty, pra quando for Null ou vazio dar exception também. E nessa aula a gente vai atacar as questões de mínimo e máximo tamanho de string, né. Então, vamos começar com o tamanho mínimo. Vamos começar recebendo o teste que vai, o teste que vai lançar a exception, beleza? Então, vamos lá. Vai ser um public void, o nome vai ser minLength. minLength, né. minLength throw when less. When for less do que o limite que a gente colocou.

**[00:46]** Então, vamos lá. Ok. E bom, como que a gente vai fazer esse teste? A gente vai fazer igual a gente fez aqui, porém esse teste aqui, o legal dele vai ser ser um theory e a gente receber aqui dois parâmetros. Um vai ser o tamanho mínimo, né. Um vai ser a string e o outro vai ser o tamanho mínimo. E nesse aqui a gente quer aquele lance exception, né. Então, eu vou primeiro aqui passar a string. String target e int min, que é o mínimo. Na verdade, minLength, né, minLength, que é o tamanho mínimo, ok? Então, eu vou estar verificando, eu vou criar o nosso domain validation.

**[01:36]** Igual aqui, vai ser domain validation minLength. Esse minLength vai receber o target, que é a string que a gente vai validar. Ele vai receber também o tamanho mínimo, né, que vai ser o minLength. E ele vai receber também, igual aos outros, o nome daquele desse campo. Vai ser aqui, eu vou seguir com o field name. Field name, ok? E bom, e é isso. Está dando erro porque ainda não existe, de fato. Vai ser exatamente igual de cima. Esse daqui é o que dá erro, então eu vou colocar aqui um action, action igual. Aqui criaram a lâmidazinha, né, que vai ser a action. E aqui eu tenho que ver se a action realmente vai me dar o erro.

**[02:24]** Action choose.true. E aqui eu passo o tipo da exception, que vai ser uma entity validation exception. E essa entity validation exception tem que estar com a mensagem, então withMessage. E a mensagem que a gente vai passar, que a mensagem vai ser esse carinha aqui, né, vai ser o field name. Aqui a gente coloca o field name. A truth. Truth. Not be less than. Então não pode ser menos do que o nosso limite, né?

**[03:14]** MinLength. Vou colocar aqui. Aqui vai ser o MinLength. So, should not be less than MinLength. Characters long, ok? Bom, não pode ser menor do que x, né? Por exemplo, se o limite for 3, não pode ser menor que 3. Pode ser 3, mas não pode ser menor que 3, então está correto. Bom, ok. Acredito, então, que é isso. Aí a gente vai receber os parâmetros e passar para o MinLength. E aí ele tem que dar essa exception passando aqui o MinLength. E bom, vamos então criar aqui, né, um theory, esse carinha. Vai ser um theory. Esse theory também vai ter o displayName.

**[04:03]** displayName vai ser o nome dele, o name of. Vai ser o nome desse carinha. Boa, também vai ter o create. Create. E aí continuamos lá também. E seguimos exatamente como de cima aqui. Vou até copiar ele inteiro. Tirar esse carinha daqui, que a gente já está fazendo. Então, ok, está tudo bem por causa desse cara. Mas ele vai receber um target. Vai receber o tamanho mínimo. E, enfim, a gente vai colocar valores que vão fazer com que eles não se acceptam. Então vamos lá. Eu vou passar aqui, então, os inlines. Nesse caso aqui a gente pode usar inlines, porque é bem simples. Eu vou criar aqui um...

**[04:51]** Pode ser com o mesmo caractere. Pensando aqui, talvez a gente possa estar criando assim um generator, né. Pode ser que fique mais legal criar um generator. Então vamos criar um generator aqui. Eu vou criar naquele mesmo modo aqui. Eu vou criar naquele mesmo molde que a gente fez. Que vai ser um... Public. Static. Enumerable. Vai ser um enumerable de objetos. Omnit. Vai ser um array. E aqui vai ser get. Get... GetValues. Smaller than the minimum.

**[05:42]** Ah, pegar valores menor que o mínimo. Vamos ver. Ok. E aqui a gente vai fazer aquele mesmo carinha. Vai fazer por yield. Porém vamos... Vamos também receber aqui o número de tentativas, né. Int. NumberOfSets. Que vai ser já um default de 5. E aqui a gente coloca aqui... Fazemos igual, vai ser for. Int. Igual a zero. I. Menor do que... NumberOfStats. E mais mais. E pra cada um aqui, eu vou gerar um valor, né.

**[06:30]** Eu vou colocar aqui var... Ex. Igual ao FakerCommerce. Um ProductName mesmo. Ok. Ah, é verdade, né. O Faker, a gente vai ter que gerar um Faker aqui. Faker igual a yield. Faker. Porque é estático, então eu não consigo usar o mesmo Faker da classe. Então aqui o FakerCommerce vai gerar um ProductName. E como que eu vou saber que esse ProductName é menor que o limite? Na verdade, eu vou passar o limite também. Então eu vou colocar o... Ex. ContoLength. Eu vou colocar aqui, na verdade, o... Var. O limite. O limite mínimo. Eu vou colocar, então, o limite mínimo como sendo...

**[07:18]** Um número X de caracteres a mais do que o length. Então, vamos lá. Vai ser aqui. MinLength. Vai ser igual ao length atual, né. Se eu colocasse mais um aqui, já serviria. Mas mais um ficaria muito, talvez, viciado em sempre ter um a mais do que o... Do que o tamanho do que a gente está testando, né. Então, eu vou colocar um carinha aqui. Diferente. Eu vou colocar... Vou gerar um randômico aqui. Mais. Vamos lá. New Random. Então aqui, a gente faz um Match. E nesse Match eu passo o valor mínimo e máximo, né. Então o valor mínimo vai ser 1. No mínimo ele vai aumentar 1.

**[08:03]** E no máximo ele vai aumentar 20 do tamanho. Ou seja, o que a gente está fazendo? A gente está colocando que o limite mínimo vai ser o tamanho da string que eu gerei aqui em cima. Mais, no mínimo, 1. Ou um valor até 20. Então o limite de sempre vai ser maior do que o valor que a gente tem aqui, né. Do que o tamanho, né. O limite mínimo de tamanho de string vai ser sempre maior do que o tamanho da string. Ok. Então vamos lá. E aqui eu já tenho os dois. Então eu vou dar só o yield return. Yield return. New Object. Object. Array. E aqui eu passo os carinhas que eu vou passar. Que vai ser o primeiro. A minha string, que é o exemplo.

**[08:51]** Que é o target, né. O segundo vai ser o limite. Minimum e máximo. Que é o limite. E é isso que a gente precisa para o nosso teste ali. Bom, aqui ele está reclamando, que na verdade eu ainda não importei. Collection. Então está tudo certinho agora. Ele vai gerar aqui. E, bom, a gente vai gerar um também. Antes desse carinha aqui. Vai gerar um só para teste mesmo. Eu vou gerar um aqui, que vai ser... Um fixo mesmo, mas só para teste. Depois vai vir tudo randômico. Mais vai ser 1, 2, 3, 4, 5, 6. Onde o limite mínimo era 10. Então esse primeiro aqui já vai dar um erro. E aí depois o restante vai ser gerado randomicamente.

**[09:39]** Então a gente já sabe o que é esse carinha aqui. GetValuesMatterThanMinimum. Na verdade, getValuesMatterThanMinimum. Bom, vai ser pegar valores menores do que o mínimo. E é isso que a gente vai fazer mesmo. E, como a gente viu, é um MemberData, esse cara. Então eu venho aqui, MemberData. O nosso carinha aqui vai ser NameOf. Aí eu coloco o nome dele aqui. E eu passo o Parameters. Que vai ser o tanto de testes que eu quero. Eu vou colocar 10 aqui. Então ele vai rodar 10 vezes. E, ok, então o nosso teste está escrito. Está belezinha, está gerando dados randômicos aqui. Também estamos no dado fixo. Só para a gente fazer um teste fixo também. Em que o mínimo vai ser 10.

**[10:25]** Então vai ser 10. Isso aqui vai ter só 6 caracteres. Então não chegou no mínimo. Vai dar erro esse carinha. E vamos implementar então o nosso MinLimit. Ok. Eu vou vir aqui então no meu Domain Validation. Vou criar um novo carinha. Public. Static. Void. MinLimit. E esse MinLimit vai receber o Target. Que vai ser um String. String. Target. Ela também vai receber o LimitMinim. Que vai ser um Int. MinLimit. E vai receber também o FieldName.

**[11:15]** String. FieldName. Que é o nome do campo. O nosso Target. Que é a String que a gente vai validar. O tamanho mínimo e o nome do campo. Isso é o que a gente precisa. Vamos então criar o corpo desse método. Então o que eu preciso? Eu preciso só verificar se o Target.Length é menor que o MinLength. Porque se for igual ao MinLength está ok. Está no tamanho mínimo. Mas se for menor é o nosso problema. Então eu venho aqui e faço. If. Target.Length. Menor que o MinLength. Então eu jogo exception.

**[12:10]** E esse Int.ValidationException vai novamente ser o FieldName. FieldName. E eu vou pegar aqui do nosso teste a mensagem. Que é o FieldName. Should not be less than. Ok. Peguei esse carinha aqui. A gente só apaga aqui o FieldName. Porque não vai ser mais FieldName. Então agora tem. O FieldName que veio. Should not be less than. MinLength. Characters. Length. Tem que ser menor que isso. Ok. Não pode ser menor que isso. Não pode ser menor que esse limite que eu passei. Então beleza. Vamos ver se o nosso teste vai passar.

**[12:56]** Ele já está aqui. Já tem bastante. Vai ter bastante W nele. Vamos ver. E boa. Passou. Ele gerou 10. Na verdade a gente colocou para gerar 10. E ele pegou o primeiro aqui. Que já deu erro. Que era para dar erro. Ele realmente lançou um exception. E os outros também. Mas eu vou diminuir um aqui. Somente porque a gente já faz esse aqui que foi fixo. Então se a pessoa passou para... Eu quero 10 testes. Não precisaria rodar tanto. Então vou só diminuir esse carinha aqui. Que está fazendo esse cara. Menos um.

**[13:41]** Que é o número de testes que eu pedi. Menos um porque eu já vou passar esse aqui. Esse aqui eu vou deixar fixo mesmo. Então é isso aí. A gente está fazendo o mínimo certo. Agora vamos fazer um que o mínimo passa. Vou fazer a mesma coisa. Vou pegar esse carinha aqui. Colocar ele aqui. E aqui eu vou colocar o MinLength. Ok. É quando ele passa. E eu posso também fazer a... Fazer a randômica aqui. Então vamos lá. String target MinLength. Beleza. O action aqui. Só que o action. Should not true. Not true. E já era. Should not true. Já era aqui. Bom, aqui também vai ter mensagem. É somente para garantir que ele não...

**[14:27]** Não passa certo. Beleza. E a gente pode seguir com o target e o MinLength. Esse aqui é o que vai dar certo. Então eu vou mudar aqui também. Para avisar que é o que vai dar certo. E eu vou criar também. O nosso MemberData. Que vai ser na verdade. GetValues. Greater than Min. Que vai ser os valores maiores do que o mínimo. E vamos colocar esse carinha aqui também. Que ele vai ajudar a gente agora nesse teste. GetValues. Greater. Greater than Min. E agora. A gente vai fazer a mesma coisa aqui. Só que esse carinha aqui. Vamos colocar então que o mínimo. Era 6. E de fato ele tem 6. 1, 2, 3, 4, 6.

**[15:13]** Conforme eu coloquei aqui já. Então de fato ele tem 6. Ele vai passar. Esses outros carinhas aqui. A gente pegou um ProductName. E a gente estava fazendo o mínimo ser maior. Mas agora eu vou pôr o mínimo menor. Ou seja. Se o tamanho veio 10. Ele vai pegar um mínimo que é menor de 10. De 1 a... Na verdade aqui a gente... Vamos colocar 5 aqui. Só para não ficar muito... Muito grande. Então ok. A gente vai pegar... Se veio 10 o tamanho. Ele vai pegar... 9 até 4. O limite de tamanho mínimo. Então a gente sempre vai ter uma String com... Com tamanho maior. E isso vai fazer retornar as Strings que passam. Na verdade vamos ver se vai mesmo. Então Greater than Min.

**[15:58]** Já está vindo. Aqui show.true. Ele já está ok. Então vamos ver se esse carinha está... Certinho. Min. E bom. De fato. Min passou. Aqui a gente passou 6. Ele deu certinho. Não deu exception. Aqui também não. E se a gente rodar todos esses carinhas. Vamos ver se ele vai... Continua tudo ok. O nosso está ok. Os novos aqui estão ok. Então beleza. Está certinho. Está passando. Está validando o mínimo. Quando o mínimo realmente é menor. Está sendo validado. Quando... Quando a gente tem uma String válida. Que o mínimo se encaixa ali na... Que a String se encaixa naquele mínimo. Na verdade. Também está validando ok.

**[16:43]** Quando dá certo. Quando dá errado. Então. Perfeito. A questão do mínimo. A gente fez. Na próxima aula. A gente entra fazendo a questão do máximo. Beleza. Bom. Espero que você tenha gostado. Eu gostei bastante de fazer esse teste. E estamos juntos aí. Até a próxima aula. Abração hein.

---

← [Domain Validation: NotNullOrEmpty](../m03-dominio-categoria/f336-m03-a15-domain-validation-notnullorempty.md) · [Domain Validation: MaxLength](../m03-dominio-categoria/f336-m03-a17-domain-validation-maxlength.md) →
