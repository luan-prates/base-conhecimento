---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 8
titulo: "Validar response api meta"
duracao: "02:46"
status: transcrita
conteudo_id: 9151
video_id: "cf8bc62b-7049-4989-a902-8e420a534140"
temas: []
---

# Validar response api meta

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Validar estrutura do json de retorno de paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a07-validar-estrutura-do-json-de-retorno-de-paginacao.md) · [Usar data provider para testar vários cenários diferentes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a09-usar-data-provider-para-testar-varios-cenarios.md) →

## Transcrição

**[00:00]** Vou melhorar aqui essa cobertura de testes ainda no nosso API, no nosso Pugnation. Esse status aqui eu posso deixar dessa forma, como a gente já fez. Também poderia fazer aqui um response. Assert OK. Esse OK, aí temos um OK, um NoCopy e vários outros. Então tem vários status codes de 200. É o que a gente precisa. Eu posso deixar esse Assert OK aqui. Poderia mudar pra cá também. Nosso empty. Beleza? O que mais eu preciso validar aqui? A gente já está validando a quantidade de registros. Lembrando que nesse caso a gente já está trabalhando com paginação, ou seja, página 2. Se eu tiver na página 2, página 3, página 4, eu tiver 50 registros, 200. A gente vai testar depois esses valores de ações.

**[00:45]** Ou seja, essas várias ações a partir de providers. Então aqui a estrutura está sendo validada. O que mais que eu vou validar então? A quantidade de itens em data. Eu vou validar agora também as informações do meta. Vou fazer o meu response. Então vou começar validando a página atual. Então vou fazer com Asset. JSON. Então vou verificar se é dentro do nosso JSON. Então vou pegar o nosso meta. Poderia verificar o total. Se for retornar o total, o total de registro é 20. Então tem que retornar 20. Então vou pegar aqui no caso o endpage. E depois quando a gente trabalhar com a dinâmica de páginas diferentes, aí vai ser interessante verificar isso.

**[01:31]** Então a gente fez 1. Rodando o teste aqui, fazendo teste por teste. Beleza, então a gente está na página 1. Vai ser interessante depois ir trabalhando com o provider. O que mais que eu posso validar no nosso meta? Vou validar também a quantidade de itens por páginas. Porque depois eu vou testar a dinâmica quando eu falar a quantidade de itens por páginas tem que ser 10. Depois tem que ser 5, 10, 20, 30. Não default que é 15. Page. O endpage aqui por default é 15. PF está passando da mesma forma. Beleza, então veja que está exatamente como eu quero. E é isso.

**[02:20]** Feito. E agora, acho que de validações que eu preciso fazer é só isso aqui mesmo. O que eu vou fazer agora na próxima aula é trabalhar com o provider, onde eu vou criar uma quantidade de registros pré-determinada e mudar as opções. Por exemplo, o endpage tem que ser outra, a quantidade por página tem que ser outra, eu vou passar filtros. Então tudo isso e mais seja, a gente vai testar no próximo teste. E bora para a nossa próxima aula.

---

← [Validar estrutura do json de retorno de paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a07-validar-estrutura-do-json-de-retorno-de-paginacao.md) · [Usar data provider para testar vários cenários diferentes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a09-usar-data-provider-para-testar-varios-cenarios.md) →
