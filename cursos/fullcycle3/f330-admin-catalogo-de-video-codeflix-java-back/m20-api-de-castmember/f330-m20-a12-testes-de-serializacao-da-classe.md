---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 12
titulo: "Testes de serialização da classe castmemberresponse"
duracao: "03:02"
status: transcrita
conteudo_id: 9281
video_id: "df7ebb2a-0bf0-45d7-ae22-2150668b5a6f"
temas: []
---

# Testes de serialização da classe castmemberresponse

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Implementando o endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a11-implementando-o-endpoint-de-listagem-de-castmember.md) · [Testes de serialização da classe updatecastmemberrequest](../m20-api-de-castmember/f330-m20-a13-testes-de-serializacao-da-classe.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai testar, adicionar, cobrir com testes a parte da serialização e deserialização de algum dos nossos objetos que a gente usou ali na API. Então é importante a gente também ter esses tipos de testes. Vamos lá, vamos abrir aqui, teste Infrastructure, Cast Member, e igual a gente fez para os outros aqui, que tem uns modelzinhos, a gente vai fazer a mesma coisa. Então vamos colocar aqui o models e aí vamos começar a testar. Então o primeiro deles vai ser o Cast Member Response. Então vamos lá, deixa eu pegar ele aqui, Cast Member Response, esse cara aqui. Esse cara aqui, vou usar o próprio IntelliJ para executar esse comandinho create test e ele já vai criar aqui pra mim dentro de models, ele cria no mesmo caminho aqui pra gente. Ele vai ser muito parecido com esse aqui, o JSON Response. Então vamos colocar aqui a anotação e vamos colocar aqui o auto-outage do Jackson Tester, Cast Member Response, e como ele é Response, uma resposta, a gente só precisa do teste do Marshall, que é basicamente converter esse nosso cara para uma JSON, que vai ser o JSON de resposta. Bacana? Então vamos lá, vamos instanciar

**[01:44]** aqui, a gente tem o id, a gente tem o name, categorias a gente não tem, a gente tem o type, e aí fixture, a gente nem precisa mais desses caras na mão, a gente pode usar o fixture direto aqui também, fixture.name, não tem executive, não tem delete at. Beleza, expected type, deixa eu ver aqui, é tudo string, então aqui é .name, .toString, .toString, show de bola. Então ele vai escrever o JSON, e aqui vai ter um JSON content, assert that has JSON path valename, aqui vai ser type, executive não tem, delete at não tem, e esse .toString aqui não precisa mais, porque ele é redundante.

**[02:48]** Vamos então executar o nosso teste, garantir que ele está passando corretamente, e excelente né, o testezinho aqui do Cast Member Response foi muito simples, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a11-implementando-o-endpoint-de-listagem-de-castmember.md) · [Testes de serialização da classe updatecastmemberrequest](../m20-api-de-castmember/f330-m20-a13-testes-de-serializacao-da-classe.md) →
