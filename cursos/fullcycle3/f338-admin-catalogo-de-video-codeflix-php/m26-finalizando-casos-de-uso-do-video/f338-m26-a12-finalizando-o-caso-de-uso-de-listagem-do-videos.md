---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 12
titulo: "Finalizando o caso de uso de listagem do videos com tdd"
duracao: "03:12"
status: transcrita
conteudo_id: 8741
video_id: "945d2b9a-d48a-4190-a528-a8bd2b4ebc87"
temas: []
---

# Finalizando o caso de uso de listagem do videos com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a11-caso-de-uso-de-listagem-do-videos-com-tdd.md) · [Caso de uso de deletar video com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a13-caso-de-uso-de-deletar-video-com-tdd.md) →

## Transcrição

**[00:00]** então agora bora finalizar aqui o nosso use case, tanto o teste quanto a implementação em si, do nosso use case de listagem de vídeos então vou botar aqui o nosso ONCE, pra garantir que o paginate foi chamado pelo menos uma vez se eu rodo agora obviamente vai falhar, porque aqui no nosso use case, no nosso listvideos não chamou ele, pode dar o teste e ele vai ver que vai falhar então vou pegar aqui o nosso response, vai receber esse repositor, e aqui eu vou chamar o método paginate e no paginate eu vou passar as informações, então vou passar o filter pegando aqui o nosso input, no input eu tenho o filter o que mais que eu tenho, eu tenho o order, e aí eu pego o nosso input order, o que mais, eu tenho a page, eu pego o nosso input, eu também eu tenho o page e eu tenho o total page, aí eu tenho aqui o nosso input também, o total per page, perfeito então já tem esse response, lembrando que esse paginate me devolve uma interface com um padrão muito bem definido, isso é bem importante pra gente, até mesmo pra desenhar aqui o nosso output se eu rodo agora vai passar, porque já chamou o nosso método paginate, rodo aqui, passou e agora é realmente fazer esse nosso response, ou seja, pega esse response que a gente tem que é muito bem definido, e passa ele aqui pro nosso paginate output.gqo e o que a gente pode fazer aqui, se eu pegar aqui uma saída de paginação de um outro, por exemplo do castmember

**[01:41]** então temos esse list aqui, o list.gqo então temos aqui o list basicamente a gente passa isso então eu implemento esse nosso gqo de saída então retorna os itens, total, etc e aqui eu posso até pegar o nosso use case de listagem, então eu faço list, castmembers, members, use case então vamos pegar aqui a saída, que é a mesma coisa e aqui eu passo isso veja, agora eu tenho o nosso response, pego o response, ele retorna uma interface, se não é claro, implementa a interface que tem todos esses métodos aqui, com as informações que a gente precisa para paginar e beleza, então nossa entrada e saída já está validada, já está com o teste garantido, e o que você pode fazer também é que no próprio teste, se você quiser garantir, pegar esse response verificar o que realmente retornou, se retornou a quantidade, retornou aquelas informações, mas a gente sabe que vai retornar porque a gente já tem uma interface do nosso método paginate, ele retorna, ele obriga a retornar essa interface que já tem todas as informações que precisa para paginar vamos rodar aqui então, teste esse arquivo, passou, eu vou dar um CTRL ALT L aqui, para rodar todos os testes e maravilha, está tudo passando, é exatamente isso que a gente precisa

---

← [Caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a11-caso-de-uso-de-listagem-do-videos-com-tdd.md) · [Caso de uso de deletar video com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a13-caso-de-uso-de-deletar-video-com-tdd.md) →
