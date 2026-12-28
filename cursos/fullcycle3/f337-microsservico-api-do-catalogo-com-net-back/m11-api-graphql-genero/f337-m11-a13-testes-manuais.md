---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 13
titulo: "Testes manuais"
duracao: "03:19"
status: transcrita
conteudo_id: 12330
video_id: "898c0d8a-a27b-4f55-baa9-e7074d832002"
temas: []
---

# Testes manuais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Implementação da query GetGenresById](../m11-api-graphql-genero/f337-m11-a12-implementacao-da-query-getgenresbyid.md) · [Introdução](../m12-kafka-consumer-generico/f337-m12-a01-introducao.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E para nós finalizarmos esse módulo, nós podemos executar alguns testes manuais no nosso ambiente sandbox. Então, eu já tenho aqui uma query preparada para nós testarmos a busca de gêneros, de acordo com termos específicos, compaginação e assim por diante. Aqui eu projetei todos os campos, todas as propriedades que nós temos, para que a gente verifique se tudo está funcionando. Então, eu vou rodar aqui. Primeiro, eu estou obtendo todos os gêneros que foram cadastrados, então é por isso que eu coloquei search e sort como sendo vazios. Na verdade, o sort não vai fazer diferença aqui, mas o sort sendo vazio significa que nós queremos obter todos os registros. Eu cadastrei brevemente action e comedy, então são os dois registros que nós temos. Se eu colocar aqui em search action, nós vamos obter action.

**[00:56]** Se eu colocar aqui, por exemplo, paginação, se eu colocar aqui page 1 e per page 1 também, nós teremos o seguinte. Nós vamos ter o mesmo resultado, claro. Porém, se eu colocar aqui pagina 2, nós esperamos que não seja retornado nada. Se eu remover aqui o action, nós teremos somente um registro. Nós temos aqui um total de dois registros, que deram match com essa busca. Porém, como nós estamos aqui na pagina 2, nós recebemos somente um registro, que é o de comedy. Se eu colocar aqui pagina 1, eu vou receber somente de action. Nós podemos também ordenar, então deixa eu verificar aqui. Vou colocar per page 2, para nós verificarmos os registros. Nós temos aqui primeiro action e comedy. Eu posso colocar aqui o sort como sendo no campo name, porém eu posso especificar um direction aqui, que pode ser descendente.

**[01:49]** Então, se eu colocar descendente, nós vamos receber primeiro o comedy e depois o action. Beleza, nós podemos aqui testar outros campos, mas eu acho que já está tudo certo, já deu para nós exemplificarmos e verificarmos que a integração está funcionando corretamente para a busca de gênero. Nós temos também agora um teste para a busca pelo ID. Então, eu vou remover aqui e vou fazer essa busca. Então, eu já coloquei aqui, por exemplo, o ID do comedy, ou melhor, o ID do action e depois o ID do comedy. Então, vamos verificar. Eu vou rodar aqui e aqui eu obtenho action e obtenho comedy. Se eu colocar aqui um ID que não existe, por exemplo, colocar aqui um 8 no final, eu vou obter o gênero I1 sendo igual a NULL e o outro gênero eu obtenho a resposta de acordo com o que nós cadastramos.

**[02:41]** Então, tudo está funcionando conforme nós esperamos. O único ponto de atenção é o seguinte, caso você rode aí na sua máquina e não esteja funcionando, é porque em uma das aulas, se eu não me engano, eu alterei aqui networks, eu alterei a sintaxe como nós estávamos declarando as nossas redes. Porém, dessa forma como eu declarei, é preciso colocá-la explícita aqui nos nossos containers. Então, eu precisei colocar aqui networks e referenciar catalog API e networks e referenciar também catalog API no Elasticsearch, certo? Então, é isso. Dessa forma nós finalizamos mais um dos nossos módulos. Eu espero que você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Implementação da query GetGenresById](../m11-api-graphql-genero/f337-m11-a12-implementacao-da-query-getgenresbyid.md) · [Introdução](../m12-kafka-consumer-generico/f337-m12-a01-introducao.md) →
