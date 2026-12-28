---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 8
titulo: "MCP & Langfuse pt2"
duracao: "13:19"
status: transcrita
conteudo_id: 18509
video_id: "c7cb04e4-863d-4254-b009-76969f95075f"
temas: []
---

# MCP & Langfuse pt2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [MCP & Langfuse pt1](../m04-monitoramento-observabilidade/fc15-m04-a07-mcp-langfuse-pt1.md) · [MCP & Langfuse pt3](../m04-monitoramento-observabilidade/fc15-m04-a09-mcp-langfuse-pt3.md) →

## Transcrição

**[00:00]** Legal? Então, temos um modelo sozinho fazendo essas chamadas do LLM local. Então, basicamente, se eu pegar o modelo sozinho aqui e falar Olá, você consegue olhar meu cluster K8S e me falar quais são os serviços que temos disponíveis? Vamos lá! Coloquei uma pergunta aqui para falar do serviço que a gente tem disponível. Está pensando? Deixa eu analisar a resposta aqui. Enquanto isso aqui está rodando dentro do OpenABY. Vou desativar algumas coisas aqui. Por exemplo, ele gera aqui nomes para os chats.

**[00:48]** Só que isso vai acabar pesando o meu LLM à toa. Eu não preciso de nome para chat agora. Então vamos aqui no painel do admin. E vamos desativar aqui algumas coisas da interface. Então, geração de título, geração de modelo de prompt, prompt com geração de acompanhamento, geração de tags, eu não quero. Geração de tags, eu não quero. Geração de consultas e recuperação, também não quero. Geração de consultas web, não, também não quero. Então, eu vou desativar a geração de acompanhamento aqui, acho que vai dar pena. Prompt geração de acompanhamento. Vamos deixar todos desativados por enquanto. Porque assim eu consigo que o meu LLM responda só o que eu estou perguntando e não fique gerando prompts lá.

**[01:34]** Tá bom? Mas vamos lá. Cadê a pergunta que eu fiz? Tá aqui. Então o que ele fez? Infelizmente não consigo acessar diretamente o cluster Kubernetes. Ele já me falou que não tem como. Porque ele não tem nenhuma capacidade agêntica, capacidade de tools. para fazer as chamadas do meu serviço. Então ele me deu alguns comandos aqui de CUP CTL, como que eu posso pegar, ele me instruiu como que eu posso fazer essas informações, tá? Porém, ele não conseguiu ir lá de maneira automática e pegar isso para mim, tá? Ah, acompanhamento é essa sugestão aqui, vamos colocar lá. Acompanhamento é legal para a gente conseguir ver qual que é as possibilidades que a gente tem de... De próximas perguntas. Que ele consegue fazer isso para a gente.

**[02:19]** Legal? Então vamos ativar esse acompanhamento aqui. Porque isso aqui é interessante para a gente ver as perguntas que ele pode entregar. Geração. Pronto. Geração de acompanhamento. Opa. Modelos. Geração de acompanhamento. Tá ativo. Só esse aqui. Vamos lá. Salvo. Então temos a geração de acompanhamento ativa. Legal? Então a gente viu aqui que o modelo não consegue recuperar. Ele vai te sugerir. Vai te mostrar como que você pode fazer isso. mas ele não vai conseguir fazer de fato para você. Então, primeiro passo. A gente já tem o MCPO lá de pé. Então, vamos tentar fazer a configuração desse MCPO. Vocês vão vir aqui em painel do admin, configurações, agora a gente vai vir aqui dentro de integrações e a gente vai adicionar um OpenAPI aqui, que é basicamente a nossa capacidade de criar tools, tá bom?

**[03:20]** Então a gente vai criar aqui uma ferramenta de k8s - Prometheus, ok? E a gente tem um lock lá ainda de quebra. Então aqui ele vai criar esse ID automático, a gente vai dar uma descrição para ele aqui, k8s - Prometheus - MCP. Prometheus é com H, tem um Hzinho aqui. Ok, K8s Prometheus MCP. Então, RL base aqui, verificar a conexão, vamos pegar o RL base. Basicamente, como ele está rodando no mesmo serviço, a gente vai pegar aqui a mesma estrutura de URL que a gente tem. Deixa eu procurar uma aqui, que basicamente, vamos olhar aqui dentro, não é aqui, dentro aqui do iTerm.

