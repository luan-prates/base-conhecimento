---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Rest client de Categoria"
aula: 3
titulo: "Testes integrados do getbyid do rest client de categoria"
duracao: "17:51"
status: transcrita
conteudo_id: 12406
video_id: "e48baced-ded5-447d-9912-f0b3948d0b59"
temas: []
---

# Testes integrados do getbyid do rest client de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Rest client de Categoria](f334-m10-rest-client-de-categoria.md)

← [Atualizando spring boot](../m10-rest-client-de-categoria/f334-m10-a02-atualizando-spring-boot.md) · [Implementando o getbyid do rest client de categoria](../m10-rest-client-de-categoria/f334-m10-a04-implementando-o-getbyid-do-rest-client-de.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula. E bom, vamos começar a fazer o nosso REST Client. E a melhor forma de começar a fazer, na minha opinião, é começar pelos testes. Então, vamos abrir aqui a parte do catálogo, infrastructure, category. A gente tem aqui o category elastica search gateway test e o que eu vou fazer aqui então é alt insert java class category rest client bacana esse cara por enquanto a gente já vai começar a fazer as anotações nele tá é mas por enquanto vamos definir aqui os três principais métodos que a gente precisa construir de testes agora, neste momento, quando a gente vai começar. o cenário de resposta com sucesso, o segundo deles é o cenário de 500xx e o terceiro dele é o timeout.

**[01:10]** Esses três cenários são os que mais acontecem quando a gente implementa um client que vai para uma outra aplicação. Então, o que a gente vai fazer aqui a gente vai então começar a construir esse nosso teste para o nosso teste vamos anotar aqui com a rouba é que o profile vai ser um teste integration a gente vai ter uma lib que a gente ainda não colocou já vamos aproveitar para colocar que é auto configure wiremock a gente já vai colocar esse cara, tá bom? E a gente vai desabilitar o nosso querido...

**[02:08]** Exclude... A gente vai desabilitar o nosso querido Elasticsearch. Elasticsearch repositories autoconfiguration.class. A gente vai desabilitar eles porque a gente não vai focar neste teste agora no teste de repositories a gente vai focar nos testes de http gateway né ah, e como a gente também já tem o Kafka aqui a gente já pode também tirar o Kafka auto configuration.class já tiramos os dois, não queremos focar nesses caras que são os caras mais lentos aqui para a nossa aplicação vamos rodar esses testes mesmo com o Spring Boot que é um escopo mais ampliado diferente do DataJPG, WebMBC Test que são escopos que testam layers específicas aqui a gente não tem um layer um cara específico para testar essa layer de REST client, então por isso que a gente vai construir na mão integration test configuration, a gente vai construir na mão e por isso que estamos excluindo esses caras que não importam pra gente nessa camada né e por último uma tagzinha aqui de integration test, beleza agora como eu falei pra vocês a gente vai precisar do wiremock pra pra configurar os nossos pra subir um cliente HTTP cujo nosso cliente vai, acaba fazendo requests para ele e a gente simular

**[03:49]** respostas através desse cliente HTTP fictício que a gente sobe numa outra porta, então a gente precisa do Cloud Contract Wiremock aqui esse cara aqui vou pegar essa versão mais recente, mas a gente não vai se importar muito com a versão vamos lá, build.gradle e deixa eu ver se a gente já tem alguma coisa destacar agora podemos fazer de duas maneiras diferentes a primeira é colocar ela ela aí aqui mesmo se tem quase contra a segunda é adicionar um de pênis management do spring cloud que eu acho que é mais interessante depende de management e aí a gente vai colocar aqui ó, Dependency Management, Imports, que é uma closure também, vamos identar, Maven e a gente vai trazer essa versãozinha aqui, Spring Cloud e aí com isso a gente consegue tirar daqui de cima esse cara.

**[05:36]** Beleza, já está trazendo. Indexou. indexou o que que acontece com esse cara aqui? esse cara ele vai fazer o que o Spring Boot faz o que esse plugin aqui por exemplo faz, que é setar as versões das bibliotecas que ele conhece que no caso são do que for Spring Cloud então aqui Spring Cloud com o Trackwire Mock ele vai setar a versão pra gente a gente não vai precisar ficar mexendo na mão. E aí aqui agora a gente tem a annotation que veio lá do Spring Cloud contra o TwireMock. E a gente vai colocar aqui a porta dela é zero, porque daí ela vai subir ela vai subir na porta que estiver disponível, em uma porta fixa.

**[06:27]** Beleza, então vamos lá, vamos começar aqui a construir o nosso testezinho, cenário feliz. test given a category when get when receive 200 from server should be ok beleza então arroba test, sabemos bem given when then given, a gente vai usar o wiremock então wiremock o ano de 20 anos a o arimoc o arimoc o bfor ou seja a gente vai criar um estudo e vai ter importar estaticamente para ficar mais fácil das coisas aqui então o stand for get que é o método http url peces es equals to barra api barra categories barra o identificador que no caso vai ser 1 e aí a gente vai retornar o sucesso então vai ser com uma resposta ok então então vai ser com uma resposta ok depois do get.willReturn aResponse.wifestatus200 200, WIFI, body, WIFI JSON body, ou então só WIFI body com string, e a gente vai precisar

**[08:37]** criar esse cara, então new category, deixa eu ver aqui, dto a gente tem bastante informação aqui que a gente pode preencher né a gente já tem alguma fixture pra ela, vamos dar uma olhada ou construtor que o category não temos né fixture .categories.aulas .categoriesdescription, .active Beleza, então temos aqui o nosso finalvar response-dto Vamos colocar só response body por que? porque daí a gente vai precisar injetar aqui o object mapper auto e utilizar o object mapper para white value as string não tem problema se a gente convertir para string, byte, etc por enquanto vamos colocar aqui o Trolls.ioException que é o que ele lança

**[10:19]** e ele vai devolver aqui pra gente. Beleza. Precisamos injetar também o private category rest client Pera aí que a gente tá lá no teste, né? Pera aí. Eu coloquei aqui, faltou o sufixo teste. Beleza. E... pá pá pá... agora rest client que ainda não existe o nome de target só beleza então vai devolver com esse cara ok when.getById passando aqui o id a gente até pode usar aqui .formatted pegar esse id e passar esse ID pra frente. Final var, actual category, opa, esse cara ele vai retornar um optional, né, porque a categoria pode existir ou não, de repente se vier 404, por exemplo. Ah, eu acho até importante colocar esse teste aqui também, ó. 404, 500x e timeout.

**[11:48]** Então, aí a gente vai fazer os assertions, assert equals, actual category.id, igual a, cadê, aulas.id e a gente vai fazer isso tudo para todos os outros então, name description active created at Active createdAt deletedAt Esse deletedAt eu não sei se realmente ele responderia ou se retornaria só o 404 not found, né?

**[12:36]** Mas beleza, então já temos aqui o primeiro cenáriozinho onde deveria funcionar dessa maneira. E aí a gente até pode já construir os demais então, given a category, when receive 500xx from server should return internal error então ó ao invés de retornar este body aqui a gente vai retornar um outro body criado por nós mesmo, então seria message internal server error, quem nunca viu esse erro aqui né, e aí ele vai retornar 500 aqui aqui a gente vai esperar esse cara assert assert throws internal error exception e aí actual exception a gente pode . a gente precisa de aulas?

**[14:10]** em tese não precisamos mais de aulas, então vamos colocar finalvar expectedMessage aqui e este aulas a gente coloca aqui finalvar expectedId, coloca qualquer coisa não vai fazer tanta diferença pra gente agora. Então, id, id aqui. E aí a gente pode adicionar uma mensagem de erro aqui, sei lá, Error stated to get category of ID.

**[14:58]** Porcentagem S formatted expected ID. Beleza. Vamos para os outros, outros então para a gente finalizar 404 a diferença do 404 é que ele não deve retornar uma exception category ele vai fazer isso aqui e a gente vai assert true para cache is empty ou seja, ele vai retornar uma optional daqui com vazio aqui ok id id 404 mas not found beleza e o de time out vai ser muito parecido com esse aqui de 500xx então colocar aqui given a cap when received timeout should return empty unreceive beleza aqui beleza timeout from aí

**[16:48]** tá bom aqui então a gente vai fazer a gente vai responder por exemplo 200 não tem problema só que a gente vai devolver com um delay de 600 milissegundos e aí a gente até pode devolver o a resposta correta que não tem problema é aqui ó devolver a resposta corretaou os quatro principais cenários que a gente precisa ter um teste.

**[17:48]** Então, é isso. Vejo vocês na próxima aula.

---

← [Atualizando spring boot](../m10-rest-client-de-categoria/f334-m10-a02-atualizando-spring-boot.md) · [Implementando o getbyid do rest client de categoria](../m10-rest-client-de-categoria/f334-m10-a04-implementando-o-getbyid-do-rest-client-de.md) →
