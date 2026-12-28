---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação de Usuário"
aula: 3
titulo: "Corrigindo os casos de uso de usuário"
duracao: "07:11"
status: transcrita
conteudo_id: 13476
video_id: "bd81cc65-bb59-43d5-91de-fb0f670d461d"
temas: []
---

# Corrigindo os casos de uso de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação de Usuário](f340-m12-camada-de-aplicacao-de-usuario.md)

← [Corrigindo os nomes dos casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a02-corrigindo-os-nomes-dos-casos-de-uso-de-usuario.md) · [Camada de infra de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a04-camada-de-infra-de-usuario.md) →

## Transcrição

**[00:00]** então agora que a gente refatorou todos os nossos GTOs, já definiu eles como vai ser vamos lá para o nosso use case aqui dentro de application, tem aqui todos os nossos use case primeiramente neste, é o stem aqui, e user eu podia, como eu disse, utilizar uma vector, utilizando o pattern builder para fazer isso então aqui eu vou passar a informação para a informação, então passo o name para mim, gtoName lastName, gtoLastName o tipo, aí aqui como objeto de valor não posso simplesmente usar isso, então tenho que usar new, headers e no headers eu vou passar os valores, então hit do headers na verdade aqui o próprio header já é um objeto de valor no próprio GTO então estou tranquilo no momento que eu for passar isso aqui para cá, eu já tenho que utilizar o waiters então está certo, simplesmente passar aqui um waiters mais fácil o pronto, inserir o user, inserir o usuário por enquanto não estou me preocupando com eventos de domínio, coisa que a gente vai ter simplesmente criando esse carinha, está tudo certo ok, delete está ok botar na escala, delete

**[01:40]** o edit tem que corrigir também o usuário a gente faz o update, vamos ver o que tem no update desse usuário então eu posso atualizar o nome e o lastName e eventualmente posso atualizar a age name se eu quiser atualizar a idade também o input vou editar aqui eu não vou editar tudo isso, vou editar apenas o ID o nome, o lastName e a age, eu não vou atualizar o endereço do usuário nem tem método para isso porque o nosso user não tem nenhum para atualizar isso nem precisa atualizar o endereço, eventualmente precisasse eu atualizaria age, ele é opcional eu vou deixar o valor de full e nul por que? porque aqui, agora eu faço assim eu pego o age, é um parâmetro opcional verifico se o nosso DTO informou a age, se não se informou coloca ele, se não coloca já tinha pronto vamos ver se tem algum erro aqui está ok aqui já acabou de contar um erro, vamos ver por que

**[03:20]** no momento que a gente faz essa conversão, converte essa declas eu estou passando o valor errado o nosso output, os valores corretos se a gente recapitular aqui se a gente atorna um OutputUserDTO e cada item aqui, a gente pega um STDclass que a gente recebeu do repositório e converte esse valor para o tipo do nosso OutputDTO se eu tivesse recebido aqui, obviamente se eu declarasse um próprio objeto da entidade, eu passaria ele para aquele convert ele tem o nome de FromEntity, veja que tem o nosso método FromEntity e eu poderia utilizar ele como eu não tenho, faço o nome deixa eu voltar aqui o nome, eu tenho o lastName eu tenho o Age, Adress, Type vamos ver aqui aqui mudou um pouco vamos ver o que está errado ID, Name, Age e um Array com endereço o tipo aqui ele vai retornar um String e está tudo certo o endereço aqui pegou um pouco porque ele espera um Array

**[05:04]** pegou um pouco, então o que eu faço agora? O que eu vou retornar no endereço? e ainda por que está dando um erro aqui ainda? deixa eu começar ele de novo aqui porque fica mais fácil do que ele ficar usando esse erro que só atrapalha vamos lá passo o ID, Name lastName agora o fullName e o std class aqui não vai ter o fullName, aí aqui eu tenho que combinar no caso, o std class name com o lastName próximo, Age e aqui no endereço eu tenho que montar aqui um Array aqui, Preach, vou declarar retornado o endereço dessa forma vou fazer mais informações, State, Calc, Zip Code por último o Number o Number já está lá em cima, então já está certo perfeito o Number aqui como pode ser nu, posso fazer aqui fazer uma linha int

**[06:44]** nu mesmo, problema não pronto, agora acho que todos os nossos cases estão prontos está tudo certo, então o que a gente tem que fazer agora é criar a nossa camada de infra, que é justamente ali a implementação do repositório e depois disso fazer testes, como a gente vai pegar eventuais erros que ficaram aqui é isso aí, e bora continuar

---

← [Corrigindo os nomes dos casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a02-corrigindo-os-nomes-dos-casos-de-uso-de-usuario.md) · [Camada de infra de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a04-camada-de-infra-de-usuario.md) →
