---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração usecases de gêneros"
aula: 4
titulo: "Testes de integração usecase de listagem de gênero"
duracao: "05:21"
status: transcrita
conteudo_id: 8036
video_id: "69e97f8e-079b-4cba-82dd-414873544700"
temas: []
---

# Testes de integração usecase de listagem de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração usecases de gêneros](f338-m13-testes-de-integracao-usecases-de-generos.md)

← [Testes de integração testar as transactions](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a03-testes-de-integracao-testar-as-transactions.md) · [Testes de integração usecase de listagem de vários gêneros](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a05-testes-de-integracao-usecase-de-listagem-de.md) →

## Transcrição

**[00:00]** Então agora nós vamos fazer a nossa listagem de uma categoria, não de categoria, de gênero, e principalmente a gente vai fazer aquele teste de validação, por exemplo, se eu tento listar um gênero que não existe, está instalado no exception, a gente já sabe que está, porque esse teste ficou no próprio repositor, mas a gente pode repetir aqui, embora não seja o papel do próprio use case lidar com essa exceção, quem lida é o próprio repositor, ele joga para cima e já está tudo certo, mas de qualquer forma vamos fazer aqui o nosso teste. Vamos jogar a nova classe de teste, aqui é o nosso terminal, já está passando o último comando, deixamos o create, agora a gente vai ter os lists aqui, vou copiar aqui do nosso create algumas coisinhas, como por exemplo, essa partezinha aqui, e a gente faz o nosso teste list, o nome é de testfindbyid, importar essas classes, listmodel que nada mais é do que é o gênero, vou ter que copiar desse outro que vai adiantar para a gente também, temos o use case, temos que importar esse cara, o que ele recebe, este daqui, no console

**[02:13]** ele recebe apenas o repositor, bem simples, não precisa de nada desses outros aqui, simplesmente o nosso repositor aqui, já joga direto o que fica mais em fruto para a gente, só isso, importar tudo isso, esses imports que a gente fez aqui nem precisa, é mais limpo, isso aqui eu nem vou utilizar, então ok, vamos chamar aqui o nosso execute, primeiro a gente tem que passar o nosso gênero, input.gto, e o que é que esse cara te espera, a gente passa o id, então, passo o meu id, e onde que eu tenho esse id, a gente tem que depois testar o gênero no banco, pego o nosso model, vector, e create, eu pego um id válido, ou seja, um id que realmente está lá no banco, que existe, vamos fazer isso com um chamado responses key, aí a gente pode verificar se realmente existe no banco, por exemplo vamos dizer, password, database has, vou verificar se na tabela de gênero existe algo cujo o id seja igual a gênero id, não é verificar se existe no banco, vai existir porque a gente

**[03:59]** inseriu aqui, no caso eu quero listar, então o teste aqui está errado, vou verificar aqui que ele está me retornando, no banco ele já existe, passando isso, assert equals, eu quero verificar se está retornando o item correto, não quero verificar se ele retornou o que eu tinha inserido, o id, esse cara que me retorna um detune de saída, é igual ao que ele me retornou, posso verificar o id, posso verificar o name, para verificar se retornou o item cujo o name é correto, e qualquer outra coisa que eu queira verificar, bota aqui, passou certinho, beleza, é isso, agora vou fazer um outro teste também, duplico esse cara, onde eu vou passar um valor fake, mas o fake como eu disse, ele não precisa aqui, acho que é até desnecessário, porque a gente já tem essa avaliação na própria camada de infra, e lá que realmente fora exception, então eu vou fazer a verificação que vai ficar duplicado e tem uma responsabilidade que este teste de certa forma está abraçando para ele aquilo que ele não tem, só da gente verificar se ele está retornando o exception aqui, e já está ok, exception é exception, a nossa infra que tem que instalar ela, e vida que segue.

---

← [Testes de integração testar as transactions](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a03-testes-de-integracao-testar-as-transactions.md) · [Testes de integração usecase de listagem de vários gêneros](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a05-testes-de-integracao-usecase-de-listagem-de.md) →
