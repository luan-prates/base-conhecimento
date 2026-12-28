---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 6
titulo: "Converter dados do elasticsearch para um array de entidades"
duracao: "08:21"
status: transcrita
conteudo_id: 11147
video_id: "1a35d2fd-cd70-421a-b9bd-1d0bbe5cae4a"
temas: []
---

# Converter dados do elasticsearch para um array de entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Refactor criar arquivo de configuração do elasticsearch](../m09-infra/f339-m09-a05-refactor-criar-arquivo-de-configuracao-do.md) · [Implementar o método findone do repositório de categoria](../m09-infra/f339-m09-a07-implementar-o-metodo-findone-do-repositorio-de.md) →

## Transcrição

**[00:00]** Embora a gente não tenha um teste para garantir o tipo de dado que a gente está retornando, perceba que o nosso repositório está errado. Por que ele está errado? Ele simplesmente retornou um array. Beleza, ele atendeu o requisito de retorno aqui do nosso findAll. Mas esse array precisa ser um array de categorias. No TypeScript eu podia simplesmente trabalhar com tipos aqui, definir os retornos e estaria tudo certo. Eu falaria exatamente que era um array de categoria. Se eu for PHP, a gente precisa fazer um teste para forçar esse retorno. Daquele jeito aqui está funcionando, mas não está funcionando do jeito que eu queria. Depois a gente vai trabalhar os testes para garantir esse tipo de retorno, para garantir que o dado está sendo retornado realmente do jeito que eu espero. Então vamos continuar trabalhando aqui.

**[00:47]** Então o que a gente tem que fazer? Eu tenho que retornar esse cara aqui sendo um array de categorias, como eu disse. Vamos olhar aqui a nossa estrutura hoje. Vou voltar aqui no nosso web, no nosso findAll, nós temos aqui esses hits, cada hit sendo um registro. Ou seja, um registro aqui, vai até aqui com várias informações dele, aqui já começa outro, aqui já começa outro e assim por diante. Então para me retornar os dados que eu realmente preciso, eu preciso navegar entre esses itens aqui, vir dentro de source, dentro de after, aí dentro de after tem as informações que eu preciso que as informações realmente dos dados.

**[01:34]** Então vamos trabalhar primeiramente nesse ponto. O próprio Larvel tem opções para manipulação de array, para fazer isso um ArrayMap. Eu posso utilizar o próprio ArrayMap do PHP, lá na mesma, eu faço um ArrayMap, o ArrayMap eu chamo a função de callback e no segundo parâmetro, acho que está estranho, poderia ser ao contrário, eu passo o array com os dados. Então onde está o array com os dados? Nós temos o nosso response, dentro de response, response é tudo, então a gente pega o nosso hit, poderia até copiar aqui, hit, hit, hit e dentro de hit nós temos hit de novo. Então beleza, a gente tem esses dados e eu vou chamar esse aqui de item, e aqui nesse cara, o que eu posso fazer?

**[02:26]** Eu posso retornar aqui, eu vou retornar um array mesmo, só para a gente ter alguma coisa, eu vou pegar o item, lembrando que item nesse caso aqui, é, ou seja, o item é cada itemzinho desse aqui. Então eu vou retornar apenas o que está dentro de source, after, eu já posso ir com o retorno direto, eu retorno um item, retorno o nosso underscore source, after, vamos ver se essa lógica deu certo, eu atualizo, aqui, aqui, ah, eu falto para regressar na variação, mas de por exemplo, response, result, items, olha só, a gente já tornou um array com os valores.

**[03:21]** Agora o que eu preciso fazer? Eu preciso converter cada item desse aqui, numa entidade, então aqui dentro, como a gente já tem todas as informações da entidade que eu preciso, eu posso simplesmente, fazer isso aqui, vou armazenar isso aqui, dar uma variável data, lembrando que depois eu vou retornar isso aqui, não se preocupe, são os dados do item em si, agora eu retorno aqui um new, até agora, vamos criar uma nova entidade, e aqui a gente passa as informações, então no name, eu vou passar esse data na posição name, o próximo, é o nosso id, vamos fazer aqui um new, o id, já que a gente tem o valor do id, então eu pego o nosso data, na posição id, o próximo que eu preciso passar é a nossa description, então description, eu pego o nosso data, na posição description, lembrando que esse description, ele pode ser no description, vamos usar esse no operator, e o próximo é o nosso isActive, onde eu passo, vou botar um bool aqui, para fazer um caching dele, e eu pego o nosso, como é que eu faço, eu faço um newDateTime, passando aqui o nosso data, vamos ver se isso aqui

**[05:13]** deu certo, vou ver o que eu entendi errado aqui, estou usando um erro ali, ah, porque aqui, voltou a falar que é o id, id recebendo o id, tá certo, deixa eu ver por que, ah porque o id, ele é do nosso ValueObject, provavelmente eu importei do lugar errado, ou nem importei, é isso, nem importei, então aqui ó, importa o nosso ValueObject, o objeto de valor, e perfeito, bota que atualizo, porque, deixa eu dar um dd nesse items, tá certinho, ele retorna certo, só que aqui, ele está dizendo response, aí a gente tem um array com as entidades, que é o que realmente precisa, mas perceba que o nosso dd funcionou, e só para zerar isso aqui, o que eu posso fazer, eu vou criar aqui um método privado, já que eu vou utilizar apenas aqui, private function, chamar create, porque esse mesmo processo que eu estou fazendo aqui, esse newCategory, ou seja, eu vou fazer tanto nesse método quanto nesse cá também, no findOne, eu faço createEntity, eu poderia talvez trabalhar com o FactorMethod, ou uns patterns, para fazer isso, eu vou receber um array de dados, e eu vou retornar uma categoria, qual que é a ideia, esse new aqui ó, eu jogo ele

**[07:00]** para cá, vejando que o processo de factor é interessante, para a gente poder fazer tudo uma vez, vai fazendo passo a passo, eu recebo o data aqui, e retorno um newCategory, e aqui ó, eu simplesmente faço isso aqui ó, então faço um this, return, this, createEntity, retornando aqui esses dados, maravilha, e como a gente simplificou tudo isso daqui, eu posso, simplesmente ó, criar uma newFunction, faço um afn, nem precisa fazer esse return nem nada, e eu faço isso, só que a gente matou tudo em calinha, muito bom, ainda posso deixar assim ó, só para ficar mais visualmente melhor de ver, perfeito, eu posso deixar uma aqui de records, agora está retornando uma rede de categorias, é apenas um refactor, e voilá, está funcionando normalmente, e ficou bem interessante, agora o nosso método realmente retorna aquilo que tem que retornar, então é isso aí, e bora para a nossa próxima aula.

---

← [Refactor criar arquivo de configuração do elasticsearch](../m09-infra/f339-m09-a05-refactor-criar-arquivo-de-configuracao-do.md) · [Implementar o método findone do repositório de categoria](../m09-infra/f339-m09-a07-implementar-o-metodo-findone-do-repositorio-de.md) →
