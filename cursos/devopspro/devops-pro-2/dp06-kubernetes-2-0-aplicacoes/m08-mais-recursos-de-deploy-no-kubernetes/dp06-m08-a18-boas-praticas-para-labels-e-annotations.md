---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 18
titulo: "Boas práticas para Labels e Annotations"
duracao: "02:16"
status: transcrita
conteudo_id: 721
video_id: "fe27b017-cf38-4c2f-95cc-9d4194bb86bf"
temas: []
---

# Boas práticas para Labels e Annotations

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Startup Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a17-startup-probes-tcp.md) · [Introdução](../m09-repositorios-privados/dp06-m09-a01-introducao.md) →

## Conteúdo

Links para a documentação do Kubernetes:

https://kubernetes.io/docs/concepts/overview/working-with-objects/common-labels/

https://kubernetes.io/docs/concepts/overview/working-with-objects/annotations/

## Transcrição

**[00:00]** Show de bola! Bom, antes de a gente terminar aqui o capítulo, eu quero falar com você um pouquinho mais sobre labels e apresentar também as annotations no Kubernetes. As labels, eu já falei aqui, são elementos chave valor que você coloca nos objetos do Kubernetes para caracterizar, para marcar ali o objeto com algumas informações. E esses caras são utilizados para que um objeto interaja com outro no Kubernetes a gente já viu aqui o replica set para poder interagir com o pod o service para poder expor os pods ele utiliza o selector baseado em labels e para marcar e criar as nossas labels eu já mostrei aqui algumas vezes a gente já viu aqui mas vale a pena mostrar de novo eu coloco aqui no metadados do nosso objeto então eu declaro aqui a label e coloco aqui o elemento chave o elemento valor mas junto com as labels eu tenho também aqui as annotations que parecem que são iguais né porque também trabalham com elementos chave valor eu posso colocar aqui é aplicação e colocar aqui um valor é qualquer mas as anotations elas têm ali uma característica diferente ela não serve para que os objetos interajam entre si, você vai colocar certas características também do objeto e muitas vezes algumas soluções do Kubernetes, como por exemplo o Nginx Ingress Controller, ele utiliza as annotations para poder aqui definir qual vai ser

**[01:40]** a configuração daquela solução ou daquela aplicação. Então é importante você utilizar aqui as labels e também, em alguns casos, você vai utilizar as annotations. Eu tenho aqui dois links que eu vou colocar junto na plataforma as recomendações de uso de labels, como você vai colocar aqui as suas labels declaradas e também as annotations. Então fica aqui a dica para você dar uma lida aqui na documentação. É importante para você ver como utilizar esses dois caras corretamente.

---

← [Startup Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a17-startup-probes-tcp.md) · [Introdução](../m09-repositorios-privados/dp06-m09-a01-introducao.md) →
