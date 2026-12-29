---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo Services"
aula: 5
titulo: "ExternalName"
duracao: "03:42"
status: transcrita
conteudo_id: 107
video_id: "c73c1b95-55af-4e40-bfb8-80751b4e3edc"
temas: []
---

# ExternalName

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo Services](dp15-m08-entendendo-services.md)

← [LoadBalancer](../m08-entendendo-services/dp15-m08-a04-loadbalancer.md) · [EndPoint](../m09-endpoint/dp15-m09-a01-endpoint.md) →

## Transcrição

**[00:00]** O tipo External Name já funciona no oposto. Eu utilizo o service do tipo External Name para gerar uma padronização de comunicação com o meio externo. Então, sempre que eu vou criar uma conexão externa, ao invés de conectar diretamente, eu crio um service do tipo External Name para gerar essa conexão. Assim, eu garanto que eu consigo fazer a troca tranquilamente sem alterar as configurações do meu depoimento do meu pode vamos dar uma olhada como é que eu faço isso na prática bom agora nós vamos ver o serviço do tipo external name funcionando e é bastante diferente dos certos utilizou até agora por isso eu vou criar aqui um outro arquivo service external.yml vou criar aqui o service api version v1 kind service nem vou utilizar o autocomplete, metadata, name, vou botar aqui o type, external name, e o external name vai ser veronese.dev.

**[01:42]** No caso aqui, o service vai estar apontando Para o meu domínio lá Verones.dev E agora nós vamos testar ele Utilizando aqui o terminal Apontando Lá com aquele pod Rodando em modo Interativo Executo aqui Deixa eu aumentar aqui também um pouquinho E agora eu vou fazer aqui o curl das duas formas. Primeiro http://veronese.dev Beleza, ele chegou aqui a saída, a gente dá uma olhada olhada vi que é a minha página lá em html e agora a gente vai utilizar com o service o resultado tem que ser o mesmo que aconteceu? Ah rapaz, eu acho que eu não apliquei esse cara, vamo lá. Eu não apliquei aqui ó, get services. Ah, não apliquei, né? Faz certo que dá certo.

**[03:11]** ctrl get services e agora sim, tanto que mud tá lá, igual como foi com o veronete.dev. Faz certo que dá certo. Então, beleza. O external name é tão simples quanto isso. Ele faz lá o redirecionamento para um domínio externo.

---

← [LoadBalancer](../m08-entendendo-services/dp15-m08-a04-loadbalancer.md) · [EndPoint](../m09-endpoint/dp15-m09-a01-endpoint.md) →
