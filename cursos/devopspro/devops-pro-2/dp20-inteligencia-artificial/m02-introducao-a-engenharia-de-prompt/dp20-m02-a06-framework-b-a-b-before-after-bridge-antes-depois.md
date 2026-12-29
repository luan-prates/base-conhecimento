---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Introdução a Engenharia de Prompt"
aula: 6
titulo: "Framework B-A-B Before-After-Bridge (Antes, Depois, Ponte)"
duracao: "07:41"
status: transcrita
conteudo_id: 1265
video_id: "856bc148-302f-41ca-85c4-f678a3dde2c4"
temas: []
---

# Framework B-A-B Before-After-Bridge (Antes, Depois, Ponte)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Introdução a Engenharia de Prompt](dp20-m02-introducao-a-engenharia-de-prompt.md)

← [Framework T-A-G: Task, Action, Goal (Tarefa, Ação, Objetivo)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a05-framework-t-a-g-task-action-goal-tarefa-acao.md) · [Framework C-A-R-E (Contexto, Ação, Resultado, Exemplo)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a07-framework-c-a-r-e-contexto-acao-resultado-exemplo.md) →

## Conteúdo

#### ❌ Forma Errada

```
Melhore meu monitoramento
```

#### ✅ Forma Certa

```
**Antes**: Nossa equipe descobre problemas de performance apenas quando clientes reclamam. Não temos visibilidade das métricas de sistema e perdemos receita por downtime não detectado.

**Depois**: Quero ter visibilidade completa da saúde dos sistemas, receber alertas proativos antes que usuários sejam impactados, e ter relatórios executivos mensais sobre disponibilidade.

**Ponte**: Me ajude a definir uma estratégia de monitoramento que inclua: quais métricas acompanhar, como estruturar alertas eficazes, e como apresentar dados para diferentes stakeholders.
```

## Transcrição

**[00:00]** Agora vamos falar sobre o framework BAB, o Before After Bridge, ou seja, o antes, depois e a point. Esse framework, ele gira em torno de criar uma transição clara do estado inicial, que é o agora, para o resultado desejado, para onde eu quero chegar, e explicando como eu faço para chegar lá, utilizando a ponte. E quando é que eu vou utilizar ele? Eu vou utilizar quando eu quero mostrar uma transformação ou um progresso. Mas para isso, eu preciso ter muito claro qual é o meu estado atual, com o máximo de características, com o máximo de insumos, ter definido ali como eu quero fazer para chegar no meu objetivo e qual é o objetivo.

**[00:49]** E aí a estrutura fica um pouco intuitiva. Você vai começar com o antes ou o before, onde você vai descrever a sua situação atual de uma forma bem clara, o seu ponto de partida. E depois destacar os desafios, os problemas, para você passar tudo isso para a IA. Então, como eu disse, o seu estado atual, o conhecimento de onde você está tem que ser muito claro. Depois, você vai colocar o depois, o after, onde você vai visualizar o resultado que você quer. Você vai definir aonde você quer chegar, o estado ideal que você quer. Você vai definir aonde você quer chegar, o estado ideal que você busca para que a inteligência artificial utilize isso como base para ver se o objetivo foi alcançado. E depois você vai colocar a ponte, a bridge, que vai conectar o seu antes com o seu depois, com todo o passo a passo, explicando as ações e as etapas que vão fazer você chegar do ponto A ao ponto B, certo? Então, vamos ver agora aqui o exemplo.

**[01:52]** Então, deixa eu compartilhar aqui de novo. Eu vou matar aqui o prompt atual, esse carinha. Eu vou limpar ele aqui. E eu tenho aqui o nosso exemplo maroto. Deixa eu abrir ele aqui. E eu tenho aqui o nosso exemplo maroto. Deixa eu abrir aqui. Certo? E aqui, de novo, vou botar aqui prompt porcão. Zoado. E aí, melhore meu monitoramento. Ele, claro, vai mostrar ali o monitoramento que eu quero fazer. É algo que não tem ali um objetivo claro. Eu não tenho o meu momento atual. Eu não tenho ali o momento que eu quero fazer é algo que não tem ali um objetivo claro, eu não tenho o meu momento atual, eu não tenho ali o momento que eu quero chegar e muito menos eu tenho a ponte. Ele vai me dar aqui algo muito genérico. Agora, olha só quando a gente trabalha da maneira correta.

