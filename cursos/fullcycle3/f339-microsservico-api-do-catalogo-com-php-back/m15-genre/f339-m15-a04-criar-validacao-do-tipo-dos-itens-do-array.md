---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 4
titulo: "Criar validação do tipo dos itens do array"
duracao: "09:43"
status: transcrita
conteudo_id: 11420
video_id: "3f2c8cce-da87-4925-b30e-f8906abea392"
temas: []
---

# Criar validação do tipo dos itens do array

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando os testes da entidade de genre](../m15-genre/f339-m15-a03-criando-os-testes-da-entidade-de-genre.md) · [Usar validação do tipo dos itens do array na entidade](../m15-genre/f339-m15-a05-usar-validacao-do-tipo-dos-itens-do-array-na.md) →

## Transcrição

**[00:00]** O que mais que é interessante a gente validar aqui no nosso projeto? Pensa o seguinte, a gente hoje tá criando aqui a nossa entidade de January, passando os redes das categorias pra eles pra gente não validar o tipo, e por que que é importante validar o tipo? Porque, por exemplo, por mais que eu utilize o pressão de atributo ou alguma coisa do tipo, eu consegui validar se é string, o tipo do array, mas no caso aqui a gente tem que validar algo bem específico, porque o nosso array ele precisa ser do tipo OID, então um tipo bem definido, então o que que a gente pode fazer, ó, eu vou vir aqui no core da nossa aplicação, a gente tem aqui o nosso domain, o nosso domain validation, nós temos esse cara aqui, eu vou criar um novo método aqui, pra verificar se o array, vamos falar que é o array, type, itens, tem que ser do tipo OID, é algo bem específico, se você pensar num mês interessante e mais criativo, não sou tão criativo pra nomes assim, os tipos, os itens do array tem que ser do tipo OID, então o que que eu vou receber aqui ó, vou receber um array de itens, só que é enchimento opcional, porque as vezes não tem itens pra validar, é comum, não é obrigatório informar, mas os itens precisam ser do tipo OID, beleza. Pode receber também uma mensagem, só uma mensagem customizada, enfim, depois tem que colocar essa validação também, pra validar se realmente tá funcionando, inclusive a gente pode fazer a primaveral validação desse cara aqui, um array type itens OID, então os tipos do array tem que ser do tipo OID, então aqui a gente pega

**[01:44]** o nosso array de itens, posso fazer um for it nele, pra verificar cada item do nosso array, for it, pega os itens, e aqui, eu vou verificar se esse item, ele é do tipo OID, a gente tem o nosso objeto de valor, e nele a gente tem esse método aqui, privado, chamado insert this value, mas se eu passo esse valor no construtor do nosso OID, aí ele valida pra mim, então posso fazer isso aqui ó, pra cada loop, eu faço um new, o OID pega o nosso value object, passando o valor do item, então se o valor não for do tipo OID, ele vai estar no exception, do tipo invert argument exception, perfeito, é o que a gente precisa, então basicamente, ele tá verificando isso, legal?

**[02:41]** Vamos testar esse cara, vamos abrir com o nosso domain validation unit test, vamos criar um novo teste aqui agora, vamos criar aqui um teste, vamos chamar aqui, a show, onShowed, value, array, isOID, então quando o valor não for do tipo objeto de valor OID, ele tem que ser uma exception, beleza, no caso aqui ó, a gente espera, vou copiar aqui pra adiantar, uma invalid argument exception, você importou esse cara aqui pra mim, invalid argument exception, não importou, beleza, espero que seja desse tipo, deixa eu dar um use lá em cima, porque aí fica mais fácil, o que que a gente vai fazer aqui ó, vou pegar com o nosso domain validation, vou chamar o nosso valor que a gente acabou de criar,

**[04:22]** que é o nosso array type itens OID, beleza, então aqui eu vou passar um array com valores inválidos, então aqui eu vou passar uma string, 1, 2, 3, beleza, então ele tem que ser uma exception, exatamente essa exception aqui, então se eu rodo esse teste, passou, agora eu vou fazer o que vai passar, pra gente verificar como a gente tá indo, tá fluindo, agora eu vou passar aqui um valor válido, então eu pego o nosso OID, quero um random, beleza, agora eu tô passando um valor válido, nesse caso, não pode ser uma exception, e aqui só pra ter uma validação, ou seja, uma expectativa, então posso ter uma expect, já falhou aqui, vamos ver por que, eu dei um erro aqui, beleza, então vamos validar o que tá acontecendo, então quando a gente faz um OID random, tem que fazer um caching pra converter esse valor pra string, vou rodar aqui de novo, ainda tá estourando a nossa

**[06:04]** exception, então vamos ver por que tá dando isso, vamos debugar aqui o nosso teste, então a gente tem aqui o item, vou dar um DD nesse cara aqui, só pra ver o que tem nele, rodo o nosso teste de novo, ver se eu não fiz nenhum erro crucial, também tá chegando aqui, vou debugar aqui os nossos itens, beleza, vamos rodar esse teste aqui, ainda tá dando erro ainda, vamos ver nesse importe aqui, vou remover esse cara, e deixo aqui assim, ah tá, na realidade é porque eu deixei o mesmo nome, não, vamos ver qual que tá dando erro aqui na realidade, vamos ver aqui a mensagem de erro, tá certo, tá dando erro nesse cara aqui, porque esse cara aqui não deve dar erro.

**[08:06]** Vamos remover isso aqui pra ver se errou na validação em si ou onde que é, tá dando o mesmo erro, que bizarro, uma coisinha bem simples aqui que tá me pegando, é true to be true, porque o nome é o mesmo né, a questão é tudo é um nome, deixa eu até dar um CTRL Z, porque foi vacilo meu deixar o mesmo nome, outro pass, agora tem que passar, agora passou, começou a debugar lá, chegou aqui no nosso DD, posso até remover esse DD aqui, e agora a gente vai passar, passou, o vacilo é porque realmente deixei o nome duplicado, tava bem claro lá a mensagem, sendo que o valor, ou seja, os dois testes estavam com o valor duplicado.

**[09:21]** Então é isso, então veja que quando eu passo o valor correto, tá passando, então agora a gente tem essa validação e o teste da validação que garante que eu só posso passar valores válidos, se você quer ter mais testes que eu, você pode passar vários testes, eu sou o Aidis, então se eu passo aqui, tá passando, isso é o que a gente precisa e bora continuar.

---

← [Criando os testes da entidade de genre](../m15-genre/f339-m15-a03-criando-os-testes-da-entidade-de-genre.md) · [Usar validação do tipo dos itens do array na entidade](../m15-genre/f339-m15-a05-usar-validacao-do-tipo-dos-itens-do-array-na.md) →
