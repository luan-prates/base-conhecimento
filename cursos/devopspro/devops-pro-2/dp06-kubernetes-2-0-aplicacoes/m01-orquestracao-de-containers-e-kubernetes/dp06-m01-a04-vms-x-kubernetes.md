---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Orquestração de Containers e Kubernetes"
aula: 4
titulo: "VMs x Kubernetes"
duracao: "03:36"
status: transcrita
conteudo_id: 626
video_id: "4f026085-680f-41c5-abb6-89c830cfa398"
temas: []
---

# VMs x Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Orquestração de Containers e Kubernetes](dp06-m01-orquestracao-de-containers-e-kubernetes.md)

← [Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a03-kubernetes.md) · [Cloud Native Computing Foundation](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a05-cloud-native-computing-foundation.md) →

## Transcrição

**[00:00]** Bom, vamos entender agora qual a diferença de execução de máquinas virtuais em relação a ter um cluster Kubernetes. Quando a gente fala em executar uma aplicação em um ambiente virtualizado, quando a gente trabalha com VMs, eu tenho aqui uma máquina virtual, uma VM, que vai rodar a minha aplicação. Eu já falei sobre VMs e containers na aula de Docker, lá no nosso curso de Docker. Então quando eu vou rodar aqui a aplicação em VM, eu vou ter a minha VM e eu vou ter aqui a minha aplicação. E caso eu queira escalar a minha aplicação, eu vou criar uma réplica completa daquela VM, certo? E eu vou colocar, é claro, também um balanceador de carga aqui na frente, que vai receber as requisições, certo? E vai distribuir aqui entre as VMs.

**[00:59]** E aí, caso uma máquina virtual dessa caia, eu vou ter que esperar uma outra máquina virtual levantar para poder rodar ali a minha aplicação. E, normalmente, a gente tem uma máquina virtual para rodar a aplicação ou eu vou ter ali rodando a minha solução completa. Quando a gente fala em Kubernetes, quando a gente fala em cluster kubernetes a execução é bem diferente na verdade porque além da gente ter o conceito de container onde eu tenho lá a minha máquina que tem o sistema operacional e executando todos os containers no cluster kubernetes eu vou Eu vou ter aqui o mesmo cenário, onde eu tenho aqui várias VMs, certo?

**[01:47]** E, na verdade, cada VM pode estar executando aqui diversas... Opa! Pode estar executando aqui diversas aplicações diferentes. Eu posso estar rodando aqui uma aplicação, aí aqui eu estou rodando uma réplica em outra máquina, e aí nessa mesma máquina eu tenho executando aqui uma outra aplicação, vou botar aqui numa outra cor, e por aí vai, posso ter aqui uma outra réplica aqui, certo? E aí, o que acontece? Como eu tenho as minhas máquinas executando diversas aplicações e essas aplicações estão em containers e sendo executadas em qualquer instância ali do Kubernetes, ou melhor, qualquer nó ali do meu curso da Kubernetes, qualquer máquina, o que acontece?

**[02:40]** Eu vou ter aqui o meu balanceador de carga, da mesma forma na frente. A gente vai ver que não é bem só um balanceador de carga. Conceitualmente é um pouco diferente. Mas relaxa, vamos fazer aqui com um cenário mais simples, com uns conceitos mais simples que a gente conhece. Caso uma máquina aqui seja derrubada, como por exemplo essa aqui, o que acontece? Eu vou ter que subir uma outra máquina, sim, mas os containers que estavam sendo executados aqui nessa máquina, eles vão ser movidos para uma outra instância. Então eu consigo ter muito mais flexibilidade e resiliência no meu ambiente quando a gente fala em containers, quando a gente fala em orquestração com o Kubernetes, além de todos os benefícios que você já sabe em relação à execução de containers e VMs.

---

← [Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a03-kubernetes.md) · [Cloud Native Computing Foundation](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a05-cloud-native-computing-foundation.md) →
