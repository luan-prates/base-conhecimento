---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Estrutura do projeto"
aula: 2
titulo: "Relembrando DDD"
duracao: "05:13"
status: transcrita
conteudo_id: 8492
video_id: "9fb01406-2e2d-4b50-ad11-2853f023fed4"
temas: []
---

# Relembrando DDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Estrutura do projeto](f323-m03-estrutura-do-projeto.md)

← [Dinâmica de entendimento do mini projeto](../m03-estrutura-do-projeto/f323-m03-a01-dinamica-de-entendimento-do-mini-projeto.md) · [ContextMap](../m03-estrutura-do-projeto/f323-m03-a03-contextmap.md) →

## Transcrição

**[00:00]** Bom, pessoal, nesse vídeo aqui, eu quero relembrar um pouco alguns conceitos sobre Domain Driven Design para que fique um pouco mais claro para você a lógica que a gente vai utilizar para organizar esse nosso pequeno projeto, legal? Vamos pensar o seguinte, quando a gente está falando em Domain Driven Design, fundamentalmente além da linguagem universal que cada área precisa ter, o sistema como um todo precisa ter, a gente sempre vai pensar no quê? No domínio, na razão do sistema existir. Porém a gente sabe, quando a gente tem uma aplicação muito grande, a gente, no final das contas, vai ser obrigado a quebrar esses domínios em subdomínios, por quê?

**[00:55]** Porque a gente vai começar a perceber que esses pedaços muitas vezes vão fazer parte de um domínio principal, ou até mesmo vão ser domínios, subdomínios auxiliares ou genéricos que vão nos ajudar a complementar toda a solução, legal? Uma vez que a gente sabe e entende esses subdomínios, a gente vai começar a transformar o quê? Esses subdomínios em contextos, ou seja, a gente vai ter um mapa de contexto e esse mapa de contexto, obviamente, a gente vai ter ali o domínio principal, a gente vai ter os domínios auxiliares, os genéricos, a gente tem shared kernel, a gente tem camadas anticorrupção e toda aquela história que a gente já viu sobre o domínio driven design.

**[01:47]** E uma vez que a gente consegue ter esses contextos definidos, começa a ficar muito mais fácil pra gente começar a criar qualquer tipo de sistema, legal? E é por conta disso que quando nós vamos criar sistemas monolíticos modulares, o nosso principal ponto, o nosso principal desafio aqui não é codificação, você vai ver que durante todo o nosso processo de codificação, ela é extremamente simples, mas o conceito que está por trás, ele realmente, ele acaba sendo mais complexo e a nossa ideia aqui é a gente conseguir ter clareza desse conceito pra que você saia sem dúvidas desse modo, então qual que vai ser o nosso objetivo nesse momento?

**[02:42]** Saber que quando você tem contextos separados, esses contextos, eles têm um universo dele, eventualmente ele vai falar com outros contextos, mas lembre-se, quando a gente está criando software, a gente sempre pensa em desacoplamento e a gente pensa em coesão, o que é desacoplamento? É manter as coisas cada vez mais independentes, o que é ter coesão? Fazer que coisas que mudam junto, ficam junto, então quanto mais coeso você deixar a sua aplicação e mais independente, mais você vai conseguir fazer com que esses contextos, realmente fiquem separados e que logicamente, na hora que você vai criar todas as coisas, você tenha essa independência.

**[03:42]** Com independência, independente de você estar trabalhando com sistemas monolíticos ou com uma arquitetura distribuída, você vai ver que você está criando um universo dentro daquele sistema e esse universo, ele acaba sendo, entre aspas, independente do outro e aí é nesse momento que você consegue tirar, por exemplo, vantagens de sistemas monolíticos modulares, porque você vai ter menos complexidade de comunicação, você vai ter menos complexidade de infraestrutura, menos complexidade para fazer o processo de deploy e tudo mais. Então não adianta, galera, a gente querer utilizar, por exemplo, sistemas distribuídos, micro serviços, somente porque o nosso sistema é grande, a gente tem que ter mais motivos para querer trabalhar dessa forma, porque somente se o sistema for grande, você consegue fazer isso de forma monolítica e você vai ver que se você fizer bem feito, você vai ter uma ótima experiência em todo esse processo.

**[04:51]** Legal? Então o que a gente vai ver no nosso próximo vídeo? A gente vai pegar esse nosso mini projetinho, eu já vou trazer o contexto pronto aqui para a gente conseguir pensar, para que nós possamos fazer o quê? Entender o nosso desafio para que a gente consiga colocar a mão na massa. Maravilha? Então, grande abraço para você, até o nosso próximo vídeo.

---

← [Dinâmica de entendimento do mini projeto](../m03-estrutura-do-projeto/f323-m03-a01-dinamica-de-entendimento-do-mini-projeto.md) · [ContextMap](../m03-estrutura-do-projeto/f323-m03-a03-contextmap.md) →
