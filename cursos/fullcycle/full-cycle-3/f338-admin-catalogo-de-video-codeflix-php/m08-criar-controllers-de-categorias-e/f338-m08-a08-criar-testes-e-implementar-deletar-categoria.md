---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Criar controllers de categorias e testes com TDD"
aula: 8
titulo: "Criar testes e implementar deletar categoria"
duracao: "07:04"
status: parcial
conteudo_id: 7852
video_id: "f53b31a9-0b6f-4cd0-8844-bc787dace8cd"
temas: []
---

# Criar testes e implementar deletar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Criar controllers de categorias e testes com TDD](f338-m08-criar-controllers-de-categorias-e.md)

← [Criar testes e implementar atualização de categoria](../m08-criar-controllers-de-categorias-e/f338-m08-a07-criar-testes-e-implementar-atualizacao-de.md) · [Boas vindas ao módulo](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a01-boas-vindas-ao-modulo.md) →

## Transcrição

> A legenda da plataforma termina em 02:51 de 07:04. O restante está pendente.

**[00:00]** Pra fechar agora o nosso controller, o que a gente vai fazer? O nosso delete, que ele é bem simples, bem fácil. Então vamos lá. O que mudou nele, basicamente, para os outros ali, por exemplo, o update, que tem uma assinatura semelhante, é que o delete, por exemplo, o status code é de 204, no content. Então vamos trabalhar nisso. Então aqui, o que a gente vai fazer? Começar pelo nosso teste, para definir exatamente a assinatura do nosso controller. Vamos pôr o pessoal aqui para o nosso CategoryControllerTest, CTRL-P, pesquisa por ele. Então aqui eu vou criar uma categoria, sempre vou pegar aqui os dois exemplos anteriores, que a gente não é bobo. Criei uma categoria, ver se está no banco, para a gente ter algo para trabalhar aqui.

**[00:52]** E agora o que a gente faz? Pega o nosso controller. E o nosso metadelete, a gente vai passar a assinatura dele. Então o que no delete a gente vai ter? Primeira coisa, eu não preciso validar nada, eu passo o nosso useCase, vou falar que está no nosso useCase, que é justamente o nosso useCase, que é o deleteCategoryUseCase. E nele a gente injeta o nosso repositor. Não injeta, eu passo um repositor. O próximo parâmetro é o id, e a gente vai passar um id real.

**[01:40]** Se eu passar um id inválido, obviamente vai dar um erro de 500, que a gente não tratou isso ainda. Vou fazer um dump. A vida. E o que a gente faz agora? Vou lá no nosso categoryController, e vamos criar o nosso metadelete. O que é destroy? O nosso metadelete. O Largo utiliza esse método, que é uma convenção do Largo, quando você trabalha com o API REST. Ele joga o nome desse método com o nome de destroy, eu vou seguir essa mesma nomenclatura, tanto é que os outros métodos seriam a mesma assinatura.

**[02:30]** Index para listagem, store para cadastro, show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro, o show para listagem em um registro,

---

← [Criar testes e implementar atualização de categoria](../m08-criar-controllers-de-categorias-e/f338-m08-a07-criar-testes-e-implementar-atualizacao-de.md) · [Boas vindas ao módulo](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a01-boas-vindas-ao-modulo.md) →
