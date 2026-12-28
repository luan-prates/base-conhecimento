---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 5
titulo: "Usar validação do tipo dos itens do array na entidade"
duracao: "04:24"
status: transcrita
conteudo_id: 11421
video_id: "c30f4a86-5d30-4fd3-a6fe-e5d98a4d60b2"
temas: []
---

# Usar validação do tipo dos itens do array na entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criar validação do tipo dos itens do array](../m15-genre/f339-m15-a04-criar-validacao-do-tipo-dos-itens-do-array.md) · [Criando o teste do caso de uso de listagem de um genre](../m15-genre/f339-m15-a06-criando-o-teste-do-caso-de-uso-de-listagem-de-um.md) →

## Transcrição

**[00:00]** Agora que na aula passada a gente criou o nosso Domain Validation, justamente para validar os itens do ArraySet do tipo UID, que são valores válidos, agora está bem fácil a gente ir lá na nossa entidade de Genre e aqui na validação eu vou chamar agora o nosso meta, que a gente acabou de criar na aula passada, que é justamente o ArrayTypeItems, o UID, que a gente passa nas categorias itens e beleza agora vamos lá no nosso teste, onde é a UnityTest, vou rodar todos os testes aqui desse cara, depois eu rodo isso, já vamos testar especificamente, colocar a quantidade de testes por bit, só para ficar diferente, vou deixar assim Beleza, então o que nesse caso a gente espera, eu espero que esteja um exception show true exception if values of Array not UID, então se os itens do Array não forem do tipo objeto de valor UID é para dar um exception, então aqui eu vou pegar e o que que eu vou fazer, eu vou criar uma nova Genre, então meu Genre, nesse Genre vou passar o único campo, os campos obrigatórios, então o name, vou passar um valor válido, eu quero que passe neste, e no category ArrayDis, eu quero que seja um exception então vou passar aqui um valor inválido, um string, 1, 2, 3, estamos passando um ID inválido

**[01:42]** e aqui ele vai falar em Invalid, Invalid, Argument, Invalid, Argument, Perception então ele vai dar esse tipo de exceção, assim que eu espero, olha o teste aqui, passou, beleza agora eu vou criar um segundo teste, porém ele tem que criar normalmente, então vou criar um Genre recebe meu Genre, e agora eu vou passar um valor válido, então eu passo aqui um UID vou gerar aqui um UID, que é justamente o nosso Value Object, Random, então passando um valor realmente válido passando apenas um, pode ser o quanto você quiser, vou só mudar esse texto aqui para diferença então se vai passar, nesse caso tem que passar, porque a gente está passando valores válidos então aqui eu posso fazer um Expect, só para verificar, Expect, posso mudar qualquer coisa aqui só para ter algum tipo de exceção, por esse teste que não dá Warning, subir, subir, então vou pegar aqui

**[03:30]** nossas categorias, e eu espero que esse valor, seja igual a isso, vamos fazer um Count aqui de novo vou pegar as categorias e espero que seja 1, verdade, vou rodar esse teste aqui, passou, maravilha vou rodar todos os testes do arquivo, veja que todos estão passando com sucesso, veja aqui, todos passaram bonitinho com isso é o que a gente precisa, e com isso agora eu garanto que os tipos dos itens do nosso Array, ou seja os valores que eu passar aqui, são valores realmente corretos, se eu passo um valor inválido, não vai funcionar nossa entidade não é criada, ela só cria no estado realmente válido, isso é algo bem importante e agora está validado, então é isso aí, e bora para a prática

---

← [Criar validação do tipo dos itens do array](../m15-genre/f339-m15-a04-criar-validacao-do-tipo-dos-itens-do-array.md) · [Criando o teste do caso de uso de listagem de um genre](../m15-genre/f339-m15-a06-criando-o-teste-do-caso-de-uso-de-listagem-de-um.md) →
