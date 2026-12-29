---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 3
titulo: "O que vamos fazer ?"
duracao: "07:01"
status: transcrita
conteudo_id: 1303
video_id: "834e1e57-4700-4799-bb18-b570e29a5b15"
temas: []
---

# O que vamos fazer ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Instrumentação](../m03-coleta-de-metricas-na-pratica/dp21-m03-a02-instrumentacao.md) · [Projeto e o Prometheus Client](../m03-coleta-de-metricas-na-pratica/dp21-m03-a04-projeto-e-o-prometheus-client.md) →

## Material complementar

### Resumo da aula

<https://devfullcycle.notion.site/ebd/2551423c038880bcbb93c3b153d28e97>

###### A Empresa

Você acabou de ser contratado como **Engenheiro DevOps** na **TechCommerce**, uma startup de e-commerce em rápido crescimento. A empresa desenvolveu uma plataforma de vendas online que está ganhando tração no mercado, mas enfrenta sérios problemas de observabilidade.

###### A Situação Atual

Durante sua primeira semana, você descobriu alguns problemas críticos:

**📞 Segunda-feira, 09:30**

> Sara (CTO): "Precisamos de sua ajuda urgente! Nosso e-commerce está tendo problemas de performance, mas não temos nenhuma métrica para entender o que está acontecendo. É como dirigir no escuro!"

**📞 Segunda-feira, 11:45**

> João (Product Manager): "Quantos usuários temos online agora? Quais produtos são mais populares? Não faço ideia... Estamos tomando decisões no chute!"

**📞 Segunda-feira, 14:20**

> Maria (Desenvolvedora): "O checkout trava às vezes, mas não sabemos se é problema de código, banco de dados ou infraestrutura. Precisamos de dados!"

###### O Diagnóstico

Após análise, você identificou os problemas principais:

❌ **Zero Observabilidade**: A aplicação não possui nenhuma métrica

❌ **Caixa Preta**: Impossível investigar problemas sem dados

❌ **Performance Desconhecida**: Não sabem onde estão os gargalos

❌ **Banco sem Monitoramento**: PostgreSQL sem visibilidade

❌ **Decisões sem Base**: Product managers sem métricas de negócio

##### 🎯 Sua Missão

Implementar instrumentação Prometheus na aplicação Fake Shop da TechCommerce.

##### 🎯 O Que Deve Ser Feito

> Sara (CTO): "Precisamos instrumentar nossa aplicação com métricas Prometheus para finalmente termos visibilidade do que está acontecendo em produção."

###### Implementar as Métricas

**Counter:**

- Adições ao carrinho por produto
- Quantidade de erros no sistema

**Gauge:**

- Sessões ativas com carrinho
- Uso de CPU sob demanda

**Histogram:**

- Tempo de resposta de requests HTTP (distribuição por buckets)

###### Resultado Esperado

✅ Aplicação instrumentada com os 3 tipos principais de métricas

✅ Endpoint `/metrics` respondendo

✅ Métricas atualizando conforme interação com a aplicação

✅ Instrumentação funcionando em ambiente distribuído

---

##### 🎉 Critérios de Sucesso

###### ✅ **Instrumentação Completa**

- [ ] **Counter**: Adições ao carrinho funcionando
- [ ] **Counter**: Contagem de erros implementada
- [ ] **Gauge**: Sessões ativas atualizando
- [ ] **Gauge**: CPU sob demanda funcionando
- [ ] **Histogram**: Tempo de resposta HTTP medindo

###### ✅ **Funcionamento**

- [ ] Aplicação acessível
- [ ] Métricas expostas em /metrics
- [ ] Todas as métricas incrementando conforme uso
- [ ] Instrumentação funcionando em ambiente distribuído

###### ✅ **Validação Funcional**

- [ ] Navegar pelo site incrementa métricas
- [ ] Adicionar produtos ao carrinho incrementa counter
- [ ] CPU gauge atualiza quando `/metrics` é acessado
- [ ] Tempo de resposta aparece no histogram

