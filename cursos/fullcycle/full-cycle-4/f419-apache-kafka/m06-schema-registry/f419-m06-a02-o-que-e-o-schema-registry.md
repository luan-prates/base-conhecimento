---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Schema Registry"
aula: 2
titulo: "O que é o Schema Registry"
duracao: "07:05"
status: transcrita
conteudo_id: 17497
video_id: "54b38450-22c1-49fd-b80b-86b49e9cc177"
temas: []
---

# O que é o Schema Registry

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Schema Registry](f419-m06-schema-registry.md)

← [Introdução](../m06-schema-registry/f419-m06-a01-introducao.md) · [Avro](../m06-schema-registry/f419-m06-a03-avro.md) →

## Transcrição

**[00:00]** Agora que nós já sabemos o problema que o Schema Registry resolve, nós vamos trazer uma definição um pouco mais formal sobre ele e iremos também mostrar um diagrama que ilustra como ele funciona em conjunto com o produtor e o consumidor. Bom, então a definição aqui do Schema Registry é que ele é um repositório centralizado para gerenciar, versionar e validar esquimas de dados. Essa parte aqui de versionamento e validação são as mais importantes, que é aquilo que garante, de fato, que nós iremos resolver os problemas da aula anterior. Bom, através do Schema Registry, nós conseguimos definir contratos para produção e consumo de mensagens. Aquilo que antes era somente um array binário, agora precisa seguir um formato específico, um esquema específico. Nós precisamos fazer o deploy do Schema Registry como um componente separado do Kafka.

**[00:51]** o esquema registry não roda junto com os brokers do Kafka, não roda no mesmo processo, é um processo totalmente diferente e totalmente independente, isso garante também que a gente consiga fazer ali escalar o esquema registry de forma independente. Os formatos suportados atualmente pelo Schema Registry são JSON, Avro e Protobuf. Porém, o principal aqui mais utilizado é o Avro e nós iremos utilizá-lo nos exemplos que nós teremos nas aulas posteriores, tá? Mas se você entender aqui como trabalhar com Avro, trabalhar com JSON ou com Protobuf não será um problema caso você precise. Agora nós iremos aqui, então, dar uma olhada nesse diagrama que eu preparei para nós entendermos um pouco melhor. Na parte interior aqui, nós temos o nosso produtor, temos o broker e temos o consumidor, que é aquilo que nós já sabemos. Mas quando nós colocamos aqui um esquema registry na nossa pipeline, nós vamos ter aqui o seguinte fluxo.

**[01:49]** Antes de o produtor enviar a mensagem, primeiro ele envia o esquema da mensagem para o esquema Registry. Quando o esquema Registry recebe esse esquema, ele verifica se esse esquema já está persistido, se ele já foi utilizado alguma vez anteriormente para a produção de mensagens. Se já é um esquema conhecido, beleza, ele simplesmente pega o ID daquele esquema que já existe e retorna aqui para o produtor. Caso contrário, se for um esquema novo ou se é a primeira vez que eu estou produzindo uma mensagem, por exemplo, naquele tópico, ele vai fazer uma verificação de compatibilidade. Se é a primeira vez, beleza, qualquer esquema vai funcionar. Agora, se eu estou atualizando o meu esquema, ele precisa verificar se essa nova versão do meu esquema é compatível com a minha versão anterior. Se não for compatível, ele já lança uma exceção. Então, dessa forma, nós garantimos que não serão enviadas mensagens que não sejam compatíveis com o esquema registrado. É dessa forma que nós temos essa garantia. Agora, se é compatível, nós vamos, então, retornar aqui... Nós vamos registrar aquele novo esquema, vamos salvar aqui, persistir no esquema registry, e o esquema registry, então, retorna o ID daquele novo esquema.

