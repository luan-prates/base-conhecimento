---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Ajustes Gerais"
aula: 3
titulo: "Métodos helper para leitura de valores do resultset"
duracao: "06:34"
status: transcrita
conteudo_id: 13437
video_id: "3d0424f3-c123-4078-a3c7-6808e8953014"
temas: []
---

# Métodos helper para leitura de valores do resultset

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Ajustes Gerais](f335-m17-ajustes-gerais.md)

← [Corrigindo problema de coluna json no mysql e h2](../m17-ajustes-gerais/f335-m17-a02-corrigindo-problema-de-coluna-json-no-mysql-e-h2.md) · [Criando endpoint e caso de uso de atualizar billing address da account](../m17-ajustes-gerais/f335-m17-a04-criando-endpoint-e-caso-de-uso-de-atualizar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, aproveitando que a gente está nessa onda de ajustes gerais, né, que eu até renomei o nome do módulo porque era pra gente já ir pro módulo de Identity Provider, mas não tem problema, né, já que a gente está nessa onda, tem uma mudança que a gente pode fazer, que é bastante interessante, que nos permite ter menos problemas, que é justamente criar um helperzinho pra justamente fazer isso aqui, né, um helperzinho pra leitura de valores aqui do ResultSet. Então, o que a gente vai fazer? Aqui no Utils eu vou criar um carinha novo chamado jdbc-utils, que ele vai facilitar... ele até poderia estar aqui dentro do jdbc, tá?

**[01:03]** Como a gente já tem aqui a parte de Utils, na verdade vamos fazer o seguinte, eu vou mover ele pro jdbc, e esse http-client a gente poderia mover pra dentro aqui de gateway-clients, tá? Não sei se ele está sendo usado em algum lugar, acho que ele nem está sendo usado ainda não, então a gente aproveita e põe aqui, e aí já mata esse Utils aqui, beleza. Então, o que a gente vai fazer aqui nesse jdbc-utils? Primeiro, marcado como final, e construtor privado pra ninguém entender dele, public static, a gente vai colocar aqui instant, getInstant, e aí vai ter basicamente ResultSet, rs, e string prop.

**[01:56]** E a gente vai basicamente chamar rs.getObject, e ele pode lançar, esse aqui é Deception, vou continuar lançando, não tem problema. Só que tem um pequeno detalhe aqui, que é o seguinte, vamos fazer uma programação mais segura, então if prop == nulo, ou prop == isBlank, ou rs == nulo, a gente já vai retornar nulo aqui, então já é uma medida de segurança.

**[02:44]** Depois, a gente vai obter, na verdade, esse cara, e nem vamos utilizar assim, vamos utilizar, prop.getTimeStamp.toInstant, e dar um, ou melhor, esse cara pode ser nulo, então var ts if ts == nulo, return nulo, senão ts.toInstant. Então, dessa maneira, a gente cria esse helperzinho que já converte pra instant.

**[03:36]** Aquele getObjectInstant, ele não funciona direito pra todas as bases. E aqui a gente vai criar um outro que é localDate, então getLocalDate, que é basicamente a mesma coisa, a única que muda aqui, que não é getTimeStamp, é getDate, e aí a gente, toLocalDate. E aí esses aqui, isso já é suficiente. Então, se prop == nulo, ou forBlank, ou rs == nulo, ele já retorna. E aqui, por exemplo, a gente chama jdbcUtils.getInstant, passando rs e passando o eventDate.

**[04:25]** E aí a gente até pode reutilizar esse cara em vários outros lugares. Aqui, account jdbc, com certeza a gente também deve ter aqui. Aqui a gente tem string, account, nossa, a gente nem tem datas aqui, né? Então aqui temos getString, e aqui não temos nenhuma modificação no plano. No plano a gente tem 1, 2, 3, inclusive. 1, 2, 3.

**[05:14]** E na subscript a gente também tem. A gente tem aqui, passando esse cara. E a gente tem aqui, aqui e aqui, inclusive. getLocalDate, doi, e aqui é createDate e updateDate. Show de bola, hein? Vamos mudar todos os testes? Vamos mudar todos os testes para garantir que está tudo passando.

**[06:06]** Boa! Excelente! Então todos os nossos testes estão passando corretamente, o que significa que é ótimo e agora a gente está mais safe aqui nessas conversões de datas que podem apresentar esses problemas aí. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Corrigindo problema de coluna json no mysql e h2](../m17-ajustes-gerais/f335-m17-a02-corrigindo-problema-de-coluna-json-no-mysql-e-h2.md) · [Criando endpoint e caso de uso de atualizar billing address da account](../m17-ajustes-gerais/f335-m17-a04-criando-endpoint-e-caso-de-uso-de-atualizar.md) →
