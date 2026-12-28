---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra Video - Storage Service"
aula: 6
titulo: "Implementação do Storage Service"
duracao: "06:24"
status: transcrita
conteudo_id: 10781
video_id: "a5a643f3-cbe2-4f63-a00f-ca5db6a5afc6"
temas: []
---

# Implementação do Storage Service

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra Video - Storage Service](f336-m18-infra-video-storage-service.md)

← [Refatorando Interface do Storage Service](../m18-infra-video-storage-service/f336-m18-a05-refatorando-interface-do-storage-service.md) · [Testando a integração com o GCP Storage](../m18-infra-video-storage-service/f336-m18-a07-testando-a-integracao-com-o-gcp-storage.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Nas aulas anteriores nós estivemos trabalhando nos testes unitários do Storage Service e agora chegou o momento de nós de fato implementarmos o Storage Service. Então, ao final dessa aula todos os nossos testes estarão passando. Beleza? Já estou com o Storage Service aberto e a primeira coisa que eu vou fazer é definir duas propriedades privadas aqui para essa classe. A primeira delas é do tipo Storage Client. Beleza? Esse aqui é o client que nos permite interagir com o GCP. E a segunda é do tipo Storage Service Options, onde nós iremos receber o bucket name. E agora nós precisamos atribuir a essas propriedades que nós criamos as instâncias que nós estamos recebendo aqui no nosso construtor. Storage Client é igual a Storage Client e Options é igual a Options.Value.

**[01:05]** Esse Options aqui, pessoal, ele vem encapsulado nesse IOptions que é lá do Microsoft Extensions Options. Beleza? Então aqui nós já temos o nosso construtor definido, já temos as nossas propriedades privadas todas com valores atribuídos. E agora nós precisamos implementar o método delete. E muito simples. Nós vamos chamar aqui o Storage Client e nós vamos chamar o método deleteObjectAsync, onde o primeiro parâmetro é o nome do bucket. Então nós vamos aqui adicionar uma quebra de linha. Nós vamos chamar Options.BucketName. O segundo argumento é o ObjectName e o ObjectName é o nosso FilePath que nós estamos recebendo aqui no nosso método. O terceiro argumento é o deleteObjectOptions, porém esse parâmetro aqui é opcional. Nós vamos utilizar os Options já definidos. Default, nós não vamos mexer em nada aqui. Porém o CancellationToken, nós vamos repassar o CancellationToken que nós estamos recebendo aqui e quem chama esse método é o método delete. Beleza? Agora nós vamos aqui anotar esse método como um Async e vamos dar um await no deleteObjectAsync. Beleza? E é isso pessoal. O método delete já está implementado, bastante simples e o método upload segue a mesma linha. Nós já vamos adicionar aqui a assinatura desse método, um Async. Já vamos chamar um await aqui também e vamos chamar o StorageClient.UploadObjectAsync.

**[02:47]** Vamos verificar a assinatura desse método. O primeiro parâmetro é o Bucket, a mesma coisa, nós vamos chamar o nosso Options.BucketName. O segundo parâmetro pessoal é o ObjectName também no nosso caso, nós vamos chamar aqui o FileName. Beleza? O terceiro parâmetro é o ContentType, nós temos aqui o ContentType também. O quarto parâmetro é o Stream, nós vamos passar aqui o Stream que nós estamos recebendo aqui também. E agora nós temos alguns parâmetros opcionais. Da mesma forma do método delete, nós não vamos definir nenhuma opção customizada aqui, nenhum Options customizado, porém nós precisamos de repassar o nosso CancellationToken, certo? CancellationToken e CancellationToken conforme está vindo aqui no nosso método. Vamos só adicionar quebra de linha aqui para o método upload para ficar mais fácil de nós lermos o código, tá bom? E é isso pessoal, já temos aqui a chamada do Object, do StorageClientUploadObjectAsync, agora nós precisamos retornar o FilePath, onde o arquivo foi salvo. O arquivo pessoal foi salvo no FileName, foi salvo no mesmo caminho que foi passado aqui para o Upload. Nós vamos simplesmente retornar FileName.

**[04:11]** E agora nós já não temos nenhum erro mais de compilação. Vamos fazer um Build aqui, vamos verificar se nós temos algum erro no Output do nosso projeto, nenhum erro, todos bem sucedidos, dois atualizados. Vamos verificar aqui na nossa aba Test Explorer, se a gente já consegue visualizar os nossos testes, vamos dar uma olhada aqui, e aqui embaixo a gente já tem, FC CodeFlixCatalogUnitTestInfraStorage, justamente os testes que nós precisamos executar. Então vamos executar esses testes aqui primeiro, individualmente, para o StorageServiceTest, e está com algum problema, então vamos visualizar aqui o que nós queremos passar na implementação dos nossos testes. Pessoal, vamos abrir aqui o InfraStorage, e já sei, nós esquecemos de adicionar aqui um Annotation para referenciar qual que é a FixtureCollection que o nosso teste está utilizando. Então nós vamos corrigir isso agora mesmo, então vamos só verificar se nós conseguimos pegar de algum outro teste, conseguimos, aqui está a Collection, nós precisamos aqui referenciar o nosso Collection, CollectionFixture, e nós vamos colocar aqui a Fixture que nós estamos utilizando.

**[05:40]** Beleza? Deixa eu fechar aqui para vocês verem melhor, e é isso, era somente isso aqui que estava faltando nos nossos testes. Agora já foi corrigido, vamos verificar se tem mais algum problema, vamos rodar os testes, e era isso pessoal, todos os testes agora passaram, o teste do Delete e o teste do Upload. Para a gente garantir, vamos executar novamente aqui todos os testes unitários do nosso projeto, e todos os 270 testes passaram. Pessoal, na aula de hoje é isso, então nós verificamos aqui quão fácil é nós utilizarmos o Client do GCP para interagir com o StorageService, todos os nossos testes estão passando, e é isso, vejo vocês na próxima aula.

---

← [Refatorando Interface do Storage Service](../m18-infra-video-storage-service/f336-m18-a05-refatorando-interface-do-storage-service.md) · [Testando a integração com o GCP Storage](../m18-infra-video-storage-service/f336-m18-a07-testando-a-integracao-com-o-gcp-storage.md) →