**[03:02]** Bom, quando o produtor recebe esse ID, ele então faz a serialização da mensagem utilizando aquele schema e ele envia a mensagem junto com o ID do schema. Então agora nós não enviamos somente a mensagem, nós enviamos também o ID do schema. A mensagem está persistida aqui no Kafka junto com esse ID e depois ela é recebida pelo consumidor. Antes de nós entrarmos aqui em detalhes no consumidor, faz sentido nós falarmos sobre cache, porque se nós precisarmos, a cada mensagem produzida, fazer esse fluxo aqui de consulta do schema, de obtenção do ID, nós vamos ter uma latência muito maior, nós vamos ter ali um impacto muito grande na nossa performance. Então é por isso que os esquemas são mantidos em cache. Então, a primeira vez, de fato, que nós subimos o nosso produtor, nós vamos ter essa consulta. Mas, para as próximas mensagens que nós vamos produzir, como elas com certeza vão seguir o mesmo esquema, nós já mantemos aquele esquema em cache e não precisamos mais consultar o esquema registry. A mesma coisa vai acontecer aqui no consumidor também. Então, olhando aqui agora para o lado do consumidor, nós teremos o seguinte. Nós vamos receber a mensagem junto com esse ID, nós vamos solicitar o esquema da mensagem para o esquema registre. Lembre-se, o consumidor agora tem acesso a esse ID. Então, ele solicita o esquema registre. Olha, me entregue aqui o esquema dessa mensagem que possui o ID tal.

**[04:25]** O esquema registro, então, vai retornar o esquema solicitado. E agora, com esse esquema em mãos, beleza, o nosso consumidor já consegue fazer a desserialização daquela mensagem, já consegue entender todas as informações que estão contidas naquela mensagem. E detalhe, todo esse processo que eu estou falando aqui, ele é implementado pela Libre do Kafka, então você não vai precisar fazer isso de forma manual, tá? Basta você setar ali o serializador e o deserializador das mensagens como sendo o Schema Registry, nós passamos ao URL do Schema Registry e esse processo aqui vai acontecer para nós de forma automática. Certo? Então nós vemos aqui que um erro pode acontecer se o nosso produtor tentar registrar um novo esquema que não seja compatível. E esse compatível, ele depende do modo de compatibilidade com o qual nós estamos trabalhando. É uma configuração que nós...

**[05:18]** setamos aqui no schema registry, porém nós falaremos sobre isso um pouco mais adiante. E pode acontecer um erro também se o nosso schema, o nosso reader schema aqui no consumer for incompatível. O que é esse reader schema? Nada mais é do que aquela classe que nós utilizamos, que ela é instanciada no momento da desserialização e é preenchida pelo desserializer. Então, imagina ali uma classe que você vai utilizar para desserializar um JSON. Se você espera que nesse JSON tenha um campo orderId do tipo numérico, do tipo int, mas no seu JSON você tem ali aquele orderId como sendo uma string, você vai ter uma exceção no momento de tentar desserializar para aquela classe específica. A mesma coisa vai acontecer aqui. Se o seu consumidor estiver esperando uma mensagem Ele tiver um reader schema que não é compatível com esse schema que foi utilizado para produzir a mensagem. Então você tem uma exceção. Mesmo que...

**[06:25]** o esquema esteja correto aqui, o que é tornado pelo esquema registry vai estar correto, mesmo que o seu... o consumer, a lib do consumer consiga desarializar a mensagem, ela não vai conseguir criar aquela classe que você... ou instanciar aquela classe que você criou para ler as informações, tá? Isso vai fazer mais sentido quando nós criarmos o nosso exemplo. Mas basicamente é isso daqui, tá? O fluxo é esse. Depois nós precisamos entrar em mais detalhes sobre a questão de compatibilidade, como nós setamos ou configuramos o Schema Registry para fazer essa verificação de compatibilidade.

---

← [Introdução](../m06-schema-registry/f419-m06-a01-introducao.md) · [Avro](../m06-schema-registry/f419-m06-a03-avro.md) →
