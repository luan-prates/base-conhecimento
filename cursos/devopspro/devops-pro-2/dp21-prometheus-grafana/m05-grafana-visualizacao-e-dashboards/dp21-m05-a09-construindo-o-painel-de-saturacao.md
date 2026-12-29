---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Grafana - Visualização e Dashboards"
aula: 9
titulo: "Construindo o Painel de Saturação"
duracao: "05:04"
status: transcrita
conteudo_id: 1432
video_id: "949410b2-3a7d-414b-b2aa-0c9f53c57d12"
temas: []
---

# Construindo o Painel de Saturação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Grafana - Visualização e Dashboards](dp21-m05-grafana-visualizacao-e-dashboards.md)

← [Construindo o Painel de Erros](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a08-construindo-o-painel-de-erros.md) · [Variáveis, Compartilhamento e Boas Práticas](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a10-variaveis-compartilhamento-e-boas-praticas.md) →

## Transcrição

**[00:00]** Bom, agora vamos lá, vamos fazer aqui por último, mas não menos importante, o painel de saturação. Na verdade, eu vou criar aqui dois painéis, e aí a gente vai fazer um esquema aqui que vai ficar bem legal. Como saturação eu posso ter de diversos elementos da minha infraestrutura, CPU, memória, disco, eu vou fazer painéis separados, certo? No caso aqui eu peguei o de CPU e peguei o de memória. A primeira query é a de CPU, eu vou executar aqui um rate baseado em 5 minutos, que é o mesmo esquema que a gente já fez aqui, e eu vou utilizar aqui a query que é o processCPUSecondsTotal, onde ele é um counter com o total de segundos de CPU que eu consumi ali no meu processo.

**[00:46]** E aí, o que eu vou fazer aqui? No final, vou multiplicar por 100 para converter para a porcentagem. E aí, o importante, o rate vai me dar o contador do CPU e ele vai retornar para mim uma fração de CPU utilizada. 0.15 é 15% de um core. No caso, quando a gente trabalha com CPU, eu tenho ali o tempo de uso de CPU em um determinado período, então 0.15 eu estou utilizando 15% e por aí vai. Aqui em seguida eu vou converter para percentual e valores acima de 100 indicam o uso de mais de um core de CPU, ou seja, se está acima de 100 eu já estou utilizando mais de uma CPU, certo? porque é a fração de tempo de uso da minha CPU, certo? E aí eu tenho aqui a query de memória, que é o processResidentMemoryByte, e aqui eu vou dividir por 1024 e depois por 1024. Esse cara é um gauge que vai definir a memória residente do meu processo, e aí depois aqui ele converte para bytes. A memória residente, ela representa a quantidade de memória física, ou seja, não inclui memória virtual ou compartilhada. E aí eu vou colocar para megabytes porque é mais legível. Então, são essas duas queries aqui que eu vou utilizar. Então, eu já vou pegar aqui a primeira e vou colocar aqui para a gente trabalhar no Grafana. Vem aqui. E aí eu vou adicionar aqui a visualização. Beleza? Vou pegar aqui a query e aí eu vou colocar ela aqui certo vou executar e aí já aparece aqui para mim e aí olha um detalhe importante ele mostra para mim aqui por instância olha lá ele mostra o e-commerce e ele mostra aqui também o Prometheus certo e aí eu posso inclusive colocar aqui aquele esquema maneiro da legenda colocando aqui o custom e aí eu boto aqui o

**[02:42]** job e aí ele vai mostrar pra mim o e-commerce e também o prometheus certo vai mostrar aqui como é que tá o consumo de cada um beleza eu posso botar aqui saturação barra cpu beleza dessa forma aqui Aí salvo, ok, tudo certo, deixa ele aparecer aqui. Ou então posso fazer até o seguinte, posso botar aqui em gaúcho, 2.26, 0.84 do Prometheus, assim fica até mais legal, certo? Colocar aqui dessa forma, deixa eu botar ele mais aqui para baixo, ok, certo? E aí agora eu vou fazer o da memória, vou adicionar aqui a visualização, vamos lá, quantidade de memória, beleza executo e aí aqui ó mesma coisa vai mostrar o e-commerce e aqui também o prometheus que eu tô monitorando o próprio prometheus que eu posso fazer a mesma coisa bota aqui job certo e aí eu boto aqui o gaucho certo dessa forma aqui beleza irado né e aí eu posso colocar aqui o threshold também posso definir isso também bota aqui save ok e aí eu dou aqui um back agora eu posso dar uma melhorada nisso aqui porque Acabou que eu não coloquei aqui. Vamos lá. Edit. Vou botar aqui. Saturação. Memória. Aqui. Beleza. Beleza. Foi. Olha lá. Show de bola. Mas eu posso fazer o seguinte. Aqui, como Saturação envolve vários parâmetros, vários elementos diferentes, eu posso fazer um agrupamento aqui diferente. Eu posso vir aqui e botar um Edge Row. E aí adiciona uma linha aqui onde eu posso organizar.

**[04:25]** aqui ó eu posso vir aqui subir aqui opa fazendo uma bagunça botar assim ó e aí aqui o row eu coloco ó saturação e aí aqui eu tenho todos os dados de saturação posso recolher inclusive se eu quiser lá aí é uma outra forma que eu tenho de organizar bom então cara você conseguiu montar aqui um dashboard junto comigo aqui com alguns painéis representando os quatro sinais de ouro. Agora eu vou te dar uma dica de como fazer backup e salvar aqui esse dashboard. Deixa eu salvar aqui e a gente vai ver isso no próximo vídeo.

---

← [Construindo o Painel de Erros](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a08-construindo-o-painel-de-erros.md) · [Variáveis, Compartilhamento e Boas Práticas](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a10-variaveis-compartilhamento-e-boas-praticas.md) →
