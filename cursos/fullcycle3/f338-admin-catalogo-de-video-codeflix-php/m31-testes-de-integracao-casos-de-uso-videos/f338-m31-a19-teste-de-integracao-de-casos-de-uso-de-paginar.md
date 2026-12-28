---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 19
titulo: "Teste de integração de casos de uso de paginar vídeos com provider"
duracao: "03:58"
status: transcrita
conteudo_id: 9058
video_id: "051683d1-731c-40d1-88ad-fb70aa51a562"
temas: []
---

# Teste de integração de casos de uso de paginar vídeos com provider

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Teste de integração de casos de uso de paginar vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a18-teste-de-integracao-de-casos-de-uso-de-paginar.md) · [Boas-vindas ao módulo de testes de exceptions](../m32-testar-excecoes-de-eventos/f338-m32-a01-boas-vindas-ao-modulo-de-testes-de-exceptions.md) →

## Transcrição

**[00:00]** E agora, o que a gente pode fazer no nosso teste aqui do nosso use case de paginação? Eu posso criar um provider para testar vários cenários. Eu poderia testar com filtros, com ordem, com page, total page, etc. Aí seria o meu critério, o nosso critério. Então, o que a gente vai fazer? Eu vou criar aqui um provider, vou criar aqui, package, function, formatprovider, ele vai retornar um array, mais ou menos um array, array, e agora a gente passa as informações. O que eu vou passar de forma dinâmica? Eu vou passar esse total, então eu vou receber esse total, vou acabar esse método aqui para ver o que vai ficar, deixa eu ver, total, o meu total é aqui, eu vou criar um nomeado, vou passar um total de 30, beleza, às vezes mais o trabalho do que a ajuda.

**[01:11]** Agora eu tenho um total, então eu passo o total aqui, e logo o total tem que bater. Vou passar agora esse per page também, o per page, de forma dinâmica. Per page, poderia deixar um valor de foco? Poderia, eu não quero. Então, o per page aqui vai ser de acordo com o nosso provider, perfeito? Vou abrir esse arquivo aqui, a atualização dele, per page 10, vou testar em um cenário, vou ctrl alt f, não muda nada porque eu não mandei utilizar o nosso provider, não adianta nada.

**[01:58]** Vou fazer um resultado, provider, vou utilizar o nosso provider, qual o nome que eu sugiro aqui? Não. Perfeito? Alt f, vou passar, só que agora a gente pode testar vários cenários, mas a gente pode deixar aqui, quero testar esse page, posso, posso testar o page, poderia testar a quantidade, vou testar aqui o per page, esse per page também pode variar, por exemplo, se eu testo o page, como a gente fez lá na camada de, por exemplo, tem 30 itens, vou jogar 35 itens, vou na página 4, na página 4 vai ter 5, então esse teste, a dinâmica dele já mudaria.

**[02:53]** Então perceba que se eu for testar o page também, como a gente já testou, mudaria. Poderia testar com o filter, a gente já fez esse teste de integração lá no nosso repositório, já fiz esse teste lá, no teste de integração dele, então estou em paz com isso, a gente tem o que? Só testar o page ou tratar o page aqui está ótimo, vou tratar aí o per page, agora aqui eu só vou postar o nome aqui também, para saber, se eu quiser identificar, aqui o exception para saber exatamente qual foi o exception, nesse caso aqui eu nem consigo testar o nome aqui para descrever esse teste em específico, é só para a gente testar várias possibilidades mesmo. Com o total agora eu vou testar 20, o per page vai ser 5, default F, está passando da mesma forma, então com isso agora a gente consegue testar através de Provider vários cenários diferentes, igual a gente já fez em outros testes, só que agora a gente fez mais simples, a gente fez de uma forma mais complexa trabalhando com Provider.

---

← [Teste de integração de casos de uso de paginar vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a18-teste-de-integracao-de-casos-de-uso-de-paginar.md) · [Boas-vindas ao módulo de testes de exceptions](../m32-testar-excecoes-de-eventos/f338-m32-a01-boas-vindas-ao-modulo-de-testes-de-exceptions.md) →
