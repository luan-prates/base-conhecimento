---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Estrutura do projeto"
aula: 5
titulo: "Comunicação interna vs externa"
duracao: "07:41"
status: transcrita
conteudo_id: 8495
video_id: "bbaea9f8-5be3-4103-9392-19277dc163a8"
temas: []
---

# Comunicação interna vs externa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Estrutura do projeto](f323-m03-estrutura-do-projeto.md)

← [Comunicação entre módulos](../m03-estrutura-do-projeto/f323-m03-a04-comunicacao-entre-modulos.md) · [Entendendo processo de codificação](../m04-iniciando-projeto-exemplo/f323-m04-a01-entendendo-processo-de-codificacao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente falou como que os módulos se comunicam através de façade para evitar o acoplamento ao máximo. A gente falou também sobre trade-offs em relação desses caras utilizarem um único banco de dados na mesma tabela ou também em tabelas diferentes. Legal? Agora a gente tem que pensar que de uma forma ou de outra a gente entendeu como que esses módulos se falam internamente, mas a gente sabe que no final do dia a gente precisa de alguém acessando o meu módulo da loja para retornar a loja funcionando ali pra mim. Legal? Como que isso funciona? Então nesse nosso caso a gente vai ter isso aqui.

**[00:51]** Legal? Ou seja, eu vou colocar uma camada de infraestrutura geral, ou seja, ela vai cortar o nosso sistema inteiro. Então por isso que a gente chama nesse caso aqui de cross-cutting, a gente corta o nosso sistema inteiro, quando o usuário acessa a minha loja, eu vou bater aqui essa informação, vai cair aqui nessa minha camada, baseada na url, vai falar olha está acessando barra loja, então vai cair num controller, esse controller aqui o que ele vai fazer, acessou barra loja, o que ele vai fazer? Ele vai chegar e vai falar seguinte, pra acessar a loja eu preciso ter os dados da minha loja, então eu vou chegar aqui, vou bater nesse módulo, vou retornar os dados que a minha loja precisa e vai trazer aqui pro cara. Legal? Então olha só que interessante galera, eu tenho uma API, um endpoint que eu gero essa informação, pra eu trazer os dados que a loja precisa. Eu posso ter também uma camada de apresentação, onde para que eu gere o HTML e pegue essas informações, eu vou bater aqui nessa minha camada, vou acessar esses dados e vou retornar pra essa minha camada de apresentação.

**[02:30]** O mais importante de tudo aqui pra mim, de uma forma ou de outra, é o que? É que fique muito claro que para que alguém do mundo externo acesse a esses meus módulos, eu preciso de ter uma camada que abstraia esse ponto e aí nesse nosso caso, como nós estamos trabalhando com sistemas monolíticos, não necessariamente eu preciso falar diretamente com a minha façade. Eu posso pegar meu controller e chamar direto o meu use case. Por quê? Porque aquele meu controller, ele faz parte do meu módulo de checkout.

**[03:22]** O meu controller de checkout, ele depende do meu módulo de checkout, realmente. Eles foram feitos um para o outro aqui, entendeu? Mas se o meu checkout quiser falar com a minha loja, ele precisa bater na minha façade. Então, a minha API pode falar direto com esse cara. Esse cara não pode falar direto com ele, tem que falar através de façade. Então, aqui começa a ficar mais interessante, porque a gente tem essa nossa camada e essa nossa camada, ela começa a realizar essa nossa intenção do usuário. E você vai perceber que tudo vai ficar um pouco mais fácil.

**[04:09]** Agora, uma coisa que eu quero que você perceba e você pode estar matutando é bom, esse cara aqui vai chamar esse caso de uso, esse cara que vai chamar essa façade e essa façade vai chamar esse caso de uso. Então, eu não estou executando dois casos de uso na mesma chamada? Bom, se a gente pensar dessa forma, sim. Wesley, mas faz sentido um caso de uso chamar o outro? Não, mas lembre-se, um caso de uso não está chamando um outro caso de uso. Um caso de uso está chamando, entre aspas, um serviço externo, que é a façade. A façade é o cliente desse meu caso de uso.

**[05:04]** Então, para esse cara aqui, ele simplesmente está recebendo uma chamada de um caso de uso. Então, isso aí é o que eu estou querendo deixar o mais claro pra você. Apesar de dois casos de uso estarem sendo executados na mesma chamada, isso não significa que um caso de uso está chamando o outro. Significa que um módulo é cliente do outro. Ok? Ou seja, como um módulo é cliente do outro módulo, não é que um módulo, um caso de uso chama o outro. Um caso de uso chama um outro sistema externo, que é a minha façade. Essa minha façade, esse sistema, não tem ideia que um caso de uso está sendo chamado. Eventualmente, eu nem estou trabalhando com um Clean Architecture aqui dentro. Entende?

**[06:06]** Então, eu não estou fazendo um caso de uso chamar o outro. Eu estou fazendo um módulo ser cliente de outro módulo. Legal? Então, com isso, pessoal, eu acredito que deva ter ficado um pouco mais claro essa nossa dinâmica. E eu estou dizendo isso por quê? Porque uma vez que a gente consegue cortar nossa aplicação e fazer com que essa aplicação bata em controllers e bata nos nossos módulos e os nossos módulos sejam clientes dos outros módulos, eu fico agora mais confortável de realizar minhas transações e servir o resultado para o cliente externo. Lembre-se, nesse caso, a gente tem clientes internos, que são clientes que nos respondem dentro do mesmo sistema monolítico, mas, ao mesmo tempo, nós temos clientes externos que vão entrar para a gente via controller, via API. Ok? Então, isso aí é um ponto importante para você entender agora aqui pra gente. Legal?

**[07:18]** Quais são os nossos próximos passos agora, galera? Os nossos próximos passos vão ser o quê? A gente estruturar essa nossa brincadeira aqui para ficar um pouco mais fácil nesse processo de trabalho. Maravilha? Então, é isso aí, galera. Um grande abraço pra você. Até o nosso próximo vídeo, onde a gente vai começar, então, com a nossa mão na massa.

---

← [Comunicação entre módulos](../m03-estrutura-do-projeto/f323-m03-a04-comunicacao-entre-modulos.md) · [Entendendo processo de codificação](../m04-iniciando-projeto-exemplo/f323-m04-a01-entendendo-processo-de-codificacao.md) →
