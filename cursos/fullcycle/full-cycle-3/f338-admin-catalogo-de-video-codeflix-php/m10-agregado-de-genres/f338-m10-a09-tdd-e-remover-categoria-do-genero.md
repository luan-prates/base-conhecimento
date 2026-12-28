---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Agregado de genres"
aula: 9
titulo: "TDD e remover categoria do gênero"
duracao: "06:36"
status: transcrita
conteudo_id: 7935
video_id: "b9dff380-046d-4174-8b35-af0d564aadf0"
temas: []
---

# TDD e remover categoria do gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Agregado de genres](f338-m10-agregado-de-genres.md)

← [TDD e adicionar categoria ao gênero](../m10-agregado-de-genres/f338-m10-a08-tdd-e-adicionar-categoria-ao-genero.md) · [Criar a interface do repositório de gênero](../m10-agregado-de-genres/f338-m10-a10-criar-a-interface-do-repositorio-de-genero.md) →

## Transcrição

**[00:00]** Ok, a gente já tem a nossa lógica que adiciona uma categoria ao nosso Genua, e se eu quiser fazer o contrário, quiser remover uma categoria do Genua, então o que a gente vai fazer? Eu vou repetir esse método aqui, quando a gente vai remover, a gente precisa dar essa lógica também. Agora vamos fazer o nosso remove, vamos, se lembrei que o valor de foca, em cima a gente vai verificar tudo certinho, vou adicionar aqui algumas categorias, só para a gente ter algo. Ao invés de adicionar aqui também, aí vale também você pensar como que é implementar aqui, por exemplo, quando você for atualizar, você já vai ter essas categorias no banco, ou seja, esses IDs aqui que vai estar persistindo no banco, então eu poderia também deixar esse aqui no nosso próprio consultor, de forma que eu receberia isso aqui, não tem problema.

**[00:54]** Se eu fizer assim, não tem erro algum fazer dessa forma. Não tem problema fazer desse jeito aqui, não tem problema, porque assim, quando eu crio a categoria, eu já posso passar aqui, as categorias ID, com array das categorias, vamos supor que eu já tenha essa daqui, vou repetir ela, perfeito, vamos ver a quantidade de MC2, vai passar, espero que passe, passou, e eu vou remover então, vamos usar a nossa lógica para remover, vou remover uma categoria qualquer, no caso vou remover, vou até gerar duas aqui para ter valores certinhos, vou gerar um novo, inserir duas categorias diferentes, o nosso general, verificar a quantidade, agora vou remover, passo o general, a gente tem o nosso ID de categoria, eu vou chamar agora esse de remove, o nome do parâmetro que eu quero que passe para lá, até agora, ID, eu vou passar o ID da categoria que eu quero que remova, aqui você poderia até verificar se removeu realmente a categoria correta, vale este teste, interessante, beleza, vou remover, agora eu verifico se a quantidade

**[02:37]** já passou para 1, e teoricamente é 1, beleza, perfeito, nosso AAA, onde a gente fez a implementação, a ação e a acertação, ok, agora vamos implementar aqui o nosso method removeCategory, com essa assinatura, que vai ser relativamente semelhante ao nosso add, agora eu vou remover, aqui já para de dar erro, e como a gente pode fazer para remover, a primeira coisa que a gente tem que fazer é achar, no nossa rede de categorias, essa categoria aqui, tem algumas estratégias para remover, você pode usar um map, um array, enfim, tem várias estratégias, vamos baixar aqui, usando a função arraySearch, lembrando que você tem várias estratégias, então eu vou pesquisar por categoria ID, no nosso array de categorias, ele vai me dar exatamente qual que é aqui, uma vez que eu tenho isso, eu posso simplesmente agora fazer um set, você vai encaixar qual que é o índice, eu me devolvo o índice, aqui no arraySearch, eu pego o nosso categoriasID, aqui eu tenho o índice dele, e agora eu faço um set desse índice, lembrando que, como eu disse, repeto, tem várias estratégias para fazer isso, fiz a implementação, vamos ver se está passando, ctrl alt r, passou,

**[04:21]** reduziu sim, aqui o que você pode fazer, a gente pode inclusive fazer um, para verificar se o valor que está aqui é este, ou seja, o que a gente não removeu, vou sair com o índice, passSearch, array, passSearch, array, passKey, qual que é a key que eu quero que tenha, no caso eu não preciso nem verificar aqui, eu posso fazer outra verificação, por exemplo, eu vou verificar aqui, vou fazer um assert, posso fazer um assert, verificar se o valor que ficou é igual ao valor da categoria que eu não removi, então eu pego aqui as categorias, no caso eu sei que tem apenas uma, então eu pego a da posição zero, então este aqui é o valor esperado, aliás, o esperado que tenha é este aqui que eu não removei, categoria 2, e aqui é o que a gente tem, vamos verificar se realmente removeu a categoria correta, opa, não passou, vamos ver o que é que eu pude ver, derpynote key zero, porque eu removei a zero, certo?

**[05:46]** Vamos ver o que é que tem nesta aqui, para ser mais fácil de a gente testar, pegar por índice ali e fica vago, acho que eu só tenho a 1, só está com o nosso array de 1, ok, vamos pegar pelo próprio 1, não tem problema, já que o nosso teste é fixo, faço assim, vou fazer um array map também, e aí tem milhões de estratégias, ctrl-alt-r, está passando certinho, vou rodar todos os testes aqui, vou dar um ctrl-j, vou rodar todos os testes de forma geral, vou pegar perto de um teste para ver se não errou nada, e está tudo perfeito, então é isso aí, e bora para a próxima aula.

---

← [TDD e adicionar categoria ao gênero](../m10-agregado-de-genres/f338-m10-a08-tdd-e-adicionar-categoria-ao-genero.md) · [Criar a interface do repositório de gênero](../m10-agregado-de-genres/f338-m10-a10-criar-a-interface-do-repositorio-de-genero.md) →
