---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 18
titulo: "Finalizando caso de uso de editar plano parte final"
duracao: "06:24"
status: parcial
conteudo_id: 12802
video_id: "98eaa042-d084-4a08-ada1-6f0aa1fecf01"
temas: []
---

# Finalizando caso de uso de editar plano parte final

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Finalizando caso de uso de editar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a17-finalizando-caso-de-uso-de-editar-plano.md) · [Estourar uma exception quando nao encontrar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a19-estourar-uma-exception-quando-nao-encontrar-um.md) →

## Transcrição

> A legenda da plataforma termina em 02:26 de 06:24. O restante está pendente.

**[00:00]** Continuando aqui, o que a gente vai fazer agora? Tem um pequeno ponto, por que? Quando eu vou editar uma entidade ou seja, quando a gente edita esse cara aqui eu tenho que pegar a entidade que já existe se não existe essa entidade tem que instaurar um exception ponto super importante que a gente ainda não validou tem que validar esse ponto também pra verificar se a entidade que não existe ele está instaurando um exception eu estou delegando a responsabilidade de instaurar esse exception pro repositório então a gente tem que validar isso no teste se realmente está instaurando esse exception assim como tem que instaurar e vamos lá eu vou pegar essa entidade que já existe vou pegar aqui, entity vou chamar de plano posso, vamos fazer o nome aqui depois a gente muda de onde eu vou pegar esse cara?

**[00:50]** vou fazer um dis antes de fazer isso, aliás melhorar essa coisa aqui deixa exatamente como estava deixa assim e o que a gente vai fazer? eu vou esperar ele instaurar um exception aqui nesse nosso mocker eu vou criar um novo carinha que é justamente o findById a gente vai ter o findById findById e eu vou ver se ele chamou ele uma vez e não chamou porque não tentou recuperar uma entidade foi que o primeiro recupera ela pra atualizar os dados dela pra depois em si fazer a alteração olha só, não chamou já instaurou o exception que eu preciso agora se eu venho aqui nosso plano vai vir de dis repositor findById d beleza onde eu passo esse id aqui nesse edit, faltou um ponto importante que é justamente o id veja que a gente não validou esse ponto aqui então aqui veja que eu tenho que passar este id esse id a gente pode utilizar o id que a gente criou nosso value object beleza ...

---

← [Finalizando caso de uso de editar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a17-finalizando-caso-de-uso-de-editar-plano.md) · [Estourar uma exception quando nao encontrar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a19-estourar-uma-exception-quando-nao-encontrar-um.md) →
