---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "LSP"
aula: 5
titulo: "Sistema de Log"
duracao: "07:18"
status: transcrita
conteudo_id: 15434
video_id: "4408dce9-0405-46d9-afaa-101ba529f65d"
temas: []
---

# Sistema de Log

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [LSP](f413-m05-lsp.md)

← [Processador de pagamento](../m05-lsp/f413-m05-a04-processador-de-pagamento.md) · [Introdução ao ISP](../m06-isp/f413-m06-a01-introducao-ao-isp.md) →

## Transcrição

**[00:00]** bom pessoal, um último exemplo que eu tenho aqui do LSP pra vocês é um exemplo bem prático de forma geral que pode realmente acontecer no dia a dia que você tá trabalhando, tá? então o que que acontece é o seguinte eu tenho uma classe que faz log de mensagens, né? então eu crio uma classe eu crio um objeto logger dou um log, passo uma mensagem e ele imprime a mensagem do log. Maravilha? Agora, o que acontece aqui? Eu poderia criar diversas classes para fazer o log um pouquinho diferente. Mas não tem problema nenhum, porque para mim aqui o que importa é o meu console.log. Vamos imaginar que eu coloco aqui uma classe class log colorido.

**[00:48]** Legal? Eu estendo o logger e aqui, toda vez que aparece o log, eu coloco um emoji ou alguma coisa aqui para mim. Isso aqui, entre aspas, não tem problema nenhum, porque o comportamento aqui do log colorido é exatamente o comportamento do logger. A única forma é uma decoração que ele acabou fazendo. Correto? Ou seja, para o sistema que vai exibir o log, nesse caso, para ele tanto faz, porque vai funcionar normalmente. Agora, vamos imaginar aqui que eu tenho essa situação. Eu tenho uma classe chamada Limited Logger, que eu vou estender de logger aqui normalmente.

**[01:34]** E aqui, nessa classe, eu estou passando o tamanho máximo que eu posso utilizar nesse log. Então, nesse caso, eu estou criando um logger e eu estou passando assim que ele pode, sei lá, com 100 caracteres no máximo. Aí, estou utilizando, estou chamando a classe pai e tudo mais, e eu passo aqui as definições do maior tamanho que eu posso trabalhar. E aí, essa minha classe de log, o que eu vou fazer aqui com ela? Eu vou fazer um if se o tamanho do log for maior do que o estipulado eu vou receber um erro falando que a mensagem está excedendo o tamanho máximo permitido de log e acabou então se você perceber aqui nesse caso quem for utilizar essa minha classe limited logger, pode receber um comportamento inesperado.

**[02:30]** Ok? Então, na prática, como é que isso fica? Eu tenho uma função para processar logs, onde eu passo um logger. Aí eu dou um logger.log, passo uma mensagem curta e vai funcionar normalmente. Passo um logger com uma mensagem muito longa e ela pode causar algum problema dependendo do log que está sendo utilizado porque a gente tem esse camarada. Na prática, o que acontece? Eu criei um simple logger aqui e aqui eu criei um limited logger com no máximo 20 caracteres. Quando eu der um processar os logs aqui pra mim, o que vai acontecer aqui na prática? O log mais simples, no final das contas... Então, no final das contas, a gente tem uma saída esperada. Coloco o simple logger, tenho a mensagem curta e a mensagem muito longa aqui para mim.

**[03:20]** Agora, quando eu dou um process log passando o log que tem a limitação eu vou quebrar o princípio de Liskov, porque a minha mensagem curta vai funcionar, mas a minha mensagem longa eu estou recebendo um erro, e não era pra eu receber esse erro nem a pau, por quê? porque essa minha função ela está sempre esperando que eu consiga exibir os logs. Ela não fala como eu vou receber os logs, mas ela fala que eu deveria sempre conseguir registrar meu log. E, nesse caso aqui, eu tenho mais um, uma falha de comportamento que esse camarada não consegue prever, porque ele sempre está partindo do princípio que ele vai utilizar as restrições da classe pai.

**[04:09]** Como que eu resolveria uma situação nesse tipo para não quebrar, tá? Então, eu vou trazer uma pseudo-solução do que daria para fazer, onde eu trocaria o meu log limitado, mas, ainda assim, eu não quebraria o comportamento, vamos dizer assim, desse meu process logs. Então, aqui eu tenho um exemplo. Então, eu tenho a minha classe logger e eu tenho uma classe com limite de log. Coloco o limite normalmente e tudo mais. Mas na hora que eu vou logar a mensagem, o que eu estou fazendo? Eu estou dando um truncate. Ou seja, se a mensagem for maior do que o tamanho esperado, eu coloco a mensagem e três pontinhos, ou seja, eu estou truncando a mensagem e retorno o log ali para o camarada.

**[04:57]** Então, o que vai acontecer? Apesar de eu não estar retornando 100% do conteúdo do log, esse meu process log ainda assim consegue rodar normalmente utilizando um logger diferente, mas nesse caso eu sei que o logger que eu estou utilizando ele é limitado. Mas não é porque ele é limitado que ele vai quebrar o comportamento. Então, nesse caso aqui, não há uma quebra de comportamento. Por quê? Porque eu estou apresentando o log de uma forma diferente com os dados truncados. Mas eu não estou retornando exception, não vai dar nenhum erro, e toda a função, aqui nesse caso process log, que chamar ou simple logger ou o limited logger aqui vai funcionar normalmente, a diferença é que esse cara que está utilizando o limited logger, ele sabe que ele pode ter alguma limitação em relação aos caracteres que eu estou passando no começo, mas ainda assim o meu programa ele vai funcionar liso, então pessoal para resumir esse princípio de substituição de Liskov, se a classe filha mudar o comportamento, adicionar restrições, fazer com que o programa que esteja chamando ela se comporte de forma diferente da classe pai, a gente vai ter essa quebra da substituição de Liskov.

**[06:26]** Então, eu acho que aqui é um exemplo bem claro para você do que a gente está falando. Então, o ponto principal aí do nosso caso, do princípio de substituição de Liskov é você precisa entender contexto, tá? O que é uma violação aí nesse caso? É uma exception? É não conseguir executar um dado, tá? O que é uma violação aí nesse caso? É uma exception? É não conseguir executar um dado, né? Ou processar alguma informação que seja importante naquele momento? Se esse comportamento muda e impede que eu consiga fazer algo que eu esteja esperando que eu possa conseguir, esse princípio,io está sendo quebrado. Então, essa que é a principal ideia do Liskov Substitution Principle.

**[07:13]** Espero que você tenha gostado e espero que tenha ficado mais claro aí para você.

---

← [Processador de pagamento](../m05-lsp/f413-m05-a04-processador-de-pagamento.md) · [Introdução ao ISP](../m06-isp/f413-m06-a01-introducao-ao-isp.md) →
