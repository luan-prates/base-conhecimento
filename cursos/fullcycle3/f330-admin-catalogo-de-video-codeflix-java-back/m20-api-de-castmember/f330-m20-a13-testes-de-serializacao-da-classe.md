---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 13
titulo: "Testes de serialização da classe updatecastmemberrequest"
duracao: "02:07"
status: transcrita
conteudo_id: 9282
video_id: "7d7e34f0-0d93-4270-8bd8-44f04e617883"
temas: []
---

# Testes de serialização da classe updatecastmemberrequest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Testes de serialização da classe castmemberresponse](../m20-api-de-castmember/f330-m20-a12-testes-de-serializacao-da-classe.md) · [Testes de desserialização da classe castmemberlistresponse](../m20-api-de-castmember/f330-m20-a14-testes-de-desserializacao-da-classe.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e seguindo nessas aulas de teste de modelos, testar serialização e desserialização, vamos para o próximo módulo que agora é uma request, então a gente tem que testar a desserialização, ou seja, converter ela de JSON que veio no payload da request para o módulo. Então, vamos testar aqui o update.createTest, para já criar um teste para a gente, então ele é um Jackson test, a gente vai precisar desse cara aqui, privateJacksonTester, então JSON, auto-edit, e aí agora a gente vai precisar testar essa parte que é o seguinte, a gente vai copiar daqui do createRequest mesmo, a gente copia esse cara, testeUnmarshal, esse é o cara que a gente precisa, então vamos colocar aqui, o que a gente precisa? Name, name a gente precisa, então fixture.name, e aí a gente precisa aqui agora do type, são essas duas propriedades que a gente vai usar basicamente. Beleza, e aí a gente vai até pegar o name, bom, se bem que não precisa, jsonName, type, é só isso, então expectedName, expectedType, beleza,

**[01:41]** vou apagar isso aqui, actualJson, a gente vai esperar que ele tenha a propriedade type chamada deste tipo aqui, e é simples assim. Vamos rodar o nosso teste, e ele passou com sucesso, então é um teste muito simples. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes de serialização da classe castmemberresponse](../m20-api-de-castmember/f330-m20-a12-testes-de-serializacao-da-classe.md) · [Testes de desserialização da classe castmemberlistresponse](../m20-api-de-castmember/f330-m20-a14-testes-de-desserializacao-da-classe.md) →
