---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 9
titulo: "Teste de integração no caso de uso de retornar todos os planos"
duracao: "08:13"
status: transcrita
conteudo_id: 13266
video_id: "bc05c65b-1869-490b-ba7e-86c95176733b"
temas: []
---

# Teste de integração no caso de uso de retornar todos os planos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de editar plano validar exception not found](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a08-teste-de-integracao-no-caso-de-uso-de-editar.md) · [Teste de integração no caso de uso de paginação](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a10-teste-de-integracao-no-caso-de-uso-de-paginacao.md) →

## Transcrição

**[00:00]** Continuando, então agora vamos para o nosso próximo use case, o nosso próximo use case aqui ó, é o de Define All Plans, beleza, esse aqui tem um nível de complexidade um pouco maior, vai ser mais interessante de trabalhar nele, lá, Define All, tem a chamada de Defined Paginate também, enfim, vamos criar aqui manualmente mesmo, use case, nosso Define All, teste, ok, vou só copiar aqui do outro, esse hook, o mais fácil, esse before each, então aqui a gente vai utilizar o nosso Define All Plans Use Case, o que importa é essa interface, ok, também podemos usar o nosso teste, então teste, all plans, vou criar aqui alguns registros, então pego aqui um model, no caso é o plano, nomeio aqui para model, eu faço um model, depois a gente tem que fazer um empty também, para verificar

**[01:41]** o comportamento, é importante isso, porque por exemplo, quando eu tenho registros retorno ok, e quando eu não tenho registros, o que que acontece, eu faço um factor, vou criar aqui uns logos sem registros, great, maravilha, a gente tem 100 registros aqui para brincar, tá aqui bonitinho, ok, aqui não tem que instalar não exception, nenhum cenário, faz muito sentido, response, use case, execute, aqui no execute a gente pode passar alguns parâmetros, então a gente poderia, poder lidar com filtro, com ordem, etc, esse execute aqui eu vejo que é mais tranquilo, vamos sacar as new, input, find, all plans show, aqui eu posso passar esses parâmetros, ou não, por enquanto eu não vou passar nada, só vou passar nosso show aqui para não dar nenhum erro, e aqui no response eu vou validar o return, expect, isso daqui, to be instance of, que no caso é um output, vejo que ele retorna um output all plans show, certo, nesse all plans show a gente tem todas as informações, os itens e o total. A gente não tem um bit show aqui, estou vendo agora que um use case, a gente

**[03:38]** no final implementou um use case para paginação, faltou, enfim, essa é a importância do teste, depois que a gente pegou algo aqui que não foi implementado, a gente pode implementar depois, ok, aqui é o que retorna todos os registros, então vou criar menos registros aqui, já vai retornar todos, num paginate, show return all plans, vamos rodar esse cara aqui, agora que vai rodar o nosso find all, beleza, a saída aqui está certinha, e agora a gente pode validar as informações que ele está retornando, expect, aí eu verifico o response items, não é possível verificar se é um array, porque o próprio bit show já vai garantir isso, mas eu posso, poderia verificar cada item, verificar se cada item que está retornando é um bit show, porque aqui a gente faz um array map para converter para um output bit show, para ter um padrão bem rigoroso do tipo de retorno, eu posso aqui, um array map, por exemplo, verificar item por item, certo, verificar se eu uso 10 itens, por ora, vou usar aqui o nosso count, e falar que tem que ser igual a 10, já deve passar, depois a gente faz um teste mais rigoroso de cada item, opa, o valor é count mesmo, deixa eu ver aqui, é total, vamos ver, muito bom, passou, vamos para o nosso segundo caso

**[05:20]** aqui, onde eu vou pegar item por item, vamos fazer um array map, então vou pegar cada item aqui, e verificar se ele é uma instância desse bit show, ele já completou o que a gente já fez esse teste antes, em outros cenários ali, basicamente estou pegando os 10 itens, e verificando se esses 10 itens, cada um item, ele fica convertido para uma instância desse cara aqui, a gente tem várias acertações, 10 acertações, então beleza, com isso a gente finaliza esse cara, ele é bem simples, só para encerra-lo aqui, eu vou fazer um cenário onde a gente não tem vazio, ou seja, a gente não tem registros, então nesse segundo cenário aqui, eu não vou, beleza, vamos ver aqui, não tem registros, eu verifico se o retorno é ok, a quantidade que tem que ser zero, e aqui nem vai ter registros para me validar, então nesse caso aqui nem faz sentido, é só para ver se ele não quebra quando não tem registros, perfeito, a gente pode testar agora também com filtros, aí nesse caixa que eu copiei aqui de cima, vamos testar com filtros, beleza, então eu vou criar 10 aleatórios, e vou criar 10 cujo nome é plainfilter, e aqui no nosso input, eu vou passar aqui o nosso pano do filter, chamado plainfilter, e não pode retornar

**[07:05]** 10, ou seja, não pode retornar 20, que é o total, tem que retornar apenas 10, beleza, eu posso remover essa seção que eu já fiz ali em cima, esse aqui também eu vou remover, que eu já validei ali em cima, o que importa para mim é a quantidade, perfeito, passou certinho, eu poderia até deixar essa aqui, e validar, essa, aí aqui eu verificaria se o valor retornado, ou seja, o valor retornado em si, ele é igual ao valor filtrado, para a gente retornar apenas os filtrados, plainfilter, certo, esse é isso mesmo, é, aqui com isso eu consigo ler cada item se for o valor certinho que retornou, se não foi outros valores, porque aí no caso eu validei só a quantidade, agora estou validando a quantidade e o registro em si, então com isso a gente fez o nosso final plan, foi e bora continuar.

---

← [Teste de integração no caso de uso de editar plano validar exception not found](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a08-teste-de-integracao-no-caso-de-uso-de-editar.md) · [Teste de integração no caso de uso de paginação](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a10-teste-de-integracao-no-caso-de-uso-de-paginacao.md) →
