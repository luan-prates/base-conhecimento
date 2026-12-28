---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 6
titulo: "Dinâmica dos exporters"
duracao: "05:19"
status: transcrita
conteudo_id: 7156
video_id: "d795b1c8-a521-40fe-8db7-da884c55dc67"
temas: []
---

# Dinâmica dos exporters

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Prometheus vs pull](../m03-prometheus/f309-m03-a05-prometheus-vs-pull.md) · [Arquitetura do Prometheus](../m03-prometheus/f309-m03-a07-arquitetura-do-prometheus.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora vamos um pouco mais a fundo e entender um pouco essa parada que eu acabei de falar, né? Como que o Prometheus consegue pegar essas informações de sistema operacional, mas ao mesmo tempo ele acaba tendo que pegar informações da minha aplicação. Então vamos lá e vamos entender um pouco mais sobre métricas e como que o Prometheus acaba trabalhando. Seguinte, quando a gente está trabalhando ali com a nossa aplicação, a gente precisa de métricas e essas métricas podem ser normalmente relevantes ao negócio. Como assim métricas ao negócio? Por exemplo, numa loja, quantidade de compras, tempo de resposta no processo de compra, quantidade de usuários logados, a utilização da minha nova feature que está acontecendo.

**[00:58]** Então todas essas informações são informações importantes para o negócio, são métricas e essas informações eu preciso saber para eu não ter um vôo cego em relação ao negócio, para cada dia ter informações em tempo real do que está acontecendo com o negócio é tão importante como saber a disponibilidade do meu sistema. A parte de tecnologia e negócio nunca elas estiveram tão alinhadas quanto agora, legal? Então vamos imaginar quantas buscas estão sendo realizadas ali no site, eu tenho que ter essas informações, não tem mais como fugir. Por outro lado, essas informações que eu acabei de falar, eu consigo me virar.

**[01:48]** Concorda comigo? Eu consigo ir no meu site e fazer um contador para ver quantas visitas ele teve, eu consigo ver quantos usuários logados, eu consigo pegar essas informações. O grande problema é quando nós não desenvolvemos a solução. Por exemplo, o MySQL, eu não desenvolvi o MySQL, o Endinex, o Apache, um servidor Linux da vida, por exemplo. Como que eu consigo pegar métricas desses caras? Afinal de contas, eu quero pegar métricas deles também, eu preciso ter métricas de sistema operacional, eu preciso ter métricas do meu servidor web, eu preciso ter métricas do meu banco de dados. Então esse aí é o que é a parte mais horripilante, vamos dizer assim, porque a gente acaba realmente se perguntando. E o Prometheus, ele criou algo que a gente chama de exporters.

**[02:49]** Os exporters, eles nos ajudam exatamente nessa tarefa. Então vamos imaginar que eu tenho o Prometheus de um lado, eu tenho um servidor Linux do outro lado, e eu preciso fazer com que o Prometheus pegue as métricas de um servidor Linux. Então como que a gente vai fazer? A gente vai botar ali no meio do caminho um exporter. Esse é o nome que eles deram. Como que funciona esse exporter? Basicamente, o exporter vai fornecer um servidor web com aquele barra métricas que eu falei pra vocês. Legal? Aí o que vai acontecer no final das contas? Quando eu quiser pegar minhas informações do meu servidor Linux, eu vou fazer o pull no barra métricas do exporter, e aí esse exporter vai até o servidor Linux, coleta todas as métricas e disponibiliza para o Prometheus.

**[03:51]** Então é uma forma bem bacana que eles criaram, porque o exporter ele acabou virando uma interface, e a gente consegue no final das contas ter exporters para tudo, quanto é coisa. Então isso aí é um dos pontos bem interessantes. Então eu tenho o exporter para tudo, quanto é coisa. Para banco de dados, para diversos sistemas, para sistemas operacionais, ou seja, o Prometheus com esses exporters, ele foi para um outro nível. Por que? Porque agora ele não monitora e pega as métricas apenas específicas de aplicações, onde os desenvolvedores, vamos dizer, fizeram ali para aquela aplicação, mas eles conseguem acabar pegando o exporter de tudo, quanto é coisa. E o mais bacana de tudo isso é que tem exporter para tudo, quanto é coisa. E se, vamos dizer, se em algum momento você não tiver um exporter para aquilo que você queria, há a possibilidade desse exporter ser criado por você, por exemplo. Então isso aí é um dos pontos mais interessantes que você tem que se ligar e como o Prometheus acaba tratando essa informação com uma facilidade, e eu acredito que é até simples de você entender o funcionamento desse cara por aqui.

---

← [Prometheus vs pull](../m03-prometheus/f309-m03-a05-prometheus-vs-pull.md) · [Arquitetura do Prometheus](../m03-prometheus/f309-m03-a07-arquitetura-do-prometheus.md) →
