---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Event Storming na Prática"
modulo: "Event Storming"
aula: 1
titulo: "Introdução ao event storming"
duracao: "03:48"
status: transcrita
conteudo_id: 7875
video_id: "9912b716-2e07-4523-be59-ff7b448256f7"
temas: []
---

# Introdução ao event storming

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Event Storming na Prática](../f320-event-storming-na-pratica.md) › [Event Storming](f320-m01-event-storming.md)

[Fundamentos](../m01-event-storming/f320-m01-a02-fundamentos.md) →

## Transcrição revisada pela plataforma

Agora, entramos em um capítulo realmente muito especial e eu estou dizendo isso porque vamos consolidar o que aprendemos em Domain Driven Design. Mas, essa consolidação não é uma consolidação técnica necessariamente, é aquela famosa consolidação conceitual. Normalmente, quando estamos trabalhando com Domain Driven Design, eu costumo falar que temos duas vertentes. Temos uma modelagem, o entendimento da aplicação mais estratégico, onde conseguimos entender o que está acontecendo na aplicação e, a partir disso, definir os nossos contextos delimitados. A gente conseguir definir se estamos trabalhando com um subdomínio principal, se estamos trabalhando com um subdomínio genérico, um subdomínio auxiliar e camadas anti corrupções. Então, nesse momento, temos toda essa parte estratégica do Domain Driven Design. Por outro lado, também temos um lado mais tático, mais como fazer, mais como implementar, quais patterns vamos trabalhar e o event storming vai nos ajudar nessa parte mais estratégica. Na realidade, é uma técnica que, na minha opinião, ela é tão poderosa que vai conseguir dar uma noção de clareza muito maior para todo mundo que está envolvido no processo, tanto para os domain experts, para o arquiteto de software, para o desenvolvedor, ou seja, para todos os stakeholders que estão ligados diretamente naquele processo.

 

É uma técnica extremamente especial, realmente necessita da colaboração de todos. Se todo mundo não estiver envolvido no processo, é um pouco mais complicado. Mas, de uma forma ou de outra, você vai perceber que quando estamos nesse processo de event storming, você vai conseguir, inclusive, entender a sua aplicação com um nível maior de profundidade aos pontos de você ter até uma espécie de sugestão de quais microsserviços ou subsistemas você pode ter, ou até mesmo, quais módulos você pode trabalhar quando está utilizando um sistema monolítico, ou também, eventualmente, quais vão ser os principais eventos e as consequências de cada evento que o sistema gerar, e isso vai ajudar muito quando você estiver também trabalhando com uma arquitetura baseada em eventos, um event driven architecture. Então, bota os cintos, temos bastante coisa para ver, é um capítulo bem especial, é um módulo bem especial que vamos trabalhar e eu acredito que você vai gostar bastante. Beleza, um grande abraço e a gente se vê aqui para falar de event storming.

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente entra num capítulo realmente muito especial. E o porquê que eu estou dizendo isso? Porque a gente vai consolidar o que a gente aprendeu em Domain Driven Design. Mas essa consolidação, ela não é uma consolidação técnica, necessariamente. É aquela famosa consolidação conceitual. Normalmente, quando a gente está trabalhando com Domain Driven Design, eu normalmente costumo falar que a gente tem duas vertentes. A gente tem uma modelagem, um entendimento da aplicação, mais estratégico, onde a gente consegue entender o que está acontecendo na aplicação e a partir disso definir os nossos contextos delimitados, a gente conseguir definir se a gente está trabalhando com um subdomínio principal, se a gente está trabalhando com um subdomínio genérico, um subdomínio auxiliar, camadas anticorrupções.

**[01:17]** Então nesse momento a gente tem toda essa parte estratégica do Domain Driven Design. Por outro lado, a gente também tem o lado mais tático, o mais como fazer, o mais como implementar, quais patterns a gente vai trabalhar. E o Event Storming, ele vai nos ajudar nessa parte mais estratégica. Na realidade, é uma técnica que na minha opinião é tão poderosa que ela vai conseguir dar uma noção de clareza muito maior para todo mundo que está envolvido no processo, tanto para os Domain Experts, para o arquiteto de software, para o desenvolvedor, ou seja, para todos os stakeholders que estão ligados diretamente naquele processo.

**[02:12]** É uma técnica extremamente especial, realmente necessita da colaboração de todos, realmente se todo mundo não estiver envolvido ali no processo é um pouco mais complicado, mas de uma forma ou de outra, você vai perceber que quando a gente está nesse processo de Event Storming, você vai conseguir, inclusive, entender a sua aplicação com um nível maior de profundidade, aos pontos de você ter até uma espécie de sugestão de quais microserviços ou subsistemas que você pode ter, ou até mesmo quais módulos você pode trabalhar quando você está utilizando um sistema monolítico, ou também, eventualmente, quais vão ser os principais eventos e as consequências de cada evento que o sistema gerar, e isso vai ajudar muito quando você estiver também trabalhando ali com uma arquitetura baseada em eventos, event-driven architecture.

**[03:30]** Então bota os cintos aí, a gente tem bastante coisa para ver, é um capítulo bem especial, é um módulo bem especial que a gente vai trabalhar, que eu acredito que você vai gostar bastante. Beleza? Então, um grande abraço e a gente se vê agora aqui para falar de Event Storming.

---

[Fundamentos](../m01-event-storming/f320-m01-a02-fundamentos.md) →
