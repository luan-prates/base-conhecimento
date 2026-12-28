---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 5
titulo: "Teste de integração no caso de uso de deletar um plano validar o not found exception"
duracao: "04:27"
status: transcrita
conteudo_id: 13262
video_id: "5efe2d21-d7ab-4eb4-83e8-895cd25f4017"
temas: []
---

# Teste de integração no caso de uso de deletar um plano validar o not found exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de deletar um plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a04-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) · [Teste de integração no caso de uso de editar plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a06-teste-de-integracao-no-caso-de-uso-de-editar-plano.md) →

## Transcrição

**[00:00]** Então, continuando aqui, a gente tem que validar agora porque que não está estourando a nossa exception, quando não encontra a entidade. Então vamos lá. Eu vou abrir aqui a nossa implementação real, o command.py, o nosso plan repositor. Beleza. Vamos aqui no nosso delete, para ver qual que está sendo a dinâmica dele. Então perceba, quando não encontra, a estratégia que a gente adotou é não estourar a exception. Obviamente, eu podia utilizar aquele find or fail, aí ele estouraria uma exception do próprio ORM, que não estaria errado, mas também não seria uma exceção específica. Certo? Então o que eu vou fazer?

**[00:46]** Eu entendo que retorno é falso, é para estourar uma exceção. Então aqui, veja que ele não está estourando uma exceção, então a gente tem que validar isso. Por ora, a minha ideia é fazer esse teste aqui falhar. Certo? Eu vou colocar um on aqui, para rodar apenas este cara. E vamos ver. Ele está passando. Ele está passando porque segundo ele, está estourando essa exception. Então, eu vou tirar essa clause aqui. E... Tem aqui um plain not found.

**[01:31]** Veja que está estourando uma exception. Vamos entender porque está estourando essa exception. Deixa eu ver o meu delete aqui. Vou fazer de novo. Fazendo um byte. Ok. Realmente está estourando a exception. Aqui vamos ver, está chamando o lugar certinho. Se eu conferir de novo, qual foi a exception que estourou? Está estourando a nossa ant not found exception. Pode entender porque realmente está estourando essa exceção. Porque... Para validar aqui, por enquanto, o que a gente vai fazer? Eu posso enfiar um try catch.

**[02:18]** Vou colocar um try catch aqui. Executa isso. E aqui eu vou simplesmente, vou deixar essa exceção estourar. Mas... Eu quero validar essa exceção. E... Para ver de onde está vindo ela. Está vindo aqui antes. Mas olha só, o grande ponto. Porque lá no nosso findById. Veja que eu já utilizei ele. E no findById, olha aqui no nosso repository. Então, findById. Aqui. Ele já estoura essa exception.

**[03:04]** Então ele já implementou isso para a gente. Então está ok. Porque indiretamente, como a gente já utilizou o findById aqui antes. Está feito. Eu poderia não utilizar esse cara, se eu quisesse. Aí por exemplo, seria uma outra estratégia. Aí eu não utilizaria ele. Ok. Aí eu teria que criar minha entidade. A partir do id. E dos valores e tudo mais. Só que assim já funcionou. Então ele já, indiretamente. Sem a necessidade de ter que re-implementar o nosso TrueException. Ele já fez isso. Então aqui eu estou tranquilo em relação a isso. Então nem precisei interceptar isso no UseCase. Minha ideia era justamente interceptar aqui no UseCase. Mas assim, para ser sincero, ficou até melhor. Certo.

**[03:49]** Então deixa aqui o nosso UseCase bonitinho. E está tudo certo. Beleza. Então aqui está tudo ok. Só para finalizar aqui. Nesse cara aqui também. Eu vou fazer aqui o response. Vou pegar aqui. Ele tem, como o Ditto de saída. Ele tem um deleted. Eu vou verificar se esse valor é true. Vou fazer mais uma inserção. Vou rodar aqui de novo. Todos os testes devem passar. E está com o comportamento exatamente como deve ser. Obrigado.

---

← [Teste de integração no caso de uso de deletar um plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a04-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) · [Teste de integração no caso de uso de editar plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a06-teste-de-integracao-no-caso-de-uso-de-editar-plano.md) →
