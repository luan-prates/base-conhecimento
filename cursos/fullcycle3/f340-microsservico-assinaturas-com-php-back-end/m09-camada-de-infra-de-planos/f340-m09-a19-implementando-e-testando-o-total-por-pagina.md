---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 19
titulo: "Implementando e testando o total por página"
duracao: "02:48"
status: transcrita
conteudo_id: 13204
video_id: "f09b7d2a-abd2-464c-a72e-bdb48dd5e731"
temas: []
---

# Implementando e testando o total por página

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Melhorando o convert array to stdclass com casting](../m09-camada-de-infra-de-planos/f340-m09-a18-melhorando-o-convert-array-to-stdclass-com-casting.md) · [Implementando e testando o filtro](../m09-camada-de-infra-de-planos/f340-m09-a20-implementando-e-testando-o-filtro.md) →

## Transcrição

**[00:00]** Então, vamos continuar aqui os nossos testes. O que é que o próximo teste a gente tem que fazer aqui? Vamos olhar o nosso repositório. Eu posso passar filtro, posso passar ordem, posso passar qual página, o total de itens por página. Então, a gente tem que testar tudo isso. Vamos começar de trás pra frente aqui. Vamos testar esse total per page. Então, eu vou criar um novo teste. Agora. Basicamente, eu vou paginar agora com um total de 10 itens por página. Então, esse é o nosso próximo teste. Então, aqui no nosso paginate, eu vou passar aqui o nosso total per page.

**[00:49]** Vou deixar no 10. Beleza. Então, o total de itens aqui agora tem que ser 10. Agora, vamos validar a informação por informação. Os valores aqui tem que continuar retornando dessa forma. Não precisaria necessariamente duplicar esse teste aqui porque a gente já validou ali em cima, mas vou deixar aqui. Não atrapalha mesmo. Então, o total de itens continua sendo 100. A última página agora mudou tudo. Como a gente tem 3 itens por página, a última página é 10. A primeira página é 1. O total per page agora é 10. A próxima página é 2. E o previous page é no. Perfeito. Vamos rodar aqui e ver se passa de primeira. Passar. A gente já fez mais um teste super significativo. Falhou, porque tem um total de 10. Certo. Aqui é justamente os nossos itens.

**[01:44]** Realmente, falhou, tem que falhar mesmo. O teste é feito para falhar. Por isso que é importante. O próprio marketing funnel bate bastante nessa tecla que você faz os testes. Primeiramente, você falha eles. A partir do momento que falhou, ele vai te dar uma perspectiva se realmente está funcionando ou não. O teste tem que falhar para você ver se ele realmente está pegando erros. Eu proposto um teste. Por que falhou? Porque o nosso total per page aqui não está implementado. Então, eu vou implementar esse paginate. Deixa eu ver se me ajuda a completar aqui. No paginate, eu passo primeiramente o total per page. Por enquanto, eu passo apenas esse parâmetro. Os outros a gente vê depois. Os outros parâmetros são esses aqui. São quais colunas eu quero retornar. Vou deixar genérico. Retornar todas as colunas.

**[02:29]** Page, que é o parâmetro de paginação, que vai retornar ali também. E qual a página que é para trazer. Por enquanto, apenas isso. Isso aqui já vai garantir que vai passar. Sim, eu espero. Pronto. Então, esse teste passou e agora a gente vai para o nosso próximo teste. É isso aí e bora continuar.

---

← [Melhorando o convert array to stdclass com casting](../m09-camada-de-infra-de-planos/f340-m09-a18-melhorando-o-convert-array-to-stdclass-com-casting.md) · [Implementando e testando o filtro](../m09-camada-de-infra-de-planos/f340-m09-a20-implementando-e-testando-o-filtro.md) →
