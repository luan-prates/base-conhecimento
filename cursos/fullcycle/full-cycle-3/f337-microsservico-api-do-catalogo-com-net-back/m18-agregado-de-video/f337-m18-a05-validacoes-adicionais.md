---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 5
titulo: "Validações adicionais"
duracao: "05:40"
status: transcrita
conteudo_id: 12722
video_id: "fb63c5f1-2d9f-465b-91fe-5fc91072745e"
temas: []
---

# Validações adicionais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Criação da entidade Video](../m18-agregado-de-video/f337-m18-a04-criacao-da-entidade-video.md) · [Finalizando a camada de domínio](../m18-agregado-de-video/f337-m18-a06-finalizando-a-camada-de-dominio.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós vamos criar aqui os métodos que nós ainda não temos lá no nosso Domain Validation, que são justamente esses dois métodos aqui. Então, deixa aqui eu descomentar essas linhas de código, e aqui nós vamos definir esse non-negative r0, beleza? E nós vamos definir também esse notMeanDateTime. Então vamos criar esse método, os dois métodos criados, já poderíamos de uma forma muito simples colocar a implementação, mas seguindo as duas práticas nós vamos criar primeiro os testes. Então vamos lá, vamos até os nossos testes unitários, vamos até Domain Validation, e aqui nós temos a classe Domain Validation Test. Então vamos aqui testar o nosso primeiro cenário, que é o seguinte, nós queremos testar um cenário de sucesso para um not-negative r0.

**[00:49]** Então nós vamos testar quando o valor ali não é negativo e nem zero. Eu vou colar aqui a definição, porque é bem simples. Vamos seguir aqui o mesmo padrão que nós temos seguido até aqui, onde nós temos um target, que vai ser um valor inteiro aqui aleatório. Nós temos aqui também um fieldName, onde nós obtemos um productName qualquer e pegamos a primeira parte desse produto. Em seguida nós chamamos o nosso método notNegative r0, passando esses dois argumentos, e verificamos que nenhuma exceção foi lançada. Esse int aqui, nós garantimos que ele vai retornar um valor positivo, porque o valor mínimo que nós colocamos aqui é 1. Então, perfeito. Agora nós teremos aqui um cenário em que nós vamos ter um erro. Então nós podemos fazer o seguinte, vamos colocar aqui, deixa eu pegar aqui essa definição, notNegative r0 throw when zero, ou when r negativo.

**[01:53]** Então vamos colocar aqui zero ou negativo, dessa forma, beleza? E aqui nós podemos fazer o seguinte, nós podemos pegar um valor entre menos 10 e zero. Então dessa forma nós vamos garantir aqui que nós temos todos os nossos cenários. E a ideia agora é que seja lançada uma exceção. Então nós faremos o seguinte, nós vamos aqui garantir que uma exceção é lançada e o cenário que nós teremos é o seguinte, uma entityValidationException com a mensagem fieldName, que nós criamos aqui, deve ser maior do que zero. Então nós já temos a nossa primeira parte, o primeiro método testado, agora nós precisamos testar a parte da data, data de criação.

**[02:39]** Como nós estamos testando a DomainValidation, que é uma classe genérica, pode ser qualquer data, tá? Eu falei data de criação porque foi o primeiro cenário em que nós precisamos validar esse tipo de data. Então nós teremos aqui notMinDateTime, ok. Nesse caso nós estamos utilizando faker.date.recent, ele vai pegar uma data recente, então nós garantimos que não será o valor mínimo de data. Nós fazemos a mesma coisa para obter o fieldName aqui, e nós garantimos que não é lançada uma exceção quando o notMinDateTime é chamado. Vamos copiar aqui esse método, agora vamos colocar o outro nome, agora nós só vamos substituir ok por trueWhenMinDateTime, beleza?

**[03:27]** Agora o que nós precisamos mudar aqui é que nós precisamos de um DateTime.minValue. Nós queremos um minValue e agora nós queremos que uma exceção seja lançada, então nós vamos garantir aqui que uma exceção do tipo EntityValidationException seja lançada e que a mensagem seja fieldNameShouldBeAvalidDate, beleza? Então nós já temos aqui todo o comportamento desses métodos adicionais e agora com confiança, com segurança nós conseguimos implementar esses dois métodos, então vamos lá. Para esse primeiro cenário, nós podemos ter um if bem simples aqui, se o nosso target, na verdade eu coloquei duration aqui, é porque eu coloquei a implementação, o rider mesmo implementando esse método, criando a definição dele, então ele pegou os parâmetros da classe de vídeos, o certo é target e aqui nós temos o nosso fieldName, aqui também a mesma coisa, nós teremos o target, eu acabei colocando errado aqui, e agora fieldName, tá? Então ajustando aqui os nomes dos nossos argumentos, se esse target for menor ou igual a zero, nós queremos que uma exceção seja lançada, que é justamente aquela exceção que nós colocamos no nosso teste, tá?

**[04:52]** Agora nós faremos algo semelhante com esse NotMinDate, que é o seguinte, se o target for igual a DateTime.MinValue, uma exceção deve ser lançada, que é a exceção que nós colocamos também lá no nosso teste, beleza? E dessa forma, nós já temos aqui tudo definido, tudo criado, para garantir que tudo está funcionando, nós precisamos executar os nossos testes, então deixa eu navegar aqui até a nossa aba de testes unitários, deixa eu pegar aqui o Explorer, e eu vou executar todos os testes unitários, tá? Para garantir que tudo continue funcionando, então vamos esperar compilar e executar, e todos os nossos 54 testes unitários estão passando, eu espero que você tenha gostado, e nós nos vemos na nossa próxima aula.

---

← [Criação da entidade Video](../m18-agregado-de-video/f337-m18-a04-criacao-da-entidade-video.md) · [Finalizando a camada de domínio](../m18-agregado-de-video/f337-m18-a06-finalizando-a-camada-de-dominio.md) →