**[04:15]** Vamos abrir aqui nosso cluster e a gente vai no nosso service. A gente tem aqui o nosso MCP. Então vai ser http://mcp. Ele está rodando dentro do mesmo pod, então a gente nem tem necessidade de colocar o nome do namespace. Porém, vamos ver se a gente consegue... Colocar aqui o nome do namespace para vocês. Deixa eu só achar aqui certinho onde que tá. Beleza, encontrei aqui. Então, basicamente, é mcp 2.8000, que é a porta que ele está rodando lá, tá bom?

**[05:07]** E aqui embaixo ele vai usar na URL um openapi.json, que é o padrão. Então ele vai fazer as chamadas para essa URL aqui. Legal? Então, se a gente vier aqui dentro do nosso cluster, a gente vai ver que o MCP está rodando na porta 8000. Então basicamente é isso, é simples fazer a chamada. Como eu estou dentro do mesmo namespace, está tudo dentro do mesmo lugar, ele vai fazer só uma chamada lateral, a gente pode usar esse MCP 2.8000. Beleza? Vai funcionar. Porém, se você estiver dentro de outro namespace, a gente pode colocar a URL mais completa. Essa é a URL interna dele. Então vai ser mcp.openweby, que é basicamente o namespace que ele está, .srv, que é de serviço, .cluster, .local, que ele está chamando de cluster local.

**[06:03]** Beleza? 2.8000. É a mesma coisa daquela parte pequena. Se a gente testar a conexão aqui, ela vai dar falha. Será que eu digitei alguma coisa errada? É S, aqui, digitei errado, é SVC. SVC, cluster.local. Então, a gente consegue fazer a conexão bem-sucedida do mesmo jeito, tá? Só que ele vai fazer a chamada aqui. Não importa a maneira, tá, gente? Isso aqui não muda nada, tá? Somente se você tiver um pod separado, tiver algumas restrições dentro do cluster, que você tem que colocar isso, que você pode colocar. Como a gente está dentro do mesmo namespace, vamos manter a URL curtinha aqui, que a gente consegue validar, tá bom? Aqui a gente tem algumas opções de acesso, a gente consegue mandar um token de acesso. A gente consegue mandar a sessão do usuário, a gente consegue mandar um OAuth, A gente tem várias possibilidades aqui para fazer autenticação. No nosso caso aqui, Vamos colocar nenhum. Só para a gente que não tem autenticação nenhuma.

**[06:58]** E aqui a gente pode inserir alguns cabeçalhos personalizados, inclusive com variáveis de ambiente do sistema. Se vocês forem na documentação do OpenWebWire, lá você consegue ver quais são essas variáveis de ambiente que vocês podem usar nesse envio de token. Então vamos salvar esse cara aqui. Tá salvo. Basicamente agora a gente consegue já usá-lo. Então, se a gente vier aqui no OpenWebUI, aqui no modelo do Queen, espero que não dê errado, né? Demonstração assim sempre dá errado. Então, vamos lá. K8S prometeu-se perguntar quais são meus pods dentro do namespace do OpenWebUI.

**[07:47]** Então, a partir desse momento, estou com a ferramenta ativada aqui. Eu não mostrei, né? Deixa eu mostrar. A gente tem aqui ferramentas, tá? E a gente tem a capacidade aqui da ferramenta que eu acabei de criar. K8S Prometheus. Então, se eu fizer essa pergunta, eu já tenho uma ferramenta habilitada. Vou mandar. E, basicamente, ele está pensando aqui o que ele deve fazer. Deixa ele terminar de pensar. Nesse momento eu estou enviando a capacidade da ferramenta já lá para o meu LLM, então ela já tem reconhecimento de que ela tem a possibilidade de fazer aquela chamada. E acabou de dar um erro. Vamos descobrir aqui o porquê. Ele não fez a chamada da ferramenta. Pode ser que... Chamada de função. Normalmente isso aqui tem que estar como nativo. Vamos fazer uma nova chamada?