##### 💡 Dicas de Validação

###### **🐛 Debug e Troubleshooting**

- Use `curl <http://localhost:5000/metrics`> para verificar métricas
- Monitore logs dos containers para errors

###### **📊 Testando as Métricas**

1. **Counter**: Adicione vários produtos ao carrinho para ver incremento
2. **Gauge**: Acesse `/metrics` para ver CPU e sessões atuais
3. **Histogram**: Acesse páginas diferentes e observe tempo de resposta com buckets

#### Código Fonte Inicial

Link: introducao-instrumentacao-main.zip

## Transcrição

**[00:00]** Bom, então agora vamos começar aqui a entender como instrumentar a aplicação, mas a gente vai fazer aqui de uma forma diferente. Eu trouxe aqui, deixa eu compartilhar aqui a tela, mas eu trouxe aqui um contexto para a gente trabalhar em cima da instrumentação. Peguei aqui um cenário prático e criei aqui um desafio para a gente ir fazendo aqui no decorrer das aulas. Aqui, instrumentação de métricas na TechCommerce. A empresa, TecCommerce, contratou você como engenheiro DevOps e, cara, tá passando aqui por uma série de problemas. E aqui tem a situação atual, falando sobre o problema da empresa, que basicamente é o quê? Zero observabilidade. Não tem métrica, não tem log, não tem trace, não tem nada. Então, a aplicação, ela funciona como uma caixa preta. Não se faz a menor ideia de como ela tá sendo executada no ambiente, se tá funcionando, e quando não está funcionando, alguém liga e fala que não está funcionando e aí você tem que agir. Ou seja, cara, tiro no escuro. Então aqui é o diagnóstico e a missão da gente aqui nessas aulas vai ser o quê? Instrumentar essa aplicação utilizando o Prometheus para coletar as métricas da aplicação.

**[01:14]** E para isso, nós vamos implementar aqui diversas métricas diferentes. Onde eu vou ter aqui uma métrica com counter, toda vez que tiver adição ao carrinho por produto, adicionar um produto no carrinho, eu vou colocar. Preciso ter essa métrica de negócio. Quantidade de erros no sistema. Eu vou ter aqui o gauge para sessões ativas com o carrinho. Quantas sessões eu tenho com o carrinho aqui disponível. Quantos carrinhos eu tenho ativos nesse momento. Aqui o uso de CPU, para a gente ver aqui o consumo de recursos. e também tempo de resposta da aplicação, no caso aqui utilizando o Instagram. Pô Fabrício, mas e o Sumari aqui? Você falou que tem quatro. Calma que a gente vai ver isso mais na frente. Mas aqui o objetivo é ter essas métricas implementadas no endpoint barra metrics, certo? Com todas as métricas sendo atualizadas em tempo real. Aqui eu tenho os critérios de sucesso, funcionamento, validação, eu tenho que ter aqui o barra metrics funcionando.

**[02:12]** e aqui como eu posso fazer para validar né, acessando aqui a aplicação aqui pelo barra metric certo e depois testar aqui as métricas então o objetivo da gente é esse e a gente vai trabalhar nesse cenário aqui em todas as aulas. Fabrício cadê o Então o projeto tá aqui ó, o projeto vai ser esse carinha aqui, introdução a instrumentação, então o link do projeto vai tá aí embaixo ou então vai tá aí disponível o zip do projeto pra você baixar e aí você vai conseguir seguir aqui todo o passo a passo. Que projeto é esse? Esse projeto, ele é um projeto escrito em Python. Então, a nossa instrumentação vai ser utilizando o Python. Pô, Fabrício, mas eu não trabalho com Python, eu trabalho com .NET, com Node. Não tem problema, aqui o princípio é o mesmo. Você vai utilizar aqui o Python para ter a ideia da instrumentação e aí você pode aplicar em qualquer linguagem. Esse conhecimento aqui, ele é agnóstico, certo? Então, esse aqui é o nosso projeto. Como eu disse, ele é um e-commerce.

