---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 1
titulo: "Introdução"
duracao: "04:43"
status: transcrita
conteudo_id: 576
video_id: "060312fb-9784-4803-858d-521966270c67"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Docker exec](../m24-troubleshooting/dp05-m24-a08-docker-exec.md) · [Docker Restart - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a02-docker-restart-introducao.md) →

## Conteúdo

Repositório do Projeto:
 https://github.com/KubeDev/simulador-do-caos

## Transcrição

**[00:00]** Fala aí, beleza? Bom, nesse capítulo aqui nós vamos falar sobre gerenciamento de recursos e resiliência no Docker. Porque nós até agora, nós conseguimos executar as nossas aplicações no Docker, utilizando o Compose, utilizando linha de comando, tudo rodou lá, pô, fino, rodou aqui, beleza, se comunicando, a gente conseguiu montar um ambiente 100% utilizando o Doc. Mas nós precisamos também garantir a eficiência do nosso ambiente. E gerenciar recursos de CPU, memória, nas aplicações que estão rodando nos containers, ter controle sobre a resiliência, saber como é que está a saúde daquele container que está sendo executado, é extremamente importante, porque não adianta só executar, você tem que executar de maneira eficiente, é assim que o profissional que trabalha com containers, que trabalha com Docker, que trabalha com Kubernetes, que atua com DevOps e SRE, faz você diferenciar no mercado, e eu quero que você seja esse profissional.

**[01:12]** Então esse capítulo é sobre isso e eu quero que você assista com todo carinho, amor e cuidado, porque isso aqui vai fazer a diferença para você no dia a dia, beleza? E para ensinar aqui mais para você sobre resiliência, sobre recuperação de problemas na aplicação, sobre recuperação de problemas na aplicação, gerenciamento de recursos, eu tinha que criar uma aplicação meio caótica, que consumisse muita CPU, que desse problema no meio da execução. E é por isso que eu criei o projeto Simulador do Caos. Sugestivo esse nome, né? E esse projeto é um projeto escrito em Node. Tá aqui, ó. Ele tá lá no repositório do Kubedev. Eu vou colocar o link aí embaixo pra você ir lá, verificar como é que tá o projeto. Mas é um projeto simples, tá?

**[01:58]** É um projeto, como eu disse, escrito em Node.js, que vaiular a execução vai simular consumo de CPU consumo de memória vai encerrar aplicação com erro vai encerrar aplicação com sucesso tudo isso para ajudar a gente a entender mais como gerenciar recurso e resiliência no Docker eu vou mostrar aqui para você o projeto rodando ele tá lá no repositório do Kubedev como eu disse o link vai estar em baixo pra ele já vai tá aqui ó com o dockerfile tá tudo certinho você pode construir a imagem pra você ou se você não quiser você pode também utilizar a imagem que está lá no docker hub também do kubedev e no caso aqui é eu não tô autenticado, deixa eu abrir aqui com o meu browser autenticado, já, tá aqui, né?

**[02:48]** E aqui, ó, você vai conseguir, ó, acessar aqui o simulador do caos, tá? Ele não tá privado, você consegue acessar numa boa, tá? Aqui, ó, versão 1, versão latest, é só a versão que eu criei. E só pra mostrar aqui rapidinho pra você é docker container run menos d menos p para fazer o publish de porta 8080 ele no caso roda aqui na porta é 3000 e aqui veronês barra stress opa, melhor, simulador do caos deixa eu botar aqui, simulador do caos v1, tá lá, eu vou executar, deixa eu mostrar aqui como eu rodei como é que ele funciona, pra você ver como é que ele roda beleza, deixa eu colocar ele aqui rodei como é que funciona você vê como é que ele roda beleza a deixa eu colocar ele aqui local roxo 8080 tal simulador do caos é simplesmente aqui é essa aplicação você consegue quebrar a aplicação simular que o health check não funcionando a gente vai ver isso com mais detalhes encerrar a aplicação com sucesso encerrar a aplicação com sucesso, encerrar a aplicação com erro, consumo de CPU, memória.

**[04:06]** A aplicação é basicamente isso. Você pode olhar aqui no repositório. Eu até falei que ela é escrita em Node.js, mas na verdade é escrita em TypeScript, utilizando aqui o Express. Você pode utilizar o repositório e verificar direitinho. Você pode utilizar o repositório e verificar direitinho, certo? Então, agora, vamos simular aqui um caos no nosso ambiente Docker e ver como é que a gente pode fazer para tratar de forma eficiente,

---

← [Docker exec](../m24-troubleshooting/dp05-m24-a08-docker-exec.md) · [Docker Restart - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a02-docker-restart-introducao.md) →