**[08:37]** Vamos fazer aqui. De novo. Mesmo prompt. Vamos colocar esse aqui e vamos mandar esse cara. Pensando. Está aqui rodando. E provavelmente eu acho que não vai conseguir chamar de novo, hein, gente? A demonstração dando problema aí. Então vamos aqui descobrir o que está acontecendo para ele não conseguir chamar essa sua. Isso aqui não era para ter dado erro, não. Mas vamos dar uma investigada aqui. Vamos pegar essa URL aqui. Lembra que a gente criou o ingress lá no começo, quando a gente fez a stack?

**[09:27]** Vamos tentar chamar aqui o HTTP MCPO 8000 OpenAI. Ah, beleza. Não temos um roteamento aqui. Porém, a URL está incorreta aqui. A gente tem que colocar a URL do ingress para a gente fazer alguns testes. Então, mcpo.test, que é o nosso URL aqui local. Todas as portas são 8080. Então, mcpo.test:8080, openapi.json. Temos aqui um retorno do OpenAI. Ok. Automatization API from MCP2 esquemas. A gente tem aqui os esquemas Kubernetes, Prometheus e Lock. Ah, bacana. Então, faltou uma parte aqui, porque ele está disponibilizando essas ferramentas. Temos essas ferramentas aqui para usar. Porém, faltou isso aqui, ó.

**[10:17]** Barra Kubernetes barra OpenAPI.json. Aí a gente vai ter acesso às tools. Então, eu tinha feito a configuração errada. Vamos refazer essa configuração. Então, vamos olhar aqui. Tem como trocar o nome? Tem. Então, vamos lá. Kubernetes. Então, a gente agora começa a ter os MCPs separadinhos para o Kubernetes, não todos juntos mais, porque ele dá essa possibilidade. Então, temos o Kubernetes aqui. Vamos fazer aqui o MCPO 2.8000, MCPO 2.8000, barra Kubernetes, barra OpenAPI.json. Vamos salvar aqui agora, mesmo esquema. Ok, salvo com sucesso. Agora a gente tem a ferramenta Kubernetes ativa aqui.

**[11:04]** Vamos ver só o nome dela aqui, tudo certinho, ID opcional. Ok, vamos lá de novo no nosso chat. Sempre lembrem de manter a chamada de função nativa, porque o próprio LLM vai definir quem quer chamar e qual vai ser o loop dessa chamada. No modo padrão, funciona como uma gama mais ampla de modelos, chamado de as ferramentas uma vez antes da execução. Ou seja, com o modo nativo, ele consegue fazer um loop, O próprio LLM consegue fazer um loop de chamadas ali. O modo nativo aproveita os recursos integrados de chamadas de ferramenta do modelo, mas exige que o modelo suporte o recurso internamente.

**[11:52]** Inerentemente. Falei errado. Mas é isso. Então usem o modo nativo porque ele vai ter a possibilidade. Vamos tentar fazer um teste aqui no padrão para mostrar para vocês. Vamos lá. Vamos pegar a mesma pergunta. Que eu fiz. Copiar ela aqui. Vamos criar um novo shot. Colocar a pergunta. E ativar agora a ferramenta nossa que vai chamar Kubernetes. Ok? E fazer a chamada. Vamos lá. Cruzei os dedos e foi. Então agora o modelo está pensando. O processamento. Já conseguiu chamar a origem. Ele tem aqui uma origem. A origem a gente pode criar. Ele conseguiu fazer. Namespace, Open Web UI. E aqui tem todos os resultados do namespace. Olha que legal.

**[12:40]** A gente consegue saber tudo que tem dentro do nosso namespace. Legal? Então, olha, dentro do namespace, Open Web UI, os pods identificados são. E aqui tem toda a listinha. Colocou, inclusive, uma referência lá da minha chamada. Legal? Então, o que ele fez? Eu fiz uma pergunta. O próprio Open Web UI, por trás, fez a chamada, tá? Lá dentro do... O próprio OpenBI orquestrou essa chamada e fez lá dentro das tools. Conseguiu definir que é essa tool que eu iria usar. Legal?

---

← [MCP & Langfuse pt1](../m04-monitoramento-observabilidade/fc15-m04-a07-mcp-langfuse-pt1.md) · [MCP & Langfuse pt3](../m04-monitoramento-observabilidade/fc15-m04-a09-mcp-langfuse-pt3.md) →
