---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 8
titulo: "Testes e2e e recuperar plano pelo id"
duracao: "02:50"
status: transcrita
conteudo_id: 13648
video_id: "19b50fad-498a-4f07-8819-e18cfdd4d33f"
temas: []
---

# Testes e2e e recuperar plano pelo id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Testes e2e de validação](../m14-final/f340-m14-a07-testes-e2e-de-validacao.md) · [Testes e2e e interceptar exceptions no laravel](../m14-final/f340-m14-a09-testes-e2e-e-interceptar-exceptions-no-laravel.md) →

## Transcrição

**[00:00]** então vamos continuar aqui, o que é o próximo que a gente vai fazer agora? temos a listagem, a inscrição, vou fazer aqui no nosso Folder então aqui eu pego o nosso plano não vou pegar do model, obviamente, a gente passa pelo nosso use case vamos lá, vamos injetar aqui o nosso use case sketch, plan, use case use case vou botar aqui use case nosso show return new first, plan, pronto a gente criou a implementação e agora vamos usar o teste vou deixar esse teste aqui, depois desse describe teste show, return, plan i, i, j certo? function vou criar um novo plano aqui vamos lá fechamos o nosso plan shows, passamos o nosso plan id que é o plano que eu acabei de criar aqui o status tem que ser ok estrutura é essa, perfeito é isso aqui ó passou, maravilha

**[01:42]** então qual é o próximo agora que a gente tem que fazer e se eu tentar criar um plano que não existe show, return certo? quando o plano aqui a gente tem um ponto bem interessante plan not found beleza, então aqui eu não vou criar um plano eu vou passar um id inválido eu vou passar aqui um fake id e esse status aqui eu quero que seja um not found found, 404 maravilha e vou validar se isso aqui vai dar certo não vai dar certo, vai retornar um erro 500 porque o nosso domínio ele estoura uma exceção se você patrolhar logo vai ver que ele estoura uma exceção e o que a gente vai ter que fazer tá certo a gente vai ter que deceptar aquela exceção que estourou e retornar o objeto JSON com ela então eu vou mostrar na próxima aula como a gente intercepta essa exceção e faz essa correção e bora continuar

---

← [Testes e2e de validação](../m14-final/f340-m14-a07-testes-e2e-de-validacao.md) · [Testes e2e e interceptar exceptions no laravel](../m14-final/f340-m14-a09-testes-e2e-e-interceptar-exceptions-no-laravel.md) →
