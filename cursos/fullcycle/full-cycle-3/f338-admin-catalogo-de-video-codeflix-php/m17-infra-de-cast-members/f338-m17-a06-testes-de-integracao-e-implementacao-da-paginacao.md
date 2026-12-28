---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 6
titulo: "Testes de integração e implementação da paginação de cast members"
duracao: "06:33"
status: transcrita
conteudo_id: 8147
video_id: "dafb6501-6006-46fc-b629-39f06b10914e"
temas: []
---

# Testes de integração e implementação da paginação de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [Testes de integração e implementação do findall de cast members](../m17-infra-de-cast-members/f338-m17-a05-testes-de-integracao-e-implementacao-do-findall.md) · [Testes de integração e implementação do update de cast members](../m17-infra-de-cast-members/f338-m17-a07-testes-de-integracao-e-implementacao-do-update-de.md) →

## Transcrição

**[00:00]** Então, agora o que nós vamos fazer? Vamos implementar o nosso pagination. Começando, obviamente, pelos testes. Então, vamos aqui nos testes. Nós colocamos o nosso teste pagination e aqui a gente vai fazer esse teste. Então, primeiramente, eu vou inserir alguns registros no banco. Vou pegar daqui. A gente não é bobo nem nada. E já insiro, por exemplo, 50 registros. Vou inserir 20. Beleza, a gente tem 20 registros lá no banco. Então, agora, o que eu faço? Vou vir aqui e chamar o nosso depositor. Vamos lá para o paginate. Aí os parâmetros que eu tenho aqui são opcionais.

**[00:45]** Você pode testar com parâmetros aqui e tudo mais. Ou pode deixar esse teste também justamente para o nosso teste end-to-end, onde você testa filtros, etc. A vantagem de testar aqui é que você já pega se o erro está, por exemplo, no próprio repositor, se está diretamente no user case, no controller. Beleza. Novamente, eu repito, eu não preciso testar se ele está retornando algo que implementar essa interface aqui porque a própria assinatura do método já garante isso. Desde o PHP 7 ajuda bastante. É até difícil saber como a gente sobreviveu sem isso, sem esses recursos. Beleza. Então, o que ele tem que retornar? Tem que retornar 15 registros, já que a gente está paginando. Então, vou fazer aqui um assert count.

**[01:36]** Eu espero 15 registros, mesmo tendo 20. E aqui eu passo a re-enterable, ou seja, eu pego a nossa response. Items. Por que esse items aqui? Porque quem implementar essa interface precisa ter um método items que retorna os itens deste cara daqui. Por isso. Eu vou verificar também se o total, vou fazer um assert equals, se o total bate com o total que tem no banco. Ou seja, ele está retornando 15 registros, mas o total que tem no banco é 20. Então, eu passo um this, não disso. Um response, e lá tem o método total, que retorna justamente esse total para mim.

**[02:26]** Perfeito. Se eu rodo, obviamente, não vai passar, não tem que passar mesmo. Agora vamos fazer a nossa implementação para passar pelos testes. O que a gente vai fazer é igual o que a gente fez com os outros. Então, quer quer recebe this model. Agora que a gente aplica os fields, as operações normalmente. Agora eu faço carry, vou continuar a somar carry aqui. Eu vou filtrar pelo name, vou fazer igual o que eu fiz aqui. Este filter. Esse é o valor que esse cara pode fazer de novo. E aqui a gente tem o nosso carry.

**[03:16]** Vou ter o valor thereby, exatamente como eu fiz aqui também. E por último, eu faço um paginate. Então, carry paginate, eu vou armazenar isso aqui em debedeira. É só isso que eu preciso. E agora eu tenho que retornar algo que implementa essa interface. E a gente já tem isso pronto. Nós já temos um presenter. Essa é a vantagem de aproveitar a códiga. O drill ali, o contribute cell. O solid, solid principles. Agora nós temos aqui um presenter. Paginate com presenter.

**[04:01]** Onde eu passo o construtor dele. Algo, ou seja, eu passo justamente o nosso paginate. Será que isso aqui dá certo? Deixa eu ver se eu não me bolo a linhada aqui. O page já pega o automático. O order a gente está filtrando. O filter aqui. E o total page eu tenho que passar também. Tem que passar o total page aqui. E ok. Vamos testar aqui. E passou de primeira. Que coisa linda. Se você quiser testar também agora com outras opções, por exemplo. Paginate 1.

**[04:51]** Page 2. Vamos testar agora a página 2. Agora aqui nos nossos parâmetros. Eu vou passar aqui. Page 2. 3, 2. Logo, o total continua sendo 20. Vou colocar 30 pra estar diferente aqui. Vou colocar 20 pra estar um número quebrado. Vai ser legal. Porque eu poderia mostrar um valor diferente. Beleza. Na página 2, a primeira página vai precisar de 15. E na segunda página. Ele tem que retornar 5. Opa, falhou, falhou, falhou. Ele retornou 15, mas espera 5. Deixa eu ver aqui o porquê.

**[05:37]** Pra eu conseguir fazer o teste do page aqui, na verdade. Do page em específico. Preciso fazer uma requesta de HTTP. Porque como a gente não está passando aqui no nosso paginate. E ele pega através da requesta. Então não dá pra testar aqui. Pelo menos não dessa forma. O que a gente faz então? Eu vou testar o nosso total page. Esse parâmetro aqui. Eu falo que quero um total per page. De 10 registros por página. Então. Sendo 10 registros por página. O que eu vou fazer? Eu vou verificar se a quantidade de itens que me retornam. Ou seja, na página 1. Que é a que a gente está aqui. É igual a 10. E o total tem que ser. O valor que eu passar aqui. 80.

**[06:23]** Eu tenho 80 registros no meu banco. Então eu vou retornar apenas 10. Porque o total de itens por page é 10. Passei. É isso aí. E bora para os nossos próximos testes.

---

← [Testes de integração e implementação do findall de cast members](../m17-infra-de-cast-members/f338-m17-a05-testes-de-integracao-e-implementacao-do-findall.md) · [Testes de integração e implementação do update de cast members](../m17-infra-de-cast-members/f338-m17-a07-testes-de-integracao-e-implementacao-do-update-de.md) →
