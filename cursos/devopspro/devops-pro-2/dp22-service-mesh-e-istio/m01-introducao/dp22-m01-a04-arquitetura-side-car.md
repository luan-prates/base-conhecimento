---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Introdução"
aula: 4
titulo: "Arquitetura Side Car"
duracao: "03:12"
status: transcrita
conteudo_id: 1390
video_id: "89f7c050-7a1d-4dfe-b17c-fba04b81a259"
temas: []
---

# Arquitetura Side Car

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Introdução](dp22-m01-introducao.md)

← [Introdução ao Istio](../m01-introducao/dp22-m01-a03-introducao-ao-istio.md) · [Instalação do Istio (Ambiente de Estudo e Prova de Conceito)](../m01-introducao/dp22-m01-a05-instalacao-do-istio-ambiente-de-estudo-e-prova-de.md) →

## Transcrição

**[00:00]** Bom, então agora vamos falar um pouquinho sobre a forma de trabalhar com o modelo Sidecar. Quais são as arquiteturas que eu posso trabalhar com o Ishu utilizando o modo Sidecar. Eu posso trabalhar basicamente aqui com quatro modelos diferentes. Eu posso trabalhar com dois modelos onde eu tenho só Cluster Kubernetes, onde eu vou trabalhar só com Kubernetes, e aí eu posso ter um Cluster Kubernetes ou múltiplos Clusters Kubernetes, e eu posso trabalhar também num modelo meio que híbrido, onde eu tenho Cluster Kubernetes e também máquinas virtuais formando a minha malha de serviço. Então, se você tiver aí sistemas legados que ainda rodam em máquinas virtuais, você pode inserir eles na sua malha de serviço também. Vamos entender aqui esses modos.

**[00:48]** O primeiro, que é o mais simples, é o Single Cluster Mesh, onde nós vamos ter aqui um cluster Kubernetes e tudo vai estar dentro aqui desse cluster. Então, o control plane do issue, o issued, ele vai ser instalado nesse cluster e os proxies o envoy vão ser instalados ali junto dos meus pods utilizando o padrão sidecar formando a minha malha de serviço tudo em um único cluster no modelo multicluster já é diferente porque eu vou ter múltiplos clusters cada cluster pode estar em uma região diferente do meu ambiente de cloud e eu vou ter um Control Plane gerenciando esses dois clusters. Eu vou ter o Control Plane WSD, recebendo essas configurações definidas por mim e espalhando para todos os Data Planes, para os Invoice que vão estar tanto em um cluster Kubernetes quanto no outro. E aí eu fecho essa minha malha de serviço, essa minha malha de comunicação.

**[01:54]** Aqui eu estou trabalhando com só cluster Kubernetes. Já quando a gente trabalha num modelo híbrido, também com máquinas virtuais, eu posso ter esse modelo utilizando uma única network, uma única rede, onde eu tenho o meu cluster Kubernetes, ali com o E2D, também com o meu Envoy formando o Data Plane, e eu vou ter um Gateway que vai fazer a comunicação com as minhas máquinas virtuais. Cada máquina virtual vai ter também o seu Envoy para receber as configurações, para fazer parte do Data Plane e fazer o gerenciamento de tráfego, a parte de segurança, observabilidade, fechando a minha malha de serviço. Isso tudo em uma única rede.

**[02:40]** E eu posso ter aqui a mesma coisa, só que em redes separadas. Então, você percebe o quão flexível é o Istio em relação à arquitetura e também em relação à instalação. Agora, vamos ver como realmente fazer a instalação do Istio. dentro de um cluster kubernetes. O nosso curso aqui vai ser baseado nesse primeiro setup aqui que vai ser o single cluster mesh. Fechado? Então vamos lá!

---

← [Introdução ao Istio](../m01-introducao/dp22-m01-a03-introducao-ao-istio.md) · [Instalação do Istio (Ambiente de Estudo e Prova de Conceito)](../m01-introducao/dp22-m01-a05-instalacao-do-istio-ambiente-de-estudo-e-prova-de.md) →
