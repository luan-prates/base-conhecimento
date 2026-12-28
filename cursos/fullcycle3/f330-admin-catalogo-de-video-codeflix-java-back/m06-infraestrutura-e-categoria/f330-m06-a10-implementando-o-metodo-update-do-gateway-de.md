---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 10
titulo: "Implementando o método update do gateway de categoria"
duracao: "01:55"
status: transcrita
conteudo_id: 8425
video_id: "4319f344-5659-483e-96b4-9e05a40fe820"
temas: []
---

# Implementando o método update do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Testes integrados do método update do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a09-testes-integrados-do-metodo-update-do-gateway-de.md) · [Testes integrados do método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a11-testes-integrados-do-metodo-deletebyid-do-gateway.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o método update, que ele ainda não existe e estava retornando, não passando no TDD passado. Então, vamos vir aqui. Eu já abri o meu CategoryMySQLGateway. Vou marcar como final aqui, porque quem tinha gerado essa instância foi a própria IDE. E ela não tinha colocado. E a gente vai chamar o método dis.repository.saveCategoryJPA.from.toAggregate Então, como esse cara é basicamente o mesmo método do create, a gente até poderia reutilizar e passar o dis.save aqui.

**[00:50]** Vamos fazer o seguinte. Passar o dis.createACategory. E esses dois caras a gente jogar para um método chamado save. Final aqui. Um método privado chamado save, que seria encapsular o save do próprio repositório. E aí a gente chama save aqui e save aqui. Beleza. Vamos executar o nosso teste aqui da atualização. Garantir que o teste que estava quebrando agora está passando. E beleza. A gente também pode executar todos os testes da aplicação para garantir que tudo está funcionando.

**[01:35]** Inclusive o create, porque afinal a gente mudou o método dele para chamar o encapsulado save nosso lá. Então, show de bola. Tudo passou corretamente como esperado. E o método update também agora está criado. Vejo vocês na próxima aula.

---

← [Testes integrados do método update do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a09-testes-integrados-do-metodo-update-do-gateway-de.md) · [Testes integrados do método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a11-testes-integrados-do-metodo-deletebyid-do-gateway.md) →
