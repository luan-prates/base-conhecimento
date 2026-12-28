---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 13
titulo: "Criando teste para a entidade adicionar e remover categorias"
duracao: "06:34"
status: transcrita
conteudo_id: 11429
video_id: "f1970b0a-294d-4fa2-b086-1e960c66ecb9"
temas: []
---

# Criando teste para a entidade adicionar e remover categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criar um abstract base repository](../m15-genre/f339-m15-a12-criar-um-abstract-base-repository.md) · [Criando teste de integração de genre](../m15-genre/f339-m15-a14-criando-teste-de-integracao-de-genre.md) →

## Transcrição

**[00:00]** vamos agora então trabalhar naquela nossa cobertura de testes porque se eu vou do meus testes aqui agora PHP Artisan, Test ou Composer Test veja que a cobertura veja que esse cara aqui ó, nossa entidade General não tem uma cobertura de 100% isso é algo que a gente precisa trabalhar, então vamos trabalhar nele por que não tem? porque a gente não testou aqui ó, o nosso Add Category e o nosso Remove Category para verificar se realmente os comportamentos desse método são ok algo bem importante que realmente passou batido então abrimos aqui o nosso teste, General, Unit, teste e vamos trabalhar nesse cara, então o que a gente vai fazer?

**[00:49]** vou copiar qualquer um aqui, deixa eu fazer do zero marquei o de Edge, e é só então nesse Add Category vamos pegar a nossa entidade, primeiramente vamos ver se não tem nenhuma categoria então, expect, e a gente pega aqui o nosso General como a gente testou ele mesmo? o General mesmo, um General Categories, Ids, Categories, Ids Sub, Await e eu vou fazer uma outra verificação, onde eu vou verificar se a quantidade é igual a zero se a quantidade é de full o B, nesse caso aqui é igual a zero se eu rodei esse teste aqui em especifico passou, erros de outras implementações beleza, então está passando, vamos tentar aqui de novo beleza, está passando, é isso que a gente precisa está sendo um Array, embora esse Array que eu nem precise, que a gente faz essa verificação lá em cima nas propriedades, onde eu garanto que o valor é um Array aqui, olha aqui o Array, deixa eu ver aqui se não tem, eu tenho que fazer refatorar, mas já está aqui estou tranquilo então agora vamos adicionar uma categoria

**[02:31]** vamos criar aqui um Id vamos de categoria, Id, apenas uma, tanto faz, a quantidade categoria Id, então ele pega o nosso objeto de valor random, e criamos um Id aqui vou usar um Cache, para converter esse cara para String perfeito, então agora a gente pega nosso General General, Hatch, categoria volta o complete, não está me ajudando aqui? Hatch, categoria e eu passo esse categoria, Id ele faz todas as validações porque aqui a gente tem o Validate, que vai fazer as validações beleza tanto é que se eu passo para o 3D Vision Test, para verificar se eu passo um valor em Valid, ele vai validar?

**[03:23]** sim, porque aqui está chamando o Validate beleza então o que a gente pode fazer agora então? verificar, fazer a mesma verificação depois que eu adicionei, porque agora eu espero que esse valor seja igual a 1, não igual a 0 adicionei uma categoria Alt J, rodei, passou, perfeito a gente testou o nosso Edge então agora vamos testar o nosso Remove remove eu poderia até adicionar duas aqui, tanto faz então eu vou esperar inicialmente seja 0 beleza aí eu vou adicionar 1 não tem essa verificação, mas eu posso remover que eu já verifiquei isso lá em cima e uma vez que eu adicionei eu também poderia criar uma categoria, ou seja eu posso criar um novo aqui, diferente este teste eu vou usar um Genre, Recebe New Genre aqui eu passo informações obrigatórias então o Name vai ser Teste e Categories ID eu passo de novo categoria ID, então eu vou passar esse valor aqui beleza então o valor tem que ser 1 e depois que eu remover vou pegar nosso Genre aqui, faço um Genre Genre, Remove qual que é o nome que a gente deixou aqui agora

**[05:04]** depois que eu remover a categoria, passando a ID da categoria que é para remover, que é justamente aquela que a gente adicionou lá em cima essa quantidade aqui tem que passar a ser 0 beleza é isso, vamos rodar esse teste aqui já falhou o valor é 0, mas retornou 1 vou desentender mas retornou 1, então não removeu olha só, será que a gente pegou um bug na nossa entidade? bem importante vou deixar só aquela seção de cima a de cima não está passando olha só que interessante porque eu estou pegando de Disgenera e eu tenho que pegar a desse Genre que eu criei um objeto local rodar aqui de novo, está passando a nossa entidade está perfeita, só estava faltando o teste e agora para encerrar, vou rodar aqui de novo e ver como é que ele teste é isso aí, e agora está com 100%

---

← [Criar um abstract base repository](../m15-genre/f339-m15-a12-criar-um-abstract-base-repository.md) · [Criando teste de integração de genre](../m15-genre/f339-m15-a14-criando-teste-de-integracao-de-genre.md) →
