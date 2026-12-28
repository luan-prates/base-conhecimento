---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Trabalhando com GraphQL"
aula: 7
titulo: "Adicionando CastMembers"
duracao: "04:02"
status: transcrita
conteudo_id: 15047
video_id: "4ca8d9ae-3c39-43a3-9b15-2735f618b20e"
temas: []
---

# Adicionando CastMembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Trabalhando com GraphQL](f342-m11-trabalhando-com-graphql.md)

← [Testando a API GraphQL](../m11-trabalhando-com-graphql/f342-m11-a06-testando-a-api-graphql.md) · [Configurando o Keycloak](../m12-ajustando-autenticacao/f342-m12-a01-configurando-o-keycloak.md) →

## Transcrição

**[00:00]** Agora, pessoal, como exemplo, a gente vai adicionar um outro modelo aqui, que vai ser o castMembers, tá bom? Então, você vai perceber que a gente vai fazer praticamente um copia e cola, né? Aqui, ó, categoria domain, agora vai ser castMemberDomain. Vamos importar ele lá de domain. Opa, castMember. Import. castMember as castMemberDomain. Ótimo, já deve estar aqui, perfeito. Altera aqui para castMember. Ele tem id, ele tem name, mas ele tem type. E aí, mais uma vez, poxa, não sei que tipo é, não quero me preocupar caso esse tipo mude, não quero ter que ficar mudando aqui nas nossas camadas mais externas. Então, a gente simplesmente vai utilizar o Strawberry.auto O nosso meta, claro, continua o mesmo, o nosso result continua o mesmo porque ele é genérico, um T e aqui a gente vai copiar o getCategories para um getCastMembers e atualizar os valores, por exemplo, castMemberSortableFields vamos importar isso aqui maravilha, castMemberSortableFields.name se eu não me engano, perfeito, name sortDirection, mesma coisa, result, aqui vai ser um castMember e aqui vai ser um list, castMember, um repositório que vai ser getCastMemberRepository.

**[01:25]** Vamos importar isso aqui também. Mais uma vez. Use case Execute, tudo igual. Retorna o result. Aqui, castMember ponto fromIdentic castMember for, para cada um fechei aqui sem querer, para cada um desses castMembers em output.data meta from identity output meta, então com isso já temos aqui o nosso resolver, só falta a gente registrar esse campo aqui na nossa query castMember vai ser um result de castMember com o strawberry field igual olha só, um resolver igual a getCastMembers e é isso, vamos ver se isso já funcionou deixa eu verificar aqui se meu terminal tá com algum erro parece que sim define description ah tá, já sei deixa eu voltar aqui, eu acho que eu tô, ah não, é o erro que eu tinha copiado e ele tava falando, olha só o seu tipo aqui tá definindo um campo que não tá no nosso campo base, tá bom? Porque ele só tem name type. Então, já tirei o description que estava aqui.

**[02:26]** Então, a princípio, vou até parar aqui e rodar de novo para verificar se está tudo ok. Parece que está tudo ok. Rodando na porta 8001. Isso significa que o nosso FastAPI também já deve estar atualizado automaticamente. Ó, nosso categories continuou funcionando. E agora vamos fazer o seguinte. Deixa eu fechar aqui. E vamos executar aqui agora para Cast Members. Eu quero Data. E aí, por exemplo, só o EasyDash. Olha que legal. Temos aqui Categories e tem os Cast Members só com EasyDash. Ah, mas eu quero também o nome dos Cast Members. Aí você adiciona aqui. Olha só. Cast Members. Griselda Bench, Jane Doe, John Doe, e se você quiser o tipo, está aqui também o tipo dos seus Cast Members. Então com isso você vai perceber que, olha só, a gente faz apenas uma requisição e consegue selecionar todos esses dados, tá bom? Então é sim que essa é uma das vantagens que a gente tem ao utilizar o GraphQL e com isso a gente consegue finalmente fazer a integração, ou melhor, a adição de uma a outra entidade. E com essa nossa última aula aqui desse módulo, eu queria deixar pra vocês o desafio, talvez seja bem previsível, de adicionar, é claro, testes para QCast Members e também adicionar vídeo e gênero como outros endpoints nessa nossa API aqui, tá bom? Então, aqui, tá bom? Então, basicamente vai ser seguir ali o passo a passo do que a gente fez, e os testes sobre escrevendo o GetRepository, enfim, fazendo tudo que vocês já sabem fazer, mas eu acho que vai ser bem legal para vocês praticarem, ao invés de só eu ficar aqui, né, mostrando para vocês como faz, e fica isso o exercício para vocês então, tá bom?

---

← [Testando a API GraphQL](../m11-trabalhando-com-graphql/f342-m11-a06-testando-a-api-graphql.md) · [Configurando o Keycloak](../m12-ajustando-autenticacao/f342-m12-a01-configurando-o-keycloak.md) →
