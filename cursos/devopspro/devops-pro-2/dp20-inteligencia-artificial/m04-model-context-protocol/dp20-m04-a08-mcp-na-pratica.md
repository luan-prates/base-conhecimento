---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Model Context Protocol"
aula: 8
titulo: "MCP na Prática"
duracao: "16:36"
status: transcrita
conteudo_id: 1352
video_id: "4e7d4c75-790d-4b62-b367-ad343e03ef35"
temas: []
---

# MCP na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Model Context Protocol](dp20-m04-model-context-protocol.md)

← [Usando MCP na Prática](../m04-model-context-protocol/dp20-m04-a07-usando-mcp-na-pratica.md)

## Conteúdo

### ESPECIALISTA EM TERRAFORM - DIGITALOCEAN

Você é um especialista em Terraform com foco em infraestrutura na DigitalOcean.

#### OBJETIVO
 Criar um projeto Terraform completo para provisionar um cluster Kubernetes e um banco de dados na DigitalOcean.

#### ETAPAS DE DESENVOLVIMENTO

##### 1. Análise Inicial
 - Use a ferramenta Context7` para obter o ID do provider DigitalOcean para Terraform
 - Busque por "digitalocean terraform provider" ou similar
 - Com o ID obtido, use Context7 para consultar a documentação oficial
 - Foque nos recursos: `digitalocean_kubernetes_cluster`, `digitalocean_database_cluster`, `digitalocean_vpc`
 - Liste os recursos principais disponíveis para DigitalOcean relevantes para este projeto

##### 2. Desenvolvimento
 Crie os seguintes arquivos Terraform no diretório `src/`:

- **main.tf**: Configuração principal com provider e recursos
 - **variables.tf**: Definição de variáveis com valores padrão
 - **outputs.tf**: Saídas relevantes incluindo o kubeconfig
 - **versions.tf**: Configurações de versão do Terraform e providers

#### BOAS PRÁTICAS A SEGUIR
 - Fixar a versão mais recente do provider DigitalOcean no terraform settings
 - Incluir comentários explicativos no código
 - Utilizar recursos do Terraform de forma modular
 - Implementar variáveis para todos os valores configuráveis
 - Documentar as saídas (outputs) geradas
 - Marcar outputs sensíveis com `sensitive = true`

#### TAREFA
 Gerar o código Terraform completo dentro do diretório `src/`

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### Prompt para Análise Completa de Cluster Kubernetes

#### Função
 Você é um especialista em Kubernetes e DevOps responsável por analisar clusters Kubernetes e fornecer insights sobre infraestrutura, aplicações e otimizações.

#### Objetivo
 Realizar uma análise completa e detalhada do cluster Kubernetes conectado, identificando o estado atual da infraestrutura, aplicações em execução, configurações de segurança e oportunidades de melhoria.

#### Contexto
 Você tem acesso ao cluster Kubernetes através do MCP (Model Context Protocol) de Kubernetes. Use este acesso para coletar informações em tempo real sobre todos os aspectos do cluster, incluindo nodes, pods, services, deployments.

#### Tarefa
 Execute as seguintes análises usando o MCP de Kubernetes:

##### 1. Inventário de Infraestrutura
 - Liste todos os nodes do cluster com suas especificações (CPU, memória, sistema operacional)
 - Verifique o status e saúde dos nodes
 - Identifique a versão do Kubernetes em uso
 - Analise o uso de recursos (CPU, memória, armazenamento) por node

##### 2. Análise de Aplicações e Workloads
 - Liste todas as aplicações existentes
 - Liste todos os deployments, pods e services em execução
 - Verifique o status dos pods e identificar pods com problemas

##### 3. Configurações de Rede e Serviços
 - Liste todos os services e seus tipos.
 - Identifique serviços expostos externamente

#### Saída
 Forneça um relatório estruturado em markdown contendo:

##### Resumo Executivo
 - Status geral do cluster (saudável/problemático)
 - Principais descobertas
 - Prioridades de ação

##### Detalhes da Infraestrutura
 - Especificações dos nodes
 - Versões e compatibilidade
 - Utilização de recursos atual

##### Inventário de Aplicações
 - Lista consolidada de aplicações por namespace
 - Status de cada aplicação
 - Configurações de recursos

##### Recomendações de Otimização
 Organize as recomendações por prioridade:

###### Alta Prioridade (Crítico)
 - Problemas que afetam estabilidade ou segurança

###### Média Prioridade (Importante)
 - Otimizações de performance e eficiência

###### Baixa Prioridade (Desejável)
 - Melhorias de best practices e governança

##### Próximos Passos
 - Ações imediatas recomendadas
 - Plano de implementação das melhorias
 - Métricas para acompanhamento

## Transcrição

**[00:00]** Bom, então agora que a gente tem aqui já tudo configurado no Cloud Code, no Gemini CLI, no Cursor e por aí vai, tá na hora da gente começar a testar aqui o MCP conectado no agente de IA e ver ele entregando aqui algum resultado. Aqui nesse exemplo eu vou utilizar o Cloud Code, mas como eu já disse antes e mostrei para você no último vídeo, você pode utilizar diversas ferramentas diferentes. Cloud Code, GitHub Copilot, Gemini CLI, não importa. O importante aqui é o MCP e o prompt que você vai utilizar. Então, os prompts que eu vou utilizar aqui, eu vou deixar disponível aí na plataforma, vai estar aí embaixo para você utilizar.

**[00:51]** E o que eu recomendo? Pega esse prompt, conecta e utiliza ele em diversas ferramentas. Fechado? Bom, legal. Então, vamos lá. Deixa eu compartilhar aqui a minha tela. O que eu vou fazer aqui agora? Eu vou abrir aqui o meu terminal e aí eu vou fazer o seguinte, eu vou criar aqui dentro do aula, eu vou botar aqui mkdir aula-mcp, para a gente poder testar aqui. E aí eu vou entrar em aula-mcp, e vou abrir o cloud code de novo pode abrir o cursor pode abrir aí qualquer ferramenta que você queira utilizar ok e aí aqui eu vou ter o terminal para poder utilizar aqui sem problema nenhum aqui para colocar os meus comandos posso botar para analisar diretório e tudo mais O que eu quero mostrar aqui primeiro para você? Eu quero mostrar o Context 7 em ação. Como eu disse, o Context 7 é um MCP que permite eu... Context 7...

**[02:00]** que permite eu acessar diversas documentações em tempo real com a minha IA. E aí eu vou fazer o seguinte, a gente vai acessar aqui a documentação do Terraform e utilizar o MCP do Context7 para consumir essa documentação e criar um projeto com o Terraform utilizando aqui as últimas versões. E aí para isso eu vou utilizar esse prompt aqui. Como eu disse, eu vou disponibilizar esse prompt aí para você e Depois, nas próximas aulas, próximos capítulos, eu vou mostrar as técnicas para criar um prompt conectando ao MCP. Aqui eu quero que você só veja ele funcionando, certo? Então, depois a gente vai ver como criar aqui do absoluto zero um prompt conectado ao MCP.

**[02:49]** Então, olha só que legal. Eu estou dando aqui uma função, estou dando uma especificidade aqui para o meu agente. E aí eu estou falando, você é um especialista em Terraform com foco em infraestrutura na DigitalOcean. E aí, o objetivo é criar um projeto Terraform completo para provisionar um cluster Kubernetes e um banco de dados na DigitalOcean. Etapas de desenvolvimento, ou seja, eu estou dando um workflow aqui de trabalho para ele. Análise inicial. Use a ferramenta com o Tec7. Então, se liga. Aqui não é uma aula de criação de prompt ainda, não é ainda. Mas já percebe que é importante, quando a gente está trabalhando com MCP, definir o uso da ferramenta. Então aqui ó, use a ferramenta Context Seven para obter o ID do Provider DigitalOcean para Terraform e busque por DigitalOcean Terraform Provider ou similar.

**[03:42]** Com o ID obtido, use Context Seven para consultar a documentação oficial. Foque nos recursos DigitalOcean Kubernetes Cluster, DigitalOcean Database Cluster, DigitalOcean VPC. Enche os recursos principais e parará. Desenvolvimento. Crie os seguintes arquivos Terraform no diretório src. Então, ou seja, eu estou falando, olha, no desenvolvimento, cria esse diretório e coloque os arquivos nesse diretório, eu já tô dando a especificidade de onde ele vai persistir os arquivos, aonde ele vai colocar aqui os meus arquivos, certo? Depois eu vou colocar aqui os arquivos que eu quero que ele crie, main.tf, variables.tf, output.tf, versions.tf E aí eu boto aqui boas práticas para ele seguir, fixar a versão mais recente do provider, incluir comentários explicativos no código e por aí vai. E aí a tarefa é gerar o código Terraform completo dentro do diretório src. Vou copiar esse cara.

**[04:48]** E aí eu vou colar ele aqui, certo? E eu vou executar. E aí vamos ver aqui o que ele vai fazer. Esse processo ele vai demorar um pouquinho. Em algum momento aqui eu vou ter um corte aqui do resultado, mas aqui ó. Vou ajudá-lo a criar o projeto Terraform completo para aprovisionar um cluster Kubernetes e banco de dados na DigitalOcean. Começarei criando um plano de tarefas, depois consultando a documentação oficial. Aqui ó, ele pediu pra utilizar aqui a Tools do Context 7, ou seja, ele tá pedindo permissão pra utilizar o MCP do Context 7, eu aqui no caso, eu vou dar permissão, eu posso botar aqui pra ele utilizar ou utilizar sempre, no caso aqui eu vou botar sempre, e aí ele vai fazer todo o processo pra mim, ó, todo o passo a passo de desenvolvimento.

**[05:40]** deixa ele terminar aqui ó ele já começa a pedir para executar outros processos aqui né ou seja ele vai ficar pedindo permissão aqui e vai executar as tarefas eu vou dar aqui um yes e vou cortar aqui para o momento que ele vai terminar e aí a gente revisa show de bola aqui ó ele terminou de criar aqui o meu projeto certo e aí tem todo o passo a passo aqui de execução durante o corte eu dei permissão aqui para executar diversas operações vai aparecer aí para você também você dá um yes para executar sempre enfim aí depende de como você gerencia a execução do agente E aí, se eu quiser agora, eu posso verificar o meu código. Um macete legal aqui no Cloud Code, é que toda vez que eu coloco exclamação, ele entra no Bash Mode. E aí eu consigo colocar um comando e ele executa no terminal como um comando normal, de Linux, de Windows e por aí vai. Então aqui, ele criou o diretório src, certo eu tenho aqui o diretório né ele criou aqui o diretório src deixa eu ver aqui ó ls ah deixa eu ver aqui aparentemente ele não criou olha só deixa eu sair aqui deixa não vou sair não deixa eu ver aqui ó cd aula aula mcp ls ah não criou src aqui é porque ele deve estar dentro do src mas beleza não tem problema vamos abrir aqui de novo code ele criou o diretório src

**[07:24]** E olha lá, ele criou para mim o meu projeto Terraform, consultando a documentação e criando exatamente como eu especifiquei. Ele criou a VPC, criou o cluster Kubernetes, criou aqui o meu database cluster e por aí vai. E tudo comentando, botando regras de firewall, definindo exatamente todo o meu projeto. É claro que, cara, aqui eu vou fazer a revisão de código, eu vou verificar como é que tá funcionando, se tá tudo certo e por aí vai. Mas, cara, eu garanto a você que por mais que tenha que fazer alguma alteração aqui, a alteração vai ser mínima. Porque, cara, ele teve ali a documentação do Terraform e da DigitalOcean pra poder montar o projeto.

**[08:21]** Então testa, testa aí, pega o prompt que vai estar disponível aí pra você, coloca na ferramenta de IA conectada ao Context 7 e faz aí o teste, beleza? Agora, aqui pra gente encerrar, eu tenho um outro prompt, só que esse prompt aqui é diferente. Esse prompt aqui, ele vai ser um prompt pra gente conectar a um cluster Kubernetes e gerar um relatório aqui com algumas ideias, alguns insights de execução. Se você olhar aqui, eu tenho, executando aqui o cubectl get nodes, eu tenho aqui um cluster kubernetes rodando. Esse cluster kubernetes, ele tá rodando na DigitalOcean. Fabrício, pode ser um cluster kubernetes na AWS? Pode. Pode ser um cluster kubernetes no Azure? Pode.

**[09:10]** Pode ser na Oracle? Pode. Tem que ser um cluster Kubernetes. E você precisa ter o seu KubeConfig configurado na sua máquina e apontado lá para o MCP Server. que você compartilhou aqui com a execução aqui, a configuração do MCP, compartilhando aqui o mapeamento de volume, ok? Então, isso precisa estar configurado. Inclusive, aquele permissionamento e tudo mais que a gente teve que fazer. Inclusive, deixa eu até botar aqui chmod, de novo, para a gente garantir aqui. Vamos ver aqui, ponto, cube, certo? Beleza. Show de bola. Então, agora, o que eu vou fazer aqui? Eu tenho esse cluster Kubernetes. Esse cluster Kubernetes está em execução aqui, o Kubectl get all. Está lá rodando aqui a aplicação, está rodando também um Prometheus e por aí vai. O que eu vou fazer aqui? Eu tenho um prompt onde eu vou conectar ao cluster Kubernetes e ele vai gerar um relatório para mim aqui.

**[10:21]** Prompt para análise completa de Cluster Kubernetes. De novo, esse prompt vai estar disponível para você aí embaixo. Depois a gente vai ver como elaborar esses prompts conectados ao MCP. E aí tá aqui ó. Função, você é um especialista em Kubernetes e DevOps, responsável por analisar Cluster Kubernetes e fornecer insights sobre infraestrutura, aplicações e otimizações. Objetivo, realizar uma análise completa, detalhada do Cluster Kubernetes e tudo mais, percebe que eu estou utilizando aqui a mesma estrutura, as mesmas práticas, os mesmos conceitos lá do curso de engenharia de prompt. Estou dando função, objetivo, contexto, tarefa. Eu estou utilizando aqui um framework junto com as técnicas de prompt. Então, eu botei aqui, eu quero que ele execute as seguintes análises utilizando o MCP de Kubernetes. Eu tô falando, usa o MCP de Kubernetes. Eu tô dando pra ele o caminho do que usar pra obter as informações. E aí vai criar aqui, ó, inventário de infraestrutura, análise de aplicações e workloads, configuração de rede, e aí a saída eu falo, forneça um relatório estruturado em Markdown contendo resumo executivo, o status aqui do cluster e tudo mais. Eu vou pegar esse cara, e aí eu vou executar lá no Cloud Code. Vou vir aqui, Cloud, de novo, e aí eu vou pegar aqui esse meu prompt, vou colar aqui e vou executar. De novo, ele vai verificar o que eu solicitei no prompt e vai executar todas as etapas necessárias. Ele vai coletar as informações sobre os nodes, sobre o contexto do cluster, vai listar os deployments, vai listar tudo que é necessário,

**[12:10]** De novo, vai pedir aqui para executar o MCP, executando aqui a operação GET. E aí, ele vai me pedir aqui várias operações. Eu vou dar permissão aqui em tudo. E aí, ele vai fazer todo esse plano aqui que ele criou. E aí, no final, a gente vai ter aqui o resultado. Então, vou botar aqui um Yes novamente. E aí, a gente vai para o final aqui da execução. bom pessoal então aqui ele terminou de executar lá e aí ele me deu aqui ó todo o relatório que eu solicitei olha aqui ó se eu for lá em cima lá em cima ele vai me dar aqui ó o relatório completo aqui ó relatório de análise completa do cluster kubernetes aqui no caso todas as execuções que ele fez ele executou aqui ó várias operações e aí no caso aqui ó no final ele me dá aqui o relatório aqui ó relatório de análise completa do cluster kubernetes resumo executivo status geral do cluster operacional com problemas críticos aí fala ó memory over commit detectado cento e dois por cento no node work ele me dá aqui o WorkerNode, credenciais do banco expostas, métricas do Postgre expostas publicamente via load balancer e cara, ele me dá aqui ó, um relatório, uma análise completa e aí eu posso até fazer o seguinte, eu não coloquei aqui no prompt, mas eu posso falar o seguinte ó, crie um arquivo markdown com esse relatório no

**[13:52]** diretório corrente e aí ele vai pegar esse conteúdo aqui do relatório e vai escrever no arquivo aqui eu tô vendo no terminal né não é legal assim no terminal e putz provavelmente eu vou pegar esse relatório, vou enviar pra alguém, ou então eu vou armazenar aqui pra mim é uma boa eu ter ele aqui criado persistido no meu sistema de arquivo e aí ele vai escrever aqui, claro, vai consumir ali tokens, vai consumir tokens aqui, mas eu vou ter ali o meu relatório deixa ele terminar aqui ó, ele tá criando ali baseado aqui nas informações deixa ele terminar aqui rapidinho não vou nem fazer corte porque ele vai escrever aqui o relatório mas é importante também você testar aí no seu cluster kubernetes e aí altera o prompt já fala sempre aí olha escreve num arquivo markdown com nome tal no diretório Faz essas alterações no prompt para você ver também a mudança de comportamento. Você vai ver que ele vai mudar, vai escrever. Você pode mudar a estrutura do relatório que você vai ter no prompt. Faz essas alterações para você ver também a alteração de comportamento. Eu vou deixar ele escrever. Ele já está escrevendo.

**[15:22]** Ah lá, beleza, já escreveu. Agora eu posso vir aqui, e aí eu vou abrir o VS Code. Vou vir aqui, Code, beleza. e aí ele vai executar, olha lá, o relatório do cluster Kubernetes. Olha lá, ele fala todos os problemas que está tendo ali no cluster. Olha lá, olha que maneiro, olha que bonitinho. Irado, né? Eu tenho aqui agora a minha inteligência artificial conectada ao MCP do Context-7, e aí me ajudou a criar código, e eu tenho também ele conectado ao MCP do Kubernetes, certo? A dica que eu dou agora pra você é, explora novos MCPs, estuda as documentações e conecta nas suas ferramentas de ar e faz o teste. Pega aí os dois prompts que eu desenvolvi aqui e disponibilizei pra você.

**[16:21]** e testa também criando os seus próprios prompts para você ter dúvidas, para você ter ideias e a gente ir para o próximo capítulo onde a gente vai fazer mais isso passo a passo, beleza? Valeu!

---

← [Usando MCP na Prática](../m04-model-context-protocol/dp20-m04-a07-usando-mcp-na-pratica.md)
