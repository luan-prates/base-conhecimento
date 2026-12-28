---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 3
titulo: "Implementando o caso de uso de criação de castmember"
duracao: "08:37"
status: transcrita
conteudo_id: 9039
video_id: "c6e00d58-f118-499f-84ac-c5cffe74c98d"
temas: []
---

# Implementando o caso de uso de criação de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Testes unitários do caso de uso de criação de castmember com fixtures](../m17-use-cases-cast-members/f330-m17-a02-testes-unitarios-do-caso-de-uso-de-criacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar, de fato, o nosso caso de uso. Então, bora lá. Então, a gente está aqui no nosso teste, ele ainda está quebrado. Eu vou... vamos começar expandindo aqui, ó, o nosso querido pacote main java, né, e aqui dentro de application a gente vai criar um pacotinho novo chamado castmember. Legal. Aqui no castmember a gente vai começar, então, com outro pacote chamado create, né, beleza. Então, agora a gente vai, de fato, criar o nosso caso de uso, a implementação do caso de uso, o comando e o output. Como no caso de uso a gente precisa fazer referência para o comando e para o output, vamos começar por eles primeiro, né. Então, create castmember command. Legal. Ele é um record class, né, então, imutável para o padrão. Ele recebe um name e recebe um castmember type e a type. Ok. Ele já tem aqui um metodozinho, né, helper, um factory method, create castmember command with final string a name e final castmember type a type. Return new create command a name a type. Bacana. Agora vamos para o output do nosso comando, né, então

**[01:45]** create castmember output. Bacana. Record. Para o output, né, assim como nos outros casos, a gente está retornando apenas o id, então vamos manter este padrão, né. Se, do ponto de vista do negócio, eu precisar retornar algo mais, é só vir aqui e retornar algo mais com base no nosso castmember, a member. Return create, opa, return, ah, faltou o nome do método aqui, from, return new create castoutput a member.getid.getval. Bacana.

**[02:37]** Agora, a gente pode ir para o nosso caso de uso de fato. Então, vamos criar uma nova classe, create castmember use case. Legal. Dessa vez, eu quero ensinar para vocês uma funcionalidade nova do Java, né, que nos ajuda a ter um controle maior sobre herança. Não sei se vocês já ouviram falar, mas da forma como a gente estava fazendo era através de um simples método, uma simples classe abstrata. E a gente vai continuar fazendo dessa forma, mas a gente vai limitar e escolher a dedo as pessoas que podem estender para a nossa classe, da nossa classe abstrata, né, e gerar uma nova implementação. E para fazer isso, a gente vai utilizar aqui uma nova keyword chamada sealed. Alguém aí conhece a sealed? Mas é basicamente falar que esta minha classe abstrata, ela só pode ser estendida por quem ela permitir. E como que ela vai permitir? Através de uma outra nova keyword chamada permits. E aí aqui ela vai permitir quem? A default create castmember use case, que ainda não tem, e a gente vai criar aqui agora e falar que ela estende o create castmember use case. E um outro detalhe que vocês precisam saber é o seguinte. Pelo fato dessa minha

**[04:19]** classe abstrata ser sealed, ou seja, ela controlar quem ela pode estender, as pessoas que estendem ela precisam usar um modificador. Então, eles precisam ser sealed também, eles precisam ser, de fato, non-sealed ou então final. O que isso significa? Final significa que ela não pode ser estendida por ninguém. Sealed significa que ela vai poder ser estendida apenas por quem ela permitir, igual a gente fez. E non-sealed que torna essa classe pública de novo para qualquer uma pessoa estender. Então tem as três opções, no nosso caso vamos usar o final, porque a gente não quer que ninguém estenda o nosso default create castmember, pelo menos não por agora. E aí se a gente vier aqui, ele vai parar de reclamar também, tá vendo? Bacanudo, né? Então vamos continuar aqui, o nosso use case, ele estende de use case, ele recebe um create castmember command e retorna um create castmember output.

**[05:28]** Legal, então agora a nossa implementação, eu vou usar aqui o próprio IntelliJ ao meu favor, recebemos o comando, então a command, vamos injetar aqui o nosso castmember gateway, porque sabemos que vamos utilizar, e novamente vamos utilizar o IntelliJ ao favor para gerar aqui o nosso construtor para a gente. Bacana, então deixa eu colapsar isso aqui para a gente focar aqui no centro da tela. Então vamos lá, assim como os outros, vamos começar com o que chamamos de destructuring, que é assinalar, é que assim, não existe destructuring aqui no Java, a gente está fazendo um fake destructuring, que na verdade também é conhecido como cópia defensiva, vamos assinalar o que veio aqui do nosso comando para uma variável aqui do nosso corpo. Então, a name e temos também o type, a type. Bacana, então agora a gente vai criar o nosso notification, ainda vamos estar utilizando o notification pattern, e aí agora vamos instanciar, ponto validate, vamos instanciar o castmember, ponto newmember passando a name, passando a type. Se tudo der certo, a gente vai ter um membro aqui do outro lado. Bacana, se não der certo, a gente vai ter um erro aqui no nosso notification, e

**[07:11]** se tiver de fato um erro, a gente vai lançar um notification exception, cuja mensagem é could not create aggregate castmember, e o notification. Então vamos até extrair para um método esse cara, para extrair para um método igual eu fiz assim, eu seleciono tudo que está perto, no caso do meu Mac é Command Option M, então extrair para um método, então Command Option M, e a gente vai chamar de notify, afinal é uma notificação. Se nada der errado e der certo, a gente vai retornar um castmember output, ponto from a member, e está bonito, está bacana, e na verdade temos também que chamar o castmember.create, na verdade faltou o create aqui, e a partir do resultado do create, que vamos gerar o output. Então vamos executar o nosso teste, que por compilação ele já parou de quebrar, e olha que loucura, o nosso teste passou corretamente, show de bola. Então já temos o caminho feliz, na próxima aula a gente começa a trabalhar os cenários infelizes. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de criação de castmember com fixtures](../m17-use-cases-cast-members/f330-m17-a02-testes-unitarios-do-caso-de-uso-de-criacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →
