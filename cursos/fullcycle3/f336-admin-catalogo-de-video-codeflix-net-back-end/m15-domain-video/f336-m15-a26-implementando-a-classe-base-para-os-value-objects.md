---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 26
titulo: "Implementando a classe base para os Value Objects"
duracao: "14:45"
status: transcrita
conteudo_id: 9517
video_id: "634b0014-8c9c-4fab-9dba-dea53c62127d"
temas: []
---

# Implementando a classe base para os Value Objects

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando o ValueObject Image](../m15-domain-video/f336-m15-a25-implementando-o-valueobject-image.md) · [Adicionando as imagens ao agregado Video e implemenatndo o UpdateThumb](../m15-domain-video/f336-m15-a27-adicionando-as-imagens-ao-agregado-video-e.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda. Então, vamos lá, né? Continuando aqui, aí agora, só pra gente garantir e pra gente criar a nossa classe base, né, que a gente havia falado do nosso image aqui. Na verdade, é a nossa classe base de ValueObjects, né, que o nosso image vai estender ela. Vamos criar aqui um novo teste, que vai ser o teste de igualdade. Vamos ver aqui. Pode ser um fact mesmo, né? SprayName vai ser equalsByPath, ByProperties, né, vai. ByProperties. Vai ter ByPath, sim. Por enquanto, é pelo path mesmo, né? Então, equalsByPath, equalsByPath, que é, eu vou ter duas imagens aqui, né?

**[00:51]** ImageToCompare. Na verdade, eu vou chamar de SameImage. Esse SameImage vai ser um newImage, porém, com o mesmo path. Então, ele vai ser a mesma imagem. Aí, eu venho aqui, então, esses carinhas aqui, na verdade, agora, são parte do Arrange. var isItEquals vai ser igual a nosso image, igual, igual, né, nosso SameImage. E eu espero, né, que isItEquals seja true. Então, eu venho aqui, isItEquals.should be true, ok? E vamos ver se ele vai trazer true mesmo.

**[01:41]** equalsByPath, equalsByPath, vamos lá. equalsByPath Deu que não, né? Deu que são diferentes. Por quê? Porque ele está verificando, né, pela referência. Como eu dei 2000, são duas referências diferentes. Ok, até aqui, perfeito. Então, vamos implementar esse cara e já aproveitar e criar o nosso ValueObject. Então, vamos lá. Aqui, o nosso image, a gente vai ordar, né, ValueObject, ok? Esse ValueObject aqui. A gente vai criar ele. Vou pegar esse cara aqui, vamos lá. Vai ficar aqui no Steward, ok? A gente não tem ValueObject, né? Então, vamos lá criar esse cara.

**[02:28]** class ValueObject, ok? Esse cara vai ser, pode ser public, sim. Porque a gente vai ter que acabar, pode ser internal também, né? Um cara que eu não quero que seja usado fora do domínio também. Pode ser interno. Mas vamos colocar public, a gente já vem colocando public nas outras, né? Se por acaso for usado externo ao domínio, não dá nada. Ok, public. Então, abstract, né? Abstract, class, ValueObject. Abstract, class, ValueObject. Beleza. E esse cara aqui, ele também vai implementar o i. Equitable, né? É o i, Equitable mesmo. Deixa eu transformar. E Equitable.

**[03:16]** Bem, aqui eu preciso passar pra ele o tipo de igualdade, que vai ser igualdade com o próprio ValueObject, né? Não vai ser igualdade com esse cara, não. Ok, agora ele vai reclamar que eu tenho que implementar. Ok, esse aqui é o ReSharper, né? Reclamando, mas ok. Então, eu vou ter um equals aqui com ValueObject, vou ter um equals com Modest aqui também. E vou ter um GetHashCode, né? Então, vamos lá. Duas partes aqui então, que eu vou precisar, né? Eu não sei se o ReSharper que preencheu isso aqui pra mim, mas é o que a gente ia fazer mesmo, né? Eu acho que o Visual Studio também, a hora que você colocar aqui o botão direito e preencher, implementar o que o Cracktable traz, ele também já vai trazer pra você, né?

**[04:04]** Mas ok. Então, beleza. Vamos lá. No Object, beleza, eu verifico, né? Se for NULL, ReferenceEquals, NULL e Object, eu já retorno FALSE, né? Porque o objeto de comparação aqui é NULL, então se eu for chamando isso aqui é porque eu tomei um objeto. Então, se o outro for NULL, eu já retorno FALSE. Se os dois tiverem a mesma referência, aí, bom, já temos certeza que é TRUE, porque vai ser exatamente igual. Se o tipo deles forem diferentes, aí também eu já posso retornar FALSE, né? Porque se o tipo é diferente, já não vai ser igual, beleza. Aqui eu até tenho como mudar, aqui, e eu posso fazer já o return desses caras juntos. É, até se solar melhor também.

**[04:49]** Bom, e aí ao final, né? Viu que os tipos são iguais, ele também verifica, né? O Equals aqui, e aí ele passa o ValueObject desse objeto, ok? Que é o que a gente vai puxar aqui. Então, agora com o ValueObject aqui, né? Esse Equal aqui, a gente não vai dar o TRUE. Na verdade, a gente vai acabar chamando um outro Equal. Ou melhor, na verdade, esse cara aqui, a gente pode já passar a bola pra quem for implementar fazer esse cara. Então, esse cara aqui, na verdade, Public, Abstract, Virtual, na verdade, né?

**[05:40]** O que tá acontecendo aqui? Na verdade, é Abstract, sim. Abstract, a bola. Beleza, né? Um Public, Abstract, Equals. Aqui, belezinha. Então, esse Equals vai ser implementado lá na nossa classe que vai extender esse cara. E aqui o GetRestCode também, né? Vai acabar sendo implementado por quem extende esse cara. Aqui eu vou acabar fazendo o seguinte. Como eu já tô dando um override, eu acho que eu não vou conseguir fazer o Abstract. Não vou. Então, o que eu faria aqui, na verdade, vai ser chamar um método interno que eu vou colocar aqui, que vai ser Protected.

**[06:31]** Esse cara aqui também poderia ser Protected. Ah, não. Mas ele vai acabar chamando aqui, né? Beleza. Mas esse cara que a gente vai colocar aqui pode ser Protected. Protected. Abstract, né? GetCustomRestCode. E aqui vai retornar um índice também. E aqui nesse cara, o que eu vou fazer, na verdade, vai ser isso aqui, GetCustomRestCode. Vou chamar ele e vai ser uma expression. Ok. Vou dar um zoom aqui, só que eu acho que eu tinha tirado do zoom. Acabei esquecendo de voltar. Beleza.

**[07:18]** Então, eu só gerei esse custom aqui, somente para a gente ter esse cara para quem foi implementado implementar ele, né? Eu vou pegar esse cara aqui e colocar aqui, então. Beleza. Então, esses dois caras a gente vai ter que implementar lá na nossa classe. Então, se eu voltar aqui no image, agora que eu já tenho esse variable, ele vai reclamar aqui que eu tenho que implementar dois caras. Vamos lá. Então, bom. Temos o equals aqui e, bom, para verificar a igualdade, né, vai ser o seguinte. Return. Opa. Return.

**[08:04]** Isso. Se o outro for imagem, né, e se o path for igual. E é isso que a gente tem que verificar. Se tivesse mais, a gente verificava o restante também, mas é que a gente pode até mudar para uma expression body. Então, é isso que a gente precisa verificar de fato, né? Se for o mesmo tipo, image, né, e se o image tem o path aqui, então a gente sabe que é o mesmo, né? Se o path bater, é o mesmo. Beleza? E aqui no getCustomHashCode, o que a gente pode fazer também, vai ser um expression, vai ser hashCode combineSpec. E aí, quando a gente tiver mais propriedades, a gente vai combinando aqui as que fazem parte da igualdade, porque o próprio Visual Studio também usa esse hashCode, né, para calcular igualdade de certa forma, e se a gente for usar algum tipo de hash table para salvar, ou quando ele vai salvar a memória, ele usa esse cara também.

**[08:57]** Ok? Então, bom, a gente fez aqui a nossa igualdade, né? Vamos ver se o nosso teste vai passar? Acredito eu que não ainda. Quer ver? Vamos lá. Opa, na verdade não era debug não, mas... Aí, deixa aí o debug. Porque eu acho que ele não vai passar, porque a gente não implementou o operator, né? Então, se eu der um .i, inclusive, até, vai conseguir verificar a igualdade, se eu não implementei o operator de igualdade, que é o igual, igual. Deixa eu ver, vai... Opa, isso, né? Expected it to be true, but found false. Por que falso? Porque a gente não implementou o operator de igualdade. Vamos lá, então, voltar lá no nosso velho logo, este aqui.

**[09:44]** E aqui, então, a gente já vai implementar dois caras, né? Um vai ser, né, a public static bool operator. Só não tenho certeza se esse cara tem que ser estático. Acho até que... Bom, vamos ver, né? Como está? O que ele está reclamando aqui? The operator total requires a matching... matching operator... Ah, tá. É, depois eu vou ter que fazer o... o inverso também, né? Vai ser isso aqui, mais ou menos. Aí ele já fica ok. E aí esse aqui, na verdade, vai ser apenas, né, se a gente for pensar aqui, vai ser apenas eu voltar o carinha de cima, né? Que é o igual, igual.

**[10:35]** É, exatamente isso aqui. Eu pego o igual, igual e faço... altero, né? Então... Então... Se os dois forem iguais, aí eu altero para falso porque o diferente é falso, porque são iguais, né? Se os dois não forem iguais, eu altero para true porque são diferentes. Então, ok, o operator é diferente, né? Até acho que o .NET já devia fazer isso, porque sempre vai ser a inversão, em tese, né, pelo menos. Mas, bom, beleza. E o que ele fez no operator? Ele acabou fazendo bem parecido com o que ele fez ali em cima, né? Ele verificou o... se é... se os dois tão na mesma referência, se tem o no, se tem etc. Só que aí a gente vê que a gente acaba, né, fazendo a mesma verificação. Então, acaba que eu não precisaria desse cara aqui, não.

**[11:21]** Poderia só fazer isso aqui e... trazer esse cara pro expression body. Aí eu passo aqui e caso esse cara seja no, eu retorno falso. Falso. Ok? Porque, bom, é, se for no, né, eu já posso retornar falso porque não vai ser igual, né? Se os dois forem no, será que é igual? Porque os dois no nem é do tipo de objeto, então acho que falso já resolveria também. Bom, beleza então, né, se for que eu já retorno falso e... e boa. E aqui ele já vai verificar. Então agora, em tese, pelo menos, esse cara aqui é pra passar, né? Passar. Vamos rodar o nosso teste aqui, na verdade, os dois testes.

**[12:11]** EqualsByPath e o InstantChange, só pra ver se continua tudo certinho. E agora passou, né? Nosso EqualsByPath agora tá funcionando, porque o igual igual a gente implementou, né? A gente implementou o Equal, o EqualTable aqui, então fizemos o Equals e fizemos os operadores igual a igual. Realmente, né, o estático aqui é porque é estático mesmo, precisaria dele. Mas, bom, perfeito. Então agora a gente, sempre que a gente declarar um value oldest, a gente vai ter que falar como definir se ele é igual, né? Assim. E também a gente vai acabar falando como criar o hash, que é o que a gente precisa, e colocar as propriedades aqui. Beleza? Então, bom, é isso. Um último teste aqui, só pra gente garantir que tá tudo certinho, antes da gente fechar essa parte.

**[13:01]** Vamos fazer o inverso. Eu fiz aqui o Equals, né? Vamos fazer o DifferentByPath também. EqualsByPath e DifferentByPath também. DifferentByPath, né, só pra garantir que tá funcionando certinho. EqualsByPath, agora é DifferentByPath. DifferentByPath, beleza. Vou gerar, então, dois paths. Path1, Path... DifferentPath, DifferentPath. E aí eu vou criar o DifferentImage. Ok? E aqui o DifferentImage, então, vai pegar esse DifferentPath.

**[13:49]** E eu vou testar agora o inverso, então. IsItDifferent? E aí, aqui o IsItDifferent? E agora tem que ser diferente mesmo. Vamos lá, vamos dar o último teste aqui, só pra gente garantir. Vou dar todos. E belezinha, né? Tudo passando aqui, então, né? O Diferent tá dando diferente, Equals tá dando igual e Instantiate tá instantiando ali certinho, bonitinho, sem problemas. Bom, nessa aula aqui é isso, então. Na próxima aula a gente parte, então, pra colocar essas imagens lá na nossa entidade de raiz de agregação vídeo, conforme a gente já havia falado. E, bom, é isso, então.

**[14:41]** Obrigadão por estar comigo mais nessa aula e até a próxima. Abração. Valeu!

---

← [Implementando o ValueObject Image](../m15-domain-video/f336-m15-a25-implementando-o-valueobject-image.md) · [Adicionando as imagens ao agregado Video e implemenatndo o UpdateThumb](../m15-domain-video/f336-m15-a27-adicionando-as-imagens-ao-agregado-video-e.md) →
