---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Containers Runtime"
aula: 2
titulo: "Principais container runtimes"
duracao: "03:40"
status: transcrita
conteudo_id: 14567
video_id: "a1907400-5291-4636-815d-9491d9a2e4f5"
temas: []
---

# Principais container runtimes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Containers Runtime](f404-m02-containers-runtime.md)

← [Container runtime](../m02-containers-runtime/f404-m02-a01-container-runtime.md) · [LXC](../m02-containers-runtime/f404-m02-a03-lxc.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou rapidamente sobre a ideia de um container runtime, algumas características desses caras, mas de forma geral é importante você entender os principais que foram sendo criados ao longo da história. Então a gente vai falar sobre esses caras agora, mas antes Mas antes de a gente falar um a um com as suas principais características, eu vou listar esses caras aqui somente pra você ter uma ideia dos caras que a gente vai falar, tá? Então, um dos caras é o LXC, né? Esse cara é um dos mais antigos, ele é bem utilizado até hoje, tá? Mas ele é um pouco mais baixo nível, tem configurações mais granulares, você precisa ter assim, um conhecimento bem bacana, bem forte realmente de Linux pra trabalhar, tá?

**[00:52]** Depois desse cara, a gente vai falar sobre o Docker, né? Que é uma das ferramentas e provavelmente você já deve ter ouvido falar, ou já deve trabalhar com o Docker no seu dia a dia. A gente vai falar sobre o RKT, né? O Rocket, né? Que foi uma iniciativa da, eu acho que é da CoreOS, que faz parte da Red Hat agora, né? De criar um concorrente do Docker. A gente tem também o Cryo, que ele é um container runtime mais focado em rodar em ambientes Kubernetes, tá? Então, a ideia desse cara é fazer o Kubernetes rodar de uma forma mais rápida, leve, com recursos extremamente específicos, tá? Para o Kubernetes, mas removendo um monte de funcionalidade que o Kubernetes não necessariamente precisaria ter em um container runtime.

**[01:43]** É uma grande promessa nesse cara aí, tá? E também o Podman, né, eu acho que o Podman também ele é bem conhecido, né, entre todos esses caras aí, né, tirando o Docker, eu acho que o Podman é o mais conhecido, inclusive existem diversas comparações, pessoas que falam que o Podman é muito melhor que o Docker e tem todo um jogo de emoções e muita informação, falta de informação. Então a gente vai falar bastante com esse cara e eu também vou fazer um comparativo numa tabela, eu acho que eu gostaria muito de ter tido essa tabela pra eu conseguir comparar esses dois no passado, quando eu comecei a estudar o Docker, o Podman também, eu também utilizo esse cara o Docker é o cara que eu uso realmente no dia a dia, mas o Podman ele tem algumas coisas bem bacanas também que vale a pena a gente falar, beleza? Então o que vai acontecer, pessoal?

**[02:45]** No nosso próximo vídeo, eu vou falar especificamente do LXC, tá? E não só vou falar especificamente do LXC, como eu vou fazer uma demo bem rapidinha aqui pra vocês, no Linux rodando, pra gente botar o LXT pra funcionar, beleza? Então, a gente vai fazer isso LXT para funcionar. Beleza? Então, a gente vai fazer isso. E também, mais ao longo do curso, quando a gente for falar especificamente nos containers runtime, que eles são um pouco mais de baixo nível, a gente também vai ter ali mais demonstrações. Então, esse curso não é apenas de slides, tem prática, sim, mas é um curso que tem bastante fundamento. Então, assim, é importante você saber isso, você gostando de slide ou não, você gostando de prática ou não, são informações que você precisa ter, fechou?

---

← [Container runtime](../m02-containers-runtime/f404-m02-a01-container-runtime.md) · [LXC](../m02-containers-runtime/f404-m02-a03-lxc.md) →
