---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciamento de Recursos da sua Aplicação e dos Ambientes"
aula: 3
titulo: "Kubernetes Quality of Service (QoS)"
duracao: "04:38"
status: transcrita
conteudo_id: 119
video_id: "c572fdc4-1a9d-40ae-8183-82e95aa378be"
temas: []
---

# Kubernetes Quality of Service (QoS)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciamento de Recursos da sua Aplicação e dos Ambientes](dp15-m15-gerenciamento-de-recursos-da-sua.md)

← [Horizontal Pod Autoscaler](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a02-horizontal-pod-autoscaler.md) · [Resources na nossa Aplicação](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a04-resources-na-nossa-aplicacao.md) →

## Transcrição

**[00:00]** Outro ponto também muito importante em relação ao uso do request do limit é a configuração do QoS que é o Quality of Service a qualidade do serviço do meu pod. Se eu vier aqui agora, kubectltr describe pode tem aqui ó qualidade do meu serviço aqui ó tá como bus table se eu retirar o request e o limite vamos fazer um teste aqui rapidinho eu venho aqui, ó, kubectl apply, opa apply f beleza, deixa eu dar um get novamente terminando, esse aqui é o da vez kubectl describe pod aqui, ó, qualidade serviço, best effort e se eu vier aqui agora e mudar novamente, colocando os dois iguais, eu vou ter um outro valor.

**[01:18]** Aqui. Beleza. Está rodando aqui ó kubectl describe pod aqui ó, garantido o que que são esses níveis? é o quanto o meu kubernetes vai se preocupar em manter esse cara ativo quando eu coloco que o meu kubernetes vai se preocupar em manter esse cara ativo quando eu coloco que o meu resource o request e o limit são iguais a qualidade do meu serviço é garantida quando tiver qualquer problema no meu cluster kubernetes eu precisar começar a eliminar certos pods esse cara vai ser um dos últimos a ser eliminado porque ele é garantido a qualidade de serviço dele é garantida o bustable ele é um intermediário ele vai colocar uma prioridade um pouco mais baixa e o best effort cara primeiro que no primeiro caso que precisar é despachar alguns pods vai ser um dos primeiros beleza então para eu conseguir colocar de forma garantida o request e o limit precisam ser iguais o bustable podem ser diferentes o request e o limit vão ter valores diferentes. E o best effort, não vou ter aqui nenhum request, nenhum limit.

**[02:49]** Então, cara, olha a importância do resource na vida de um pod. Com ele, eu consigo garantir a eficiência da minha aplicação, porque eu garanto a quantidade mínima de recursos para ele startar e para ele executar. Eu protejo o meu cluster Kubernetes e a minha aplicação também, de certa forma, porque eu vou barrar ali, caso ele comece a extrapolar a quantidade de consumo de recursos. E também eu consigo habilitar o HPA. A gente viu também que consigo habilitar o HPA. Além disso tudo, eu ainda tenho o QoS, a qualidade do serviço. Então, não deixe de utilizar o Resource Request Limit. Normalmente me perguntam, Fabrício, qual o valor que eu coloco? Depende. Em um ambiente de desenvolvimento e até homologação, você pode não colocar esse valor, colocar um valor um pouco maior, um chutômetro, vamos dizer assim, e você vai fazer teste de carga monitorando esse pod para ver o consumo dele.

**[04:00]** Aí sim, quando você colocar em produção, você vai colocar um valor mais assertivo. Mas você precisa monitorar a sua aplicação de qualquer forma. Um ponto muito importante aqui é, nunca coloque um valor muito absurdo, um valor muito alto. E nem coloque um valor aqui absurdamente baixo. Porque provavelmente a sua aplicação vai precisar de mais recursos para poder ser executado e pode ser que ele não tenha que você não especificou ali no resource request beleza então agora vamos fazer isso na nossa aplicação

---

← [Horizontal Pod Autoscaler](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a02-horizontal-pod-autoscaler.md) · [Resources na nossa Aplicação](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a04-resources-na-nossa-aplicacao.md) →
