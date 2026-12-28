---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Prática"
aula: 6
titulo: "Definindo estratégia de RollingUpdate"
duracao: "05:13"
status: transcrita
conteudo_id: 17817
video_id: "2d50bda7-8a4a-4fa8-af8a-cd497c5c0942"
temas: []
---

# Definindo estratégia de RollingUpdate

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Prática](f423-m03-pratica.md)

← [Probes](../m03-pratica/f423-m03-a05-probes.md) · [Definir resources (request and limits) de CPU e Memória](../m03-pratica/f423-m03-a07-definir-resources-request-and-limits-de-cpu-e.md) →

## Transcrição

**[00:00]** Outra estratégia extremamente importante é justamente a holding update. Eu vou mostrar isso aqui que ajuda muito. Por exemplo, uma vez, a primeira vez que eu apliquei Kubernetes em produção, não em produção, no ambiente de teste, e comecei a receber carga e eu mandei a atualização, por não ter feito isso e estar recebendo uma quantidade considerável de requisições, o meu cluster parou de responder. Aí você pensa, poxa, o Kubernetes é justamente para manter essa alta disponibilidade. Mas, se você não configurar direitinho, você pode sim ter dor de cabeça. Então, uma das configurações que é extremamente importante é justamente essa de strategy de rolling update. Eu vou mostrar agora como funciona. Então, você vai vir aqui logo depois de réplicas, e aqui a gente faz o nosso strategy. Como que ele funciona? Então, eu vou vir aqui, ó, strategy, tipo rolling update, rolling update, e eu vou falar assim, ó, o máximo...

**[00:57]** indisponível, unavailable, eu vou falar que zero, porque a minha taxa de tolerância é zero, eu já explico isso, e o máximo que pode surgir é 2. Então o que que isso acontece? Quando eu tenho, imagina, 50 pods, eu lancei uma atualização. Qual que vai ser o procedimento? Ele vai subir sempre de 2 em 2 pods, então se eu tiver 50 pods, ele sobe a nova atualização 2 pods, depois sobe esses 2 pods, os 2 estão ok, tá tudo certo, pode receber tráfego, aí eu vou lá e mato dois pods que já estavam da versão antiga e com isso então manda as novas seções para os novos dois pods e ele vai fazendo de dois em dois então dois dois, obviamente dependendo do tipo de versão você tiver, vale a pena dependendo também de custos, porque ele vai criando mais nodes ali no teu cluster, mas vale a pena você colocar para surgir mais pods para a atualização ser mais rápida, depende muito do tipo de aplicação, então cada caso é um caso, mas no geral 2 aqui, eu vou colocando 2, a aplicação está pronta, e vai matando 2. E esse máximo unavailable, minha tolerância é 0, por quê? Eu não quero um TGN indisponível.

**[02:05]** Porque se eu falo, olha, pode estar indisponível 2, então ele permite matar 2 pods ali, e não ter o total mínimo que eu preciso de réplicas. Então pode ter dor de cabeça. Então eu sugiro, por experiência própria, deixa com essa configuração aqui. Só esse cara aqui que você vai aumentar de acordo com... a velocidade que você precisa de deploy, a quantidade de pods que você tem, enfim. Deixa eu aplicar esse cara aqui. Ele aplicou aqui. E agora eu vou usar um scaling só para a gente ver. Então, kubectl. Deixa eu ver aqui. Então, eu vou pegar o nosso app, 8S Deployment. Vou replicar ele para, sei lá, 10. Está ótimo. Só para a gente testar aqui.

**[03:02]** Aumentei para 10. Ele vai criar os nossos pods ali. Beleza? E... O que eu vou fazer agora? Eu vou atualizar essa imagem. Vou esperar todos ficarem disponíveis ali, tudo ficar bonitinho. Clube CTL. Set Image. E eu vou setar a imagem 2. Olha, todos são disponíveis. Beleza? Então, a partir do momento que eu setar a nova imagem aqui, ou seja, estou atualizando a imagem dos nossos pods, ele vai fazer aquele processo. Cria 2, vai lá e mata os 2 para substituir aquilo lá. Veja aqui. Atualizou. Olha, está criando 2. Exatamente como a gente mandou. Não estou deixando nenhum disponível. A partir do momento que esses dois aqui estiverem prontos, Ele mata outros que já existiam, vai matar aqui um antigo. E a partir do momento, olha, de dois em dois, dois em dois. Então perceba também que fica um pouco mais lento.

**[03:52]** Mas a vantagem é que eu vou ter a garantia que vai ter sempre os nossos dez pods aqui sempre disponíveis. Então o próprio Kubernetes vai gerenciar isso aqui, ó. Nosso update. Então veja que tá trazendo de dois em dois. Então, obviamente, como eu disse, o nosso deploy demora mais dependendo da quantidade de pods que você tem. Agora é só ter paciência até ele finalizar ali. Vou usar o nosso pod forward. Pode ser que ele caia de novo. Vou atualizar aqui. Ele está caindo na versão 1. Aqui ainda tem muito pod na versão 1. Eventualmente pode cair na versão 2, porque já tem bastante pod também na versão 2. E agora é só aguardar. Vou terminar de atualizar tudo aqui. O meu servidor já caiu. Normal.

**[04:43]** Não o servidor. Lembrando que, como eu disse, esse cara aqui não cai em produção, porque ele é um load balancer. Load balancer é próprio para receber requisições. Porque a gente está local, então eu tenho que fazer esse forward. Aí está aqui atualizado e tudo bonitinho. Então a gente tem aqui a alta disponibilidade. De forma que a gente tem 10 pods, eu atualizei, ele atualizou de 2 em 2, sempre mantendo aí o meu mínimo de 10 pods, que é o que eu quero.

---

← [Probes](../m03-pratica/f423-m03-a05-probes.md) · [Definir resources (request and limits) de CPU e Memória](../m03-pratica/f423-m03-a07-definir-resources-request-and-limits-de-cpu-e.md) →
