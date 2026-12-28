---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 20
titulo: "Implementando e testando o filtro"
duracao: "04:18"
status: transcrita
conteudo_id: 13205
video_id: "91465450-3e56-4517-b1e6-d146e2f06baa"
temas: []
---

# Implementando e testando o filtro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Implementando e testando o total por página](../m09-camada-de-infra-de-planos/f340-m09-a19-implementando-e-testando-o-total-por-pagina.md) · [Implementando e testando a paginação](../m09-camada-de-infra-de-planos/f340-m09-a21-implementando-e-testando-a-paginacao.md) →

## Transcrição

**[00:00]** Continuando, eu posso combinar os parâmetros, por exemplo, eu quero que ele traga 10 registros por página e com filtro, mas agora especificamente a gente vai testar o filtro, então bora lá. Eu vou vir aqui ó, posso duplicar, né, code.paginate.with.filter, ok, neste filtro eu vou criar 50 registros de forma alatória e vou criar outros 50, porém aqui eu vou customizar, vou passar aqui cujo name é planfilter, perfeito, então a gente customizou o nome, 50 são de nomes alatórios e outros 50 são de nomes bem específicos, agora aqui o total.prp já não vou passar, vou passar aqui um filter e no filter eu vou passar este planfilter, está vendo, ok, então o total de índices aqui por página, como eu deixei de full, vai ser 15, o total de resultados agora é 50, porque eu tenho apenas 50 que vai atender o escritório de pesquisa.

**[01:10]** O nosso last page volta para, não 7 agora, como vai trazer 50 registros, 15 por 50, 15 por 30, vai trazer 4 páginas, se não me engano. Primeira página é 1, beleza, total per page volta para 15, que é o valor de full, next page 2, previous page no, e a gente valida os itens novamente, pronto, isso aqui vai falhar porque a gente não implementou o nosso filtro ainda, o teste tem que falhar, bate bastante nessa tecla, eu super concordo, então aqui, refatorar, eu vou aplicar um filtro, então, where, aqui eu vou passar uma função de callback, browser, vou pegar aqui a carry, a gente mostra a carry dentro, então use o nosso filtro, agora que eu verifico se o filtro está lá, se o filtro está de outras coisas que a gente já fez, ele vai filtrar pelo nome ou pela description.

**[02:27]** Muito bom, vou utilizar o where name, deixar apenas o filter, vai dar certo, o filtro foi de frente vazio, vou aplicar os nossos dois filtros aqui, vamos ver se isso aqui vai dar certo, agora que a gente implementou o filtro lá no nosso repositório, veja que passou com sucesso, então, deu super certo, aqui se você quiser, por exemplo, criar combinações, eu coloco aqui o nosso teste, vamos fazer um novo arrange, posso fazer aqui, onde a gente passa também, total, e 10, para ver a combinação dos dois, o que acontece, se a gente faz o novo specs, se ficar muito grande, você pode criar dois testes aí, para não ficar tão grande esse teste, não tem problema com isso, a gente está fazendo um novo expectativo, ou seja, uma nova action, então aqui a gente tem um arrange, mas que é o triple A, arrange, action e o que a gente espera, a versão, o terceiro A, estou passando o total de 10, então aqui vai me trazer 10, beleza, o total continua sendo 10, a última página aqui vai ser 5, o total de índices por página volta para 10, a gente já está combinando os parâmetros, próxima página 2, e é isso, quando combino também, funcionou

**[04:15]** com sucesso, é isso aí, e bora continuar.

---

← [Implementando e testando o total por página](../m09-camada-de-infra-de-planos/f340-m09-a19-implementando-e-testando-o-total-por-pagina.md) · [Implementando e testando a paginação](../m09-camada-de-infra-de-planos/f340-m09-a21-implementando-e-testando-a-paginacao.md) →
