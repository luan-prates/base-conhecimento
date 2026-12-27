---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 11
titulo: "Observabilidade de Agentes pt1"
duracao: "09:36"
status: transcrita
conteudo_id: 18531
video_id: "c1cbe6e5-0905-41b3-8939-0dec161f0436"
temas: []
---

# Observabilidade de Agentes pt1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [MCP & Langfuse pt4](../m04-monitoramento-observabilidade/fc15-m04-a10-mcp-langfuse-pt4.md) · [Observabilidade de Agentes pt2](../m04-monitoramento-observabilidade/fc15-m04-a12-observabilidade-de-agentes-pt2.md) →

## Transcrição

**[00:00]** Isso aí, pessoal. Estamos de volta aqui para a nossa última parte desse módulo, onde a gente vai falar um pouco da observabilidade de Agents e de processos de LLM através do LangFuse. Então, basicamente, a nossa stack que a gente criou lá no início, a gente já subiu o LangFuse, então já temos ele aqui disponível, aquela stack de observabilidade que a gente criou. E agora a gente vai aprender aqui como ativar isso, tá? Na aula passada, eu disse que tem duas maneiras de a gente ativar o LangFuse para rodar com o OpenMUI. Quais são essas duas maneiras? Via OpenTelemetry, que eu conecto o LangFuse, conecto o OpenMUI no OpenTelemetry e o OpenTelemetry faz o export das informações para dentro do LangFuse.

**[00:53]** E via pipelines aqui dentro do LangFuse, chamadas de funções aqui dentro, tá? Sendo que a segunda é a maneira mais simples de fazer, tá bom? Então vamos focar nessa maneira mais simples, até porque a gente está usando a versão mais defasada do LangFuse, que não tem também a possibilidade de conectar via OpenTelemetry. Então usem a versão 3 superior, tá? A gente está usando a versão 2. Usem a versão 3 superior se vocês quiserem fazer o teste para fazer a conexão. do Open Web UI através do OpenTelemetry. Ok? Então, vamos lá. Primeiro passo aqui, a gente vai criar, vamos começar direto com a demo, né? Observabilidade com o NetVLM. Então, a gente vai criar uma org lá dentro do LangFuse, gerar as APIs, keys, a gente vai instalar filter dentro do Open Web UI, vai fazer uma pergunta no Open Web UI e observar os traces chegando no LangFuse e vai verificar os dois pipelines, o hotel, o tempo, essas coisas tudo, se vai chegar tudo lá.

**[01:53]** Tá bom? Vamos validar aqui, isso vai funcionar tudo legal. Vamos numa primeira parte aqui de criar a nossa org lá dentro do LangFuse. Vamos abrir aqui o LangFuse, LMStudio, Docker, opa, está aqui do lado. Vamos abrir aqui o LangFuse. Que até lindo prometeu, se vocês quiserem fazer alguns testes, tá? Mas vamos abrir aqui o nosso LangFuse. DTP, dois pontos, barra, barra, LangFuse. LangFuse. Teste. Dois pontos, 80, 80. Ok, temos o LangFuse aqui. No primeiro login, você pode criar aqui um login para você.

**[02:43]** Então, vamos chamar o Robson aqui. Robson, arroba, MBA .com. Vamos colocar uma senha aqui para a gente fazer um primeiro login na nossa ferramenta. E ele redirecionou aqui para o localhost. Não era para fazer isso, mas tudo bem. Provavelmente as configurações dele lá. Só vou fazer a entrada de novo aqui. Provavelmente as configurações dele estão com o redirect para localhost. Não deveria. Tinha que estar com o redirect para cá. Mas tudo bem. Basta você recarregar aqui que você vai conseguir já entrar na área logada. Legal? Primeira parte. Vamos criar uma organização aqui. Vamos chamar ela de MBA, ok? E aqui a gente vai ter um tracer que a gente vai chamar de Open Web, tracer não, né?

**[03:31]** Um projeto que a gente vai chamar de Open Web UI, ok? E vamos criar ele aqui agora. Ok, após o projeto criado, a gente vai fazer agora a parte aqui de gerar as APIs aqui, tá bom? Nas APIs Keys do LangFuse, ele sempre gera duas, tá? Uma que chama Secret Key e a outra que chama Public Key, esse padrão. E aqui é o host que ele vai ser chamado, tá? Vamos deixar essa tela aberta que a gente vai precisar dela ainda. Por agora, a gente vai voltar no OpenMBY, ok? Basicamente, para a gente fazer a criação aqui do nosso function, a gente vai abrir o Playground aqui, não é Playground não, a gente vai aqui em Painel de mim, vir aqui em funções, tá bom? E vamos aqui adicionar nova função.

