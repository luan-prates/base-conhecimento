---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 11
titulo: "Teste de integração método pagination com data providers"
duracao: "05:32"
status: transcrita
conteudo_id: 8841
video_id: "c69b6bda-b6d1-44d4-8005-e008ff594c52"
temas: []
---

# Teste de integração método pagination com data providers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração método pagination](../m28-repositorio-de-video/f338-m28-a10-teste-de-integracao-metodo-pagination.md) · [Teste de integração atualizar video not found exception](../m28-repositorio-de-video/f338-m28-a12-teste-de-integracao-atualizar-video-not-found.md) →

## Transcrição

**[00:00]** e agora então vamos fazer esse teste aqui de novo só que a gente vai passar valores dinâmicos para testar na página 2 e a gente pode testar com filtro, a gente pode testar várias coisas agora. Então vamos criar aqui primeiramente o nosso Provider, vai para Provider, vou criar aqui o package, pode ser .exe mesmo Vou chamar ele de Pagination, Data, Provider, Pagination, vai para retornar um Array e a gente vai passar os dados, o que eu preciso retornar aqui, eu posso retornar a informação de Page ou Total Page, posso retornar inclusive a quantidade de itens que eu quero que insira Vamos passar item por item, eu só vou nomear para ficar fácil de testar, vamos passar aqui o Page, esse é o primeiro parâmetro que eu vou passar, já coloco aqui, é clássico como Data Provider, já expliquei lá nos nossos testes unitários, com Data Provider no caso nosso Data Provider aqui vai ser o método DataProviderPagination, o primeiro parâmetro que eu vou receber aqui, vai ser o nosso Page, não vou utilizar o autocomplete dele, aí eu já passo a Page aqui, e o nosso Page vai ser 1, nesse primeiro caso 1, já

**[01:52]** dupliquei esse cara aqui, a gente está testando item por item, caso Page 2, já tem dois testes nesse mesmo cara aqui, vamos usar ele para ver, Ctrl Alt R e passou, ele já deu oito acertações, a gente já testou com a página 1 e a página 2 e passou bonitinho, tudo perfeito o próximo item que a gente pode trabalhar aqui também, TotalPage, no primeiro, no segundo eu vou passar um TotalPage por 15, vai ser o default, agora recebeu um int PerPage, agora aqui eu passo o TotalPage dinâmico, vamos usar o TotalPage aqui, o PerPage aqui também e a quantidade também vai ficar dinâmica, vou dar de novo para ver, passou também, maravilha o que mais a gente pode fazer para dar uma dinâmica legal, deixa eu ver aqui, acho que aqui já ficou legal, se a gente quiser passar esse count aqui também, para variar, porque dependendo de você que quer testar com várias páginas, com menos páginas, pode fazer também, vamos passar aqui também, um int total, eu vou deixar esse total com o valor de 50,

**[03:38]** eu vou criar 50 registros por default e logo aqui o total é 50, e quando eu quiser variar o total, eu passo aqui o total, passando um total de 100 registros, aqui eu vou deixar o valor depois e vamos lá dar de novo, default e R e voilá, passou bonito, e agora eu consigo fazer várias variações, ou seja, fazer várias assertões com o nosso Provider, agora eu quero testar na página 2, na página 3, por exemplo, o total de registros vai ser 50, 50, 15, 15, 45, então vai ter página 3, e o total 15, beleza, então aqui vai dar certo aí podia verificar o CurrentPage, mas tem que eu testar o CurrentPage, então ok, vamos testar de novo então, para ver essa nova variação, que maravilha, e agora vamos testar aqui, um teste, onde eu passo o Page 1 mesmo, o total PrePage vai ser 0, e o que mais que vai ter aqui, o que a gente pode fazer para ficar legal, o total 0, então vai ter 0 registros, vamos rodar de novo, vai verificar quando é um ImpedePaginate, ou seja, não tem nada para paginar, já falhou, porque tornou 15, o total aqui nesse caso, de qualquer forma ele inseriu um total de 50, então não tem como eu testar o 0, para não testar o 0,

**[05:19]** eu tenho que fazer um teste específico para 0, mas já está ok, dessa forma que a gente criou uma dinâmica, onde a gente faz uma cobertura aqui com vários tipos de assertões, a gente pode combinar vários valores, então esse aqui é o DataProvider.

---

← [Teste de integração método pagination](../m28-repositorio-de-video/f338-m28-a10-teste-de-integracao-metodo-pagination.md) · [Teste de integração atualizar video not found exception](../m28-repositorio-de-video/f338-m28-a12-teste-de-integracao-atualizar-video-not-found.md) →
