---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 13
titulo: "Implementando o método create do gateway de video"
duracao: "03:43"
status: transcrita
conteudo_id: 9773
video_id: "066e1dbc-89d7-4af6-831e-5e6473467aa3"
temas: []
---

# Implementando o método create do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Refatorando nome da tabela de category](../m24-infrastructure-de-video/f330-m24-a12-refatorando-nome-da-tabela-de-category.md) · [Implementando o método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a14-implementando-o-metodo-deletebyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai criar a implementação do método de create do vídeo gateway. Então, bora lá! Vamos criar aqui uma nova classe chamada DefaultVideoGateway. Diferente dos outros que a gente andou colocando VideoMySQLGateway, esse eu vou deixar DefaultVideoGateway mesmo porque ele vai ter um comportamento a mais do que o do próprio e apenas MySQL. Esse cara ele vai usar do repositório do MySQL para fazer toda a camada de persistência mas ele vai ter também, toda vez que uma alteração acontecer, ele vai publicar uma mensagem no broker do RabbitMQ para que seja notificado o outro microserviço de encoder, como a gente já comentou. Então, ele vai ter umas logiquinhas a mais aí por isso o nome vai mudar. Então, esse cara aqui, RefactorMove, vamos mover ele para fora. DefaultVideoGateway, beleza! E aí ele implementa o VideoGateway. E aí, show de bola!

**[01:18]** Esse cara, a gente vai precisar do VideoRepository, perfeito! Vamos precisar do construtor. Então, essa receitinha de bolo que a gente já conhece bastante. E a gente vai fazer o primeiro método que é o create aqui. E pela primeira vez a gente não começou com o TDD. É bom observar. Não comecei com o TDD porque a gente vai precisar incluir outros comportamentos como a integração com o Rabbit, entre outros. Então, a gente vai fazer a primeira implementação, depois a gente vai lá fazer um teste. Para vocês também tem essa perspectiva de como é fazer a implementação primeiro e depois voltar a fazer um teste sem seguir o TDD.

**[02:05]** Bom, beleza! Então, aqui eu já chamei o Save, só que eu vou fazer um cara diferente aqui, que é colocar o Transactional aqui. Opa, Transactional do Spring aqui. Esse cara eu vou, basicamente, colocar ele no escopo maior do que apenas no Repository, que normalmente aqui no Repository do Spring, ele já vem declarado com os Transactional pra gente. Então, a gente não precisa declarar. Só que como eu quero que o escopo transacional seja um escopo maior do que apenas o da persistência. Então, eu vou tentar persistir primeiro, depois eu vou mandar mensagem para o broker e depois eu vou cometer a transação. Se der um problema na hora de mandar para o broker a mensagem, ele vai dar rollback na transação. Então, ele vai ficar um pouco, vai ficar com uma, meio que junto, atômico. Essa é a palavra, atômico.

**[03:09]** Então, beleza! Esse é o nosso create por hora. A gente vai implementar os outros também. Depois a gente vai vir e adicionar a nossa querida interação com o Rabbit. Ok? Então, não tem muito segredo. A gente está chamando o vídeo JPA Entity From, convertendo ele para o JPA Entity. Depois do que voltar nesse save, a gente volta para um agregado para devolver para a nossa camada e manter a compatibilidade de interfaces. Então, é isso! Espero que vocês tenham gostado. Vejo vocês na próxima aula!

---

← [Refatorando nome da tabela de category](../m24-infrastructure-de-video/f330-m24-a12-refatorando-nome-da-tabela-de-category.md) · [Implementando o método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a14-implementando-o-metodo-deletebyid-do-gateway-de.md) →
