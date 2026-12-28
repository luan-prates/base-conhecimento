---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "DIP"
aula: 5
titulo: "Considerações finais e cuidados importantes"
duracao: "05:45"
status: transcrita
conteudo_id: 15443
video_id: "a509c3e8-cf57-4ca0-89bd-6c16923f0ce7"
temas: []
---

# Considerações finais e cuidados importantes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [DIP](f413-m07-dip.md)

← [Containers de Injeção de Dependência](../m07-dip/f413-m07-a04-containers-de-injecao-de-dependencia.md)

## Transcrição

**[00:00]** bom pessoal, então pra finalizar e pro nosso final aqui do nosso curso, eu espero que você tenha conseguido compreender o quão amplo o Solid ele acaba sendo a história que teve por trás da criação do Solid e até mesmo como que a gente consegue olhar um problema claro no nosso software e como que a gente seguindo um problema claro no nosso software e como que a gente, seguindo os padrões do Solid, a gente consegue trazer essa solução. Então, a minha ideia e a minha linha de raciocínio sempre nesse curso foi consiga deixar isso cada vez mais transparente, mas não apenas um antes e um depois, mas sim conseguir trazer sutilezas e estratégias que são sendo utilizadas através do Solid para você utilizar aí no seu software.

**[00:54]** Por isso que eu fiz muita questão de trazer conceito, por isso que eu fiz muita questão, inclusive, de dar exemplos mais escrachados, mas também trazer exemplos mais sutis que fazem com que a gente tenha a falsa sensação de que nós estamos fazendo a coisa certa, mas que, no final das contas, ao longo do tempo do desenvolvimento de um software, a gente só vai perceber que a gente comeu bola quando nós precisarmos fazer uma mudança, fazermos a implementação. Então, eu acho que a minha maior dica que eu dou aqui para você é como que você consegue encontrar o balanço, ter um balance, ter um equilíbrio entre criar um software que seja sustentável ao longo dos anos, mas que ele também não seja um software que seja sustentável ao longo dos anos, mas que ele também não seja um software que tenha tanta abstração, que tenha tanta interface, que tenha tanta camada, que para você fazer um Olá Mundo, você vai ter um trabalho muito forte.

**[02:02]** Então, tente fazer esse balanceamento. Existem coisas que são muito estruturais no seu software. Essas coisas que são estruturais, você já consegue no dia 1, utilizar, fazer as abstrações e fazer com que essas partes realmente fiquem modulares. Quanto mais você tiver no core do seu software, mas eu recomendo você criar umas camadas de abstrações mais fortes. Quanto mais na ponta que você vai estar no seu software, sei lá, no user service, que tem um user, que tem um domain service, que tem não sei o que, um DTO, quanto mais alto nível fica o seu software, essa parte de alto nível eu deixaria ela menos abstrata. Por exemplo, um user service. Dependendo, eu não preciso de criar uma interface de cara de um user service. Se eu tivesse criar outro user service num outro contexto do meu software, aí nesse momento eu vou lá, crio uma interface e faço o meu antigo implementar nova.

**[03:08]** Mas eu não preciso criar uma interface para o K-Class no meu software. E eu vejo isso muito acontecendo. Aí a gente começa a ter um software com um trilhão de arquivos que fica cada vez mais difícil de a gente trabalhar. Então a minha dica é, quanto mais no núcleo do software você estiver, melhor vai ser para você conseguir Então, a minha dica é, quanto mais no núcleo do software você estiver, melhor vai ser para você conseguir trabalhar aí com a sua aplicação, deixando ela mais sustentável aí ao longo dos anos, tá? Então, pense bem nisso, tente encontrar esse equilíbrio. Eu acho que 8 ou 80 nesse caso não vai dar muito bom, tá? Quanto mais no core, mais abstração, quanto mais no alto nível, menos abstração. Esse é o princípio que eu tento utilizar. Sempre vão ter situações que você vai perceber que você criou uma classe, uma interface, que você forçou a mão, que dependendo você não precisava ter aquela abstração tão forte, mas sempre você também vai perceber que aquela decisão de você não criar uma abstração tão forte naquele momento vai fazer com que você tenha que modificar um monte de coisa no seu software conforme o tempo passa, então a gente só consegue ver entre aspas as besteiras, os erros que a gente faz quando a gente olha pra trás seis meses, um ano depois que aquele software foi desenvolvido porque antes disso sempre vai parecer que está tudo perfeito tudo é perfeito enquanto funciona a partir do momento que você precisa de mudança nesse momento você vai começar a perceber o quão complexo um software pode ficar, gerando assim uma refaturação tão forte que vai fazer com que o seu software perca a estabilidade

**[04:53]** e faça com que o seu software em alguns momentos ele não funcione, ou você não consiga entregar a tempo e aí você começa a afetar o negócio, você começa a afetar a saúde da empresa, você começa a afetar o negócio. Você começa a afetar a saúde da empresa, você começa a afetar a sua saúde, você começa a ficar desmotivado e ter aqueles softwares que todo mundo no final do dia tem que falar. Eu quero reescrever. Mas tome cuidado, porque reescrever software não vai garantir que você não vai cometer os mesmos erros. Ou erros similares. Porque começar do zero nem sempre vale a pena. Principalmente quando a gente está falando sobre software. Maravilha? É isso aí, pessoal, que eu queria ter trazido aqui para vocês.

**[05:39]** Espero que você tenha curtido aí o nosso curso de Solid. Um grande abraço e até mais.

---

← [Containers de Injeção de Dependência](../m07-dip/f413-m07-a04-containers-de-injecao-de-dependencia.md)
