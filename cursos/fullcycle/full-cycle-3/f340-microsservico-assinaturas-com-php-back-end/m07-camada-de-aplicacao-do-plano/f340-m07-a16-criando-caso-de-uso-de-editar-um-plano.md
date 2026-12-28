---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 16
titulo: "Criando caso de uso de editar um plano"
duracao: "07:47"
status: transcrita
conteudo_id: 12800
video_id: "8b3c0afc-f730-421f-8765-8c635f7a6770"
temas: []
---

# Criando caso de uso de editar um plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Finalizando caso de uso de inserir novo plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a15-finalizando-caso-de-uso-de-inserir-novo-plano.md) · [Finalizando caso de uso de editar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a17-finalizando-caso-de-uso-de-editar-plano.md) →

## Transcrição

**[00:00]** Continuando, vamos abrir aqui a nossa interface Aqui ó, beleza E qual que é o próximo? A gente já fez o insert, o find, o paginate E agora a gente fez o insert Por último agora vamos fazer esse update Beleza, o update vai ser bem semelhante Ou seja, a gente tem que fazer o use case pra gerenciar esse cara aqui Aqui está essa parte do domínio agora Novamente vamos começar pelo teste Se você quiser vir aqui e pegar isso aqui do create Dar um ctrl shift s aqui e criar um novo a partir dele Dá certo também, muda pouca coisa Agora então vou fazer o nosso edit use case unit test Botou aqui a extensão Beleza Então aqui a gente já dá um use no nosso use case E vamos lá Vamos fazer um use case Recebe new edit.useCase

**[01:43]** Define que tem que ter o repositor Importa aqui o nosso repositor A gente extrai isso aqui pra uma variável Pra conseguir definir os métodos aqui que vai ter que ter Então vamos lá para o nosso edit use case Neste namespace a gente define aqui Então dentro de core, plan, application, use case Namespace é core Pronto, aqui já está certinho Aqui já para de acusar erro também Maravilha Vamos definir também o nosso método execute Por enquanto não vou definir um parâmetro Aqui já dá erro Então a gente vem aqui e implementa o execute Veja que a gente está exercitando bastante a questão do TDD Aqui vai ter um retorno void Beleza, por enquanto apenas isso Só para não ter erro E aqui a gente já pode não fazer Validar o retorno, enfim Uma infinidade do que a gente pode ter Vou jogar esse nosso mockery pra fora aqui

**[03:30]** mockery repositor, chama-se essa variável Beleza, e aqui a gente tem que implementar os métodos Exatamente como está aqui Só para evitar erros no nome Progressive Progressive update Que é o método repositor Aí a gente pode até ver que se chamou Faz o times, o once, tanto faz Uma vez O limite Beleza Se eu voltar isso aqui já vai falhar Porque não chamou o nosso método Maravilha, veja aqui, não chamou ele Então agora vem aqui Faz passar, então faço dis Repositor O nosso método update O plano é um update que ele tem Se ele precisa de um plano, então vamos criar aqui um novo plano Plan Recebe new plan Onde eu passo o name E eu passo a description do plano Muito bom Acho que já não dá erro mais Vamos apertar esse plano aqui Certo

**[05:11]** Vamos salvar agora Já vai passar Maravilha A saída aqui, ele me devolve um plano Uma de Entity Ele me devolve justamente a nossa Entity E essa saída Eu poderia retornar a própria entidade? Poderia Mas a gente já tem um Ditto de saída padrão Então toda vez que a gente vai retornar aqui esse Ditto de saída padrão Ok Também poderia retornar um True ou Falso Falar ela deu certo, o update não falhou Poderia também Beleza, então aqui eu já vou definir esse response Pra trabalhar o próximo Então response E agora faço nosso expect Expect Esse response To be instance of Opa Instance Output Plan Beleza Ele já vai falhar Forçando aqui bem o nosso ciclo de TDD Já falhou E agora Em vez de retornar Uma Entity Eu retorno um Output Plan Então no teste manda Agora a gente pega o nosso Output Plan DigitO E converte essa Entity Para o tipo dele Apenas isso Já volta a passar

**[06:51]** Opa Ainda falhou Por conta aqui do ID Porque ele espera aqui um ID E o nosso Mock Ele não tem saída ainda Nesse cara Faço um return E nesse return a gente retorna A nossa Entity Maravilha, lembrando que essa Entity Também eu poderia Mock ela, sem problema algum Podia Mock ela, criar um método ID ali Para retornar um ID, eu teria até mais controle Mas enfim, então veja aqui A gente está seguindo aqui bem a risca E está bem caminhado já Aí na próxima aula A gente já valida aqui a entrada E exatamente também Os valores que está retornando Então por hora já está ok Isso é o que a gente precisa e bora continuar

---

← [Finalizando caso de uso de inserir novo plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a15-finalizando-caso-de-uso-de-inserir-novo-plano.md) · [Finalizando caso de uso de editar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a17-finalizando-caso-de-uso-de-editar-plano.md) →
