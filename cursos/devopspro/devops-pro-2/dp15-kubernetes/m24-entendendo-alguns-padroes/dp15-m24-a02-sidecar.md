---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo alguns padrões"
aula: 2
titulo: "SideCar"
duracao: "02:22"
status: transcrita
conteudo_id: 182
video_id: "85ff743a-9d51-4912-aada-41f73be6d17f"
temas: []
---

# SideCar

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo alguns padrões](dp15-m24-entendendo-alguns-padroes.md)

← [Introdução](../m24-entendendo-alguns-padroes/dp15-m24-a01-introducao.md) · [Adapter](../m24-entendendo-alguns-padroes/dp15-m24-a03-adapter.md) →

## Transcrição

**[00:00]** Como você já sabe, com um container eu consigo executar processos em um ambiente isolado e que é uma boa prática ter apenas um processo executando por container, deixando ele o mais especializado possível. E no Kubernetes nós temos o pod como objeto que executa os containers, compartilhando os recursos de volume e rede entre os containers declarados no mesmo pod. Esse compartilhamento de recursos entre containers me dá um leque de possibilidades gigante. Eu consigo compor containers que são especializados em várias coisas diferentes e cria uma solução única para minha aplicação. Por exemplo, eu tenho uma imagem de uma API que cadastra pedidos, e todo o processo de cadastro de pedido é logado em um arquivo gravado em um diretório.

**[00:55]** Mas como os pods são efêmeros, esse log vai ser perdido em algum momento, certo? Eu preciso enviar esses logs para algum centralizador desses dados. Pode ser um Elasticsearch, pode ser um MongoDB, pode ser um Lock, não importa. Mas será que eu preciso codificar isso na minha API? E se o modo de envio desses logs muda de um cluster Kubernetes para outro? Eu teria que criar várias implementações na minha API para enviar esses logs. Então, por que eu não crio uma imagem para coletar as métricas e enviar para o centralizador de logs? Assim, eu tenho duas imagens diferentes que cada uma delas cumpre o seu papel muito bem definido. E eu ainda consigo reaproveitar a imagem de coleta de logs em outros cenários. Esse padrão de reaproveitamento tem um nome, se chama Sidecar. Esse nome vem por conta dos Sidecars de moto, onde eu tenho a moto e um carrinho preso do lado carregando o passageiro. A ideia é exatamente essa, eu tenho um container principal, no caso API, e containers especializados em cumprir outros requisitos não funcionais, como coleta de log, tráfego de rede e por aí vai. Existem mais dois padrões que veremos agora em seguida que derivam do Sidecar, o Adapter e o Ambassador. Vamos dar uma olhada neles.

---

← [Introdução](../m24-entendendo-alguns-padroes/dp15-m24-a01-introducao.md) · [Adapter](../m24-entendendo-alguns-padroes/dp15-m24-a03-adapter.md) →