**[03:18]** E aqui eu tenho a documentação. Nada mais é do que o nosso enunciado anterior. E eu tenho aqui o projeto inicial. Esse aqui é o projeto sem instrumentação nenhuma. Sem métrica, sem nada configurado do Prometheus. Não tem nada aqui. Só tem realmente a aplicação. E aqui eu tenho o Dockerfile e eu tenho também aqui o Docker Compose. Então, nesse momento, a gente não precisa do Kubernetes. Porque o Kubernetes aqui vai acabar gerando um custo. Você vai rodar em cloud, ou então você vai ter que rodar com mais recurso computacional. Para instrumentar, rodando no Docker vai atender de boa. Daqui a pouquinho a gente vai no Kubernetes e aí a gente vê ele funcionando no Kubernetes. Mas a instrumentação não vai fazer diferença. Ah Fabrício, eu quero usar o Kubernetes. Beleza, pega aí, utiliza aí o Kubernetes, sem problema nenhum. Você pode rodar no Kubernetes, como você viu na aula anterior, vai funcionar de boa. Então aqui é o nosso projeto. Para rodar ele, eu vou vir aqui, sd 011, aqui ó, projeto inicial.

**[04:20]** eu vou executar aqui ó vou executar aqui ó docker compose up-d build certo se você não sabe sobre docker vai lá no curso de docker você vai entender mais sobre docker compose docker file e tudo mais então aqui ó ele vai baixar a imagem no caso do postgre que ele baixou que é o banco de dados e também do python que ele vai construir aqui a imagem da aplicação que não caso utiliza o python aqui como base então deixa ele terminar aqui pronto aqui ó terminou agora eu vou verificar se está tudo funcionando docker container ls vamos ver até um monte de coisa que rodando aí deixa eu rodar aqui de novo docker container rm-f docker container irs-qa beleza matar aqui deixou rodar aqui novamente beleza agora é rapidinho já foi rodar aqui de novo beleza agora sim vamos lá termina recriando aqui foi e aí agora eu vou executar aqui docker container RS, beleza, a aplicação está rodando. Deixa eu abrir aqui no navegador, aqui para a gente verificar. Cadê? Tá aqui, beleza. E aí eu vou botar aqui, localhost 5000. Beleza, aplicação aqui rodando, aplicação fake shop. Como eu disse, é uma aplicação inscrita em Python, utilizando aqui o Flash, e a gente vai agora instrumentar ela.

**[05:53]** Um ponto aqui muito importante, se você já conhece sobre Python, se você já tem alguma certa experiência em relação à instrumentação, você vai ver que alguns passos que eu vou fazer aqui, não é que eles vão estar errados, tem formas mais simples de se fazer que eu vou mostrar mais na frente. Mas aqui eu quero mostrar a forma mais complexa, eu quero mostrar pra você aqui o que dá mais trabalho pra gente depois simplificar, porque eu quero que você entenda o conceito. Então, se você começar a olhar aqui, putz, Sambu, espera aí, eu não faço assim, eu utilizo uma outra biblioteca e tal. Calma, calma que a gente vai chegar lá. mas segue aqui nas aulas para você entender o conceito. Se você acha que você já sabe, putz, cara, assiste, dá essa chance para você, porque muitas vezes foge algum conceito ali que é importante e, cara, se você já conhece, é sempre bom revisar. Fechado? Então, vamos começar aqui na parte de instrumentação, falando sobre a edição da biblioteca, ver qual a biblioteca que a gente vai trabalhar aqui nesse projeto, mas no próximo vídeo.

---

← [Instrumentação](../m03-coleta-de-metricas-na-pratica/dp21-m03-a02-instrumentacao.md) · [Projeto e o Prometheus Client](../m03-coleta-de-metricas-na-pratica/dp21-m03-a04-projeto-e-o-prometheus-client.md) →
