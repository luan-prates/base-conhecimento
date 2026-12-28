---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Genre"
aula: 11
titulo: "Ajustes nos testes unitarios dos usecases de categoria"
duracao: "03:12"
status: transcrita
conteudo_id: 14925
video_id: "3335d9df-48bb-4270-b4eb-3b2c408eac6e"
temas: []
---

# Ajustes nos testes unitarios dos usecases de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Genre](f345-m08-genre.md)

← [Fazendo atualização de uma so vez nos registros relacionados](../m08-genre/f345-m08-a10-fazendo-atualizacao-de-uma-so-vez-nos-registros.md) · [Construindo agregado de Video](../m09-camada-de-aplicacao-video/f345-m09-a01-construindo-agregado-de-video.md) →

## Transcrição

**[00:00]** Então, beleza? Continua essa saga aqui no nosso API do catálogo. Agora vamos terminar essa parte ali do gênero que tinha dado alguns erros nos testes e na verdade era por conta daqueles dois métodos que nós acrescentamos nas últimas aulas para poder verificá-las se só tinha uma categoria ativa ou excluída no relacionado e agora nos nossos testes de unidade nós temos que fazer um mock dos dois métodos, porque nós não implementamos como eu tinha explicado a gente teria que ter para poder fazer essa verificação aqui, ter um storage e um array shared entre os repositórios em memória, como a gente não tem isso, então faz um bypass ali no repositório, no método do repositório.

**[01:08]** do useCase de sincronização de salvar ou atualizar, a gente só chama a instância do repositório, faz um mock implementation e ele substitui a implementação do método, a mesma coisa que no delete. Então, eu até rodei os testes novamente aqui, e aí já está tudo passando. E o que é legal disso tudo, veja, que a maioria dos testes, na verdade, que nós estamos fazendo, são testes de integração. Tudo isso rodando com o teste container, rodando apenas em 4 segundos. Claro que daria para poder até atualizar esse tempo aqui, melhorar, na verdade. Se eu quisesse colocar mais workers agora, eu posso jogar aqui workers no Jest e rodar esses testes com... Provavelmente daria para poder reduzir pela metade aqui tranquilamente, sem usar muitos recursos.

**[01:56]** Então agora, pessoal, com isso aqui feito, os testes já estão passando, nós vamos partir pra parte do vídeo e não vão ter muitas coisas envolvendo o vídeo como a gente teve no microserviço número 1 ali, que teve a questão do de fazer o upload, né, aquela história toda de fazer a conversão, nós aqui só estamos recebendo as informações então vai acabar envolvendo ali os relacionados vai ter aquela história desses dois métodos, tanto no cast member quanto no gênero, para impedir que o vídeo fique inconsistente, que ele fique com as informações que não estejam corretas para a busca. Mas no vídeo vai ter algo diferente que é justamente a busca, é ali que a gente tem que ter uma busca muito boa, justamente a busca. É ali que a gente tem que ter uma busca muito boa, conseguir encontrar o vídeo com os termos, permitindo que o usuário escreva palavras erradas, coisas incorretas, e mesmo assim a gente consiga retornar alguma coisa ali com o vídeo. Então, a gente vai se concentrar mais nessa parte. O restante eu vou acabar trazendo já as implementações para a gente poder adiantar que não tem porque ficar fazendo tudo do zero, então vamos seguir nossa saga é isso aí e até a próxima

---

← [Fazendo atualização de uma so vez nos registros relacionados](../m08-genre/f345-m08-a10-fazendo-atualizacao-de-uma-so-vez-nos-registros.md) · [Construindo agregado de Video](../m09-camada-de-aplicacao-video/f345-m09-a01-construindo-agregado-de-video.md) →
