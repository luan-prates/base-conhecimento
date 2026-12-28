---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 12
titulo: "Implementando o endpoint de atualização de categoria"
duracao: "10:29"
status: transcrita
conteudo_id: 8562
video_id: "830d6736-3961-451c-92b7-1e25a6d7d5e2"
temas: []
---

# Implementando o endpoint de atualização de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes integrados do endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a11-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a13-testes-integrados-do-endpoint-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai criar o endpoint, o nosso entry point final de update de categoria, perfeito? Então, vamos lá. Primeiro a gente tem que ir lá no nosso Category API, que é a interface com a qual a gente define todos os nossos queridos métodos. Então, vamos copiar aqui o do get mesmo e a gente vai mudando. Copiei aqui para baixo. Vamos mudar, começar pelo retorno, então ele vai ser um response-entity de interrogação, porque vai ser ou do post de retorno ou de um notification. O nome do método, agora ele é update by id. Aqui ele é um put mapping, então ele recebe. Aqui é update, e categoria bytes identifier, no 204, que é o no-content. Ou melhor, vamos retornar o 200 mesmo, ao invés de 204. Category updated successfully.

**[01:04]** Show de bola. E aí aqui a gente precisa do request body update category API input. Nunca se esqueça do request body, tá? É ele que fala para o Spring, ó, faz o bind, né? Converte o JSON do body da requisição para este objeto aqui, é importantíssimo. Beleza, então, acho que é isso. Agora vamos aqui no nosso controller, vamos implementar o update e vamos precisar injetar também o update aqui, né? Então, private final update category use case. Beleza, vamos também fazer a mesma coisa aqui, e aqui a gente faz a mesma coisa. Ficou de bola. Então, eu vou copiar este cara aqui do create, que ele vai ser bem parecido, né?

**[01:53]** Então, aqui a gente vai mudar para update category command e passar o id, né? Porque ele tem id como o primeiro cara aqui. Beleza, depois disso a gente vai anotar esses caras como final. Aqui é o update category output e aqui vai ser apenas um ok do output. Então, eu nem preciso desse cara e ele até pode, tá falando que eu posso até convertir aqui, ó, um simples reference method. Beleza, e aqui a gente muda para o pdx também. E aí, acho que é isso de adequações. Uma coisa que a gente tem que mudar aqui no teste é que a gente deixou o content, então ele vai ser um isok e a gente agora até pode colocar um assertion do que ele está retornando de id aqui, porque o nosso output tem o id. Então, a gente está retornando desse cara e ele tem o id aqui.

**[03:02]** Vamos rodar o nosso teste, vamos ver se o teste está passando. E aí, logo em seguida, a gente já cria um teste, né, o cenário infeliz, retornando um left. Foi de bola, passou. Então, bora fazer agora o cenarinho infeliz, né? Então, eu vou copiar esse cara aqui. Eu vou lá até o update category id para copiar o nome do cenário infeliz também. Given an invalid name. Vou copiar. Cadê? Aqui. Expected error count. Beleza. E aí, agora, deixa eu ver se eu tenho aqui um mock já com isso. Temos. Temos aqui um mock com isso.

**[03:53]** Um not found. Um not found também pode ser, né? Vamos colocar aqui, então, um mock para not found no nosso querido update category. E quando... Cadê? Category id.from. Beleza. E comand, então, quando a gente enviar esse erro, né? Deixa eu copiar também o assert daqui de cima. Cadê? Is not found e o message tal. Beleza. Vamos lá, então. Aqui não vai retornar mais id. A gente vai colocar o expected do erro. Beleza. Não é mais ok. Is not found. Beleza. And do print. Ok. Então, esse cara a gente vai colocar aqui, né? Então... Ah, não. Se bem que ele só retorna erro, então ele não precisa. Então, vamos lá.

**[04:54]** O que a gente fez aqui no nosso teste, então? A ideia é given a... Deixa eu copiar até aqui o not found também. Not found. Vou pôr aqui, ó. Not found. Para ficar um pouco mais claro. Então, given a comand with invalid id when calls update category should return not found. Ou seja, é um cara que vai retornar not found. Ele não encontrou na base. Então, o nosso update category case lançaria um not found exception, né? Ele até lança aqui, ó. Or else it will not found exception. Opa, a gente até precisa ajustar ele, porque precisamos lançar desta maneira agora, né? A gente mudou. Então, pra ficar compliance com o outro cara.

**[05:45]** Beleza. Então, ele lançaria um not found exception. Quando fizer a chamada HTTP, ele vai lançar o not found exception. A gente vai esperar que é um no content. E vamos esperar essa mensagem, mas a gente também vai esperar que ele tenha chamado o nosso use case corretamente, passando as propriedades aqui. Então, vamos executar esse teste. E, beleza. Opa, vamos ver o que ele falhou aqui. Is not found. Name should not be null, but was. Ah tá, acho que eu copiei a mensagem errada. Name should not be null. Vamos pegar a mensagem correta aqui, só pra ajustar. Beleza. Vamos deixar rodando o teste. Enquanto roda o teste, a gente já faz o outro cenário infeliz. E aí sim, agora vai ser o... ó, passou o teste ali embaixo já. Vamos agora fazer o teste retornando um erro left por invalid name. Então, vamos colocar aqui. No nome, expected id.

**[06:55]** Agora, o expected id vai ser 1, 2, 3. Não vai ser mais throw, vai ser then return left notification.create new error. E aí sim, agora o expected description vai ser igual esse que a gente tinha aqui em cima. Cadê, cadê, cadê? Aqui ó, name should not be null. Beleza, vamos lá, vamos colocar aqui. Expected error message vai ser essa aqui. Beleza, left. E aqui vai ser is unprocessable entity com essa mensagem de erro. E show de bola. Só que a gente acha que só precisa mudar dessa forma que ele vai retornar. Então, vamos lá.

**[07:46]** Na verdade, então vamos sugestar aqui. Show de bola, error head size 1. Belezinha, esse 1 ele até pode estar aqui ó. Final var expected error count. Pra ficar mais simples de entender o que é esse número. Beleza, show de bola. Então vamos lá, executar o nosso teste. Beleza, passou. Vamos executar todos os testes agora, porque a gente mudou o nosso update category para lançar uma not found exception. Então, aqui por exemplo, ele é not found exception. Esse aqui é o invalid edition. Show de bola.

**[08:35]** Então ele quebrou porque a gente mudou a exception. Agora a exception é esta. Beleza, então vamos executar todos os testes novamente. Teste. Opa, ainda está quebrando. Ah tá, beleza. Então é porque agora ele é um not found exception. Então ele está vindo só pela mensagem. Get message. Beleza, vamos executar de novo. Aí, passou. Agora sim, vamos executar todos os testes, então pra ver se nenhum teste mais quebrou, porque a gente também tinha teste integrado que verificava.

**[09:25]** Então, no próprio update category IT, a gente verificava se era um, vamos lá no not found, not found, not found, aqui. Ele é um not found exception, e aí a mensagem de erro está no get message. Foi até ele que quebrou. Isso mesmo, vamos executar ele agora. Show de bola, agora todos estão passando. Vamos executar todos os testes novamente pra garantir que tudo está passando. Já passaram 31, agora vamos começar os testes integrados.

**[10:13]** Beleza, 41, 61, 62, 70, 84, legal, show de bola. Todos os testes passaram, a gente ajustou o update category, e no vídeo de hoje é isso. Muito obrigado e vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a11-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a13-testes-integrados-do-endpoint-de-delete-de.md) →
