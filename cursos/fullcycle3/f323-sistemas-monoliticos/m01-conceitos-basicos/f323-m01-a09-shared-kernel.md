---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Conceitos básicos"
aula: 9
titulo: "Shared Kernel"
duracao: "05:07"
status: transcrita
conteudo_id: 8376
video_id: "8af0270a-7789-4374-a122-d519e6833135"
temas: []
---

# Shared Kernel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Conceitos básicos](f323-m01-conceitos-basicos.md)

← [E os Microsserviços](../m01-conceitos-basicos/f323-m01-a08-e-os-microsservicos.md) · [Repositório](../m02-codigo-fonte/f323-m02-a01-repositorio.md) →

## Transcrição

**[00:00]** Agora, tem uma coisa aqui que, na minha opinião, é um ponto de atenção que você tem que ter, se você está trabalhando com sistemas monolíticos modulares aqui, tá? E quais são esses pontos de atenção? Você vai perceber que cada módulo tem uma responsabilidade cada vez mais específica, independente se a gente está trabalhando com múltiplos databases ou não, tá? Agora, tem uma coisa que você vai perceber, tá? É que esses módulos, eles têm a responsabilidade de negócio, trabalhar com negócio, mas esses módulos não são eles que vão falar com o mundo externo, não são eles que vão disponibilizar endpoints, que vão falar com Kafka, com RabbitMQ, com GraphQL, com gRPC, com REST, quem faz isso é framework.

**[00:59]** A grande vantagem nesse momento é que, se você está trabalhando com um sistema monolítico, nesse caso, você vai ter que tirar proveito ao máximo do seu framework, para o seu framework virar uma camada auxiliar onde todos os módulos, de alguma forma, vão bater nele, né? Ou seja, primeira aplicação baixa no framework e depois o framework vai empurrando e entrando ali na aplicação. E, eventualmente, os seus módulos, eles podem utilizar bibliotecas compartilhadas para conseguir trabalhar. Então, vamos imaginar que eu tenho os meus módulos aqui do lado e aqui eu tenho o meu framework. E, se você perceber, o framework está ao lado por quê?

**[01:45]** Porque a nossa ideia não é deixar o cara extremamente acoplado também. Obviamente, galera, a gente não precisa, pelo menos na minha opinião, tá? Você totalmente purista, nossa, eu não vou usar nada do meu framework naquele módulo se eu não estou acoplado. Sim, você tem que tentar desacoplar ao máximo, esse é um fato, tá? Mas tome cuidado com o purismo. Por outro lado, não é só o framework que já vem pronto lá que, normalmente, a gente tem que tomar conta. E é isso que a gente tem que tomar cuidado. Por quê? Porque a gente tem algo que a gente chama de shared kernel, tá? Shared é o quê? É um núcleo compartilhado. Ou seja, é algo que todos os módulos usam, mas ele não faz parte de um framework de terceiro, mas ele faz parte do projeto.

**[02:37]** Normalmente, existe um termo bem interessante, que foi o Michael Fethers, que ele colocou que isso é chamado de seed work. Seed é uma semente, e o work vem de framework. Quando ele fez esse post, eu até vi o post dele, nossa, faz muito tempo que ele veio com essa ideia. E ele falou o seguinte, galera, eu fiz um monte de biblioteca que vai servir para aquele meu projeto em si, mas é tão pequeno aquele negócio, que não é um framework, mas também não é algo de um módulo específico. E daí ele falou, ah, eu vou chamar essa parada de seed work, como se fosse uma semente para aquele meu framework que vai me ajudar, é algo pequenininho. Legal?

**[03:23]** Então você tem que tomar cuidado em relação a isso, porque quando você está trabalhando num monolito modular, e tem meia dúzia de pessoas, fica simples, porque está tranquilo. Agora, se você tem muita gente trabalhando, e você tem esse seed work, é uma biblioteca compartilhada entre todo mundo, isso aí é um problema. Qual é o problema? Se alguém quiser melhorar essa biblioteca, fizer alguma coisa, essas mudanças vão afetar diretamente no seu módulo. Um outro ponto, essas bibliotecas, elas realmente vão precisar de manutenção, e o grande problema é, qual time vai dar manutenção?

**[04:10]** Sabe aquela história de, como é que é, cachorro com dois donos morre de fome? É mais ou menos isso. Então a gente tem que tomar cuidado com isso. Sempre quando você tiver uma biblioteca que vai ser utilizada entre todos os módulos, vocês precisam ter políticas claras de como vão funcionar essas atualizações, para que não haja nenhuma interferência em relação aos módulos, mas que ao mesmo tempo essa biblioteca seja atualizável e que possa ser utilizada por diversos times. Isso aí não dá para deixar passar, pessoal. Então tome muito cuidado em relação a isso, porque faz diferença sim.

**[04:57]** Mas não esqueça, Framework e o seu shared kernel, eles vão estar logo ao lado dos seus módulos. Beleza? Um grande abraço e é isso aí.

---

← [E os Microsserviços](../m01-conceitos-basicos/f323-m01-a08-e-os-microsservicos.md) · [Repositório](../m02-codigo-fonte/f323-m02-a01-repositorio.md) →
