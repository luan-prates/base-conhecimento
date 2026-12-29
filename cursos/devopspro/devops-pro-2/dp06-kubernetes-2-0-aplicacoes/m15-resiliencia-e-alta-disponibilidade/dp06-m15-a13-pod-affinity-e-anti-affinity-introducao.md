---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 13
titulo: "Pod Affinity e Anti Affinity - Introdução"
duracao: "04:22"
status: transcrita
conteudo_id: 834
video_id: "72bb1346-8d77-40fa-876a-a3d75423854d"
temas: []
---

# Pod Affinity e Anti Affinity - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Node Affinity - Prática parte 02](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a12-node-affinity-pratica-parte-02.md) · [Pod Anti Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a14-pod-anti-affinity-pratica.md) →

## Transcrição

**[00:00]** Muito bem, então agora você já sabe como trabalhar com o Node Affinity para agendar a execução das suas aplicações dentro do cluster Kubernetes de uma forma muito mais refinada, muito mais controlada nos worker nodes e com muito mais possibilidades do que o Node Selector. Mas agora eu quero falar sobre um outro recurso do Kubernetes em relação à afinidade, que é o Pod Affinity e o pod-anti-affinity. Esse cara faz toda a diferença na hora de você distribuir as suas aplicações no cluster Kubernetes para garantir escalabilidade e resiliência da forma correta da sua aplicação e também das suas outras aplicações, seus microserviços e por aí vai. Deixa eu compartilhar aqui a minha tela como é que funciona o Pod Affinity. Vamos imaginar um cenário como esse aqui, onde eu tenho aqui um pod sendo executado dentro de um worker node. Um podzinho só, uma aplicação com uma réplica só.

**[00:59]** E aí chega a hora que eu quero escalar essa aplicação, quero criar mais de uma réplica dessa aplicação. O que vai acontecer? Eu vou criar aqui uma cópia e ela vai ser executada em alguns desses worker nodes. E pode acontecer do pod ser agendado para ser executado no mesmo worker node que eu já tenho um pod. E aí você pensa, putz, beleza, eu tenho aqui resiliência da minha aplicação, minha aplicação está rodando com alta disponibilidade. Mas será mesmo que isso acontece? O que aconteceria aqui quando eu tenho duas réplicas rodando no mesmo worker node e de repente esse worker node vai para o saco, esse worker Node ele morre. Acabou sua resiliência, você vai ter ali sim beleza, o pod ele vai ser executado aqui em outro worker Node depois, mas você vai ter um período aqui de downtime da sua aplicação, porque as duas réplicas da sua aplicação estavam sendo executadas no mesmo worker node.

**[02:05]** É aí que entra o conceito de afinidade e anti-afinidade em relação ao pod. Você vai criar vínculos entre os pods ao invés dos worker nodes. No Node Affinity, eu criei um vínculo, uma afinidade, em relação a setup de nó do cluster, em relação ao worker node. Aqui eu faço em relação ao pod. E aí eu posso criar uma regra de anti-afinidade, onde dois pods da mesma aplicação precisam ser executados mesmo dentro do mesmo worker node. E aí você consegue fazer uma distribuição da sua aplicação de uma forma muito mais eficiente.

**[02:53]** E também posso fazer o seguinte. Digamos que eu tenha uma aplicação que consome uma instância do Redis, do banco de dados. E eu quero que essas instâncias estejam próximas umas das outras para não ter problema de latência, por exemplo. Eu posso criar uma afinidade entre pods, onde o pod da minha aplicação precisa ser executado próximo do pod aqui do banco de dados ou do outro serviço que eu vou me conectar para ter um tempo de resposta muito menor, para demorar muito menos para obter a resposta já que eu vou estar aí próximo não só isso aqui mas você pode utilizar também para distribuir seus pods em diferentes zonas de disponibilidade do seu cluster kubernetes então quando a gente trabalha com o node select ou quando a gente trabalha com o node select, ou quando a gente trabalha com o node affinity, a gente está criando afinidade da nossa aplicação com o nó do cluster Kubernetes.

**[03:51]** Quando a gente trabalha com o pod affinity e o anti affinity, a gente está criando afinidade ou anti afinidade em relação a outros pods, inclusive pods da mesma aplicação, réplicas da minha mesma aplicação, certo? Então agora que ficou mais claro esse conceito, cara esse conceito é importantíssimo quando a gente fala em distribuição de aplicações no nosso cluster Kubernetes, certo? Então vamos ver na prática como esse cara funciona.

---

← [Node Affinity - Prática parte 02](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a12-node-affinity-pratica-parte-02.md) · [Pod Anti Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a14-pod-anti-affinity-pratica.md) →
