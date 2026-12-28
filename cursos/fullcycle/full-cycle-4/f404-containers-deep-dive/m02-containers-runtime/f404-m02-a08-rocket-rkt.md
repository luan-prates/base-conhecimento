---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Containers Runtime"
aula: 8
titulo: "Rocket rkt"
duracao: "04:45"
status: transcrita
conteudo_id: 14573
video_id: "d1ade83e-7be0-42dd-a45a-72a998bddb5e"
temas: []
---

# Rocket rkt

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Containers Runtime](f404-m02-containers-runtime.md)

← [Docker vs Docker Inc](../m02-containers-runtime/f404-m02-a07-docker-vs-docker-inc.md) · [CRI-O](../m02-containers-runtime/f404-m02-a09-cri-o.md) →

## Transcrição

**[00:00]** Pessoal, e continuando aqui pra gente falar sobre container runtimes existe uma ferramenta, tá? que hoje ela é descontinuada, tá? que é chamada de RKT ou Rocket, tá? o que que acontece? o Rocket, ele foi criado logo após o Docker o Docker em 2013 e o Rocket em 2014, tá? o Rocket, ele foi uma tentativa da CoreOS, tá? de criar uma alternativa ao Docker, mas com mais foco em segurança e também seguir padrões abertos. Inclusive em falar em seguir padrões abertos, a gente vai ver mais pra frente que tem uma parada chamada OCI, inclusive que foi uma iniciativa que a Docker, junto com a CoreOS, criaram pra gerar essa padronização no mundo dos containers.

**[00:46]** Mas a grande sacada é que esse Rocket, ele tinha um foco muito forte ali em segurança, conseguir ter algumas coisas muito mais intencionais do que o Docker tinha ali na época, tá? Ele foi descontinuado pela CoreOS e a CoreOS agora faz parte da Red Hat, tá? O foco dele foi em segurança e compatibilidade em padrões abertos. A ideia também ali naquela época ali do Rocket é ele ter suporte a múltiplos tipos de run times. Então, apesar dele ser um run time, ele poderia ter run times embaixo dele ou trocar o principal dele por outro. Por isso que a ideia de padronização era muito forte, porque a gente poderia deixar o runtime de forma intercambiável, né?

**[01:36]** Por um gerenciador de containers, tá? Então isso aí é uma ideia, assim, bem importante, interessante, e você vai ver que isso acabou refletindo, interessante, e você vai ver que isso acabou refletindo, inclusive, nos dias de hoje e de outras iniciativas que existem exatamente pra ter essa padronização, essa intercâmbia, não sei como é que fala, deu pra você entender, né? Essa mudança, essa modularização em container runtimes. Inclusive, hoje, por exemplo, quando a gente fala em Kubernetes, que é um orquestrador de container, o Kubernetes ele é independente atualmente de container runtimes. Antigamente, o Kubernetes ele era totalmente acoplado ao Docker. Como é que funcionava esse acoplamento?

**[02:25]** Eu tinha o Kubernetes, tá? Aí eu tenho o Docker, e para fazer essa ponte entre o Kubernetes e o Docker, tinha uma lib ali, um software, chamado de DockerChain, que fazia essa comunicação. Por quê? Porque o próprio Docker, tá? Não falava diretamente com a interface do Kubernetes, tá? Depois de um tempo, o que aconteceu? O Kubernetes fez um drop disso e falou, não vamos mais gastar tempo com o Docker para fazer o Docker ser compatível com o Kubernetes, tá? Então, o que a gente vai fazer é quem quer rodar dentro do Kubernetes tem que fazer parte de um padrão, tá? E o Kubernetes vai implementar essa interface e logo você escolhe qual o container runtime ali para o Kubernetes. Tanto que hoje em dia você consegue rodar Kubernetes com diversos containers runtimes ali no dia a dia.

**[03:16]** Legal? Então, isso aí é importante. Esses movimentos que começaram a ser feitos ali em 2013, 2014, 2015, começaram a gerar esse mundo de padronização. E por que isso é importante e a CoreOS tem um papel muito grande aí nessa forma? Porque naquele momento, principalmente para quem conseguiu ter aquela visão forte de container, hoje em dia tem pessoas tendo contato com containers hoje pela primeira vez, muitas vezes, mas naquela época essas pessoas, essas empresas já perceberam que container é algo que não tinha mais volta. E se é algo que não tem mais volta e que eles conseguiam pensar a longo prazo, sei lá, com 10 anos de antecedência, o que acontece?

**[04:08]** Eles falaram, se isso não tem volta, a gente tem que criar iniciativas para a gente poder padronizar. Então, a CoreOS foi bem específica e já começou a ter muito esse foco em padronização de containers, de container runtime, especificações e coisas do tipo, tá? O Rocket, ele não dependia, tá? De um daemon centralizado, que nem o Docker de E, tá? Então esse era um diferencial também desse cara. Bacana? Próximo vídeo a gente vai falar sobre esse cara CRI, ou Cryo, como muita gente fala, tá bom? Então vamos nessa.

---

← [Docker vs Docker Inc](../m02-containers-runtime/f404-m02-a07-docker-vs-docker-inc.md) · [CRI-O](../m02-containers-runtime/f404-m02-a09-cri-o.md) →
