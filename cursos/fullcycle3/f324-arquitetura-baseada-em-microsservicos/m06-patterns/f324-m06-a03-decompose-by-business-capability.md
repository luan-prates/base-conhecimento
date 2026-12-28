---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 3
titulo: "Decompose by business capability"
duracao: "07:53"
status: transcrita
conteudo_id: 9314
video_id: "2a3ff73d-d0ce-4a44-b17f-da257018ae96"
temas: []
---

# Decompose by business capability

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [API Composition parte-2](../m06-patterns/f324-m06-a02-api-composition-parte-2.md) · [Strangler application](../m06-patterns/f324-m06-a04-strangler-application.md) →

## Transcrição

**[00:00]** Bom pessoal, agora é o seguinte, a gente está começando a entender melhor os padrões que permeiam aí esse nosso mundo dos micro-serviços. E olha só que interessante, um dos padrões que a gente viu aqui é o API Composition que normalmente ele foca bastante inclusive nessas regras de negócio. Agora, uma coisa bem interessante aqui que a gente vai começar a ver é um outro padrão bem interessante que ele é até conhecido, mas às vezes acaba não passando pela nossa cabeça. E o nome desse cara é Decompose by Business Capability.

**[00:48]** O que isso significa? Muitas vezes nós temos um sistema monolítico e esse sistema monolítico precisa ser migrado para uma arquitetura baseada em micro-serviços por N motivos. Esses motivos podem ser realmente para conseguir escalar o time de devs, imagina que de um dia para outro a empresa tinha 10 devs e foi para 200, 300. Muitas vezes a gente faz essa separação por times, mas o grande ponto nesse momento é como que eu começo esse processo de decomposição. Então vamos imaginar aqui que eu tenho o meu sistema monolítico. Meu sistema monolítico grandão está aqui, todo bonitão, sistema monolítico e eu preciso decompô-lo. Decompô-lo? Acho que é isso.

**[01:49]** Bom, como que eu começo esse processo? Existem diversas técnicas. Uma dessas técnicas é a gente conseguir decompor esse cara aqui através das suas capacidades de negócio, ou seja, o que isso significa? Essa capacidade basicamente são áreas de negócio. Então vamos imaginar que dentro desse meu sistema monolítico, aqui, eu tenho um financeiro. Dentro do sistema monolítico eu tenho um módulo aqui de ADM de clientes. Nesse sistema monolítico eu tenho uma área de compras, eu tenho uma área de CS, não interessa. Normalmente os sistemas monolíticos eles acabam abrangendo várias áreas do negócio, mas como que a gente consegue decompor esse cara? Então o que esse padrão fala é o seguinte, ao invés de você querer separar isso por diversas maneiras, vamos utilizar um racional para fazer essa separação. E esse racional, nesse caso, é a separação por áreas de negócio. Então o que acontece? Nesse meu sistema monolítico eu posso pegar o financeiro daqui e fazer isso gerar um serviço. Posso pegar o compras, gerar um outro serviço. Posso pegar a CS, fazer um outro microserviço. O ADM, gerar outro microserviço. Então de forma geral é simples o entendimento da ideia desse padrão. Por outro lado, essa definição

**[03:38]** aqui galera, essa separação ela não é simples. E é isso que eu quero trazer aqui pra vocês agora. E o porquê que eu digo que porque ela não é simples? Porque existem muitas e muitas áreas cinzentas. O que que são isso? São áreas de intersecção. Imagina que o financeiro, ele está de uma forma geral, tem uma parte dele que é grudado em compras. A área de Customer Success, de alguma forma, está meio que ligado a essa área de clientes. Então o problema que a gente tem aqui é que essa área cinzenta, o que a gente faz com essa área aqui? Como que a gente vai tratar essas partes?

**[04:28]** Isso aqui realmente é complicado, não é simples. Wesley, como que a gente faz então? Acho que a primeira coisa, que se você perceber, uma das formas de você verificar as áreas do negócio é voltando para o famoso, e aqui não tem nem como não dizer, Domain Driven Design. Obviamente nesse vídeo a minha ideia não vai te dar uma aula de Domain Driven Design. A gente tem módulos sobre Domain Driven Design, mas quando você pensa em Domain Driven Design, o que você faz é o seguinte, você consegue elencar o que é o core do sistema. Você consegue elencar quais são domínios ou subdomínios auxiliares que vão ajudar esse core do sistema, a razão do sistema existir. E você tem domínios genéricos, que são normalmente produtos que a gente pode até trabalhar com prateleiras, produtos de prateleira.

**[05:40]** Então olha só que interessante galera, até nesse momento, quando a gente está falando em padrão de decomposição de micro serviços, a gente acaba falando sobre Domain Driven Design, porque quando você fala em Domain Driven Design, você acaba fazendo o que? Pensando em Bounded Contexts, ou seja, são exatamente esses contextos que normalmente podem ser as áreas de negócio, normalmente são as áreas de negócio. Então o que eu digo aqui é o seguinte, tem gente que fala decompõe pelas áreas de negócio, mas como que eu sei essas áreas de negócio? Então o Domain Driven Design, ele ajuda muito para que nós tenhamos essa visão mais clara, para que nós possamos errar menos no processo de decomposição. Eu acho muito difícil você pegar um sistema monolítico muito grande, começar a fazer essa decomposição sem errar nada, é difícil. Então com as ferramentas, com as metodologias citadas no Domain Driven Design, você mitiga esses erros, pelo fato que você consegue olhar o seu problema de uma forma mais estratégica, você consegue pegar o domínio, o problema gigante que você tem e dividir em subdomínios, esses subdomínios viram seus contextos e são esses contextos que você pode iniciar, pelo menos ter um ponto de partida para fazer a

**[07:22]** decomposição. Então está aqui mais uma ideia, mais um padrão que é muito utilizado no momento em que você pensa, por exemplo, em decompor um sistema monolítico numa arquitetura baseada em micro serviços. Então está aqui mais um padrão e a gente vai continuar falando sobre alguns padrões daqui pra frente, porque é importante pelo menos você entender que existe essa parada. Então vamos nessa!

---

← [API Composition parte-2](../m06-patterns/f324-m06-a02-api-composition-parte-2.md) · [Strangler application](../m06-patterns/f324-m06-a04-strangler-application.md) →
