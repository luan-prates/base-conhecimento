---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 15
titulo: "Trabalhando com o padrão adapter para paginar os registros"
duracao: "06:15"
status: transcrita
conteudo_id: 13200
video_id: "a783c4b9-a18b-45c7-9176-77e0c939f611"
temas: []
---

# Trabalhando com o padrão adapter para paginar os registros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Começando a testar a paginação](../m09-camada-de-infra-de-planos/f340-m09-a14-comecando-a-testar-a-paginacao.md) · [Testando e validando os retornos do adapter de paginação](../m09-camada-de-infra-de-planos/f340-m09-a16-testando-e-validando-os-retornos-do-adapter-de.md) →

## Transcrição

**[00:00]** Então agora eu vou mostrar na prática como esse padrão adapter vai ajudar a gente. Eu trouxe de um outro projeto que eu já implementei isso. Então aqui dentro de app, nós vamos criar um novo, aleatório. Se você quiser conferir os outros cursos, lá eu acabei utilizando o padrão presenter. Funciona também muito bem, mas aqui o adapter vai facilitar e muito a nossa vida. Então aqui eu vou criar um adapters. Aqui eu vou criar um pagination eloquent adapter. Porque eu estou adaptando a interface que a gente tem diretamente, essa interface diretamente para o nosso eloquent adapter. Então aqui eu defino o nosso namespace, os nossos adapters que estão aqui dentro.

**[01:07]** E agora começa a nossa brincadeira. Então a primeira coisa que eu vou fazer, eu vou falar aqui ali, extents do pagination. Deixa eu ver se ele traz para mim. Certo? Então extente disso. Então eu já extendi o próprio paginator do lado. Então ele já tem todos os implementadores que a gente precisa. Ele facilita bastante a nossa vida. E ele vai implementar a nossa pagination interface. Que legal. Como implementa o elo? Eu preciso ter todos estes métodos aqui. E agora a gente faz a implementação.

**[01:54]** Vou fazer de um a um aqui. Vamos começar a brincadeira. Então aqui no constructor desse cara, eu vou injeitar aqui. Eu vou receber aqui. Alguma coisa que implemente esse linkware paginator. Então por exemplo, quando a gente faz ali no próprio eloquent rm, eu vou ali e pego os dados, utilizo aquele método paginate. Então ele me retorna, se você conferir ali, esse linkware paginator. Então é exatamente esse cara que eu preciso. Então eu já declaro ele aqui na propriedade, no construtor. E agora eu consigo retornar esses valores. Então por exemplo, deixa eu ver se ele me ajuda a completar aqui. Eu faço um return, aqui eu preciso de um int.

**[02:39]** Vou fazer um casting, só para gerente retornar no int. Faço this. Paginator. E no paginator eu pego um total. Que legal. Last page. Vou fazer aqui para o last page também. Last item. Last page. Eu tenho aqui todas essas informações. O tipo de retorno, retorno int. O first page. First page sempre retorna 1, mas... First page. O total per page. Veja como que isso facilitou a nossa vida. Utilizando o padrão adaptor. Então eu adaptei uma interface, ou seja, uma implementação a uma interface.

**[03:27]** E ficou lindo dessa forma. Lembrando que isso aqui é validado em outros projetos que eu já trabalhei também. Em tudo que eu trago aqui tem uma pegada prática de algo que a gente já viu. Retornar o next page. Next page. Esse retorna um int mesmo. Para nem fazer o casting. Eu faço o casting, mas... Sei lá. O... Fisgado em antigos padrões do PHP. Quando a gente não tinha essa tipagem. Talvez... Previous page. Olha que legal. Beleza? Então aqui a gente já implementou esse cara, e aqui eu vou pegar pronto.

**[04:13]** Só pra gente não ter que fazer isso aqui do zero. Vou pegar aqui de outro projeto. Na verdade não. A gente vai fazer aqui do zero mesmo. Aqui ó. Retorno os itens. Beleza? Retorno os itens. Só que esses itens aqui não é do tipo stdclass, depois a gente pode fazer um loop aqui para converter esses valores para o tipo stdclass. E... Por enquanto vou deixar assim, uma vez que eu não estou retornando o tipo stdclass, vou retornar o próprio model. A gente trabalha essas questões depois. A gente faz um teste para garantir isso. A ideia inicial aqui é criar justamente esse adapter, onde a gente adaptou o nosso LengthWarePaginator para esse tipo aqui.

**[05:01]** Só por curiosidade, vou rodar esse teste aqui. Ainda não vai funcionar, mas deixa eu ver aqui agora. O que que pega agora? Aqui como eu estou utilizando o eloquent, então eu posso amarrar isso aqui diretamente no nosso adapter ali. Então eu faço um return new paginator como é que se diz paginator? Pagination mesmo, faz o nome. Pagination, eloquent, adapter. E aqui a gente passa no construtor um LengthWarePaginator. Então pra isso eu pego os nossos models planos desmodels no método paginate. Vou fazer esse paginate aqui.

**[05:47]** Você vai ver paginate, enfim, esse paginate ele retorna já um tipo LengthWarePaginator o que vai atender muito bem aqui. Ok. Vamos ver se isso aqui já passa de primeira, se não passar a gente já corrige nas próximas aulas aí. Pessoal, passou de primeira, então já está começando a encaminhar aí, criou uma estrutura bem legal. Bora continuar.

---

← [Começando a testar a paginação](../m09-camada-de-infra-de-planos/f340-m09-a14-comecando-a-testar-a-paginacao.md) · [Testando e validando os retornos do adapter de paginação](../m09-camada-de-infra-de-planos/f340-m09-a16-testando-e-validando-os-retornos-do-adapter-de.md) →