**[02:39]** Deixa eu colocar aqui o prompt. E aí, vamos lá. O antes, eu vou definir aqui o prompt. E aí, vamos lá. O antes. Eu vou definir aqui o estado atual. Nossa equipe descobre problemas de performance apenas quando os clientes reclamam. Ou seja, isso é uma dor quando você não tem observabilidade. Você descobre ali o problema quando o cliente vai lá, ó, fulano, putz, tá fora, não sei o que e tal. Beleza, você botou aqui a dor do seu momento atual. Não temos visibilidade das métricas de sistema e perdemos receita por downtimes não detectados. Cenário clássico de quem não tem observabilidade, mas eu estou deixando aqui bem claro qual é o meu estado atual. Depois, aonde eu quero chegar? Eu quero ter visibilidade completa da saúde dos meus sistemas, receber alertas proativos antes que os usuários sejam impactados e ter relatórios executivos mensais sobre a disponibilidade.

**[03:35]** Ou seja, cara, eu quero sair de um cenário caótico, onde eu não sei nada sobre a minha aplicação, só pego surpresa o tempo inteiro, e eu quero chegar nesse ponto onde eu fico sabendo, eu tenho ali relatório e tudo mais. E aí, para isso, o que eu preciso fazer? A gente já sabe que precisa ter observabilidade, mas aí tem aqui a ponte. Me ajude a definir uma estratégia de monitoramento que inclua quais métricas acompanhar, como estruturar os alertas de forma eficiente e como apresentar dados para diferentes stack holders. Então eu vou pegar aqui, vou pegar aqui esse prompt e eu vou colocar ele aqui, onde eu tenho muito bem definido o meu ponto A, o meu ponto B e o que eu preciso para chegar lá.

**[04:22]** E aí vamos ver aqui o que ele vai me mostrar. Ele vai começar a processar. Você vê que já é diferente. Olha lá, já está diferente. Inclusive, ele me dá um bônus ali. Então, aqui, vamos ver. Estratégias de monitoramento. Quais métricas acompanhar? Olha lá. Infraestrutura. Uso de CPU. Memória. Disco. Para Olha lá. Infraestrutura, uso de CPU, memória, disco, para identificar gargalos. Latência de rede, detectar conexões lentas. Disponibilidade dos servidores, o uptime e o downtime do meu servidor ou do meu serviço. Sobre a aplicação, ele fala, tempo de resposta das APIs da página, para identificar lentidão. Taxa de erro, velocidade de requisições. Você vê que aqui ele me deu o quê?

**[05:08]** Ele me deu os quatro sinais de ouro da observabilidade, que tem lá no livro de SRE, que fala sobre as principais métricas que você tem que ter na sua aplicação e no seu ambiente. Então, assim, é muito coerente com o que eu estou querendo. E aí, negócio. Ele fala também sobre métricas de negócio. Olha só que legal. Transações concluídas versus falhas. Conversão em pontos críticos de fluxo. E por aí vai. Aqui, você vê que eu botei algo muito genérico. Eu não dei informações sobre a aplicação. Não dei ali mais informações sobre isso. Então, ele me deu ali um caso geral. Se eu colocasse as regras de negócio, o que eu preciso, os meus SROs, ele me daria ainda a informação de forma mais assertiva.

**[05:55]** E aí ele fala, como estruturar alertas eficientes? Alertas em três níveis, crítico, alerta e informativo. E aí ele dá aqui alguns exemplos. O que fazia lá? Ação imediata, ação em minutos e horas e outros aqui em relação a o que pode ser feito. Não é urgente, vai ver depois e tal. Evitar ruído. Definir aqui um threshold que evite falsos positivos. Erro acima de 2% por 15 minutos, não por um minuto. Aqui ele fala sobre tolerância a falhas. Usar agrupamento para evitar alertas repetitivos do mesmo incidente. Tudo isso aqui são práticas que eu falo lá no curso de monitoramento com Prometheus da formação DevOps Pro.

**[06:41]** Então, cara, você vê que a IA está bem coerente, ela está bem alinhada com as boas práticas. Alertas proativos, então ele fala aqui também sobre utilizar monitoramento sintético, robôs que simulam usuários para detectar problemas. Então, cara, você vê que aqui ele dá um plano de ação muito mais estruturado, definido com os meus objetivos. Então, essa abordagem, o BAB, ele dá aqui um plano de ação muito bem descritivo, mas você precisa saber o ponto A, o ponto B. Então, assim, para cenários onde você quer chegar de um ponto ao outro e você tem todas as informações bem definidas, cara, é um excel ao outro e você tem todas as informações bem definidas, cara, é um excelente framework pra você utilizar. Eu confesso que eu utilizo pouco esse cara.

**[07:32]** Deveria até usar mais. Vou começar a utilizar mais esse cara. Então, exercita aí com o seu cenário e testa aí no Playground.

---

← [Framework T-A-G: Task, Action, Goal (Tarefa, Ação, Objetivo)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a05-framework-t-a-g-task-action-goal-tarefa-acao.md) · [Framework C-A-R-E (Contexto, Ação, Resultado, Exemplo)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a07-framework-c-a-r-e-contexto-acao-resultado-exemplo.md) →
