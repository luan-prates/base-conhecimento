---
tipo: aula
curso: "Programa Profissional de Elite"
disciplina: "Eventos"
modulo: "Maratona DevOps + IA - Segunda Edição (Novembro de 2025)"
aula: 24
titulo: "Dia 02 - Como conectar a IA"
duracao: "07:33"
status: transcrita
conteudo_id: 1376
video_id: "6567a1ae-7e82-4b77-a62c-362536e656d7"
temas: []
---

# Dia 02 - Como conectar a IA

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Eventos](../pe01-eventos.md) › [Maratona DevOps + IA - Segunda Edição (Novembro de 2025)](pe01-m02-maratona-devops-ia-segunda-edicao.md)

← [Dia 02 - Grafana](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a23-dia-02-grafana.md) · [Dia 02 - Sub Agentes de IA](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a25-dia-02-sub-agentes-de-ia.md) →

## Transcrição

**[00:00]** E aí, o que acontece, galera? Quando a gente continuou aqui com o nosso projeto, nós agora temos aqui o Grafana para monitoramento e também o Prometheus, certo? Eu tenho aqui já a minha solução completa. Agora, vamos integrar esse cara com a inteligência artificial. Como é que eu vou fazer isso? Utilizando o MCP, da mesma forma que a gente fez com o Kubernetes, nós vamos fazer aqui também com o Prometheus, ok? E aí, para isso, eu já tenho aqui um arquivo de configuração para configurar o meu NCP. Então aqui eu vou abrir o meu VS Code. e vou fazer aqui a configuração code.json vou abrir aqui e aí a gente vai fazer essa configuração eu vou deixar aqui o json os dois para vocês aqui ó aqui embaixo eu tenho a configuração do prometheus para poder utilizar aqui pegar aqui beleza a cadê aqui tá aqui E aí eu vou colocar aqui o meu MCP do Prometheus. É importante só mudar aqui o endereço IP. Eu vou pegar o endereço IP lá do meu Prometheus. Certo? Então, para isso, eu vou vir aqui, kubectl get service, e aí eu vou pegar aqui o meu IP público. Certo? E aí eu vou colocar aqui. Tá? Beleza? Show de bola.

**[01:39]** Legal! E aí agora ele vai conseguir conectar ao meu Prometheus. Vamos testar aqui. Deixa eu dar uma limpada aqui. Deixa eu pegar aqui. Vou criar uma outra pasta aqui. 4IA. E aí eu vou botar aqui mcps.json. Tá? Dessa forma aqui. Beleza? E aí, agora, o que eu vou fazer? Eu vou abrir aqui o Cloud Code. Vamos abrir. Beleza. E aí, eu vou vir aqui no MCP. E aí, ele está aqui conectando. Vamos ver aqui primeiro. Deixa ele terminar de conectar. Deixa eu primeiro ver se ele está aqui. Opa, você criou aqui o meu container. Deixa eu ver aqui. Espera aí.

**[02:37]** Tá aqui, deixa eu ver aqui se ele tá rodando. Tá aqui rodando, tá aqui rodando. Então, vou ver aqui, barra ncp. Ah lá, conectado. Certo? Então, beleza, a gente já pode utilizar. E aí, o que eu posso fazer aqui? Cara, eu posso fazer aqui qualquer operação que ele conecte com o Prometheus e com o Kubernetes. Então, por exemplo, digamos o seguinte, eu quero saber aqui as métricas da minha aplicação. Eu quero saber como é que está funcionando a minha aplicação e também o meu cluster Kubernetes. Então eu vou fazer o seguinte, eu tenho um prompt aqui onde eu vou fazer essa consulta.

**[03:26]** Eu vou utilizar aqui esse prompt, porque ele vai me dar um relatório completo. Função, você é um engenheiro DevOps especialista em observabilidade com foco em Kubernetes e Prometheus. Objetivo, obter e analisar as principais métricas da aplicação encontro stack executando no cluster Kubernetes para identificar gargalhos de performance para Problemas de saúde e oportunidades de otimização. Contexto. Lista de métricas. Eu falo aqui quais são as métricas que eu quero. Instruções. Mostre cada consulta para um QL utilizada. Interprete os resultados obtidos. Identifique possíveis problemas e gargalos. Eu digo aqui qual é a label para encontrar as aplicações. Realize consultas para um QL para coletar métricas da aplicação enquanto e fornecer uma análise completa da performance e saúde da aplicação. Formato de saída para cada métrica, consulta pra um QL, valor atual, análise do resultado e status ok, atenção e críticos. Eu vou pegar aqui esse cara, e vou executar ele aqui, e aí ele vai executar aqui pra mim, certo? Vamos lá. Olha lá, aí ele vai começar aqui a executar o comando pra obter essas informações. Vamos lá. Fabrício, mas e o subagente? Calma, calma que a gente vai chegar lá. Mas aqui ele vai consultar as informações aqui pra mim.

**[05:01]** então vamos lá deixa ele fazer aqui vamos lá aqui ó ele vai executar aqui para mim beleza vamos lá ver aqui ó ele vai analisar o tempo de resposta vai analisar e cpu memória vai analisar essas informações aqui para mim vamos ver Deixa eu terminar aqui. E aí, galera, IA demora. IA tem esse problema em relação ao tempo. Até porque a gente está trabalhando com muitos dados. Então, ele está consultando, ele está pegando as informações, ele está assimilando. Mas assim, putz, ele está demorando. Aí parece também que é injusto. Quanto tempo a gente levaria para criar um relatório desses? Seria muito mais. Então, vamos lá.

**[05:51]** Vamos analisar aqui, né? Ele vai analisar a utilização de memória, certo? E aí, vamos ver ele gerando aqui agora. Ah lá, ele agora já analisou e agora ele vai gerar aqui o resultado final. Vai gerar o relatório final ali com as minhas recomendações. Olha lá. Ele me deu aqui as informações. Ah lá. Vamos ver. Pera aí, vamos subir aqui, deixa eu terminar lá, vamos ver o que vai responder aqui. Ah, beleza, aqui ó, configurar, parará, deixa eu ver aqui devagarzinho, aqui ó, legal, análise. Ele vai me dando aqui, utilização, taxa de erro, aqui ó, relatório de análise de performance da aplicação Encontro Stack. E aí ele vai me dar aqui ó, taxa de erro, ele me dá aqui as consultas, me dá aqui as informações, tempo de resposta, e aí ele me mostra aqui as consultas. É importante saber isso pra poder ter essas informações de consultas, né? E pra validar aqui as consultas que ele fez, Tempo de resposta, throughput, requisições por segundo, utilização de CPU, limite de CPU, consumo de CPU, utilização de memória, resumo executivo e aí ele vai me dando aqui, problemas críticos, vai me dando aqui as informações. Eu não vou ler tudo porque, cara, é um arquivo extenso e precisa ser validado. Cara, isso é muito maneiro. Isso aqui é muito maneiro. Cara, quanto tempo você levaria para isso? Bastante tempo.

---

← [Dia 02 - Grafana](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a23-dia-02-grafana.md) · [Dia 02 - Sub Agentes de IA](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a25-dia-02-sub-agentes-de-ia.md) →
