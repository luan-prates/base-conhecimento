---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 12
titulo: "Teste de integração no caso de uso de paginação testar filtros"
duracao: "05:56"
status: transcrita
conteudo_id: 13269
video_id: "a73d0460-3d59-468d-b7dc-699ecf87319f"
temas: []
---

# Teste de integração no caso de uso de paginação testar filtros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de paginação testar tipo](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a11-teste-de-integracao-no-caso-de-uso-de-paginacao.md) · [Teste de integração no caso de uso recuperar único plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a13-teste-de-integracao-no-caso-de-uso-recuperar.md) →

## Transcrição

**[00:00]** Continuando, agora a gente vai fazer os nossos próximos testes Vou testar agora na página 2 Tem várias coisas que a gente pode testar É importante ter os testes com números diferentes, se não vai dar erro difícil de pegar Vou criar novamente 50 registros E agora nesse input aqui, eu vejo que eu posso passar filtro, página, total Tem vários parâmetros que eu posso combinar Vou passar apenas o page 2 Essas outras informações eu posso até remover elas, que eu já validei em cima Então Response Items tem que ser 15 ainda Então 15 na primeira, mais 15 na segunda e ainda tem o total ainda Na terceira página, aí já mudaria O S-Page Beleza O First Page continua 1, o Next Page Agora é 3 E o Previous Page não é NULL O Previous Page tem que ser agora 1 Isso que eu vou remover E vamos ver se isso aqui passa de primeira Passou Então no caso a gente testou com um page 2 Podia passar um page 3 e por aí vai, mas a gente já viu que funcionou Nesse segundo cenário agora, o que eu vou validar?

**[01:36]** Eu vou passar agora, deixar o page exatamente como está Mas eu vou passar agora um filter, por exemplo Filter chamado PlanFilter Então aqui eu vou criar Mais 50 planos com o nome de PlanFilter Beleza, então vai retornar apenas 50, o total agora vai ser 50 Aliás, vamos mudar a história, 25 E 25, eu tenho um total de 50 Na primeira página vai retornar 15 Na segunda página vai retornar apenas o restante, no caso 10 O total aqui agora tem que ser 25 O Last Page é 2 Primeira página 1, Next Page 2 Previous Page tem que ser NULL Vamos ver se eu passo de primeira Vamos ver aqui Esse teste com esse nome já existe Importante, está vendo?

**[02:52]** Filter Beleza, então vamos ver Passou, maravilha, então vejo que o filtro passou Obviamente aqui você pode ir testando vários cenários Eu não vou passar o filtro Eu poderia obviamente ter um teste onde eu combinaria todos os planos Então vejo que a infinidade de possibilidades aqui é quase que limitada Agora eu vou passar aqui com um Total Per Page Eu vou falar que vai ter um total de 20 itens por página Então eu vou criar aqui 60 Então a quantidade aqui tem que ser 20, não mais 15 O total agora tem que ser 60 A última página 3 Primeira página 1, Next Page 2, Previous Page NULL Passou, muito bom E aí você pode testar agora, já testou o filtro O Total Per Page que a gente acabou de testar Então com isso a gente testou, mesmo que individualmente Todos os nossos parâmetros, então com isso a gente conseguiu Cercar aqui e validar o nosso Result Só para finalizar, eu vou fazer agora um cenário onde não tem registro Não preciso que eu esqueça, e a gente quiser esse cara aqui

**[04:32]** For Get Plans, Originate Empty, beleza, então não vou criar nenhum registro O meu input que eu posso passar vazio O total que tem que ser 0, não tem que falar na exceção 0 também, Next Page NULL Beleza, o First Page, NULL também Next Page Também vai ser NULL Vai retornar 1, não sei, a gente vai ver agora Se tem erro a gente corrige Vamos ver Esse cara aqui, o Last Page Não tem problema, podia ter retornado 1 Vamos ver se esse deu certo E vamos ver para o próximo Praticamente é isso, enquanto não tem resultados O total de itens aqui é 0, tem que ser mesmo O Total também é 0, o Last Page 1 First Page NULL, Next Page NULL E a página anterior, então está tudo certo Obrigado

---

← [Teste de integração no caso de uso de paginação testar tipo](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a11-teste-de-integracao-no-caso-de-uso-de-paginacao.md) · [Teste de integração no caso de uso recuperar único plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a13-teste-de-integracao-no-caso-de-uso-recuperar.md) →
