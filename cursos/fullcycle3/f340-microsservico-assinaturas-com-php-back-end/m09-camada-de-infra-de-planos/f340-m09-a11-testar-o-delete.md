---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 11
titulo: "Testar o delete"
duracao: "04:48"
status: parcial
conteudo_id: 13096
video_id: "91df51c4-429b-4e61-9b5a-6eb0bb3ff162"
temas: []
---

# Testar o delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Validar o retorno do tipo dos items do array](../m09-camada-de-infra-de-planos/f340-m09-a10-validar-o-retorno-do-tipo-dos-items-do-array.md) · [Testar se update esta retornando null](../m09-camada-de-infra-de-planos/f340-m09-a12-testar-se-update-esta-retornando-null.md) →

## Transcrição

> A legenda da plataforma termina em 01:25 de 04:48. O restante está pendente.

**[00:00]** Continuando, agora a gente vai fazer o nosso DELETE. Então esse DELETE eu vou fazer algo diferente só pra mostrar a ideia da dinâmica. O que eu vou fazer? A gente pode, por exemplo, retornar um BULLY, dizendo se deu certo ou não. Então, se não encontrar o registro, eu posso EXTORAR EXCEPTION conforme a gente fez lá no nosso FIND BY ID, EXTORAR EXCEPTION falando que o registro não foi encontrado. Porém aqui eu vou fazer assim, se não encontrar o retorno FALSO, se encontrar e deletar, retorno TRUE. Se retornou FALSO, eu poderia até reescrever e escrever, retornar FALSO ou NULL. Porque se retorna NULL, por exemplo, EXTORAR EXCEPTION no meu USER CASE. A minha ideia é jogar essa responsabilidade pro USER CASE pra mostrar os dois cenários, pra mostrar que não tem certo e errado. Muita gente gosta de jogar no USER CASE porque você centraliza o USER CASE na lógica e deixa sua infra um pouco mais descartável. Enfim, então a gente vai seguir nessa linha. Então vamos pra brincadeira.

**[00:56]** Vamos abrir com o nosso TEST, com a repositor TEST, então eu vou criar um novo TEST, TEST TEST, TEST, TEST, TEST, TEST, TEST, TEST, TEST, TEST, TEST, TEST, TEST, TEST, TEST,

---

← [Validar o retorno do tipo dos items do array](../m09-camada-de-infra-de-planos/f340-m09-a10-validar-o-retorno-do-tipo-dos-items-do-array.md) · [Testar se update esta retornando null](../m09-camada-de-infra-de-planos/f340-m09-a12-testar-se-update-esta-retornando-null.md) →
