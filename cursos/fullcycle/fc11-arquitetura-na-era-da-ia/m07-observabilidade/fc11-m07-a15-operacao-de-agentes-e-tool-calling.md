---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 15
titulo: "Operação de agentes e tool calling"
duracao: "06:13"
status: transcrita
conteudo_id: 18762
video_id: "60941b1c-4d8d-43ca-8f84-8c155b51c1d5"
temas: []
---

# Operação de agentes e tool calling

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Aplicando limites simples por tenant, feature e modelo](../m07-observabilidade/fc11-m07-a14-aplicando-limites-simples-por-tenant-feature-e.md) · [Checklist de produção para observabilidade com IA](../m07-observabilidade/fc11-m07-a16-checklist-de-producao-para-observabilidade-com-ia.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior, a gente saiu da observabilidade passiva e a gente começou a aplicar governança operacional, ou seja, a gente não fica mais apenas olhando tokens, custo, modelo e latência, e a gente começa a transformar esses sinais em políticas, ou seja, modelo permitido, limite de saída, budget por tenant, budget por feature, bloqueio controlado e... Quando qualquer coisa acontece que a gente consegue fazer bloqueios quando alguma regra é violada, né? Agora, eu quero ampliar um pouquinho mais essa conversa para um outro tipo de arquitetura com IA, tá? Que são aplicações com tool calling e agentes. Por quê? Até aqui, o nosso laboratório principal foi um de RAG, certo?

**[00:46]** E isso fez sentido porque RAG tem várias etapas observáveis, como query planner, retrieval, re-ranking, a geração, fontes, recusa e tudo mais. Só que a mesma lógica, ela vale para outros sistemas com IA. Então, quando a aplicação usa tool calling, por exemplo, a LLM não está apenas respondendo a um texto. Ela pode decidir em chamar uma ferramenta. Essa ferramenta pode consultar uma API, buscar um pedido, abrir um ticket, consultar um banco, disparar um workflow ou executar alguma ação controlada ali pelo sistema. Então, a observabilidade precisa mostrar mais do que a chamada de um modelo. Ela precisa mostrar qual ferramenta foi chamada, quanto tempo essa chamada para essas ferramentas acabou demorando, se ela respondeu com sucesso, se deu timeout, se houve algum retry, se o payload era grande demais, se a resposta...

**[01:40]** da ferramenta foi usada na resposta final e se aquela ferramenta realmente deveria ter sido chamada naquele contexto. E isso é importante porque quando uma tool calling no final das contas acaba dando errado, o problema pode estar em lugares diferentes. Ele pode estar, por exemplo, no modelo que você escolheu, a ferramenta errada, pode estar no esquema da ferramenta, pode estar na API que foi chamada, pode estar na parte de permissão, na parte que está da timeout para a gente, ou até mesmo no retorno das informações que são trazidas ali pela ferramenta. Então, cada vez essas coisas começam a ficar mais complicadas e sem trace, tudo isso aí vira novamente aquela caixa preta que a gente falou.

**[02:26]** E em agentes, esse problema, ele cresce ainda mais. Por quê? Porque um agente normalmente não executa apenas uma etapa. Ele pode planejar, chamar a ferramenta, observar o resultado, decidir o próximo passo, chamar outra ferramenta, revisar o estado e continuar até chegar numa resposta ou numa ação final. Então, para operar agentes, a gente precisa observar também o quê? O loop. Quantos passos o agente executou? Quais foram as ferramentas chamadas? Alguma ferramenta falhou? Houve retry? O agente repetiu a mesma ação várias vezes? Ele parou por alguma condição clara ou apenas atingiu um limite? O custo total ficou concentrado em qual etapa? A maior latência veio do modelo ou das ferramentas externas?

**[03:14]** Essas perguntas são arquiteturais, porque um agente sem limite pode entrar num loop, um agente sem observabilidade pode gastar muito sem ninguém perceber, e um agente sem rastreabilidade pode tomar decisões difíceis de a gente conseguir explicar. Então, isso aí acaba impactando completamente as coisas. Então, aqui entra uma separação muito importante. Observar a gente não significa registrar raciocínio interno sensível do modelo. A gente não precisa e muitas vezes a gente não deve... Tentar capturar tudo que parece, vamos dizer assim, pensamento do modelo. O que a gente precisa capturar são os eventos operacionais. Etapa iniciada, ferramenta escolhida, ferramenta executada, tempo de execução, erro, retry, status, número de passos, custo acumulado, condição de parada e o resultado final.

**[04:08]** Ou seja, não é sobre expor a cadeia de pensamento. É sobre auditar o comportamento do sistema. Se a aplicação tem um agente que chama ferramentas, os spans podem representar algo como agent.run, agent.step, tool.call, tool.result e model.call. Cada um desses spans pode carregar atributos seguros, como o nome da ferramenta, duração, status, o número da tentativa, o tipo de erro, tokens usados e o custo estimado. Então, a governança também precisa entrar aqui. Então, você pode ter um limite máximo de passos por execução, um limite de retries por ferramenta, um timeout por tool call, um allow list de ferramentas por feature.

**[04:58]** Ferramentas que só podem rodar em determinados tenants, ferramentas que exigem confirmação humana antes de executar uma ação irreversível. Então, quando a gente fala de observabilidade em agentes, a ideia não é apenas ver o que aconteceu, é também garantir que o agente opere dentro de limites para a gente muito claros. E esse é o ponto que conecta tudo que a gente está vendo nesse módulo. A observabilidade mostra o caminho, a governança define os limites e a arquitetura precisa garantir que essas duas coisas estejam presentes antes de colocar um fluxo de IA ali em produção. E no nosso projeto a gente usou um reg como laboratório. Mas numa aplicação com tool calling ou agentes, você deve aplicar o mesmo raciocínio. Criar traces para os fluxos, spans para as etapas importantes, os atributos seguros para a investigação, as métricas de custo e latência, a política para impedir o comportamento fora do esperado.

**[05:55]** Então, a mensagem principal dessa aula é... Quanto mais autonomia a IA ganha dentro da aplicação, mais observável e, entre aspas, governado o fluxo ele precisa ser. Fechou? Então, vamos nessa.

---

← [Aplicando limites simples por tenant, feature e modelo](../m07-observabilidade/fc11-m07-a14-aplicando-limites-simples-por-tenant-feature-e.md) · [Checklist de produção para observabilidade com IA](../m07-observabilidade/fc11-m07-a16-checklist-de-producao-para-observabilidade-com-ia.md) →
