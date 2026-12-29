---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Debug e Logs no GitHub Actions"
aula: 2
titulo: "Métricas e Insigths"
duracao: "08:39"
status: transcrita
conteudo_id: 942
video_id: "89deab0f-f4a3-4f6e-a44d-3d1a7cf74215"
temas: []
---

# Métricas e Insigths

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Debug e Logs no GitHub Actions](dp07-m13-debug-e-logs-no-github-actions.md)

← [Introdução](../m13-debug-e-logs-no-github-actions/dp07-m13-a01-introducao.md) · [Criação e Leitura de Logs](../m13-debug-e-logs-no-github-actions/dp07-m13-a03-criacao-e-leitura-de-logs.md) →

## Transcrição

**[00:00]** Bom, a primeira coisa que a gente vai fazer aqui é entender como visualizar os dados e as informações de execução do nosso workflow, da nossa automação. Como é que a gente pode pegar informações referentes a isso no GitHub Actions. Para isso, deixa eu compartilhar aqui a minha tela, eu não vou usar por enquanto aqui a minha conta de aula. Eu vou utilizar aqui a conta do CUBEDEV, que tem diversas pipelines que já foram executadas algumas vezes, de lives, de aulas que eu dou. Eu vou utilizar uma de exemplo pra gente ver a execução dela. Então, deixa eu pegar aqui. Certo? A gente vai utilizar aqui como referência esse projeto aqui, projeto CICD1Live, certo? Que eu fiz aí, tem um tempo lá no YouTube. E vamos pegar aqui as informações de execução desse cara. Para visualizar as informações, eu vou vir aqui em Actions, para visualizar aqui o que foi executado. Então, aqui eu tenho algumas execuções aqui do Workflow, algumas...

**[01:11]** etapas aqui que eu executei. Se eu abrir aqui ó, a gente vê que é uma pipeline bem completa, a gente inclusive vai fazer uma pipeline como essa daqui a pouquinho, mais pra frente, no nosso projeto final. E aqui nesse dashboard eu consigo ver algumas informações referentes a essa pipeline. Eu consigo ver, por exemplo, o total de tempo que levou aqui para executar, o total de execuções, quantos artefatos esse cara me forneceu, quantos artefatos ele gerou. Se a gente vir aqui embaixo, provavelmente eu tenho aqui ó, eu tenho um artefato criado então aqui no caso é regra de proteção mas se eu vir aqui embaixo deixa eu ver aqui ó aqui sim eu tenho um artefato que foi fornecido então aqui eu consigo ver diversas informações e se eu vir aqui ó total de execução eu consigo ver mais detalhes quanto tempo cada job levou pra ser executado. Build 46 segundos, teste de integração 1 minuto, scan do Thrive 34 segundos, sonar cube e a criação da release foram os que mais demoraram. Então aqui eu consigo visualizar os gargalos na execução da minha pipeline. Eu consigo ver aonde está demorando mais para poder investigar. E entrando nesse cara aqui, a gente consegue ir direto

**[02:51]** aqui para a execução dele. Eu consigo ver quanto tempo levou cada action, quanto tempo cada action levou aqui para ser executado. Então eu sei que, por exemplo, aqui o Build e o Analyze foi a ação que mais demorou. E faz sentido, porque ele vai fazer o build, vai enviar as informações para o Sonar, então realmente é o passo que vai ser o mais demorado. Então você consegue visualizar essas informações aqui. Aqui embaixo, em Run Detail, eu tenho também o tempo de uso, que aí ele vai me direcionar, é o caminho mais rápido para aquela mesma tela que a gente acessou. Certo? Então, aqui eu consigo ver alguns detalhes muito interessantes em relação à execução da minha pipeline. Então, se eu voltar aqui em uma que foi executada com erro, eu consigo visualizar também. Vejo o tempo que levou para ser executado, consigo ver o status, tudo isso eu consigo ver nesse detalhamento aqui de execução do meu workflow. Certo? Mas, Eu também tenho uma outra aba, que eu tenho uma outra sessão, onde eu consigo visualizar métricas relacionadas a não só a execução da minha Action, mas também em relação ao meu projeto. Se você olhar aqui do lado de Security, entre Security e Settings, eu tenho Insights. Aqui é onde eu tenho os relatórios do meu repositório. Então eu consigo ver aqui, quantos pull requests foram feitos, quantos foram abertos, quantos foram fechados, novas issues fechadas, novas issues que foram criadas. Então consigo visualizar, inclusive aqui, quem fez aqui cada um deles, no caso só tem aqui eu como usuário. Consigo visualizar aqui as contribuições,

**[04:56]** Certo? Em relação a esse repositório. Deixa ele terminar aqui de executar. Beleza? Está aqui ainda carregando, olha lá. Consigo ver as contribuições, quem contribuiu mais. E aí, cada usuário vai estar aqui. No caso, eu fiz 19 commits. Eu consigo ver aqui a parte de comunidade. No caso aqui, eu não tenho. Consigo visualizar o tráfego. quantidade de clones, quantidade de visitas, visualizar aqui os conteúdos mais visualizados, os sites que acessaram, consigo ver aqui a quantidade de commits, 19 commits, consigo ver aqui os dias que tiveram mais commits, consigo ver os dias da semana que tiveram mais commits, consigo ver aqui a referência do meu código, histórico do meu código, gráfico de dependência para visualizar as dependências aqui no caso Quais são as dependências desse projeto? Então aqui eu utilizo o Checkout 2.0, o 3, o 4... Devo ter várias versões diferentes em cada action, mas eu consigo ver as dependências de actions aqui.

**[06:15]** desse meu projeto, também de bibliotecas, então aqui eu consigo ver essa parte de dependência, consigo ver a parte de network, fork caso tenha feito, e consigo ver aqui a parte de pessoas, quem tem acesso a esse repositório. Então aqui eu consigo visualizar diversas informações do meu projeto, certo? No caso de de contas enterprise, organizações enterprise como eu tenho aqui, você consegue ver também o uso das actions, certo? A quantidade de execuções, o tempo de execução das actions. Então aqui ó, eu tenho uma organização, né? Eu tenho aqui uma conta enterprise, no caso aqui é o Veronese, E aqui eu consigo ver, deixa eu ver aqui na minha organização, aqui ó, a CUBEDEV, eu consigo visualizar na conta do CUBEDEV, na minha conta da empresa, eu consigo ver mais informações. Eu consigo ver aqui execução de cada action. Quanto tempo total que eu executei de actions aqui no mês. Eu tenho aqui 182 horas de execução.

**[07:32]** a quantidade de jobs que eu rodei, então é que eu consigo ver todas essas informações, inclusive consigo ver qual o workflow que consumiu mais tempo, então eu consigo ter uma rastreabilidade. Então essas são informações essenciais quando você quer fazer um levantamento do seu repositório, verificar a produtividade, verificar até o custo desse repositório, quantas horas, quantos minutos eu tenho gastos em cada automação, até para você ter como mensurar, previsão de custo, de orçamento mesmo para você colocar aqui na sua conta, certo? Então, sempre que você quiser ver informações sobre o seu workflow, sobre a sua conta, você vai ver aqui em sites ou na execução da sua pipeline, do seu workflow. Esses dados aqui, você não precisa fazer nada. É só navegar e você já vai ter acesso direto.

---

← [Introdução](../m13-debug-e-logs-no-github-actions/dp07-m13-a01-introducao.md) · [Criação e Leitura de Logs](../m13-debug-e-logs-no-github-actions/dp07-m13-a03-criacao-e-leitura-de-logs.md) →
