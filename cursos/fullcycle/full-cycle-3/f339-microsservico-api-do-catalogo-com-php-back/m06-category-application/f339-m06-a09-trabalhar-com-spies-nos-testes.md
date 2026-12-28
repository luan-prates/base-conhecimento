---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Category Application"
aula: 9
titulo: "Trabalhar com spies nos testes"
duracao: "02:33"
status: transcrita
conteudo_id: 10884
video_id: "7e793627-adba-471e-b2a1-bf44af79f3ae"
temas: []
---

# Trabalhar com spies nos testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Category Application](f339-m06-category-application.md)

← [Criar mock da entidade de categoria](../m06-category-application/f339-m06-a08-criar-mock-da-entidade-de-categoria.md) · [Mockery close](../m06-category-application/f339-m06-a10-mockery-close.md) →

## Transcrição

**[00:00]** Continuando agora, o que a gente tem que fazer? Vamos olhar aqui o nosso teste, está rodando bonitinho, a gente moucou tudo que tinha que moucar, mas, suponha que eventualmente, eu venho nesse nosso use case aqui, ao invés de chamar o nosso method find on, eu chamo o nosso method find all, aqui está dando erro só por conta do nosso TTO, enfim, eu poderia vir aqui mesclar esses valores, ocultar eles, enfim, ou seja, errar isso aqui, teoricamente, isso aqui até funcionaria, se eu mudar esses valores aqui, deixar esses de outra saída, ok, mas, como que eu garanto que ele está chamando o method correto, o method find on, e não um method ou outro method, serve find all, create, enfim, para isso, a gente pode trabalhar com speeds, ou seja, verificar que realmente eu mou esse method, eu poderia criar um novo mock só para verificar isso, mas, a forma mais simples de fazer isso, é utilizando aqui, um once, eu consigo verificar que esse cara realmente foi chamado, aí tem um once, tem um times, que eu posso passar a quantidade de vezes que foi chamado, falar que foi chamado apenas uma vez, se eu rodo aqui, está passando, porque foi chamado uma vez, se eu falar, tem que chamar esse cara duas vezes, se eu rodo agora, ele já deu um erro, ele falou, esse cara parece que foi chamado duas vezes, mas chamou apenas uma, então, a gente pode deixar o once, que dá na mesma do times um, e eu ainda consigo, nesse caso aqui, quer ver, interessante, tem que chamar uma vez, com o que eu estou passando para lá, porque aqui, a gente passou o nosso id, e se eu venho aqui e passo isso, veja, se eu passo isso aqui, dessa forma aqui, veja que vai passar, vai

**[01:48]** passar, porque eu não garanti o que está passando, mas, agora eu falo, olha, tem que passar para lá, o id que ele recebeu no nosso input, tem que passar esse id aqui, até esse objeto antes, só tem que passar esse mesmo id, esse id aqui, se eu passo uma coisa diferente, está errado, então, se eu rodo agora, já vai falhar, falhou e tem que falhar mesmo, por quê? Porque aqui está errado, então, se eu passo o valor correto, e rodo o teste de novo, voalá, passou, então, agora a gente conseguiu verificar que realmente é um método correto, a quantidade de vezes, especialmente, se passou os parâmetros corretos. Então, é isso aí, e bora para a nossa próxima aula.

---

← [Criar mock da entidade de categoria](../m06-category-application/f339-m06-a08-criar-mock-da-entidade-de-categoria.md) · [Mockery close](../m06-category-application/f339-m06-a10-mockery-close.md) →
