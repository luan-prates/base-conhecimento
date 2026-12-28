---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Gênero"
aula: 7
titulo: "Implementação do DeleteGenre"
duracao: "04:10"
status: transcrita
conteudo_id: 12024
video_id: "4bf966e1-696d-42d7-90ae-bca5e0167667"
temas: []
---

# Implementação do DeleteGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Gênero](f337-m10-gateway-de-genero.md)

← [Testes de Integração do DeleteGenre](../m10-gateway-de-genero/f337-m10-a06-testes-de-integracao-do-deletegenre.md) · [Testes de integração do SearchGenre](../m10-gateway-de-genero/f337-m10-a08-testes-de-integracao-do-searchgenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora nós vamos trabalhar na implementação do Delete Genry no repositório, para que os testes que nós criamos na aula anterior passem. Então aqui dentro do projeto infra.data.es dentro da pasta repositories, no arquivo genry repository, nós teremos o seguinte, nós vamos definir aqui um var response, que será uma chamada assíncrona, e para isso nós vamos colocar esse método como sendo método assíncrono, para o nosso client. E o método chamado será o método delete async. Nós precisamos aqui referenciar ou especificar qual que é o tipo de documento que nós queremos excluir, que no caso é genry model. Dessa forma o Elasticsearch, ou melhor, o Elastic Client saberá qual índice ele deverá utilizar para executar essa operação de exclusão. Nós vamos passar aqui o id, e vamos também passar o nosso cancelation token. Beleza? E aqui com esse response em mãos, nós podemos verificar o seguinte, se response.result é igual a result deleted, ou melhor, result not found, nós iremos lançar uma exceção, nós teremos aqui um throw new not found exception, e nós vamos colocar a mensagem de erro que nós colocamos nos nossos testes. Então vamos copiar de lá, para garantir que nós não teremos nenhum erro. genry delete genry, vamos copiar aqui essa definição, perfeito? Vamos colar aqui dentro, e agora ao invés de input id, nós teremos simplesmente id. E é isso, esse aqui é o nosso método delete async.

**[01:44]** Nós temos que colocar essa verificação aqui, relembrando, porque quando não há um documento com aquele id, o Elastic Client não lança nenhuma exceção, ele simplesmente manda esse result aqui como sendo not found. Caso contrário, caso seja algum outro tipo de exceção, aí sim nós teremos uma exceção, mas isso não é um comportamento padrão, nós precisamos nos lembrar disso. Então se nós dermos uma olhada aqui em service registration extensions, nós teremos o seguinte, throw exceptions. Então por padrão, o Elastic Client não lança essas exceções, ele vai nos enviar o result com o status correspondente da operação, então pode ser um status de erro, a operação não aconteceu lá no Elasticsearch, e portanto ele vai nos retornar as informações do erro através de algumas outras propriedades do nosso response. Mas o que vai nos indicar o status da resposta, o status da operação, será esse result aqui, tá? Mas se nós colocarmos throw exceptions, nós seremos modificados de qualquer erro que através de exceções. Então beleza, nós já temos aqui a nossa verificação, o nosso método supostamente já deve estar funcionando, pra nós garantirmos, claro, vamos executar os nossos testes. Você precisa garantir aí que o Elasticsearch esteja rodando na sua máquina, no Docker, e aqui eu já coloquei para executar, e nós temos um erro, né? Nós podemos verificar aqui qual que é o erro, está relacionado a fixture, e eu já sei o que é, se nós navegarmos até o genry, teste fixture, nós veremos aqui que nós não colocamos uma collection definition com o nome da nossa fixture. Então vamos colocar aqui, collection definition, name of genry test fixture, teremos aqui uma classe pública, public class, genry test fixture,

**[03:35]** collection, e esse cara aqui, ele precisa implementar icollection fixture, aqui está a definição da nossa genry test fixture. Deixa eu adicionar uma quebra de linha, e aqui simplesmente abrir e fechar chaves, e perfeito, a nossa collection aqui já está definida, nós vamos agora executar novamente, e verificar se agora nós temos aqui uma execução com sucesso, os testes estão rodando, e perfeito, os dois testes agora passaram, e dessa forma nós finalizamos o delete genry. Eu espero que você esteja gostando, nós nos vemos na nossa próxima aula.

---

← [Testes de Integração do DeleteGenre](../m10-gateway-de-genero/f337-m10-a06-testes-de-integracao-do-deletegenre.md) · [Testes de integração do SearchGenre](../m10-gateway-de-genero/f337-m10-a08-testes-de-integracao-do-searchgenre.md) →
