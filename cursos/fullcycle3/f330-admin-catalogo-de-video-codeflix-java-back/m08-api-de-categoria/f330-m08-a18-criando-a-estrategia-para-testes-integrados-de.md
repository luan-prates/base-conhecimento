---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 18
titulo: "Criando a estrategia para testes integrados de serialização"
duracao: "03:21"
status: transcrita
conteudo_id: 8584
video_id: "4b254c7c-5efa-4102-9815-e6f357a233f0"
temas: []
---

# Criando a estrategia para testes integrados de serialização

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Configurando o object mapper e corrigindo os testes](../m08-api-de-categoria/f330-m08-a17-configurando-o-object-mapper-e-corrigindo-os.md) · [Testes de serialização da classe categoryresponse](../m08-api-de-categoria/f330-m08-a19-testes-de-serializacao-da-classe-categoryresponse.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje eu vou ensinar pra vocês a como fazer um teste de serialização e deserialização de objetos com o Spring. O Spring sim, ele tem uma forma, uma annotation que permite fazer esse teste e a gente vai, assim como os outros, customizar essa annotation, criando uma annotation própria pra que a gente possa utilizar esse cara. Então, vamos lá, o que a gente precisa fazer aqui? A gente vai criar uma nova annotation aqui, que vai ser JacksonTest. Essa annotation, ela vai assim como as outras, então elas precisam dessas anotações aqui e essa também, pra falar que o profile é de teste e a gente vai incluir uma outra, que é justamente o que a gente quer sobrescrever, que é a de JsonTest, tá vendo?

**[00:50]** Então, essa JsonTest, a gente vai customizá-la, né? Então, IncludeFilter e aí a gente vai incluir o componente Scam.filter, que é um filtrozinho type AssignableType e classes ObjectMapperConfig.class Então, a gente vai trazer o ObjectMapper que a gente configurou aqui pra esse filtro e aí a gente vai ver aqui InfrastructureCategory e agora vamos criar um packaging aqui, Models, igual fizemos aqui, tá vendo? A gente vai testar a serialização e destilação desses caras aqui. Pra mostrar pra vocês como é que isso vai funcionar. Então, vamos criar aqui, por exemplo, CategoryResponseTest e aqui a gente simplesmente vai anotar JsonTest, que é o que a gente criou. E como é que funcionam esses testes de serialização e destilação?

**[01:56]** É basicamente incluir aqui nesse nosso teste a injeção desse cara aqui, JsonTester, e aí passar qual é a propriedade que a gente vai testar, chama ele de Json e fala que é um auto-aliased. Também daria pra ser um teste unitário aqui, sem o Spring, mas eu tô querendo mostrar pra vocês essa anotation do Spring, que é a JsonTest, que a gente tá utilizando aqui debaixo dos panos. E aí o que esse JsonTester faz aqui pra gente, por exemplo? Ele disponibiliza algumas coisas úteis, como por exemplo Write, então eu vou passar uma instância do CategoryResponse e fazer uns Asserts em cima dele, ou a gente também consegue fazer o teste de maneira contrária, como por exemplo, fazendo Unmarshal com o Parse.

**[02:53]** Então também dá pra ser Parse aqui, e a gente passa uma String Json e vai parsear pra gente. Então, ao invés de a gente chamar o ObjectWrapper de fato, esse cara é um método útil pra gente fazer esse teste também. E qual a gente vai começar a testar na próxima aula, porque essa aula foi apenas pra fazer essa configuração da annotation. Bom, espero que vocês tenham gostado e vejo vocês na próxima aula.

---

← [Configurando o object mapper e corrigindo os testes](../m08-api-de-categoria/f330-m08-a17-configurando-o-object-mapper-e-corrigindo-os.md) · [Testes de serialização da classe categoryresponse](../m08-api-de-categoria/f330-m08-a19-testes-de-serializacao-da-classe-categoryresponse.md) →
