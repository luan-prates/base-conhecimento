---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 10
titulo: "Testar e implementar o pagination genres"
duracao: "07:14"
status: parcial
conteudo_id: 8029
video_id: "9582c280-0815-41e2-9b68-96942c0c5a98"
temas: []
---

# Testar e implementar o pagination genres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testar e implementar o find all genres](../m12-infrastructure-genres/f338-m12-a09-testar-e-implementar-o-find-all-genres.md) · [Testar e implementar o update genre](../m12-infrastructure-genres/f338-m12-a11-testar-e-implementar-o-update-genre.md) →

## Transcrição

> A legenda da plataforma termina em 05:32 de 07:14. O restante está pendente.

**[00:00]** Vamos agora testar o Pugnation, ou seja, o Pugnation do nosso repositor. Então, para isso, primeiramente, vamos abrir aqui o nosso test. Aqui está a informação do teste, o Journal. Repositor test. Vamos trabalhar primarmente nesse teste. Vamos criar um novo teste aqui. O nosso teste foi Pugnation. Vamos testar os dois casos, por exemplo, quando tiver dados e quando não tiver dados. Se tiver dados aqui, eu vou criar algum gênero. Estou assistindo o banco. Posso criar a quantidade que eu quiser. Eu vou criar apenas 10 registros. Eu vou criar 6, para ficar diferente. Ok, estão prestes?

**[00:49]** Estão a persistir 6 registros no banco. A gente pode, na realidade, persistir 60. Para trabalhar as questões de Pugnation, para verificar se a retorna é apenas 15. Se o total retorna 60. Para ficar mais amplo as nossas opções aqui. Agora que eu pego o nosso repositor. Eu uso o método Pugnate. Ele vai retornar aqui para mim um tipo específico. Eu não preciso avaliar o tipo, já que na própria implementação já vai garantir que esse retorno seja exatamente como a gente precisa.

**[01:37]** Eu vou mais ou menos que 1 grado response. Ele me retorna um Presenter. Um tanto disso. E a gente pode fazer os testes. Então, por exemplo, eu faço um Asset. Equals. E como ele retorna um Presenter. Eu posso verificar exatamente as informações que a gente tem lá, por exemplo. Quantos registros eu tenho que ter aqui? Ele tem que me retornar 15. Que é a quantidade de itens por página. Inclusive, a gente pode mudar esses parâmetros. Eu faço um Page, por exemplo, de 2. Para verificar se está realmente alternando. Um Asset. Equals 15. Ele retorna 15. Vou terremoto esse tanto aqui.

**[02:29]** Então, eu faço um Response. Itens. Lembrando que eu consigo pegar esses itens aqui, porque me retorna um Presenter. E nesse Presenter tem essa implementação de itens. Então, isso aqui vai falhar, óbvio. O que mais? O total. O total tem que ser 60. Que é a quantidade que a gente inseriu em cima. Devo fazer um Count nesse Django aqui. Ou simplesmente passo 60. E a gente pega o total. E eu posso validar o que eu quiser. Por exemplo, a CurrentPage. Ou seja, a página do Ion. Embora essas questões de CurrentPage e Page de 2. Fica mais interessante fazer esse teste diretamente no Engine. Que é validar a quantidade e tudo mais. Vou rodar esse teste. Tem que falhar. Falhou. Saltei.

**[03:14]** E vamos lá implementar o nosso Pagination no repositor. Vamos abrir ele aqui. Venho no nosso Pagination. A query vai ser bem semelhante a essa daqui. Vou ter copiado o nosso FindAll. Vou alinhar aqui pra ficar bonitinho. Vamos aplicar o filtro, caso tiver. Temos o nosso Order. Esse aqui eu até esqueci o Order. OrderBy. Name. Order. Aí você pode rodar o teste de novo lá pra ver que continua tudo ok. Fiz o nosso Order aqui também. Filtro, Order.

**[04:00]** O que mais que eu tenho aqui? O TotalPage. E o Page. O Page ele já pega por default. A gente troca o resto pelo Paginate. Passa o TotalPage. O que foi default vai ser 15. Que já é o valor default mesmo. Mas foi só pra dar dinâmica. No final, a gente retorna... O nosso Presenter. O nosso Paginate. O Presenter. Passando... O nosso Paginate aqui. Ele está no tipo bem específico. Corta a escala. Cortou certinho. Aqui.

**[04:58]** E o Paginate. Deixa eu ver o que está zoando aqui. Não está definido. Acho que o meu VS Code está zoado. Deixa eu reiniciar o meu VS Code aqui. Vou pausar o vídeo, reiniciar o VS Code e verificar se é isso. Ele deu umas bugadas hoje. Vamos ver. Iniciar o VS Code. Na verdade não. Era o problema no VS Code. Faltou aqui. New Presenter Paginate. Faz com que o Doroto faça o objeto. Beleza? Vamos testar aqui de novo. Não.

---

← [Testar e implementar o find all genres](../m12-infrastructure-genres/f338-m12-a09-testar-e-implementar-o-find-all-genres.md) · [Testar e implementar o update genre](../m12-infrastructure-genres/f338-m12-a11-testar-e-implementar-o-update-genre.md) →
