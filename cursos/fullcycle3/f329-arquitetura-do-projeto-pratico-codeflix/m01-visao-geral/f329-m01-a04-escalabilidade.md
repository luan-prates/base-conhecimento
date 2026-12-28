---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 4
titulo: "Escalabilidade"
duracao: "05:20"
status: transcrita
conteudo_id: 7608
video_id: "1f4c72d3-d8b2-478f-bee1-7e288eacc7ec"
temas: []
---

# Escalabilidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Decisões para os microsserviços](../m01-visao-geral/f329-m01-a03-decisoes-para-os-microsservicos.md) · [Service discovery](../m01-visao-geral/f329-m01-a05-service-discovery.md) →

## Transcrição

**[00:00]** Bom pessoal, uma das coisas que você vai perceber é que nós vamos trabalhar com tudo isso de uma forma escalável. E o que que nesse caso é escalável? Escalável é diferente de performático. Escalável significa que quando eu aumento mais a minha capacidade computacional, maior o meu throughput e vice-versa. E pra gente conseguir trabalhar dessa forma, nós vamos utilizar uma escala no formato horizontal. Ou seja, ao invés de a gente ficar aumentando o recurso computacional ali na nossa mesma máquina, nós vamos fazer isso de forma horizontal. E por padrão, todo esse nosso processo que a gente vai trabalhar, a gente vai utilizar um orquestrador de containers chamado Kubernetes, onde ele vai gerando mais containers pra gente conforme o aumento do tráfego.

**[00:54]** Porém, para que nós possamos fazer esses tipos de escala, a gente vai ter alguns requisitos importantes que a gente sempre vai ter que ter em mente aí. Então vamos falar, entender um pouquinho mais sobre isso aqui. Então o que acontece é o seguinte, o processo de escala vai poder ser configurado a nível de microserviço. Ou seja, eu vou poder escalar mais ou menos um microserviço em específico. E essa é a grande beleza de eu trabalhar com esse tipo de arquitetura. Eu não preciso escalar todo o meu ecossistema se eu estou recebendo uma grande carga somente em um microserviço em específico. Um outro ponto aí que é fundamental é que todos os nossos microserviços trabalhem de forma stateless, ou seja, sem estado.

**[01:49]** Tudo, todos os arquivos, qualquer coisa que é gerado dentro do próprio microserviço, dentro do nosso próprio container, é totalmente efêmero. Ou seja, a gente vai poder destruir rapidamente esses containers e criar novos containers sem perder novos dados. E pra fazer isso, você tem que partir do princípio que tudo que você está fazendo é efêmero. Ou seja, pode ser perdido a qualquer momento, porque os dados do banco de dados estarão em outro sistema, os dados do bucket, dos vídeos, vão estar em outro local. Então eu vou poder ter essa possibilidade. Outro ponto importante, sessões de usuários, coisas desse tipo, é tudo stateless. Esses dados não ficam gravados dentro da minha aplicação. Uma grande dificuldade que muitos sistemas têm nos dias de hoje é conseguir escalar horizontalmente, porque eles gravam muita informação dentro do próprio sistema, dentro da própria aplicação. E daí, quando isso acontece, você não tem o poder de destruir aquela aplicação sem perder dados. E quando eu falo dados, eu falo qualquer dado, inclusive os logs que estão sendo gerados ali pela sua aplicação. Bacana?

**[03:06]** Um outro ponto importante aqui é o seguinte, quando a gente vai utilizar o upload de qualquer tipo de asset, ou seja, pode ser uma imagem, pode ser o vídeo, pode ser qualquer coisa, isso aí vai ser gravado no storage. Pode ser no S3, no Google Cloud Storage. Nosso caso a gente vai utilizar o Google Cloud Storage, mas o grande ponto aí é que esses dados, se eles ficarem totalmente presos, o que vai acontecer? Você não vai conseguir escalar novamente a aplicação. Um outro ponto importante aí vai ser o seguinte, o nosso processo de escala, para que a nossa aplicação e os nossos microserviços possam suportar mais requisição, eles vão acontecer dessa forma, porque a gente vai utilizar o Kubernetes, um orquestrador de containers, e conforme a gente tiver mais volume, quanto maior o throughput que a gente vai ter, quanto mais CPU a gente utilizar dentro de todo nosso processo, mais pods, que vamos dizer, uma unidade do Kubernetes que roda os nossos containers, a gente vai adicionando para aumentar o nosso poder computacional. Por outro lado, para que a gente faça isso de forma automática, a gente vai utilizar um recurso do Kubernetes chamado de HPA, que significa Horizontal Pod Auto Scaler, e fique tranquilo com isso, porque é mais fácil do que você imagina, e inclusive se você fizer o nosso módulo de Kubernetes, vai estar mamão com açúcar para você entender todo esse nosso processo. Bacana? Então essas são decisões específicas

**[04:49]** que a gente vai estar tomando, para que nós possamos deixar o nosso sistema escalável e de forma horizontal. Lembrando sempre, escalabilidade é diferente, tem diferença entre escalabilidade e performance. Bacana? E no nosso próximo vídeo, a gente vai falar sobre Service Discovery e o porquê que a gente vai usar ou não vai utilizar esse camarada aí no nosso dia a dia. Maravilha? Um grande abraço e até o nosso próximo vídeo.

---

← [Decisões para os microsserviços](../m01-visao-geral/f329-m01-a03-decisoes-para-os-microsservicos.md) · [Service discovery](../m01-visao-geral/f329-m01-a05-service-discovery.md) →
