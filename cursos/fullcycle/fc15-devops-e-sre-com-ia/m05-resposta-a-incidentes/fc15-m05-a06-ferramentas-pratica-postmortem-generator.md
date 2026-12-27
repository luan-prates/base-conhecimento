---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 6
titulo: "Ferramentas & Prática (Postmortem Generator)"
duracao: "08:57"
status: transcrita
conteudo_id: 18513
video_id: "fb387f56-39b2-4533-827a-40515af66d37"
temas: []
---

# Ferramentas & Prática (Postmortem Generator)

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Ferramentas & Prática (Conectar MCP's)](../m05-resposta-a-incidentes/fc15-m05-a05-ferramentas-pratica-conectar-mcp-s.md) · [Visão Geral, End-to-End, Arquitetura](../m05-resposta-a-incidentes/fc15-m05-a07-visao-geral-end-to-end-arquitetura.md) →

## Transcrição

**[00:00]** Temos aqui o nosso SRE Threshold pronto. Próximo agent que a gente vai criar aqui é o PlusMortemGenerator. O PlusMortemGenerator, mesma coisa. Novo agent, nome do modelo aqui, Queen 3.5. Nós vamos copiar o prompt dele aqui também. Vai estar lá nos materiais para vocês conseguirem. Conseguirem detalhar melhor, se vocês quiserem. O que a gente vai precisar selecionar nele? System Prompt e as tools Incident, Prometheus e K8S. As tools Prometheus, Incident e Kubernetes. A gente já tinha criado, tá bom? Salvar e criar. Temos mais um agent pronto.

**[00:49]** E por último, o SRE Health Monitor. Vamos criar o novo agent aqui, chamado aqui de modelo, né? Queen 3.5. Copiar o nosso System Prompt e colar aqui. Ok? Não vou parar, não vou explicar esse System Prompt. Dei uma olhada também nele. E lá a gente vai selecionar a mesma coisa. As tools K8S, Prometheus e Incidente. Incidente, Prometheus e Kubernetes. Temos aqui. Salvar e criar. Ok, temos os nossos agents prontos aqui. Vamos fazer o teste de algum? Vamos pegar esse Threshold, vamos perguntar, o que você pode fazer?

**[01:37]** Ah, só um detalhe, antes da gente perguntar, eu esqueci de habilitar nesses aqui a chamada Native, para ele conseguir fazer o looping de função. Então ele consegue fazer o looping automático lá e se resolver. Então, pós-morta e direita, mesma coisa, eu não selecionei. Vamos mostrar aqui os parâmetros avançados, chamada de função nativa. Antes que a gente esqueça de fazer isso. Vamos aqui no Threshold, que a gente tem várias funçõezinhas aqui que a gente pode usar. Dar um novo chat aqui. Threshold e perguntar, o que você pode fazer? Ele vai detalhar para a gente aqui o que ele consegue fazer. Vamos esperar. É bastante contexto.

**[02:26]** Minha máquina aqui vai dar uma fritada agora que eu estou rodando o modelo localmente. Vamos ver como é que está lá dentro do nosso LM Studio. Está rodando aqui loucamente. Vamos voltar lá no OpenAI e ver. Temos a resposta aqui. Como assistente de rede de Kubernetes, pode ajudar você a diagnosticar, resolver problemas com Kubernetes e assim por diante. Como trabalho. Começo amplo, lista de pods, identifico o problema específico, faço análise profunda, e assim por diante. Então, temos aqui, inclusive, colocaram até uns textos em japonês aqui, pode ser algum erro do nosso prompt aí, ou da própria AI que colocou, tá bom? Então, a gente consegue aqui ter todo um contexto e pedir para ele fazer as coisas com esse trecho roteiro.

**[03:16]** Beleza? Na próxima aula, no módulo 5, a gente vai usar esse cara aqui de foto. Legal? Por último, a gente vai criar alguns automations lá dentro do OpenRBI. Só um ponto. Usem sempre a última versão do OpenRBI. Porque esse automation está disponível na última versão. E a gente vai usar ele aqui. Legal? Então a gente vai criar um automation de half-check. Legal? Vamos aqui dentro. A gente vai em user. Automações. Essas automações a gente vai criar uma nova automação. Aí eu já tenho aqui os parâmetros dessa automação. Deixa eu pegar aqui para a gente fazer. Automation. Aí a gente vai criar agora de Health Check.

**[04:03]** Essa aqui vai se chamar Health Check. Ela vai ter essa descrição aqui. Temos essa descrição. Verifique o status, SLO, serviço, app, API, namespace. O namespace está errado aqui na descrição. Vamos arrumar o namespace. Vou pegar aqui no Kubernetes. Namespace é demo app mba. App API dentro da tela a cada 5 minutos e detectar problema, diagnosticar, sugerir mitigação. Legal? Basicamente, a gente vai ter aqui um model ID que a gente vai selecionar, que vai ser o nosso SRE.

**[04:52]** Trash Holder. Trash Holder aqui. E a gente vai criar essa automação aqui a cada 5 minutos. Então a gente tem aqui a cada hora. Não é a cada hora não. Personalizado. E a gente vai colocar aqui o textinho de 5 minutos aqui. Ok. Feito isso. A gente vai salvar a nossa automação. Vou salvar aqui, que ela vai fazer a criação.

**[05:49]** Aparentemente travou a criação aqui. Não, não tinha travado não. Só demorou um pouquinho para criar. Dei um pause aqui até criar e voltei. Faltou só um ponto que a gente tinha que colocar o prompt para ela conseguir fazer o procedimento aqui. Então, aqui tem o detalhe, tá? Do que ela deve fazer. As instruções, né? Tá escrito aqui instruções. Número 2 aqui. Número 3. Temos aqui a número 4. Número 5. Instrução número 5. Essa é a 5. Não, a 5 tá aqui. Essa aqui não é a 5, não. A 5 está aqui na frente, a instrução.

**[06:42]** O número aqui a gente tem a 6, a número 5 tá aqui, simplesmente esse que é o próprio sistema, tá, gente, que a gente vai criar e acabou. Temos seis instruções aqui para ela seguir. Vamos salvar e a gente pode executar ela aqui. Agora vamos fazer execução. Ó, execução iniciada. Que que é essa execução? Tá, ela vai iniciar um novo chat. Aqui para mim com toda a instrução lá Colocou tudo certinho, Agora ela vai fazer essa execução para mim de 5 em 5 minutos, tá bom? Isso é bacana porque a gente consegue deixar esse cara rodando de 5 em 5 minutos para fazer um check para a gente do que está acontecendo.

**[07:33]** Então ele está fazendo esse check aqui e fazendo a validação, usando lá o Prometheus, usando os logs de dentro do Kubernetes. Fazendo algumas ações lá para a gente conseguir pegar esse funcionamento. Deixa ele terminar de rodar aqui e a gente já vê o que está acontecendo. Vamos voltar aqui em automações. Eu vou desativá-la por enquanto, tá? Para ela não ficar rodando aqui e consumindo recursos. Mas enquanto isso, vamos criar as outras automações aqui. Então a gente tem um SLO Monitor. Vamos criar uma nova automação. Essa aqui é a descrição dela. Descrição não, o título dela, né? SLO Monitor. A gente aqui vai ter uma descrição dela. Então aqui a gente tem uma descrição. E aqui a gente vai ter uma lista de tarefas que ela deve fazer.

**[08:25]** Naquele mesmo esquema de várias coisas ali de tarefa. O que ela vai usar? Ela vai usar também o SRE Trash Roller. E ela vai executar personalizado de 15 em 15. Vamos colocar aqui. Vamos colocar aqui para executar de 15 em 15 minutos e criar. Vou dar um pause aqui no vídeo até ela criar e já retorno.

---

← [Ferramentas & Prática (Conectar MCP's)](../m05-resposta-a-incidentes/fc15-m05-a05-ferramentas-pratica-conectar-mcp-s.md) · [Visão Geral, End-to-End, Arquitetura](../m05-resposta-a-incidentes/fc15-m05-a07-visao-geral-end-to-end-arquitetura.md) →
