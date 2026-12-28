---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 7
titulo: "Testando o retorno da entidade do repositório"
duracao: "03:21"
status: transcrita
conteudo_id: 13092
video_id: "c59a554e-b0d9-4057-86df-9489d7645de4"
temas: []
---

# Testando o retorno da entidade do repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testando exceptions do repositório com o pest php](../m09-camada-de-infra-de-planos/f340-m09-a06-testando-exceptions-do-repositorio-com-o-pest-php.md) · [Testando o find all retornando vazio](../m09-camada-de-infra-de-planos/f340-m09-a08-testando-o-find-all-retornando-vazio.md) →

## Transcrição

**[00:00]** então agora que a gente já validou que está instalado no exception, o nosso próximo passo é justamente verificar se está tornando o valor correto então eu posso duplicar este carinha daqui, nosso teste, certo? eu vou falar agora return entityPlan plano já é um entity, vou falar simplesmente entity apenas isso, ok? agora eu vou passar um plano válido então para isso eu vou precisar criar um plano, como que eu crio um plano? eu preciso criar ele no banco de dados, porque se não eu encontrei 6 dígitos no banco de dados eu tenho que instalar um exception, agora a gente entra no próximo passo que é justamente criar uma vector para persistir um plano, vamos fazer essa brincadeira PHP item make e dois pontos, vector, plano, vector criou a nossa vector, vou abrir ela aqui e vamos implementar a nossa vector então aqui eu passo os valores, então primeiramente o nome o description e o id vai gerar aqui pra mim bonitinho, então agora, porque o nosso modo é o plano ele está utilizando o vector, então hasVector, só isso agora o que a gente pode fazer? eu vou gerar um novo plano vou chamar de PlaneVector, recebe o plano, o nosso model plano, no caso o model

**[01:50]** vector, create, vai criar um novo plano, beleza, então a gente vai ter um registro agora então posso passar um valor válido, retorno aqui o id e isso aqui me retorna uma entity e agora eu posso fazer nossos expects, se não vou fazer um close então faço um expect e eu posso verificar se retorna o plano correto, então vou verificar que é sim eu espero que o nosso entity id ele seja igual ao nosso PlaneVector por enquanto eu publicava apenas esse, depois a gente verifica os outros vamos rodar aqui o nosso teste de novo passou, então já está retornando o valor certinho agora que eu pego o name e verifico se retornou o name certo eu mesmo faço para a description ok, muito bom, então veja que está funcionando certinho então está retornando a nossa entity quando ela realmente existe, retornando os valores corretos, então isso é o que a gente precisa e bora continuar

---

← [Testando exceptions do repositório com o pest php](../m09-camada-de-infra-de-planos/f340-m09-a06-testando-exceptions-do-repositorio-com-o-pest-php.md) · [Testando o find all retornando vazio](../m09-camada-de-infra-de-planos/f340-m09-a08-testando-o-find-all-retornando-vazio.md) →
