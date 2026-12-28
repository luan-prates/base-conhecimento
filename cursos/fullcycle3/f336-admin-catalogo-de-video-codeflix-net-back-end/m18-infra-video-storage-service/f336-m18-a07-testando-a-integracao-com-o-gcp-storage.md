---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra Video - Storage Service"
aula: 7
titulo: "Testando a integração com o GCP Storage"
duracao: "08:27"
status: transcrita
conteudo_id: 10782
video_id: "9f99cd22-1e9f-44a1-918e-46cff32da8c3"
temas: []
---

# Testando a integração com o GCP Storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra Video - Storage Service](f336-m18-infra-video-storage-service.md)

← [Implementação do Storage Service](../m18-infra-video-storage-service/f336-m18-a06-implementacao-do-storage-service.md) · [Introdução ao Capítulo](../m19-domain-events/f336-m19-a01-introducao-ao-capitulo.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Na aula anterior, nós finalizamos a implementação do Storage Service, nós verificamos que todos os testes já estão passando, porém, quando nós estamos trabalhando com integração entre sistemas, integração com GCP, integração com Azure, integração com AWS, sempre dá aquela ansiedade de nós vermos funcionando na prática, certo? Quando nós ainda não temos os controllers criados para as entidades, para os use cases relacionados à entidade de vídeo, nós vamos testar de uma outra forma, nós não vamos fazer um teste end-to-end manual aqui para nós testarmos, tá bom? Vou mostrar para vocês uma forma aqui para nós verificarmos se a nossa integração está funcionando, porém é uma forma temporária, depois nós vamos remover do nosso projeto, beleza?

**[00:45]** Eu já estou aqui com o GCP aberto, e aqui eu já estou também com o bucket aberto, o bucket que nós criamos no início desse módulo, vou atualizar aqui, e vocês podem ver que não tem nenhum objeto criado ainda nesse bucket, beleza? Vou abrir aqui o Visual Studio, já estou com o StorageServiceTeste aberto, esse daqui é o arquivo ou a classe de testes unitários que nós criamos para o StorageService, beleza? Nós vamos criar um novo teste, lembrando que é um teste temporário, ao final da aula nós vamos remover esse teste aqui do repositório, tá bom? Então, criar um método assíncrono com o nome IntegrationTest, beleza? E aqui eu vou copiar essas annotations aqui de fact e trait, para facilitar um pouco a nossa vida, e a primeira coisa que nós precisamos fazer é criar uma instância do nosso StorageClient, agora nós não queremos um mock, nós queremos uma instância real, vou criar aqui uma variável client, chamar StorageClient.create, esse daqui é um método estático, e nos retorna uma nova instância do StorageClient.

**[01:53]** Nós precisamos também criar uma instância do nosso StorageServiceOptions, para facilitar, vou copiar esse trecho de código aqui do nosso método de teste upload, beleza? Já facilita um pouco a nossa vida, e ao invés de utilizarmos o bucket name da nossa fixture, nós vamos utilizar o bucket name real, nós estamos testando aqui de fato a integração. Perfeito. Agora nós já conseguimos criar o nosso Service, vamos aqui no StorageService, passando o client que é o Options, agora nos resta somente chamar o nosso ServiceUpload, passando primeiro o nome do arquivo, vou chamar aqui de teste-file.txt, o nosso FileStream, vou criar aqui o MemoryStream, Stream igual a new MemoryStream, o conteúdo precisa ser em bytes, então nós vamos chamar aqui encoding.tf8.getBytes, e nosso famoso Hello World, beleza?

**[03:05]** Agora nós conseguimos passar esse Stream aqui para dentro do nosso método de upload, o próximo parâmetro é o ContentType, o ContentType é arquivo de texto, é text-plain, e agora um CancellationToken, vamos passar um CancellationToken none, certo? E é isso, aparentemente nós não precisamos fazer mais nada, agora nós vamos rodar o teste aqui no nosso TestExplorer, para ver se está funcionando, já apareceu aqui para mim o IntegrationTest, vou vir aqui, clicar com o botão direito, clicar em Run, vamos esperar aqui a execução do teste, e erro. Pessoal, que bom que deu erro, se nós vermos aqui a mensagem de erro, nós vamos verificar que é relacionado a permissões, então você pode ver aqui no log do TestExplorer, HTTP status code, que isso forbida, significa que nós não temos permissões para acessar o bucket, é isso mesmo, nós não queremos que uma pessoa sem permissões acesse o nosso bucket.

**[04:04]** Então como nós conseguimos agora utilizar as chaves que nós criamos lá no começo do módulo, quando criávamos a nossa conta de serviço, aqui no nosso teste? Não sei se vocês se recordam, mas eu falei para vocês guardarem aquele arquivo JSON, que nós baixamos com as chaves da nossa conta de serviço, e agora que nós vamos utilizar ela, tá bom? Então, eu vou criar aqui agora uma variável de ambiente, environment.setEnvironmentVariable, e aqui nós precisamos definir a variável de ambiente GoogleApplicationCredentials, beleza? GoogleApplicationCredentials. E qual que é o valor dessa variável de ambiente? Justamente o caminho daquele arquivo com as nossas chaves, tá bom?

**[04:49]** Então, resgatem aí esse arquivo, verifiquem onde ele está salvo, e no meu caso, para facilitar aqui, eu vou mover esse arquivo para dentro da solução, para dentro do projeto API, tá bom? O arquivo vai ter um nome aleatório, nós vamos renomear aqui, para ficar mais claro o que esse arquivo é, TCP Credentials, tá bom? E agora um passo bastante importante, nós não podemos de forma alguma subir esse arquivo para o nosso repositório, tá bom? Essas credenciais, como o próprio Tom já disse, são credenciais de acesso, então elas não devem estar disponíveis publicamente. Então o que nós vamos fazer aqui é copiar o nome desse arquivo, e vamos lá no nosso gitignore, eu estou com o gitignore aberto aqui, na verdade não, já havia fechado, mas vou abrir aqui o gitignore, e ao final do arquivo vou adicionar TCP Credentials, beleza?

**[05:49]** Vou adicionar aqui só um comentário para ficar mais claro o que nós estamos fazendo, TCP Credentials, salvei, e agora nós já podemos ver aqui na Solution Explorer que o arquivo está ignorado, então quando nós dermos um push, esse arquivo não subirá para o nosso repositório, perfeito, agora o que nós conseguimos fazer aqui é clicar com o botão direito nesse arquivo e clicar em Copy Full Path, e agora nós conseguimos colar esse valor aqui e definir essa variável de ambiente, e é isso pessoal, não precisamos fazer mais nada, agora todas as permissões de acesso relacionadas à conta de serviço que nós criamos aqui no começo do módulo, nossa aplicação irá herdar, nossa aplicação terá os mesmos acessos às mesmas permissões, beleza?

**[06:43]** Salvando, e agora nós vamos executar de novo o nosso Integration Test, vamos esperar, e passou pessoal, agora nós precisamos validar se de fato o arquivo foi criado, vamos atualizar, e aqui nós temos o diretório teste e o arquivo file.txt, vamos clicar aqui no arquivo e vamos fazer o download, e é exatamente o conteúdo que nós enviamos aqui para esse arquivo, então está funcionando perfeitamente pessoal, então nós verificamos que funciona o método Upload e que as nossas configurações de permissões estão também funcionando. Para finalizar, agora nós vamos excluir o arquivo, vamos chamar aqui Delete, a única coisa que nós precisamos passar é o nome do arquivo e o Cancellation Token, vamos remover esses demais parâmetros, nós não precisamos mais dele, passamos mais desse Stream, o restante permanece igual, e nós vamos executar de novo o nosso Integration Test, Run, e vamos esperar que o teste seja executado, rodou, nenhum erro, vamos novamente aqui no nosso Bucket, vamos voltar aqui no Bucket, e nós já podemos ver aqui que não tem mais nenhum arquivo, então pessoal, funcionando perfeitamente, e agora nós não podemos esquecer de remover do nosso projeto de testes voluntários, esse teste que nós criamos, foi só para nós testarmos mesmo se estava tudo funcionando a parte de integração com o GCP.

**[08:16]** Teste removido, vamos salvar aqui o arquivo, pessoal, esse módulo já foi finalizado, era isso que nós precisávamos fazer, vejo vocês no módulo seguinte.

---

← [Implementação do Storage Service](../m18-infra-video-storage-service/f336-m18-a06-implementacao-do-storage-service.md) · [Introdução ao Capítulo](../m19-domain-events/f336-m19-a01-introducao-ao-capitulo.md) →
