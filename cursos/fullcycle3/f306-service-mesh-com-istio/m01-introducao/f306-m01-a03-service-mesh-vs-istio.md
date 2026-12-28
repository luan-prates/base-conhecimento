---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Introdução"
aula: 3
titulo: "Service mesh vs Istio"
duracao: "04:59"
status: transcrita
conteudo_id: 7026
video_id: "a07b9f43-51a6-46c6-ade8-ff2dc5a56a46"
temas: []
---

# Service mesh vs Istio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Introdução](f306-m01-introducao.md)

← [O mundo distribuído](../m01-introducao/f306-m01-a02-o-mundo-distribuido.md) · [Principais recursos](../m01-introducao/f306-m01-a04-principais-recursos.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai começar a falar sobre algo extremamente importante e presta bem a atenção, porque tem conceitos muito importantes por trás disso aí. Legal? Então vamos começar a falar de forma geral sobre Service Mesh, vamos colocar aqui algumas definições para deixar tudo um pouco mais claro aí pra você. Maravilha? Então vamos lá. O que é Service Mesh? Service Mesh, ou malha de serviços, é uma camada extra adicionada junto ao seu cluster, visando monitorar e modificar em tempo real o tráfego das aplicações, bem como elevar o nível de segurança e confiabilidade de todo o ecossistema. Então já dá pra perceber que quando a gente está falando malha de serviços, é quando a gente sabe que a gente tem um monte de serviço trabalhando ali e a gente tem que fazer com que esses caras trabalhem em conjunto. Para que esses caras trabalhem em conjunto, eu preciso monitorar, eu preciso cuidar de segurança e eu preciso conseguir fazer ajustes no controle do tráfego para que esses caras eles trabalham cada vez mais de forma resiliente. E é por isso que quando a gente tem uma malha de serviço, a gente tem a possibilidade de colocar, entre aspas, magicamente a mão no meio da rede e mudar um comportamento, sem que a gente precise necessariamente mudar uma linha sequer do programa. E o mais louco de tudo, é que tudo isso é independente de linguagem de programação. Então eu

**[01:42]** posso ter ali um programa em PHP, um programa em Java, um programa em .NET, um programa em C Sharp, eu posso ter um programa ali rodando em Node.js, não interessa, porque isso é indiferente para a nossa malha, para a nossa mesh. E quando a gente está falando em service mesh, a gente tem um cara muito importante no meio da história, que é o famoso Istio. O que é o Istio? O Istio é um projeto open source que implementa service mesh, visando diminuir a complexidade no gerenciamento de aplicações distribuídas, independente de qual linguagem ou tecnologias elas foram desenvolvidas.

**[02:29]** Então o que o Istio vai fazer? Ele é uma ferramenta que você consegue colocar em cima no seu cluster, em cima de diversas soluções. A gente vai falar um pouco sobre essas soluções, mas de forma geral o Istio visa facilitar a nossa vida para resolver problemas hiper complexos. O mais louco de tudo é que tem gente que fala que o Istio é muito complexo, e de certa forma ele é, mas mais complexo ainda são os problemas que o Istio consegue resolver. Então o Istio realmente veio para facilitar todo esse gerenciamento para a gente conseguir trabalhar com malha de serviços. Tem muita gente que pensa que o Istio é um programa ou somente uma extensão do Kubernetes, mas na realidade o Istio é um programa, um software, uma solução mais independente do que isso. Hoje em dia você consegue rodar o Istio em cima do Kubernetes, que são os exemplos que a gente vai fazer o Kubernetes hoje em dia disparado. É a ferramenta líder no mercado para a orquestração de containers e aplicações, mas o Istio consegue rodar também em cima do Apache Mesos, que entre aspas é um concorrente do Kubernetes, mas ele até é um pouco mais abrangente porque ele gerencia clusters, ele gerencia aplicações também não conterizadas, mas de forma geral você consegue trabalhar com Istio. O Istio também consegue ser implementado em aplicações que tenham seus serviços registrados utilizando o console, que é uma aplicação, um serviço da HashCorp para Service Discovery também.

**[04:13]** O Istio também consegue rodar em cima do Nomad, que também é uma outra solução da HashCorp para que a gente possa orquestrar containers. Então o Istio não é uma plataforma exclusiva para a Kubernetes. O Istio consegue fazer muita coisa em diversas plataformas e ele funciona bem bacana mesmo. Bacana? Então essa é a ideia principal de como o Istio trabalha e no nosso próximo vídeo, o que a gente vai fazer? A gente vai ver quais são os recursos que ele consegue trazer para a gente, que vai nos ajudar no dia a dia. Maravilha? Então vamos lá e vamos entender um pouco melhor esses recursos.

---

← [O mundo distribuído](../m01-introducao/f306-m01-a02-o-mundo-distribuido.md) · [Principais recursos](../m01-introducao/f306-m01-a04-principais-recursos.md) →
