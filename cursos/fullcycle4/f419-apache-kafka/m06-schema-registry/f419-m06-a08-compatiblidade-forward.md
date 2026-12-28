---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Schema Registry"
aula: 8
titulo: "Compatiblidade Forward"
duracao: "06:12"
status: transcrita
conteudo_id: 17503
video_id: "13b128fd-4ad4-4c1b-82f6-65a424b96b3e"
temas: []
---

# Compatiblidade Forward

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Schema Registry](f419-m06-schema-registry.md)

← [Compatibilidade Backward](../m06-schema-registry/f419-m06-a07-compatibilidade-backward.md) · [Compatibilidade Full](../m06-schema-registry/f419-m06-a09-compatibilidade-full.md) →

## Transcrição

**[00:00]** Se você conseguir entender muito bem o que é compatibilidade backward, você não vai ter nenhuma dificuldade para entender o que é forward, porque é basicamente o contrário. Nós vimos que a compatibilidade backward permite que um consumidor utilizando uma nova versão do schema consiga ler mensagens produzidas utilizando uma versão antiga daquele schema, ou seja, um consumidor v2 consegue ler mensagens de um produtor V1 sem nenhum problema. Não vai haver problema de compatibilidade. Agora o forward é basicamente o contrário, ou seja, consumidores usando um esquema antigo vão conseguir ler mensagens produzidas usando um novo esquema. Em outras palavras, um consumidor V1 pode ler mensagens de um produtor V2. Nunca o inverso. O inverso é aquilo que nós vimos em backward.

**[00:48]** E consumidor V1 também não pode ler mensagem de um produtor V3, a não ser que nós estejamos trabalhando com uma compatibilidade transitiva. Se não for transitivo, nós temos que sempre manter ali no máximo uma versão de diferença entre consumidor e produtor. Nunca um cenário como V1 e V3. Isso não vai ser possível. Isso implica que todos os produtores devem ser atualizados antes dos consumidores. Então, de forma prática, a diferença do backward e forward é isso. No backward, você atualiza primeiro todos os consumidores e depois os produtores. Agora, no forward, você precisa atualizar todos os produtores para então começar a trabalhar com os consumidores. Beleza? Então, vamos dar um exemplo aqui naquilo que nós podemos fazer utilizando esse tipo de compatibilidade.

**[01:34]** nós temos aqui o seguinte cenário. Eu criei aqui um esquema fictício com Order ID, Customer ID e Amount, todos esses campos obrigatórios. Todo mundo aqui está utilizando a versão V1. E observe também que eu criei dois produtores. Claro que é mais comum nós termos vários consumidores e poucos produtores, porém em alguns cenários nós vamos ter também muitos produtores. E esse cenário aqui talvez seja até interessante para quando você trabalha com muitos produtores. Agora, nós queremos atualizar, nós queremos gerar uma V2 em que nós vamos adicionar um item obrigatório. Agora, as regras de negócio exigem que a gente tenha nessa mensagem aqui, nesse evento, a quantidade de itens e esse campo vai ser obrigatório para os nossos consumidores. Então, nós não temos aqui um valor default e por isso que o campo é obrigatório.

**[02:28]** Bom, nesse caso, como eu disse, nós precisamos começar atualizando os produtores. Então, eu posso vir aqui no produtor 1 e atualizar para V2 sem nenhum problema. O produtor 2 ainda está produzindo mensagens V1 e os consumidores estão utilizando o esquema V1. Bom, o esquema Registry nesse modo de compatibilidade vai garantir que nós não vamos ter nenhum problema, tá? Porque se nós adicionarmos aqui item Scout obrigatoriamente, o produtor 1 sempre vai enviar esse campo Porém, os consumidores estão utilizando um esquema que ainda não tinha esse campo. Então, beleza. Eles vão simplesmente ignorar. Esse campo não vai ser nem mesmo desseralizado. Ele vai vir ali na mensagem binária, porém, será simplesmente ignorado. Então, não há problema de compatibilidade. Bom, então nós atualizamos aqui produtor 1, produtor 2 e depois passamos para os consumidores. Agora, temos uma nova regra de negócio. Agora nós precisamos remover um campo obrigatório. Nós não vamos precisar mais do Customer ID, tá? Então, nesse caso, nós precisamos remover um campo que ele é obrigatório, ele não tem valor padrão, não tem valor default. E aí nós vamos ter um problema. Por quê? Quando nós atualizarmos aqui o Producer 1, observe que todo mundo já está aqui na versão 2, então está tudo certo. Nós vamos criar a versão 3, atualizando primeiro o Produtor 1 e removendo esse campo. E agora nós temos um problema. Por quê? Quando eu produzir essa mensagem na versão 3, o consumidor ou os consumidores esperavam obrigatoriamente aquele campo de Customer ID. E eles vão ter uma exceção, porque eles vão tentar ler esse campo e esse campo não existe. Então, o que nós conseguimos fazer é deixar este campo primeiro opcional, com o valor default.

**[04:13]** Aqui observe que eu coloquei aqui o valor como sendo uma string vazia, porque não é possível nós colocarmos aqui um valor do tipo nulo. Então, você poderia pensar, bom... Então, eu poderia alterar o tipo, né, para ser agora um nulo e string e colocar default como sendo nulo. Mas isso não é possível, porque nós precisamos observar aqui também outras restrições. Observe que nós temos aqui esse addUnion e removeUnion, tá? Esse addUnion nada mais é do que você... Colocar aqui um outro tipo para o seu type, um outro tipo possível, né? Como essa operação de colocar o tipo NULL e o tipo STRING. Isso seria um UNION. Eu estou expandindo os tipos possíveis para o meu campo. E isso não é possível no modo de FORWARD, tá? Então, nós não conseguimos fazer com que esse campo possa assumir o valor de NULL.

**[05:02]** Uma vez que ele seja definido aqui como string, nós nunca mais vamos conseguir adicionar um novo tipo. Mas nós poderíamos remover, tá? Observe aqui que a remoção ela é permitida, ou seja, se anteriormente esse campo pudesse assumir o valor de nulo e nós quiséssemos alterar para que agora ele não possa mais assumir o valor de nulo, então nós poderíamos fazer isso, tá? Então, é importante notar isso também. É por isso que eu coloquei aqui o valor default como sendo uma string vazia. Nesse caso, aí sim, eu poderia atualizar, porque esse campo não seria enviado, porém ele teria aquele valor de vazio assumido por default, tá? E aí, depois que todo mundo tivesse sido atualizado para esse schema aqui com esse valor default, aí eu poderia remover o campo, porque depois que o campo se torna opcional, aí observe aqui que nós podemos fazer qualquer coisa, né?

**[05:55]** Nós podemos adicionar e remover campos opcionais em qualquer um dos modos de compatibilidade. Beleza? Então, essa daqui é a ideia. Resumindo, backward compatibility, você atualiza primeiro consumidores. Forward compatibility, você atualiza primeiro produtores.

---

← [Compatibilidade Backward](../m06-schema-registry/f419-m06-a07-compatibilidade-backward.md) · [Compatibilidade Full](../m06-schema-registry/f419-m06-a09-compatibilidade-full.md) →
