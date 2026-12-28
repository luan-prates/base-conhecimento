---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure video media storage"
aula: 9
titulo: "Testes unitários para gcstorageservice"
duracao: "22:21"
status: transcrita
conteudo_id: 10003
video_id: "a45103d6-a3f6-498d-be16-1ab96b1d6272"
temas: []
---

# Testes unitários para gcstorageservice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure video media storage](f330-m25-infrastructure-video-media-storage.md)

← [Testes unitários para inmemorystorageservice](../m25-infrastructure-video-media-storage/f330-m25-a08-testes-unitarios-para-inmemorystorageservice.md) · [Implementando o media resource gateway](../m25-infrastructure-video-media-storage/f330-m25-a10-implementando-o-media-resource-gateway.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer os testes unitários do nosso G6 Storage Service. Então, bora lá. Eu vou clicar nele aqui e vamos usar aqui do IntelliJ para criar um teste record aqui. Ok. E aí, vamos ver onde ele foi criado. Criou no lugar correto mesmo. Ele vai ser um teste unitário também, dado a complexidade de testar de maneira integrada o Storage. E vocês vão ver que até o teste unitário já é difícil de fazer para ele. Bom, vamos lá. Quem a gente precisa aqui? GC Storage Service, o nosso target.

**[00:45]** E a gente também vai precisar aqui do Storage do Google. E além disso também vamos precisar do nosso querido Bucket. O Bucket a gente já pode colocar um valor para ele aqui. Então, FC3 test. Aqui é indiferente. Aí, vamos precisar criar o nosso void, o setup aqui. E aqui a gente vai fazer a pequena primeira maracutaia, que é dis.target igual a new GC Storage Service. E aí ele recebe o Bucket e o Storage. Então vamos ter que criar.

**[01:33]** O Bucket a gente já tem, dis.bucket. E o Storage é basicamente o dis.storage. Só que esse dis.storage a gente vai criar ele aqui agora através do moquito.moqstorage.class. Perfeito. Agora sim, criamos o nosso moque através do moquito e criamos o nosso target instanciando ele manualmente. Agora a gente pode ir para o primeiro teste. Então, public void givenValidResource when calls star should persisted.

**[02:29]** Então, ele é arroba test. Vamos lá. Então, dado finalVarExpectedName igual a idUtils.uid e finalVarExpectedResource que é fixture.video.resource. E a gente vai passar aqui uma mídia qualquer. Beleza. Primeiro de tudo, agora a gente vai começar a trabalhar com moques. Como a gente vai armazenar as informações, a gente precisa trabalhar com moques.

**[03:23]** Mas, de qualquer forma, a gente ainda não vai precisar dele, se eu não me engano. Deixa eu ver o que o nosso método create aqui faz. O create é o createReturnLob, então a gente precisa sim dele agora. Vamos lá. A gente vai criar um método chamado moqueBlob, que vai nos ajudar a criar um moque finalVarBlob a partir de um resource. Eu vou criar esse carinha aqui. E ele recebe esse cara e ele retorna um blob do Google Cloud Storage Blob, que é basicamente a gente fazer isso aqui. moquito.moqueBlob.class finalVarBlob. E aí a gente usa do moquito, como por exemplo o when, moquito.when, a gente vai até fazer o importo estático desse cara.

**[04:27]** blob.getBlobId, then return blobId of this.bucket e expectedFinalStringName aqui. Beleza, que é esse nome aqui. Legal. O segundo cara que a gente precisa mocar é getCRFX, então esse cara expectedResource.checkSum. O terceiro cara que a gente precisa mocar é getContent.content. E o quarto cara que a gente precisa mocar é getContentType.

**[05:21]** E por último o name, que é o name aqui dele. Na verdade é este name aqui. E aí a gente vai retornar o blob. Legal. Então temos aqui o nosso blob. Agora a gente vai mocar também a parte do storage.create. Então vamos lá. do return blob when storage.create e aqui vai ser basicamente N e aqui N porque vai ser indiferente pra gente.

**[06:22]** E aqui também N. Deixa eu só ver o que ele está reclamando aqui. N.blobinfo.class NByte E aqui acho que a gente não precisa, deixa eu ver. Ah tá, é porque aqui é NByteArray. Beleza.

**[07:11]** Agora, when this.target.store.expectedNameExpectedResource E aí no Demo a gente vai usar do argument.capture.forClassBlobInfo.classFinalVarCapture Esse cara a gente vai usar para capturar os parâmetros de uma chamada do Moquito através do Verify. Verify.storage.times1.create.capture.capture e eq.expectedResource.content E aí a gente vai usar o capture.getValue.finalVarActualBlob E aí a gente vai usar assertions.assertEquals.bucket.actualBlob.getBucket ExpectedName.getName.expectedResource.checkSum.actualBlob.getCRFX

**[09:01]** ActualContentType.getContentType.getGetName Beleza, vamos rodar esse cara aqui para ver se vai passar corretamente ou se o CRF vai precisar ser de um formato correto. Não, mas beleza, passou. Então, significa que o nosso create já tá bonitão. Se a gente até colocar um debug aqui nele, ó. A gente colocar um debugzinho, vocês vão conseguir ver ele caindo aqui no nosso breakpoint.

**[09:50]** Olha lá, caiu no nosso breakpoint com o nosso BlobInfo bonitão aqui. E é isso. Beleza, vamos para o nosso próximo teste. Então, deixa eu na real, vamos copiar o nome dos outros testes aqui, porque em teste vai ser a mesma coisa. Então, vamos lá. Create. Esse aqui. Esse aqui de getEmpty ou getCompleto.

**[10:38]** Esse aqui. O delete é o último? É, o delete que é o último. Beleza, então, agora o do get. Vamos lá. Vamos copiar esse aqui de cima, que algumas partes vai ser bem parecido, menos algumas outras. Vamos mocar o blob, e a diferença é que a gente vai ter que mocar o get. Então, quando for get para eq, melhor, n, n, e aí aqui na verdade é nString, né.

**[11:27]** String, e nString também, deixa eu ver o que a gente está passando aqui. GetBucketName, perfeito. Quando for nString, a gente vai retornar esse cara. A gente vai chamar aqui o get, passando o expectedName. E a gente vai chamar o get direto, finalVarActualBlob. A gente não precisa mais do captor aqui, também não precisamos mais desse cara. E, na verdade não é actualBlob, é actualResource. E aí esse cara aqui, indiferente, indiferente, diferente, a gente pode comparar direto um resource com o outro.

**[12:16]** E aí aqui a gente só vai verificar que foi feito chamada para o get. E aqui é eqDis.Bucket e aqui é eqExpectedName. Excelente, então vamos rodar aqui o testezinho. E, opa, o teste falhou na comparação do nosso querido resource aqui, deixa eu ver como é que ele está. A gente pode sobrescrever aqui o equals e o hashCode. Perfeito, vamos rodar de novo aqui o teste.

**[13:08]** Vamos dar uma quebrada aqui de linha, identada. Aqui que ele está reclamando. Bom, vamos ver se ele está diferente mesmo. Porque como a gente reconstruiu ele a partir da outra informação, pode ser sim que algum valor esteja diferente. Vamos dar uma olhadinha. ActualResource, ExpectedResource, Name, o nome está diferente. Checksum está o mesmo, mas o nome está diferente.

**[13:59]** Ok, agora o nome está diferente por conta do... Por conta do mock, será? Cadê? Content, Checksum, Name. Vamos ver como está a implementação dele. With Checksum, Content, Name. Será que é isso? Vamos rodar com o modo debug de novo, mas mesmo assim não deveria ser, porque o ExpectedName aqui é o mesmo. Ah, tá. Não, de fato é porque o Resource está com um nome diferente.

**[14:47]** É o seguinte, vamos adequar aqui para este GetName, ele vai retornar o do ExpectedResource.Name. E é o nome daqui que vai ser este cara. Vamos ver agora. É só uma questão problemática de mocks, na verdade. Porque o Resource gera um nome randômico toda vez. Então, agora sim passou. Perfeito. Agora o OneCalls, aquele ali. Então vamos trazer este mesmo para cá. A diferença é que a gente vai retornar aqui do Return.Null. A gente não precisa mocker este cara.

**[15:35]** Aqui a gente não vai pegar este cara. E aqui Exempt e AssertTrue. Beleza. Agora, Listagem de Prefixo. Vamos lá. Vamos copiar este cara aqui de novo. A Listagem de Prefixo, vamos fazer o seguinte. Vamos criar dois recursos. Vamos criar aqui o Video e o Banner. Banner, perfeito. A gente vai criar o Name Video e o Name Banner.

**[16:21]** Então vamos ter estes dois carinhas aí. Aí a gente vai precisar mocker dois Blobs, consequentemente. Então o Blob do Vídeo e o Blob do Banner. E aí a diferença aqui é que no do Return, a gente vai precisar gerar uma página mockada também. Que é mockito.mockpage do Google. E a gente vai retornar esta página mockada quando chamar o Storage para List.

**[17:09]** E aqui NString e aqui NArray. Na verdade vendo isto aqui dá para colocar um N direto. E também vamos precisar mocker o Retorno que vai ser uma Lista de Blob Video e Blob Banner quando no Page fizerem a chamada para Iterate All. Ou seja, estamos criando o mock do Page aqui e depois a gente está criando o mock do Storage para retornar este Page que a gente acabou de criar.

**[18:05]** Então aqui a gente vai chamar List com o prefixo. Vamos colocar um prefixo aqui para ser mais poeso. MediaUnderline, MediaUnderline e a gente vai passar aqui MediaUnderline. Ou melhor, este cara precisa FinalVarExpectedPrefix igual a isto aqui. Estes carinhas a gente usa este e aqui a gente passa ele para cá e vai ter os recursos. Vamos fazer o Verify de que foi List com o eqBucket e com o eqStorage.BlobListOption.PrefixExpectedPrefix A gente vai até Import Estático aqui.

**[19:00]** E ExpectedResources é basicamente estes carinhas aqui. Ou seja, vamos colocar ExpectedBlobs. Na verdade a gente pode deixar eles assim, mas a gente pode criar um cara novo que é FinalVarExpectedResources que é igual a List de ExpectedBanner, ExpectedVideoName. E aí a gente vai comparar a SearchTrue.

**[19:47]** ExpectedResources.Size igual a ActualResources.Size e ContainsAllActualResources. Show de bola! E agora o último, vamos passar aqui para o Delete. Então, o último é um pouquinho mais simples na verdade. A gente nem precisa dos recursos, a gente vai precisar só dos nomes mesmo. Aqui a gente vai mocar. Na verdade a gente nem precisa mocar, o que a gente vai utilizar aqui é o seguinte.

**[20:37]** Vamos pegar estes carinhas aqui. Vamos passar para o DeleteAll. ExpectedResources, ele é Void. E aí aqui embaixo a gente vai usar o ArgumentCapture de novo para a classe de Lista. FinalVar. Capture. E aí Storage para Delete. Capture.Capture. E aí a gente vai aqui GetValue, que o Value é uma Lista de BlobID.

**[21:25]** E aí este cara a gente vai já usar do String para converter ele para GetName. E aí a gente vai no List aqui. FinalVar. ActualResources. Daí a gente vai comparar ActualResources com ActualResources, que é o que a gente recebeu aqui. Perfeito. Então, vamos rodar todos os testes da nossa classe para garantir que todos passaram corretamente. E excelente, todos passaram corretamente, então a nossa classe já está bem testadinha.

**[22:16]** É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários para inmemorystorageservice](../m25-infrastructure-video-media-storage/f330-m25-a08-testes-unitarios-para-inmemorystorageservice.md) · [Implementando o media resource gateway](../m25-infrastructure-video-media-storage/f330-m25-a10-implementando-o-media-resource-gateway.md) →
