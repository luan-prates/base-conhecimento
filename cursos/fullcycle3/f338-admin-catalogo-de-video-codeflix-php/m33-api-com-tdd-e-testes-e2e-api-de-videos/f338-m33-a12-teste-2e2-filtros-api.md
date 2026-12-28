---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 12
titulo: "Teste 2e2 filtros api"
duracao: "05:00"
status: transcrita
conteudo_id: 9155
video_id: "b8d76876-3a00-4dd5-86e2-094548c53221"
temas: []
---

# Teste 2e2 filtros api

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste 2e2 validar itens por página e ordenação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a11-teste-2e2-validar-itens-por-pagina-e-ordenacao.md) · [Teste 2e2 api show](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a13-teste-2e2-api-show.md) →

## Transcrição

**[00:00]** Então o que a gente vai fazer agora? Nós vamos testar com filtros. Vamos verificar se realmente quando eu passo um filtro com valores que existem, realmente está filtrando e retornando apenas os registros filtrados. Então, para testar isso, o que a gente vai fazer? Aqui no nosso provider, na altura do nosso pagination, aqui no final, eu posso fazer um string com o filter. Vou deixar o valor de pool de vazio. Perfeito. Então, aqui eu posso vir no nosso provider. Em qualquer um deles que eu queira testar com filtro, eu vou criar um quarto aqui, um outro provider. Vou testar aqui com filtro. Eu falei que não tinha descrição coerente, mas até que teve. Teste com filtro. Então eu vou passar aqui a quantidade de itens de apenas 20.

**[00:50]** 10. Eu vou passar o parâmetro de filtro e vou focar nele. Filter. Additivo. Teste. Filter. Simplesmente teste. Então, como que vai ser a nossa dinâmica? Eu vou deixar criar, por exemplo, um total de 10. Eu vou criar mais 10 registros com o nome, com o título de teste, para a gente conseguir testar. Nesse caso, então, a current page vai ter que ter apenas 10 registros. A page atual vai ser 1. E a quantidade de itens por page eu vou deixar 10. Perceba, no banco eu vou ter 20 registros. Porém, eu vou criar mais, ou seja, eu vou ter 10, que é a quantidade que eu estou mandando criar.

**[01:38]** Vou criar mais 10 com esse valor aqui para a gente conseguir filtrar. Para tentar ser mais claro, o que é que eu vou fazer? Ele, de qualquer forma, vai criar aqui 10 registros, que é a quantidade que eu passei para cá. Porém, se eu passar esse filter, eu vou pegar aqui e vou criar mais 10. Da mesma forma, porém, no título, eu vou passar um filtro. Aqui no título, eu passo o nosso filtro. De forma que ele vai criar, por exemplo, 10 registros com nomes aleatórios, com títulos aleatórios. E outros 10 com títulos do jeito que eu espero. Se eu olhar no banco de dados, ele vai ter o dobro de registros.

**[02:25]** Mas, ok, eu quero ver se vai filtrar mesmo. Mesmo tendo o dobro de registros, eu estou passando o filtro, então tem que filtrar por isso. Então, eu vou passar aqui o via query params, nosso filter. Isso daqui vai nos trazer um problema. Eu vou mostrar o que vai dar problema. Deixa eu dar um CTRL-ALT-F. E vamos ver. Agora de erro mesmo. Será um exception, um erro 500. Vamos ver aqui se eu consigo mostrar. Está num erro 500. Lá no nosso, o importante é a gente ler os erros aqui. Para o nosso DTO de entrada, para o user case, veja que no construtor dele, o argumento filter, ele espera um string. Mas, a gente passou no.

**[03:10]** Por que isso acontece? Aqui, para o nosso filter, eu estou falando assim. Se tiver o parâmetro filter, passa filter. Se não tiver, passa no. No caso, a gente passou um filter com um valor de no. Por que foi no? Porque se olhar aqui no próprio larval, dentro aqui de app, eu cheguei a mostrar isso em aulas passadas, mas é uma coisa bem grande. Dentro de HTTP, o próprio kernel, ele tem esse middleware de foo que ele aplica aqui. Que é... Deixa eu ver. Esse aqui, constring. Na verdade, é esse aqui. Converte em constring para no. Ou seja, eu criei um string com valor de vazio, ele converte isso para no.

**[03:55]** Em muitos casos, funciona e ajuda. Em outros casos, ele atrapalha. Eu vou deixar isso habilitado, middleware de foo habilitado. E o que importa aqui para a gente, que nesse caso, quando ele está passando aqui para o construtor parâmetro filter, ele passou no. Justamente porque esse valor aqui, deu como no. Não existe parâmetro filter, então ele passou como no. Então, o que eu vou fazer? Eu posso deixar assim. E aqui eu poderia fazer um... Se o valor for igual a no, faço um vazio. Isso já resolve. Poderia deixar assim, eu também poderia pegar o próprio filter. Estaria certo também. Vou deixar assim, para a gente ver uma dinâmica diferente. Volta aqui, roda de novo. E voltou a funcionar. Então veja que funcionou certinho, porém com filtro.

**[04:42]** E só para a gente analisar esse caso aqui. Lembra que meu banco vai ter 20 registros, mas eu estou falando que o total, eu estou na página 1, vai ser apenas 10, porque eu tenho apenas 10 registros com este filtro que eu criei. Então nosso filtro funcionou, e funcionou com sucesso. Então é isso aí, e bora para a nossa próxima aula.

---

← [Teste 2e2 validar itens por página e ordenação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a11-teste-2e2-validar-itens-por-pagina-e-ordenacao.md) · [Teste 2e2 api show](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a13-teste-2e2-api-show.md) →
