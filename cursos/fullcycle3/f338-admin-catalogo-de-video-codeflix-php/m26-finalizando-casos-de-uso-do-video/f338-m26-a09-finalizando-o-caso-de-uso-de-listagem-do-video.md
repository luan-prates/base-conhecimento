---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 9
titulo: "Finalizando o caso de uso de listagem do vídeo com tdd"
duracao: "07:36"
status: transcrita
conteudo_id: 8738
video_id: "e5193a8a-49dc-4fb9-9cae-5bb7f94fb8c7"
temas: []
---

# Finalizando o caso de uso de listagem do vídeo com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Definindo o comportamento do caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a08-definindo-o-comportamento-do-caso-de-uso-de.md) · [Criando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a10-criando-o-caso-de-uso-de-listagem-do-videos-com.md) →

## Transcrição

**[00:00]** Então, continuando aqui o nosso ciclo de TDD para a criação do nosso use case de listagem de uma única video, ou seja, uma single video, single video, o próximo passo agora que a gente pode fazer aqui, é já no nosso mock do repositório, garantir que vai ter as ações, porque, por exemplo, o que eu vou ter que fazer aqui? Aqui, eu vou ter que recuperar o video através do ID que eu recebi no input, de entrada, isso já está ok. Então, o nosso mock do repositório, eu preciso ter um método, um método justamente findById, e o que esse findById vai retornar para mim? A entidade, então, andReturn, aí a entidade eu posso criar um mock, para mockar, só que aí eu terei que mockar todo o comportamento da minha entidade, que, por exemplo, se a gente olhar a nossa entidade video, perceba que ela tem vários métodos, e a gente vai precisar retornar nesses métodos, como por exemplo o banner, a amb, o video, que é a mídia do video, enfim, então a gente tem uma porrada de processos que eu teria que fazer um mock, e daria um bom trabalho fazer isso. Então, o que a gente pode fazer? Como a gente já tem essa propriedade testada, a nossa entidade testada, é, eu posso vir aqui, criar um private function chamado getEntity, ou createEntity, que vai retornar para mim justamente uma entity, essa entity aqui lembrando que ela é o video, deixa eu importar aqui a entity, mas ela vai retornar o video, beleza,

**[01:49]** aqui então eu faço um getEntity, isso aqui facilita para a gente, para não ter que mockar todo o comportamento dela, ou seja, fazer todo o comportamento dela, beleza, e na entity aqui eu faço então o return new entity, e aqui eu faço as informações da nossa entidade, título, description, demais, year, duration, format, e o rating, que é a nota, classificação, perfeito, beleza, então a gente já tem o nosso findById, e aqui inclusive eu posso dar um space, ou seja, posso garantir que ele foi chamado pelo menos uma vez, aí como vai chamar ele apenas uma vez, eu faço um 11, isso aqui já vai dar um erro para a gente, por que? Porque o nosso findById não foi chamado, então para mim garantir que ele vai ser chamado, ou seja, para não dar o erro mais que eu acabei de falar, eu posso aqui, um entity, recebe thisRepository, findById, onde eu pego o nosso input, e passo o ID, isso que me retorna a entidade, entidade bonitinha, e agora eu retorno um new listVideooutput

**[03:40]** onde eu passo todos os valores conforme a nossa entidade, beleza, e se não encontra aqui o nosso repository, eu já estou um exception aqui e já dá um notFound, então já está ok, eu só vou copiar aqui esse programa de crédito de novo, pegar aqui do nosso, de outro user case, lembrando que, às vezes você pensa, não seria mais interessante jogar SpawnBase e depois aproveitar isso? A resposta sempre depende, porque aqui no caso a gente está trabalhando com um contexto de CRUD, mas se você tivesse um cenário que você tivesse a intenção diferente, são propósitos diferentes, se eles tiverem que mudar depois, está errado, então muito cuidado quando você pensa em copiar e colar quando está trabalhando com uma arquitetura limpa. Então deixa eu pegar aqui outro output, no user case, eu copio aqui, isso é o output, colo aqui, e lindo, isso aqui está dando um errinho, porque está pegando a entidade como se fosse a própria entidade, porque o findByData não está retornando o vídeo, ele está retornando a int e a int não tem o metaUpdate, ok, não fiz a toa. Eu já estou verificando se está retornando a instância, eu poderia verificar inclusive exatamente o que está retornando, o que não está retornando.

**[05:09]** Vou dar um CTRL-ALT-F aqui, para rodar todos os testes, falhou. Botão 1U, rodo de novo, vou ver agora qual é o erro, vídeo repositor interface, o construtor do nosso listVideoUserCase, o argumento que a gente passou, precisa ser do nosso vídeo, porque está falando que precisa receber um vídeo repositor interface, e ele recebeu, deixa eu ver aqui, nosso MockRepositor, vamos ver se quando eu variar fica até melhor, MockRepositor, beleza, o MockRepositor recebe isso, vou definir o nosso show, beleza, e aqui eu retorno o MockRepositor, não era uma coisa simples, porque aqui ele estava encadeando os metas e não está conseguindo associar a chamada do ONCE com quem era quem, e perceba inclusive que como a gente utilizou o ONCE aqui,

**[06:50]** está garantindo que está sendo chamado, então nosso FindById realmente foi chamado, ficou bem ok. Em relação ao teste 404, ou seja, o NotFound, quando eu encontro aqui, não é responsabilidade desse cara estourar, porque ele estoura a camada de baixo, a camada de infra, porque se eu passo um ID que não existe, ou seja, se a ID for inválida, ela estoura esse exception, joga para o nosso domínio e está tudo certo. Então, com isso a gente finalizou também o nosso UseCase de listagem de vídeo, obviamente aqui, no próprio response, nesse response aqui, você pode testar tudo, por exemplo, você pode testar se está retornando na entidade correta, o ID correto, a description ok, o ano, a duração, enfim, você pode testar inclusive, exatamente cada tipo de retorno, no mais, está ok.

---

← [Definindo o comportamento do caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a08-definindo-o-comportamento-do-caso-de-uso-de.md) · [Criando o caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a10-criando-o-caso-de-uso-de-listagem-do-videos-com.md) →