**[04:25]** Ok, adicionar nova função. Tem a possibilidade de você importar do link também, tá? Se você quiser algum link, quer colocar um link de internet, etc, que tenha algum arquivo .python, você pode importar. Aqui a gente já tem nosso arquivo .python pronto, que eu vou disponibilizar para vocês. Aqui ele te dá até um exemplo de função. Lá no Open Web UI Functions, a gente tem aqui as várias funções que a gente pode usar. Aqui tem um catálogo aqui em algum lugar. Topic Guild, Commit, Function Library. Então aqui a gente tem um catálogo de várias funções aqui que a gente pode usar. Então a gente tem algumas possibilidades aqui. de usar algumas funções que foram criadas pela comunidade dentro do seu ambiente, ok?

**[05:15]** Só um exemplo aqui do que a capacidade da function aqui dentro. Tá bom? Então vamos deletar esse exemplo aqui e vamos pegar o que a gente criou para que se chama LengthFusePipeline. Vou colar ele aqui, ok? Basicamente, ele tem aqui algumas coisas do LengthFuse, tem aqui o import LengthFuse. Ah, tem que colocar aqui também, Aqui eu já tenho a parte de dependência, requirements na verdade. Ele tem um requirement que basicamente ele vai instalar pra gente aqui o LangFuse 3 menor que 3, né? Pra ter compatibilidade com o ambiente que a gente tá rodando. Vai importar o LangFuse aqui. vai fazer alguns filtros aqui, etc, e assim por diante.

**[06:01]** Deem uma lida no código para vocês entenderem como funciona. Mas a parte que importa para a gente é esse inlet. O inlet é tudo, quando a gente faz a chamada, manda a mensagem, ele sempre vai passar por esse inlet. Nesse inlet a gente vai conseguir pegar alguns dados que são interessantes para a gente e mandar para o LangFuse. E aqui no outlet é justamente o retorno. Basicamente, você só retorna aqui o body original para ele dar continuidade. Beleza? Então, vamos salvar essa função aqui. Confirmar. Feito isso, a gente já tem a função pronta aqui para ser usada. Quando a gente clica nessa engrenagemzinha aqui de configurações, a gente vai ter as possibilidades de informar a secret key, que está padrão.

**[06:49]** A gente vai clicar aqui em padrão. A gente tem a possibilidade de informar a public key. E aqui o host já da Langfuse 3000, que já vai pegar internamente como o Langfuse está no mesmo pod, mesmo esquema que a gente fez do MCPO, a gente já consegue chamar ele diretamente, a gente já vai verificar se é isso mesmo lá nele. Aqui a gente tem a possibilidade de inserir algumas tags e aqui algum debug, se a gente quiser ver os logs aparecendo lá dentro do OpenWebWire. Ok? Então vamos aqui pegar primeiro a Secret Key. Vamos pegar a CircuitKey, copiar ela, colar aqui dentro do LangFuse. Copiou, não? Coloque tudo. Está copiando, não? Vamos copiar aqui de maneira tradicional.

**[07:39]** Agora temos a CircuitKey aqui. Vamos pegar a PublicKey, copiar ela também e colocar aqui dentro. Aqui o LangFuse 2.3 mil. Vamos verificar lá no nosso... K8S, sei onde que o Langfuse está respondendo. Então está aqui, Langfuse 2.3000. Está respondendo nessa porta aqui. Ok? Tudo certo. Vamos voltar aqui no OpenAPI e vamos validar se está tudo certo. Vamos salvar essa configuração. Vamos ativar esse debug aqui para a gente ver ela rodando. Salva a configuração aqui. Salva a configuração. A gente vai habilitar ela, porque ela está desativada. Então, habilitou.

**[08:29]** E aqui a gente tem um global. O que é esse global? Para todos os modelos que rodam dentro do OpenMUI, todos os modelos, agents, etc., vão usar essa Langfuse aqui. Essa pipeline do Langfuse. Pipeline não, desculpa. Essa função do Langfuse. Tá bom? Então... Vamos ativar o Global, porque qualquer modelo que eu mandar mensagem, o tracing vai ser enviado lá para o Langfuse para a gente. Então vamos fazer um primeiro teste aqui, o modelo local rodando. Vamos fazer um teste, dar um oi aqui para o nosso modelo. Então, em teoria, se tudo deu certo, a gente vai ter isso aqui dentro do nosso tracing, tracers. Temos aqui o nosso oi. Então basicamente a gente consegue ver o evento de geração, que é um oi, e o generation, que é a resposta, que está aqui embaixo.

**[09:22]** Legal? Então aqui a gente tem um olá, como você está, e o meu usuário aqui, oi. Então a gente consegue ver tudo completinho aqui o que aconteceu dentro do meu, da minha chamada e de meus usuários, de todos os meus usuários.

---

← [MCP & Langfuse pt4](../m04-monitoramento-observabilidade/fc15-m04-a10-mcp-langfuse-pt4.md) · [Observabilidade de Agentes pt2](../m04-monitoramento-observabilidade/fc15-m04-a12-observabilidade-de-agentes-pt2.md) →
