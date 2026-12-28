---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 6
titulo: "Implementando o caso de uso de atualização de castmember"
duracao: "09:42"
status: transcrita
conteudo_id: 9042
video_id: "9b1be884-1d7d-4830-bcd0-b8fa3d92e0c4"
temas: []
---

# Implementando o caso de uso de atualização de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Testes unitários do caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a05-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) · [Testes unitários do caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a07-testes-unitarios-do-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje vamos implementar o nosso caso de uso de atualizar um Cast Member. Então, bora lá. Estamos aqui no teste, o teste ainda está quebrando porque a gente ainda nem tem as classes nem nada, então é um problema de compilação. Vamos até agora o source-main.java criar um pacotezinho novo aqui na raiz de Cast Member chamado update. E agora vamos começar criando as classes de entrada e saída, igual fizemos para o caso de uso de criar um Cast Member. Então, update-cast-member-commands. Bacana. O comando é um record class e ele tem aqui então uma StringId, uma StringName, um CastMemberType, e é isso.

**[01:03]** Vamos criar aqui também o nosso factory método, um métodozinho útil chamado with, que vai receber então finalStringNid, finalStringName e finalCastMemberType. Return update-cast-member-type-command, instanciando ele com newNid, newNidType, show de bola. Beleza, então agora vamos para o próximo, update-cast-member-output. Ele também é um record class e esse cara é simples, ele só vai ter o id, que será retornado, mas também conterá um factory método para facilitar e o factory método recebe o CastMember completo, aMember, para a gente, se de repente a gente precisar alterar, precisar retornar mais informações aqui, que a gente adicione de maneira mais simples, então aMember.getId.getValue. Bacana, agora a gente pode partir para a abstração e para a implementação de fato, então update-cast-member-use-case. Como a gente já aprendeu, vamos utilizar SealedAbstractClass, e aí ele precisa de um permit, de alguma

**[02:45]** classe e também tem o próprio comportamento, que eles tem de um caso de uso, que recebe o update-use-case-command e retorna o update-use-case-output. Ele permite que o default-use-case-cast-member estenda ele, a gente vai criá-lo aqui agora, extends update-cast-member-use-case, vamos usar aqui o método padrão e falar que ele é final para ser compliance com o nosso SealedClass aqui. Bacana, vamos agora focar aqui no default, deixa eu expandir aqui o nosso editor, então ele é um comando, ele recebe aqui private-final-cast-member-gateway e eu já vou até deixar o nosso querido IntelliJ criar para a gente o nosso construtor, aqui a gente já conhece bem, requires num. Beleza, então vamos começar fazendo aquilo que a gente já sabe que é o destructuring, vamos extrair todas as variáveis aqui do nosso record para variáveis safes, final-var-unid igual a cast-member-id from acommand.id,

**[04:30]** já instanciamos aqui o cast-member-id, acommand.name, final-var-a-name e por último final-var-a-type. Beleza, estamos aqui com as nossas cópias defensivas. Vamos agora então dis.cast-member-gate .findById passando o id, e se esse id não existir, a gente já vai lançar um notFoundException passando o id. Vamos criar aqui o nosso metodozinho, ele retorna um supplier de notFoundException e ele tem aqui o id, então return, né, lambda, new, notFoundException e aí o notFoundException na verdade tem um método if, que vai receber o cast-member-type e o identifier. Bacana, então final-var-a-member, né, aqui a gente já tem o nosso membro corretamente. Vamos agora instanciar o notification, né, então final-var-notification e vamos chamar o notification.validate opa, com a lambda, chamando aqui o nosso member.update, né, a gente vai atualizar o nome dele e vamos atualizar o tipo dele. Bacana, se tudo der certo, a gente não vai ter um erro e se algo

**[06:14]** der errado, a gente vai ter um erro aqui. E aí vamos fazer igual fizemos a última vez, né, vamos lançar throwNewNotificationException com uma mensagem e com um notification. Esse cara vou extrair para um método que, assim como fizemos para o create, ele vai se chamar notify. O notify não vai receber apenas o notification, como também o identificador, final-identifier, anid. Beleza, throwNewNotificationException e a mensagem que vamos colocar aqui é couldNotUpdateAggregateCastMember e %s para formatar então aqui o id com o getValue, né, então belezinha aqui. Agora, se tudo der certo, a gente vai executar aqui o nosso castMemberGate.update aMember e retornar um updateCastMemberOutput.from do resultado do update. Bacana, simples assim.

**[07:39]** Vamos voltar lá para o nosso teste, né, importar as classes. Vamos ver aqui o que ele está fazendo. Opa, faltou mudar o nomezinho do nosso método. Esse aqui é o seguinte, isso aqui é givenAinvalidId whenCalledUpdateShouldThrowsNotFoundException. Bacana, então agora está certinho. Vamos rodar todos os testes para ver se eles estão passando. Quase todos passaram e um aqui falhou. Vamos tentar identificar o porquê que ele falhou e eu acho que eu já testei exatamente. Aqui a gente devolveu o castMember inteiro, mas na verdade a gente tem que usar o if para fazer uma cópia e retornar a cópia do castMember, né, porque lembre-se sempre que o castMember, todos os nossos agregados são mutáveis. Ou seja, se no update, por exemplo, a gente está setando o updatedJet do nosso objeto e a gente está retornando essa instância do aMember aqui no findById, ao realizar o update ele vai mudar o valor interno. E lembra que a gente está usando aqui a referência dele para pegar o createdJet e o updatedJet, então essa cláusula aqui não estava sendo válida porque o updatedJet estava sendo igual para os dois porque a gente passou a instância e não uma cópia. Passando agora a cópia, ele não tem problema a multação do castMember porque a gente já vai ter

**[09:22]** o valor original, né, o snapshot, a imagem original aqui assinalada para a gente, intacta. Então vamos rodar aqui todos os nossos testes e todos os testes passaram. Temos o nosso caso de uso bonitão. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a05-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) · [Testes unitários do caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a07-testes-unitarios-do-caso-de-uso-de-delete-de.md) →
