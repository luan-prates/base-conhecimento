---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 4
titulo: "O que são Builders"
duracao: "06:20"
status: transcrita
conteudo_id: 16420
video_id: "fb9ced05-7b06-47c8-a283-637c0bf5b0ac"
temas: []
---

# O que são Builders

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Habilitando Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a03-habilitando-buildkit.md) · [Builder na prática](../m03-sistema-de-build-do-docker/f405-m03-a05-builder-na-pratica.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre os builders do Docker. BuildKit permite que nós tenhamos vários builders para poder atender as várias necessidades de builds das imagens. Nós podemos ter que fazer builds multiplataformas, ter builds mais otimizados, ou talvez até fazer builds para sistemas operacionais diferentes. Podemos ter containers para Windows. Então, esses múltiplos builders vão atender a essas necessidades. Eles podem tanto atender a essas necessidades em desenvolvimento como em produção também. Então, uma vez que se faz o comando docker build x build ou docker build, vai ser apontado para um tipo de builder diferente que vai ser baseado em um driver. Nós temos esses quatro drivers disponíveis, default, docker container, remote, kubernetes e cloud. Se você não fez nenhuma configuração no seu docker, tanto faz sem produção ou desenvolvimento, ele vai apontar para o default.

**[01:05]** que vem com o próprio buildkit back-end. Roda ali um buildkit da demo, nós já falamos sobre isso, é um servidor que aceita as solicitações e ele faz o seu devido processamento. A questão é que, no default, se você tem uma arquitetura AMD64, é necessário fazer um build para ARM. Se você tem essa arquitetura AMD64, não é possível fazer para ARM. Então, aqui nós não temos benefício de multiplataforma, além de outras otimizações. Então, nós podemos escolher criar um outro builder chamado de docker container. Esse builder vai rodar o buildkit em um container e vai utilizar que o emu ou quem enfim tanto faz a forma de pronunciar da sua máquina para poder ter a disponibilidade de fazer builds multiplataforma você tem que ter isso habilitado em sua máquina como eu tenho aqui uma virtualizar um visto um virtualizador então ele é habilitado ali dentro do container e faz o jogo para você poder fazer o build pra um AMD64, pra ARM, enfim, pra qualquer arquitetura que for necessária. Agora, lembre-se de um detalhe, que o container depende do host. Se eu tiver no Linux, eu não consigo fazer build pra Windows. Eu tenho que ter uma máquina Windows, mas também nós podemos criar um builder que é focado em Windows.

**[02:55]** Podemos também nos conectar a um Builder remoto que está sendo provido por algum serviço de terceiros ou que nós mesmos criamos justamente para poder atender essa necessidade. Tem um Builder lá que funciona tanto com Windows quanto para Linux ou ele já tem certas configurações para trabalhar com cache e otimizar o que eu necessito. Então, posso trabalhar com isso. Posso criar o meu serviço ou terceiros. Pode acontecer uma situação também que você tem uma empresa muito grande e um volume extremo de builds que vão acontecendo ao longo do dia. Então, talvez hospedar aqui um remoto, ter ali o docker container não vai ser suficiente, os seus builds vão demorar, você não vai ter um serviço que vai dar conta da demanda. Então, você pode colocar o buildkit rodando como um pod no Kubernetes. Nós já falamos disso aqui. O pod é mais ou menos igual ao container. Eu posso ter pods e pods para builds intensos. Posso fazer toda a minha configuração, enfim. Mas se você quiser um serviço já pronto para poder fazer isso, otimizar os seus builds de produção, fazer com que o cache seja compartilhado entre vários tipos de builds diferentes, também prover um serviço para que os seus desenvolvedores consigam fazer os seus builds e não dependam exatamente da máquina, você pode usar o driver cloud, que aí você usa o serviço docker cloud build com o serviço da própria docker.

**[04:53]** E aí você pode criar vários builders lá diferentes, ter estatísticas sobre isso, tempo médio dos builds, quantos builds foram feitos. Enfim, isso ajuda bastante dando métricas para que você vá melhorando esses builds ao longo do tempo. Então, esse aqui é o cenário. Agora, aqui eu já quero levantar uma diferença entre esses dois comandos. Apesar deles serem iguais, eles tem uma diferença, porque quando eu faço o docker build ele vai apontar para o default Não tem como passar aqui, eu quero usar o Builder que tem o driver de Kubernetes. Por exemplo, não tem como fazer. Aí você tem que usar o comando de cima. Então esse aqui serve como um alias, mas um alias para você poder usar o default. Default não é necessariamente esse que você está apontando para o BuildKitBackend não. É porque você pode, dentro dos seus, pode ter 10 Builders, 20 Builders. Enfim, você determina, ah, esse Builder aqui vai ser o meu default e não o default que vem ali com o docking, então quando você faz esse comando aponta para esse default que você definiu já com esse outro é possível determinar um outro builder dentro da lista que você tem

---

← [Habilitando Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a03-habilitando-buildkit.md) · [Builder na prática](../m03-sistema-de-build-do-docker/f405-m03-a05-builder-na-pratica.md) →
