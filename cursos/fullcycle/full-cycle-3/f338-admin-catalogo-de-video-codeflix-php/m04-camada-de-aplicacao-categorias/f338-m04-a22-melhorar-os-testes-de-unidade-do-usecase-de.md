---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 22
titulo: "Melhorar os testes de unidade do usecase de deletar categoria"
duracao: "02:46"
status: transcrita
conteudo_id: 7535
video_id: "324dee27-6c36-4828-965a-36e1803c4632"
temas: []
---

# Melhorar os testes de unidade do usecase de deletar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Criar implementação do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a21-criar-implementacao-do-usecase-de-deletar.md) · [Melhorias e correções](../m04-camada-de-aplicacao-categorias/f338-m04-a23-melhorias-e-correcoes.md) →

## Transcrição

**[00:00]** Para fechar o nosso ciclo de teste do nosso use case que vai deletar uma categoria, o que falta fazer? Justamente aquele space, para a gente ter certeza que realmente está chambando o método correto lá do nosso repositor, da nossa camada de input. Então, como de costume, vamos em nosso unit test de categoria, dessa vez no delete. Então, o que a gente faz? Vou fechar o nosso blocker, e aqui eu tenho que criar o nosso space do nosso repositor.

**[00:45]** Ele vai ter o método delete, perfeito. Agora que a gente pega o nosso use case, depois a chamada de equip, normal, vou passar o spy, e agora eu vou verificar se realmente chamou o método delete. Se chamar um método diferente, ele vai produzir um erro para o usuário, para o tester, perfeito?

**[01:31]** Passou? E para finalizar, o que eu vou fazer? Vou melhorar uma coisinha aqui, vou jogar esse blocker para o método tear down, o interessante é que sempre que você tiver mais de um teste na classe, você faz isso, vamos usar um protected, e eu jogo o nosso blocker para cá, vou duplicar esse cara daqui, vou tirar esse pois, já que eu já verifiquei ele em cima, e nesse daqui, vamos usar um delete false, vou retornar um false, e aqui no teste comportamento, eu vou verificar se retorna o false, acerte false, então só vai passar se realmente retorna o false, vou dar um ctrl j de novo, e roda os testes, e continua passando da mesma forma, então tá tudo perfeito, então bora para as próximas rodas.

---

← [Criar implementação do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a21-criar-implementacao-do-usecase-de-deletar.md) · [Melhorias e correções](../m04-camada-de-aplicacao-categorias/f338-m04-a23-melhorias-e-correcoes.md) →
