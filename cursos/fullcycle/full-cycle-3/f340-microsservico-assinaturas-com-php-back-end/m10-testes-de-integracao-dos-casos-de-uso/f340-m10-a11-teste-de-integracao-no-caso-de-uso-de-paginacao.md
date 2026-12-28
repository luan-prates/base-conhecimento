---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 11
titulo: "Teste de integração no caso de uso de paginação testar tipo"
duracao: "06:35"
status: transcrita
conteudo_id: 13268
video_id: "464e2617-a21a-49f7-a9b6-61c3fd020e58"
temas: []
---

# Teste de integração no caso de uso de paginação testar tipo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de paginação](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a10-teste-de-integracao-no-caso-de-uso-de-paginacao.md) · [Teste de integração no caso de uso de paginação testar filtros](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a12-teste-de-integracao-no-caso-de-uso-de-paginacao.md) →

## Transcrição

**[00:00]** então agora a gente vai converter cada item ali, ou seja, cada item desse daqui por enquanto esta declarado, mas a gente vai converter eles para Output Plane de Tiou, nosso itens esse arrow function, que nesse caso é um botão legal, porque aqui já entrou um caso um pouco mais complexo, a gente pode fazer assim eu faço um return new Output Plane de Tiou, onde eu pego esse cara aqui que eu vou chamar de STD Class, porque é um tipo STD Class mesmo e aqui a gente passa os valores, no nosso Output eu passo um ID, recebe STD Class ID NAME e DESCRIPTION, beleza, então aqui está feito, temos aqui nossos itens convertidos e aí para ter uma refutação, o que a gente poderia fazer, para esse método não ficar tão grande a gente poderia fazer isso aqui, Private Function Convert STD Class In Class Tiou, e Tiou eu retorno um Array, eu vou ter que comentar aqui que esse é um Array esse cara aqui é um Array de Output Tiou, beleza, aí eu pego essa função

**[01:51]** que essa lógica que a gente fez para cá e o que eu preciso aqui, vou precisar destes itens este é o nosso Array de itens que pode ser vazio, vou evitar erros aqui, e aqui eu dou um Return pronto, só isolar essa lógica para cá e aqui eu dou uma simplificada, eu faço um X Convert como a gente deixou aqui, STD Class Tiou, passa nossos Response Itens, maravilha ficou bem mais enxuto, estratégia de Refactor, só para ver se não quebrou nada, tudo ok e agora eu posso ir aqui no nosso teste, e verificar o item por item, exatamente como a gente fez aqui exatamente essa mesma lógica, vou até pegar daqui, vou acessar o Remap, pegar cada item retornado verificar se ele é um de Tiou certo vou chamar de Int Tiou STD Tiou eu verifico se ele é desse tipo aqui, valido aqui, se cada item retornado bateu, então veja que a conversão aconteceu com maestria

**[03:45]** e agora a gente pode testar os demais cenários, por exemplo, ele fica aqui e agora eu verifico, por exemplo, se os Itens retornados, são COUNT COUNT Itens, SUB, esse valor é igual ao valor de FULL, de 15 por exemplo, mais que eu tenha 100 registros, tem que retornar apenas 15, então está retornando certinho o que mais que a gente poderia verificar ali, eu posso verificar se as demais informações são dadas na paginação por exemplo, verificar aqui, o nosso response total, se não me engano é total, ou de Tiou ali, se não for a gente já corrige o total tem que ser 50 vamos ver se é isso, se não for já dá um erro aqui, beleza, então veja, tem um total de 50 registros se você quiser dar um dd nesse response aqui, só para pegar tudo que a gente tem ou se basear no próprio de Tiou, está na mesa então tem todas as informações que a gente tem, posso pegar aqui o total, o last page, posso verificar todas as informações last page last page é igual a 4 é a última página 4, o first page 1, next page 2

**[05:31]** first page é igual a 1, depois a gente tem que testar um cenário onde não tem registros o next page o next page é 2, já que eu estou na página 1 e o previous page e no vamos ver aqui o nosso dump e ali tem todas as versões lembrando que tem todas as versões para a primeira página, para a gente testar cenários para a segunda página e páginas que não tem registros enfim, então aqui já está criado com sucesso o nosso teste onde retorna os registros com paginação está tudo dentro do esperado então é isso aí, e bora continuar

---

← [Teste de integração no caso de uso de paginação](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a10-teste-de-integracao-no-caso-de-uso-de-paginacao.md) · [Teste de integração no caso de uso de paginação testar filtros](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a12-teste-de-integracao-no-caso-de-uso-de-paginacao.md) →
