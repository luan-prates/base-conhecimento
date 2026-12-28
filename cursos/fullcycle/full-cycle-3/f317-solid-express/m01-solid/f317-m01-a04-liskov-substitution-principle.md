---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "SOLID Express"
modulo: "Solid"
aula: 4
titulo: "Liskov Substitution Principle"
duracao: "07:29"
status: transcrita
conteudo_id: 7470
video_id: "21804f20-1b79-4597-98b7-cebd257ad7fc"
temas: []
---

# Liskov Substitution Principle

[Full Cycle 3.0](../../00-full-cycle-3.md) › [SOLID Express](../f317-solid-express.md) › [Solid](f317-m01-solid.md)

← [Open Closed Principle](../m01-solid/f317-m01-a03-open-closed-principle.md) · [Interface Segregation Principle](../m01-solid/f317-m01-a05-interface-segregation-principle.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar sobre um princípio muito bacana, que é o famoso LSP, ou Liskov Substitution Principle. Se você nunca ouviu falar nesse princípio, você deve estar pensando, por que se chama Liskov Substitution? cov vem do nome barbara liscov que foi a mulher né vamos dizer assim que conseguiu criar é que criou basicamente essa idéia da onde que veio esse princípio legal e daí foi por isso que ele é chamado de liscov substituição principal mas pra que serve esse camarada muita gente acaba complicando algo que pode ser muito simples vamos ver assim de ser entendido.

**[00:46]** E eu vou tentar ser bem claro e bem direto para conseguir dar uma visão geral para você sobre esse princípio. A ideia é a seguinte, as subclasses podem ser substituídas pelas suas classes pai. O que isso significa? Que toda vez que você tem uma classe pai, vamos pensar em uma classe X, e a classe Y estende a classe X, e vamos imaginar que essa classe X está sendo chamada dentro de um programa, provavelmente você tem que ser possível de substituir essa classe X pela isso sem mudar absolutamente nada no seu programa. Legal? Ou seja, uma vez que você tem uma subclasse estendendo da classe pai, essa subclasse tem que poder ser utilizada em qualquer momento no lugar da pai ela não poder ser utilizada o que vai acontecer provavelmente você está ferindo esse princípio tem um bom dia assim um exemplo muito clássico nesse caso é o famoso os famosos patinhos de borracha que todo mundo usa isso como exemplo o que ele fala o seguinte eles colocam um pato de verdade e um pato de borracha com um é cumprir a né então ele vai prosseguir olha ele fala como um pato ele anda como um pato ele voa como um pato mas ele usa pilha ou seja pode parecer muito parecido né ou seja tudo é um pato mas um usa pilha e o outro não.

**[02:25]** Ou seja, ele não é um pato de verdade. E aí que é o grande ponto. Vamos imaginar, se eu tenho o famoso pato aí, legal? O pato pai e o pato filho estende do pai, mas esse filho usa bateria, esse cara não vai poder ser utilizado da mesma forma. Você talvez possa estar pensando, não sei se entendi muito bem essa história do pato, então eu quero trazer aqui para você um exemplo bem simples que eu criei, para que você consiga entender aonde está o problema. Beleza? Então, vamos lá! Bom pessoal, seguinte, olha só, eu tenho aqui uma classe chamada Movie, legal?

**[03:22]** E essa classe Movie, ela tem, ela pode dar um play e eu posso também aumentar o volume aqui do meu filme, do meu Movie, legal? Ou seja, é um movie. Aí eu crio uma classe chamada The Lion King e eu estendo movie. Ou seja, The Lion King é um movie? Sim. Então, em tese, toda vez que eu for... Eu vou dar um exemplo aqui, tá? Bem simples para você. Toda vez que eu criar uma classe assim, movie é igual a new movie, ok? Eu poderia, no lugar disso, eu poderia estar fazendo isso, ó. The Lion Lion King. É isso que esse princípio fala. Uma vez que o The Lion King é um movie, eu posso utilizá-lo, ok?

**[04:08]** No lugar de um new movie aqui para mim. Legal? É isso que ele está falando. Mas, aí que é o grande ponto. O ponto de tudo isso é que a gente acaba entrando nos problemas. Vou dar um exemplo para você. Nesse caso movie, eu tenho um método que é increase volume, ou seja, eu consigo aumentar o volume do filme. Beleza? E ok, The Lion King eu consigo aumentar o volume. Agora vamos para uma outra classe que eu criei aqui. Eu criei uma classe chamada de modern times. Eu não sei se você se lembra daquele filme do Charlie Chaplin, que chama Tempos Modernos, onde é tudo mudo, é totalmente mudo. É tudo em preto e branco e ele é mudo, esse filme. E aí o que acontece?

**[04:55]** Simplesmente o Modern Times é um movie? É um movie. Mas eu consigo aumentar o volume dele? Não. Ou seja, apesar de ele ser um movie, eu não posso, nesse caso, chegar aqui que nem a gente acabou de fazer e mudar aqui, Modern Times. Por quê? Porque se eu fizer isso e der um increase volume aqui para mim, provavelmente eu vou ter um erro, porque esse filme não tem som. Ok? Mas, se eu mudar para movie, eu não vou ter problema. E se eu mudar para The Lion King, eu também não vou ter problema.

**[05:41]** Logo, esse Modern Times aqui, ele está violando esse princípio. Beleza? Então, apesar de tanto Modern Times e The Lion King serem filmes, ambos implementam um camarada aqui. Porém, somente esse cara pode usar, esse aqui não pode. A gente vai ter um problema aqui. Então, ele parece um filme, ele tem imagens como um filme, mostra cenas como um filme, mas ele é mudo. E todo filme, nesse contexto que a gente está, você pode aumentar o volume. Então, esse cara não pode ser substituído, logo, ele não pode ser estendido de move diretamente.

**[06:30]** Então, aqui que está o erro. Quando eu for criar a classe ModernTimes, o ModernTimes aqui, ele não pode ser estendido de move, porque esse método aqui não vai funcionar. Beleza? Então, essa é a regra. Aqui, vamos dizer aqui, está errado. Vamos dizer errado entre aspas. Está sempre entre aspas. Beleza? Então, espero que eu tenha conseguido passar para você essa ideia principal em relação a essa substituição de Liskov, onde você pode ter que utilizar em diversos momentos. E agora você sabe. Às vezes algo parece, mas no final das contas ele não é. É a historinha tanto do papo de borracha, quanto a história aqui dos filmes que eu acabei de dar um exemplo.

**[07:19]** Beleza? Um grande abraço para você e até o nosso próximo vídeo.

---

← [Open Closed Principle](../m01-solid/f317-m01-a03-open-closed-principle.md) · [Interface Segregation Principle](../m01-solid/f317-m01-a05-interface-segregation-principle.md) →
