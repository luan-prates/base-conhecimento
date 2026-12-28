---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 17
titulo: "Finalizando caso de uso de editar plano"
duracao: "04:39"
status: transcrita
conteudo_id: 12801
video_id: "4fdfae75-41c8-4446-bccd-4337585defea"
temas: []
---

# Finalizando caso de uso de editar plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Criando caso de uso de editar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a16-criando-caso-de-uso-de-editar-um-plano.md) · [Finalizando caso de uso de editar plano parte final](../m07-camada-de-aplicacao-do-plano/f340-m07-a18-finalizando-caso-de-uso-de-editar-plano-parte.md) →

## Transcrição

**[00:00]** Vale lembrar também que no próximo teste, que que a gente tem que fazer também no teste de integração, é que a gente vai validar aqui no banco de dados, depois de chamar nosso use case bonitinho aqui, a gente valida que se realmente atualizou no banco, que o larval, especificamente o larval, nenhum outro firmware tem uma estrutura de teste tão interessante pra isso. Beleza. Então, o que que a gente vai fazer agora, a gente vai definir aqui ó, com a entrada, vamos falar que ele tem um parâmetro chamado input, e aqui eu vou chamar de editPlanDTO, aqui vai ser a nossa DTO, recebe new, esse DTO ainda não existe, então o que que eu vou editar?

**[00:46]** Como é que eu passo a informação isso eu vou editar? Vou deixar ele aqui, name, update, description, update, beleza, eu posso chamar esse parâmetro de input, eu posso chamar ele de DTO, vou chamar de input nesse caso que vai ficar diferente do decrete, aí tá dando erro porque não tem o nosso editPlanDTO, vamos crê-lo agora, e o edit que eu vou pegar do nosso decrete, que é bem semelhante, eu mudo os nomes, vou chamar de edit, no edit eu vou receber o name e a description, beleza, então eu vejo que eu tô obrigando a informar a description, poderia deixar como new? Poderia, aí fica o teu critério, inclusive aqui na minha entidade, deixa eu olhar aqui, no edit, o edit pode ser new, então se for new, ele recebe o que já tinha, então vou deixar new, vamos abrir com o nosso DTO, vou apertá-lo aqui primeiramente, aí eu posso deixar ele como new, de forma que esse parâmetro não precisa informar ele, se não informar ele mantém o que já tem, beleza, aqui o DTO tá ok, agora a gente tem que definir o nosso parâmetro no método execute, aqui eu falo que eu vou ter um input, que é do tipo editPlanDTO, com o nome de input, beleza, eu já pego esse input e passo aqui pro nosso

**[02:27]** plan, aliás, aqui pega um ponto importantíssimo, que eu já ia esquecendo e a gente já vale isso daqui a pouco, porque aqui no caso eu crio a entidade, mas eu tenho que criar a entidade a partir da entidade que já existe, entra aqui em um ponto muito, muito legal que a gente vai validar depois, beleza, agora o que eu vou fazer, já defini aqui as entradas, eu vou dar isso aqui e vai passar, aqui se eu passar esse plan aqui, pra lá, ele já vai funcionar, mas aí tem um pequeno detalhe que a gente vai ver na próxima aula, parece que não vai ficar tão longa e deixa esse assunto bem separado, aqui eu vou verificar já o que tá retornando, se retornou o name, aí eu vou verificar se o valor é igual ao nosso DTO name, aqui o plan não vai passar, description, por que que não vai passar?

**[03:38]** Porque aqui os valores que a gente tá mocando tá diferente, então eu arrasto esse DTO aqui pra cima, e esse plan recebe esses valores aqui, se você quiser testar isso aqui tem que falhar, porque tá inconsistente, tá diferente, então aqui eu passo o DTO name, aqui eu passo o DTO description, perfeito, agora já tem que passar, teoricamente tá tudo lindo, os testes tão passando, mas tem um pequeno detalhe que a gente não pegou, e na próxima aula a gente tem que trabalhar em cima dele, porque a gente vai criar a entidade a partir de uma entidade que já existe, porque quando eu tô editando essa entidade já existe, então a partir de uma manhã a gente verifica se ela existe, se existe a gente vai fazer o update dessa entidade, enfim, isso a gente vai ver na nossa próxima aula, é isso aí e bora continuar.

---

← [Criando caso de uso de editar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a16-criando-caso-de-uso-de-editar-um-plano.md) · [Finalizando caso de uso de editar plano parte final](../m07-camada-de-aplicacao-do-plano/f340-m07-a18-finalizando-caso-de-uso-de-editar-plano-parte.md) →
