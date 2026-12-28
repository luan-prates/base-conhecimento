---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Event Storming na Prática"
modulo: "Event Storming"
aula: 9
titulo: "Entendendo o surgimento de Agregados"
duracao: "04:10"
status: transcrita
conteudo_id: 7883
video_id: "d056b7bf-5b9d-475c-879f-616a181a5957"
temas: []
---

# Entendendo o surgimento de Agregados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Event Storming na Prática](../f320-event-storming-na-pratica.md) › [Event Storming](f320-m01-event-storming.md)

← [Origem dos eventos](../m01-event-storming/f320-m01-a08-origem-dos-eventos.md) · [Definindo Contextos Delimitados](../m01-event-storming/f320-m01-a10-definindo-contextos-delimitados.md) →

## Transcrição revisada pela plataforma

Bom pessoal, agora chegamos em uma parte muito interessante, que é o seguinte: você vai perceber que sempre, entre um comando e um evento de domínio, você vai ter um agregado, e o que temos nesse agregado? As nossas regras de negócio, as nossas enterprise business rules. E o que é bem interessante nesse caso é que esse agregado, normalmente tem regras e essas regras normalmente podem ser participantes de diversos comandos que resultam em diversos eventos de domínio. Então, isso é um ponto extremamente importante na hora que estamos começando a mapear qualquer coisa. Por quê? Porque nesse momento, o desenvolvedor, principalmente, vai ter a clareza de entender quais são os agregados do sistema. Olha só que interessante, muitas vezes para a gente não está claro o nosso mapeamento de agregados. Mapear agregados de forma geral é algo complexo, porque o agregado, no final das contas, é um conjunto de entidades e objetos de valor que possuem regras de negócio e validações para garantir consistência no negócio. E esses agregados, nessas regras de negócio, geram eventos de domínio.

 

Portanto, a partir do momento que você entende os comandos, entende a resultante desse comando, você começa a pensar: “poxa, quem será que é responsável por fazer isso?”. E daí você pensa assim, por exemplo: “eu preciso criar um novo vídeo”. Este vídeo vai estar relacionado com uma categoria, com um gênero. E começamos a pensar: poxa vida, será que não tem um agregado vídeo? Será que não tem agregado categoria? Será que não tem um agregado gênero? Eu preciso fazer umas assinaturas. Será que eu não tenho um agregado de assinatura? Eu tenho um cliente, será que eu não tenho um agregado de cliente? Eu tenho um plano de assinatura, nossa, mas para eu fazer uma assinatura, eu tenho que ter um plano, será que eles estão no mesmo agregado? Logo, olha só que interessante, começamos a explorar quais são esses nossos agregados, e a partir desse momento que começamos a ter os nossos agregados. Então, esse é um ponto extremamente importante para você começar a pensar e fazer aquela conexão dentro da sua própria cabeça. Todo comando fala com o agregado, esse agregado é o responsável por gerar o evento. Assim, para cada evento gerado, você tem que saber qual agregado gerou esse evento, para você conseguir mapear e ter muito mais clareza, inclusive na hora de desenvolver o seu sistema. Maravilha! 

 

No próximo vídeo vamos continuar seguindo essa linha, mas temos outros pontos, porque você vai perceber que esses agregados começam a fazer parte de contextos, de limites e às vezes esses limites são meio cinzentos. E aí acabamos tendo, às vezes, até algumas discordâncias entre os experts de domínio. Maravilha, então vamos nessa.

## Transcrição

**[00:00]** Bom pessoal, agora a gente chega numa parte muito interessante, que é o seguinte, tá? Você vai perceber que sempre entre um comando e um evento de domínio, você vai ter um agregado. Ok? E o que a gente tem nesse agregado? As nossas regras de negócio, as nossas Enterprise Business Rules, né? E a coisa bem interessante nesse nosso caso é que esse agregado normalmente ele tem regras e essas regras normalmente elas podem ser participantes de diversos comandos que resultam em diversos eventos de domínio, tá?

**[00:47]** Então isso aí é um ponto extremamente importante na hora que a gente tá começando a mapear qualquer coisa. Por quê? Porque nesse momento o desenvolvedor, principalmente, ele vai ter a sacada de entender quais são os agregados do sistema. Galera, olha só que interessante, muitas vezes pra gente não tá claro o nosso mapeamento de agregados, né? O agregado, de forma geral, é algo complexo, né? Porque o agregado, no final das contas, ele é um conjunto de entidades e objetos de valor, né? Que no final das contas possuem regras de negócio e validações pra garantir consistência no negócio, né?

**[01:34]** E esses agregados, nessas regras de negócio, eles geram o quê? Eventos. Eventos de domínio no final das contas, né? Então, a partir do momento que você entende os comandos, você entende a resultante desse comando, você começa a pensar, poxa, quem será que é responsável por fazer isso? E daí você pensa assim, por exemplo, né? Eu preciso criar um novo vídeo. Esse vídeo vai estar relacionado com uma categoria, com um gênero, né? E daí a gente começa a pensar, poxa vida, será que eu não tenho um agregado vídeo aí?

**[02:22]** Será que eu não tenho um agregado categoria? Será que eu não tenho um agregado gênero? Eu preciso fazer, sei lá, umas assinaturas. Será que eu não tenho um agregado de assinatura? Ah, eu tenho um cliente. Será que eu não tenho um agregado de cliente? Ah, eu tenho um plano de assinatura. Nossa, mas para eu fazer uma assinatura, eu tenho que ter um plano. Será que eles estão no mesmo agregado? Então olha só que interessante. A gente começa a explorar quais são esses nossos agregados no final das contas, tá? E aí, a partir desse momento que a gente começa a ter os nossos agregados, legal? Então esse aí é um ponto extremamente importante para você começar a pensar e fazer aquela conexão dentro da sua própria cabeça.

**[03:16]** Todo comando fala com o agregado, quem é esse agregado, ele é o responsável por gerar o evento. Então para cada evento gerado, você tem que saber qual agregado gerou esse evento, para daí você conseguir mapear e ficar com muito mais clareza, inclusive, na hora de desenvolver o seu sistema. Maravilha? Então, no próximo vídeo, a gente vai continuar seguindo essa linha aqui, mas a gente tem outros pontos, porque você vai perceber que esses agregados começam a fazer parte de contextos, de limites, e às vezes esses limites são meio cinzentos, e aí a gente acaba tendo às vezes até algumas discordâncias entre os experts de domínio.

**[04:07]** Maravilha? Então, vamos nessa!

---

← [Origem dos eventos](../m01-event-storming/f320-m01-a08-origem-dos-eventos.md) · [Definindo Contextos Delimitados](../m01-event-storming/f320-m01-a10-definindo-contextos-delimitados.md) →
