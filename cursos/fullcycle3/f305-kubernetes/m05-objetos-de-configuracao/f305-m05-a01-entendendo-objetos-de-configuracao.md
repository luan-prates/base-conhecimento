---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Objetos de configuração"
aula: 1
titulo: "Entendendo objetos de configuração"
duracao: "02:17"
status: transcrita
conteudo_id: 6860
video_id: "1ff41d4f-325a-4d28-bcb5-b9162e8692c3"
temas: []
---

# Entendendo objetos de configuração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Objetos de configuração](f305-m05-objetos-de-configuracao.md)

← [Trabalhando com LoadBalancer](../m04-services/f305-m04-a06-trabalhando-com-loadbalancer.md) · [Utilizando variáveis de ambiente](../m05-objetos-de-configuracao/f305-m05-a02-utilizando-variaveis-de-ambiente.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai entrar em um novo capítulo aqui em relação a esse nosso curso de Kubernetes. E a gente vai falar sobre configuração, mas não é necessariamente configuração do Kubernetes, mas sim objetos que a gente utiliza para configuração, inclusive da nossa aplicação. Como assim Wesley? Vamos imaginar que a gente tem a nossa aplicação e a nossa aplicação utiliza um monte de variável de ambiente. Como que eu configuro essas variáveis de ambiente no Kubernetes para que a nossa aplicação consiga ler? Como que eventualmente eu consigo injetar um arquivo de configuração que eu criei dentro do meu container com as informações dinâmicas que eu preciso?

**[00:49]** Como que eu consigo, por exemplo, guardar password, senhas, dados mais sensíveis no Kubernetes para que eles sejam injetados, utilizados como variáveis de ambiente dentro da minha aplicação? Então é por conta disso que nós temos alguns objetos e recursos do Kubernetes que servem exatamente para isso. Eles vão nos ajudar a criar até mesmo arquivos físicos dentro dos nossos containers, eles vão nos ajudar a setar essas variáveis de ambiente, eles vão nos ajudar a trabalhar com dados sensíveis de uma forma muito tranquila. Por quê? Porque hoje em dia grande parte das nossas aplicações inclusive elas são configuráveis. Imagina que você tem um ambiente de homologação, ambiente de produção, o que muda de um ambiente para o outro?

**[01:43]** São as variáveis de configuração, são os dados sensíveis. Então é por conta disso que o Kubernetes tem recursos para nos ajudar exatamente nesses pontos. Então vamos lá, porque no nosso próximo vídeo a gente vai começar a falar de variáveis de ambiente. Nós vamos fazer algumas modificações no nosso projeto, no nosso arquivo server.go para que a gente consiga brincar com isso. Maravilha? Então até o nosso próximo vídeo!

---

← [Trabalhando com LoadBalancer](../m04-services/f305-m04-a06-trabalhando-com-loadbalancer.md) · [Utilizando variáveis de ambiente](../m05-objetos-de-configuracao/f305-m05-a02-utilizando-variaveis-de-ambiente.md) →
