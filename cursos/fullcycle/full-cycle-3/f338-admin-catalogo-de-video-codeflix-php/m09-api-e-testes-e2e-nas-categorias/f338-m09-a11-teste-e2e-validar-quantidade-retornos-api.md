---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 11
titulo: "Teste e2e validar quantidade retornos api"
duracao: "02:27"
status: transcrita
conteudo_id: 7863
video_id: "c33b8237-2d4a-4332-a7d0-349d4d480eb1"
temas: []
---

# Teste e2e validar quantidade retornos api

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Teste e2e deletar de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a10-teste-e2e-deletar-de-categoria.md) · [Correções finais nos testes de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a12-correcoes-finais-nos-testes-de-categoria.md) →

## Transcrição

**[00:00]** Vou fazer mais umas melhorias bem interessantes aqui no nosso teste de End-to-End, que é justamente nas questões de quantidade. Vou botar aqui nele então, que é o nosso categor API Test, você pode abri-lo aí, e a gente vai vir primeiramente nesse aqui ó, List Empty Categories, pra verificar a quantidade de itens. Impressionante, a gente vem aqui, por exemplo, fazer um teste Response, Asterisk, JSON Count, pra verificar a quantidade, ou seja, quando se diz que tem que retornar quando eu não tenho nada no meu banco, zero, então quero verificar isso, a chance de ter alguma coisa e retornar é difícil, mas pode existir, e qual que é a Key que ele me retorna? Como a gente trabalha com API Resource, veja que todos dá retorno dentro de DEIRA, então qual que é o nosso Key? DEIRA, então tem que ter zero registro dentro de DEIRA, nesse Response aqui, bota aqui o nosso teste, e maravilha, passou, então a gente está realmente retornando zero, dificilmente retornar mais de zero, mas tem essa garantia aqui, ok, nós temos esse outro aqui também, List All Categories, nós temos 30 categorias, mas ele sempre retorna após nada, então o que eu quero fazer?

**[01:07]** Vou verificar se está retornando 15 registros, por mais que eu tenha 30, 200, enfim, quando eu estou na página 1, que é a página de por, só tem que retornar apenas 15, o que é interessante é que talvez a gente fez em algum teste, em algum lugar, você deixou lá para retornar 2, então o nosso teste está garantindo que ele tem que retornar 15, bota aqui, também passou, legal, Propaginate, esse aqui a gente está na página 2, se eu fizer assim, porque a primeira página vai ter 15, a segunda vai ter 15, beleza, vai dar certo, vamos passar aqui um 15, vai dar certinho, passou certinho, mas o que eu quero fazer? Eu vou deixar aqui uma quantidade quebrada, por exemplo, 25, uma página vai ter 15 e outra vai ter 10, o total aqui vai ser 25, o mera total, ok, e na página 2, que é a página que a gente está aqui, Grand Page, eu quero que tenha 10, agora sim, a gente faz um teste mais real, porque eu sei que se eu estiver na página 1, ele retorna 15, mas se eu estiver na página 2, que é apenas 25 registros, ele tem que retornar 10, então pro Alt R, está passando da mesma forma, veja que esses testezinhos aqui de quantidade também faz total diferença, total diferença mesmo.

---

← [Teste e2e deletar de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a10-teste-e2e-deletar-de-categoria.md) · [Correções finais nos testes de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a12-correcoes-finais-nos-testes-de-categoria.md) →
