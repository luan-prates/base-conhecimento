---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 6
titulo: "Refatorando teste com mock da entidade"
duracao: "05:15"
status: transcrita
conteudo_id: 12790
video_id: "98e6caee-1308-4af0-8b05-2ccc498ddc80"
temas: []
---

# Refatorando teste com mock da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Refatorando teste com mock](../m07-camada-de-aplicacao-do-plano/f340-m07-a05-refatorando-teste-com-mock.md) · [Refatoração criando o dto a partir da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a07-refatoracao-criando-o-dto-a-partir-da-entidade.md) →

## Transcrição

**[00:00]** O que a gente pode fazer aqui também, que é bem interessante e importante, veja aqui que eu estou dando um nil no pleno, beleza, aqui já funcionou certinho, a gente já deixou o nosso teste em chute, porém, fazendo isso aqui, eu estou testando indiretamente o conteúdo de outro domínio, de outra camada, então já deixa de começar a ferir um pouco os princípios aqui do teste em unity, então o que a gente pode fazer, eu vou criar um cara chamado mochEntity, chamada de mochPlan mesmo, ou entityPlan, whatever ou não, então eu vou criar essa variável aqui, e nela eu vou criar um moch também, então eu vou mocar essa entidade, então mochEntityPlan, recebe mocker, aqui no nosso mocker eu vou mocar a nossa entidadePlan, beleza, aqui como não é interface, eu tenho que passar os valores, passar um array, existe outras formas de fazer isso, mas essa que é a mais comum, a ordem aqui tem que ser seguida a risco, então nome, description e id, beleza, vamos passar aqui o nome, description e id, e eu preciso do id também, o id aqui eu tenho que passar um valor pra ele, deixa eu gerar aqui um id, então vou pegar aquele nosso objeto de valor, o id, random, vou gerar aqui um id, beleza, vou até jogar isso aqui pra uma variável,

**[01:54]** pra ficar mais organizado, chamada de idEntityPlan, deixa o nome bem claro, idEntityPlan, beleza, então eu criei o nosso id, passo ele aqui também, então a gente já tem o nosso mocker, eu vou deixar ele dar um erro aqui só pra gente entender, o nosso return vai retornar um mocker, então veja não, criou um nil de novo, ele vai dar um erro aqui, porque aqui eu estou chamando esse método id, que não existe, então vai dar um erro, vamos ver se vai acontecer, olha só, o argumento 3 precisa ser do tipo id, beleza, aqui ó, beleza, deu um outro erro na verdade, então passa simplesmente sim, não faça o cast, ver se isso vai dar certo, aí agora sim, está dando um erro, falando que tentou chamar o método id e esse método id não existe, como a gente faz ele?

**[03:05]** a gente já viu como faz isso, bem simples, a gente vem aqui ó, implementa, show, return, save, eu poderia até verificar se chamou esse método uma vez, aí fica ao seu critério fazer isso ou não, igual a gente fez ele, basta passar o times aqui, bonitinho, então recebe id, aí eu passo lá esse id and return, vou deixar isolado aqui, acho que fica mais interessante assim ó, beleza, o id e retorna, aqui ele vai retornar o próprio id, só que ele vai retornar esse id no string, eu faço um string com id, e aqui eu consegui agora inclusive verificar se esse valor é igual a este valor aqui, o id bate agora, vou botar aqui, vamos ver, maravilha, olha só, já passou, e aqui eu consigo refatorar essa exceção, to be, ele precisa ser igual a este id, para verificar se está retornando o id correto, porque deixei que estava ali até então, deixa eu voltar aqui, deixa eu deixar do jeito que estava antes, se eu vir aqui agora e retornar aqui, basta chamar o plan para continuar passando, vou retornar aqui um id qualquer, e continuar passando, porque eu não validei o tipo de retorno do id, agora tem que falhar, aliás tem que passar né, mas agora aqui na exceção eu faço um to be, e valido o retorno também, agora vai falhar, tem que falhar mesmo, olha

**[04:51]** só, eu espero isso, mas retornou isso, aí eu venho aqui e deixo a implementação correta, então veja que o nosso teste garantiu exatamente cada peculiaridade dessa implementação, e com isso a gente segue com consciência tranquila, é isso aí, e bora continuar.

---

← [Refatorando teste com mock](../m07-camada-de-aplicacao-do-plano/f340-m07-a05-refatorando-teste-com-mock.md) · [Refatoração criando o dto a partir da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a07-refatoracao-criando-o-dto-a-partir-da-entidade.md) →
