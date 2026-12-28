---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 23
titulo: "Refatorar o stub de paginação"
duracao: "01:46"
status: transcrita
conteudo_id: 13208
video_id: "a4619f8f-ddd5-419b-b41a-87a60949d72b"
temas: []
---

# Refatorar o stub de paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Refatorar o repositório para retornar a página atual](../m09-camada-de-infra-de-planos/f340-m09-a22-refatorar-o-repositorio-para-retornar-a-pagina.md) · [Refatorar mover a interface de paginação](../m09-camada-de-infra-de-planos/f340-m09-a24-refatorar-mover-a-interface-de-paginacao.md) →

## Transcrição

**[00:00]** eu rodei aqui um composer check justamente para passar o pinch, corrigir os nossos arquivos que não estão seguindo aqui um folder style ok, não estão seguindo a psr ele corrigiu e pegou um outro bugzinho por que? a gente tem aqui um stub que a gente criou chamado pagination stub e ele implementa aquela interface então, só dar um commit aqui vector style with level pinch perfeito qual que é o ponto? aquele nosso pagination stub ele implementa essa interface aqui porém essa interface a gente mudou bastante inclusive ela tem esse método aqui a implementação de alguns outros métodos mudaram basicamente o erro dele a gente não implementou esse cara no current page eu vou retornar aqui um novo e acima de todos os outros métodos também mudaram veja aqui first page pode retornar vazio next page pode retornar um novo também e o previous page também pode retornar eventualmente um novo moda aqui um composer check novamente para fazer um hint e rodar todos os nossos testes pronto então com isso a gente resolveu um bug por isso que é importante os testes, então por exemplo a gente mexeu em uma coisa estragou um stub que implementa a mesma interface então por isso que é importante a gente sempre ter um teste com uma cobertura geral

**[01:41]** a gente vai melhorar ainda mais esses pontos é isso aí e bora continuar

---

← [Refatorar o repositório para retornar a página atual](../m09-camada-de-infra-de-planos/f340-m09-a22-refatorar-o-repositorio-para-retornar-a-pagina.md) · [Refatorar mover a interface de paginação](../m09-camada-de-infra-de-planos/f340-m09-a24-refatorar-mover-a-interface-de-paginacao.md) →
