---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Produção e Segurança"
aula: 4
titulo: "LAB: Deploy e Gateway parte 1"
duracao: "11:34"
status: transcrita
conteudo_id: 18609
video_id: "e90ef6b2-7df9-45e3-8b1f-f1b08d9fb299"
temas: []
---

# LAB: Deploy e Gateway parte 1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Produção e Segurança](fc16-m05-producao-e-seguranca.md)

← [Docker MCP Toolkit](../m05-producao-e-seguranca/fc16-m05-a03-docker-mcp-toolkit.md) · [LAB: Deploy e Gateway parte 2](../m05-producao-e-seguranca/fc16-m05-a05-lab-deploy-e-gateway-parte-2.md) →

## Resumo da plataforma

### Topologia de produção do laboratório
A topologia mínima de produção coloca o servidor MCP atrás do Docker MCP Gateway e adiciona a trilha de telemetria com OTel Collector, Prometheus, Tempo e Grafana. Essa composição existe para separar backend e internet, aplicar políticas na borda e produzir evidências observáveis do comportamento do sistema. Retomando o servidor MCP já construído anteriormente, ele continua sendo o mesmo serviço; a mudança nova é o caminho operacional pelo qual ele passa a ser exposto e auditado.

### Produção como evidência, não como intenção
Produção deixa de ser “o processo sobe” e passa a ser “o sistema prova propriedades operacionais sob teste”. As evidências centrais aqui são objetivas: `whoami` retorna um usuário não privilegiado, o gateway responde `429` sob carga, métricas não ficam expostas publicamente, o handshake MCP funciona ponta a ponta e hosts inválidos são bloqueados por DNS Rebind protection. Esse modelo importa porque segurança operacional só é confiável quando pode ser confirmada por comando, resposta HTTP ou telemetria.

### Pré-requisitos operacionais do lab
Antes de subir a topologia, o ambiente precisa eliminar causas triviais de falha: Docker Desktop e Docker Compose funcionando, porta `8080` livre, diretório correto do projeto e utilitários como `curl` e `jq` instalados. Esses checks não são burocracia; eles reduzem falsos negativos durante os testes e evitam gastar tempo depurando infraestrutura em vez de validar o comportamento do deploy. Quando um pré-requisito falha, a correção deve acontecer antes da execução do restante do fluxo.

### Subida e leitura do estado da arquitetura
O primeiro check operacional é `docker compose ps`, porque a topologia precisa atingir um estado estável antes de qualquer validação funcional. Esse comando confirma se MCP Financeiro, Gateway e componentes de telemetria estão de pé e ajuda a separar falha de boot de falha de roteamento. Se o problema estiver no serviço MCP, a investigação começa nos logs do backend; se estiver na borda de IA, o foco muda para o Gateway.

### Auditoria de usuário non-root
O Dockerfile de produção precisa materializar privilégio mínimo no runtime, e a prova prática disso é o container executar como usuário `app`, não como `root`. O check `docker exec mcp-financeiro whoami` deve retornar `app`; qualquer outro resultado invalida a premissa de isolamento esperada. Retomando a execução non-root já vista antes, o avanço aqui é tratá-la como evidência auditável de prontidão, e não como detalhe de configuração.

### Tool allowlist no gateway
O `mcp-catalog.yaml` define exatamente quais servidores, rotas e tools o gateway pode expor, transformando a borda em um filtro declarativo de capacidades. Sem essa allowlist, um cliente JSON-RPC com bug ou comportamento indevido pode enumerar e alcançar funções internas que jamais deveriam estar publicamente acessíveis. O ponto novo não é a existência da allowlist, já conhecida, mas a validação operacional dela por teste e por logs do gateway.

### Secrets na borda e isolamento de runtime
Chaves de LLM e credenciais transacionais não devem circular livremente no ambiente downstream do container quando o backend não precisa conhecê-las diretamente. O gateway concentra esse acesso na borda e reduz o espalhamento de segredos, o que pode ser verificado com inspeções simples como `env` dentro do container. A consequência prática é clara: se um segredo aparece onde não deveria, o problema não é teórico, é um vazamento operacional concreto.

### Streamable HTTP e handshake ponta a ponta
Ao sair de STDIO e entrar em HTTP, o servidor MCP passa a depender de proxy, cabeçalhos, roteamento e contrato de transporte para continuar funcional em produção. O handshake via Streamable HTTP é a prova mínima de que a infraestrutura inteira, e não apenas o processo local, consegue entregar o protocolo corretamente. Se a inicialização falhar, a investigação deve mirar protocolo, proxy e `Host` header antes de culpar a lógica da tool.

### Smoke test com `set -e -o pipefail`
O smoke test valida o caminho crítico mínimo do deploy: gateway, proteção de métricas, handshake MCP, `tools/list`, `tools/call` em sucesso, `tools/call` com erro controlado e burst final de requisições. O uso de `set -e -o pipefail` faz o script abortar na primeira falha real, preservando a causa original do erro e encurtando o diagnóstico. Esse desenho é importante porque um teste de prontidão não deve mascarar falhas em etapas anteriores nem continuar executando sobre um estado já inválido.

### Burst de requisições como evidência de rate limit
O burst final não existe para medir performance geral; ele existe para provar que a borda reage corretamente sob pressão e devolve `429` quando o limite configurado é atingido. Essa resposta é uma evidência operacional de que o rate limit está ativo e de que ataques de enumeração ou abuso não chegam livremente ao backend. Se o burst não produzir o comportamento esperado, a falha está na política de borda, não na business logic da tool.

### DNS Rebind protection
DNS Rebind protection impede que um host aparentemente legítimo seja resolvido de forma maliciosa para alcançar destinos indevidos através da borda. No contexto do laboratório, a validação não é conceitual: hosts inválidos precisam ser bloqueados de forma observável. Isso importa porque, em um gateway exposto, confiar apenas no nome solicitado sem validar a política de host abre espaço para desvio de tráfego e quebra do perímetro esperado.

### Telemetria com OTel Collector, Tempo e Grafana
A telemetria do fluxo conecta execução funcional e rastreabilidade operacional por meio de spans, traces e visualização centralizada. Quando o smoke test roda, cada etapa relevante pode aparecer no Grafana e no Tempo, permitindo enxergar o caminho de execução e localizar rapidamente o ponto de falha. Retomando a observabilidade já conhecida, a camada nova aqui é usá-la como prova de deploy saudável e como mecanismo imediato de troubleshooting.

### Interpretação de falhas
A leitura correta do ponto de quebra acelera a correção: falha em métricas aponta para a borda, falha em `initialize` sugere problema de proxy ou cabeçalho, falha em `tools/call` concentra a análise na tool, e falha no burst desloca o foco para rate limit. Esse encadeamento transforma o laboratório em checklist executável, não em tentativa e erro. Um deploy pronto para produção é aquele em que cada falha possível já tem um ponto inicial claro de investigação.

## Transcrição

**[00:01]** Pessoal, vamos para mais um laboratório. Então, olha só. A primeira coisa que você precisa entender é que nós estamos aqui não apenas para fazer deploy, tá? Nós estamos aqui para construir uma borda de API profissional. Então, muita gente acha que para a produção é dar um Docker build, abrir a porta e torcer para o melhor, né? Cruzar os dedos. Mas quando você expõe o servidor MCP, que tem acesso ao banco de dados, Chaves de autenticação, PNI, contêiner solto na rede, é um convite para o desastre, pessoal. Nós vamos tratar a produção como um conjunto de decisões arquiteturais. Nós vamos pegar o nosso servidor MCP e orquestrá-lo através de uma borda inteligente, que é o Docker MCP Gateway.

**[00:49]** O seu back-end não conversa mais direto com a internet. É o Gateway que vai fazer o papel de leão de chácara. Ele bloqueia acessos indevidos via to-allow list. Isola as suas credenciais e despacha toda a telemetria da operação para os coletores. E nós não vamos ficar na teoria. Por exemplo, se um tech lead perguntar, isso é seguro de verdade? Eu não vou responder, acho que sim. Nós vamos rodar scripts provando que o usuário do container é non-root, ele não é um usuário root, em outras palavras, que as chaves não vazam. E que ataques de enumeração morrem na borda, tá? Muito antes de encostar no seu código. Então, guarde essa frase.

**[01:36]** Produção não é sobre fazer o código rodar. É sobre fazer o código rodar com isolamento, controle e evidências operacionais. Então, pensando aqui nas etapas, olha. A primeira é o setup e o Dockerfile non-root, tá? A palavra importante aqui é auditar. O arquivo precisa garantir privilégios mínimos, tá bom? A segunda é o To Allow List. O MCP Gateway atua como leão de chácara de ar. Ele diz quais rotas, tools e permissões o seu servidor pode expor para os clientes de LLM. Então, você configura o mcp-catalog e valida, tá?

**[02:22]** Agora, a terceira estação foca no Secrets Management. Então, passar API Key em um ambiente aberto de contêiner é perigoso. Então, o MCP Gateway ajuda a gerir e isolar esses segredos no runtime exposto. E a quarta estação consolida o transporte end-to-end e a telemetria. Então, olha só, o Handshake MCP via Streamable HTTP garante que o produto se comunica ponta a ponta. End-to-end. E ao injetarmos o erro intencional, a observabilidade prova que o caos é rastreado e resolvido instantaneamente no Grafana. Bem, então a pergunta que move esse laboratório é, eu sei construir um servidor MCP, eu sei rodar MCP Dev, mas como isso vai para a produção em escala?

**[03:18]** Em desenvolvimento local, o foco é, a ferramenta funciona? Em produção, a pergunta vira. Consigo operar isso com segurança, controle de tools e rastreabilidade? A gente não está trocando o servidor MCP do módulo 3, pessoal, por outra coisa. O servidor continua sendo o mesmo. O que muda é que agora ele passa a rodar através de um gateway específico para IA, que é o Docker MCP Gateway. Então o laboratório organiza essas cinco práticas auditáveis. A primeira é usuário no root no container, para evitar que processos comprometidos façam estragos no host. A segunda é o True Allow List. Uma True MCP pode disparar LLM, banco ou API externa. Expor tudo é um risco enorme. A regra deve autorizar explicitamente o que passa. A terceira é Secrets Management, ou seja, isolar chaves críticas. A quarta é o MCP Handshake End-to-End, ou seja, provar que o streamable HTTP cruza a infraestrutura e entrega o contrato do protocolo.

**[04:18]** E a quinta é a telemetria hotel, que no final do dia, pessoal, a gente vai fazer junto com a quarta. Ou seja, porque se quebrar, você não quer procurar logs em texto no terminal, quer ver o trace ID vermelho no dashboard. Então, de novo, aqui não estamos falando de recomendações, estamos falando de evidências verificáveis. Ou o container roda como usuário não privilegiado ou não roda. Ou o gateway devolve 429 sob carga ou não. Ou as métricas estão isoladas da internet ou não. Ou o handshake MCP continua funcionando para ponto ou não. Ou a proteção contra DNS Rebind bloqueia hosts inválidos ou não. Ou seja, repare que todas as evidências podem ser comprovadas por comandos, respostas HTTP ou comportamento observável.

**[05:09]** Essa é a diferença entre dizer que algo está seguro e demonstrar que está seguro. Então, ao longo do laboratório, nós vamos validar cada uma dessas evidências individualmente. Então, guarde essa ideia simples, pessoal. Em produção, segurança não é uma opinião, é uma evidência. Tem pré-requisitos. Então, o objetivo desse slide não é ensinar Docker, pessoal, nem rede, ou menos ferramentas. É eliminar causas comuns de erro antes da execução. Primeiro, confirme que o Docker Desktop e o Docker Compose estão funcionando. Depois, verifique se as portas necessárias estão livres, principalmente a 8080 usada pelo Gateway. Em seguida, confirme que você está no diretório correto do laboratório. E, por fim, valide que as ferramentas de apoio estão instaladas, especialmente o Curl e o JQ, que a gente vai usar durante os testes.

**[06:03]** Se algumas dessas verificações falharem, vale resolver agora. É muito fácil corrigir o ambiente nesse momento do que interromper o laboratório no meio da execução. Então é, menos tempo debugando infraestrutura, mais tempo validando as evidências do laboratório, tá, galera? Bem, a etapa zero. Subimos a pequena topologia de produção. MCP financeiro, MCP Gateway, Hotel Collector, Prometheus, Tempo e Grafana. Vocês vão ver que tem alguns termos que estão aqui, Pessoal, que são termos de mercado. Sugiro vocês darem uma pausa aqui, façam uma pesquisa rápida, só para vocês contextualizarem, mas não precisam se preocupar. O código está pronto, ele está rodando, vocês vão ter pontos específicos que vocês precisam editar no laboratório, que o objetivo aqui não é ensinar essas ferramentas, é você saber que elas existem e como usá-las, tá? No final é isso.

**[06:53]** Então, o primeiro check é doc.compose.ps, tá? E preste atenção que o estado da arquitetura tem que estar estável, tá? A comunicação é feita via HTTP, a borda agora entende os pacotes do MCP. No anterior, lembra, a gente estava usando STDIO, fica a dica aqui, tá? Se o problema for boot, olhe os logs do MCP Financeiro. Se for na orquestração de IA, olhe o MCP Gateway. A etapa 1 garante que você entenda o conceito de menor privilégio. O Dockerfile cria o usuário e executa a user app. E a auditoria ao vivo acontece via docker exec mcp financeiro whoin. Que precisa... Who am I? Desculpa, pessoal. Que precisa retornar app.

**[07:41]** Para a Tech Lead, esse tipo de validação é a referência oficial. Dockerfile de produção não define só build, define fronteira de segurança. Na etapa 2, agora chegamos a uma das maiores inovações de usar o Docker MCP Gator, que é gerenciar as ferramentas da borda. Através do mcp-catalog.ialm, nós instruímos o gateway sobre exatamente quais servidores e quais rotas ele vai orquestrar. Sem a low-list, qualquer cliente conectado via JSON-RPC tem total capacidade de explorar o catálogo inteiro do seu backend. Com ele, um bug de cliente não expõe todas as suas funções internas de IA. A gente não decora o IAM, tá, pessoal? A gente usa o teste para provar. E os logs mostram se o to-alone list está sendo respeitado.

**[08:32]** A etapa 3, pessoal, é importante a gente ter foco aqui com o seguinte. Em segurança defensiva, credenciais abertas são... bombas relógio. Em MCP, não lidamos com as chaves de LLM APIs transacionais. O objetivo aqui é isolar. As variáveis sensíveis, como a API que dá Antropic, que eu tenho usado somente aqui, que eu sugiro que vocês façam isso, elas não ficam soltas. Elas devem estar no local apropriado. E o Gateway ajuda a orquestrar o acesso sem vazar tudo no ambiente de container downstream, se não for necessário. Nessa métrica, a gente garante que executar um simples ENV no container não espalha os segredos de arquitetura por toda parte. Agora chegamos ao teste fim a fim. Até aqui validamos componentes isolados.

**[09:21]** Container, gateway, rate limit, proteção de métricas. Agora precisamos provar que o sistema continua funcionando depois de todas as camadas. O smoke test existe para isso. Ele não tenta validar todas as funcionalidades. Ele valida o caminho crítico mínimo da aplicação. O teste roda. O teste roda via o seguinte comando, Bash testes barra smoke.sh. Repara na sequência. Primeiro o Gator, depois a proteção de métricas, depois o Handshake MCP, depois o tools barra list, depois o tools barra call e cenário de sucesso, depois o tools barra call e cenário de erro controlado. E por fim, um burst de requisições para validar o comportamento sob pressão. Cada etapa depende de deterioro. Por isso, o script usa set -e -o pipefail.

**[10:11]** Na primeira falha, ele para imediatamente. Isso reduz muito o tempo de diagnóstico. Se falhar em métricas, eu investigo o getter. Se falhar em initialize, eu investigo o proxy, protocolo e host header. Se falhar em tools barra call, eu investigo a tool. Se falhar no burst, eu investigo o rate limit. O esperado é simples, tá, pessoal? Sete validações concluídas com sucesso. E existe um bônus interessante. Cada execução gera spans que aparecem no Grafana a tempo. Isso conecta a validação funcional com a observabilidade. Você não apenas sabe o que o fluxo executou, você consegue enxergar o caminho de execução. E aqui acontece a primeira mudança de modelo mental da aula. Antes o MCP rodava totalmente via STDIO. Agora ele roda em HTTP, através de um Gator, com rate limit, isolamento de métricas e observabilidade.

**[11:01]** Isso introduz preocupações reais de produção. Rede, proxy, cabeçalhos, status codes, telemetria. Então, guarda essa ideia. Smoke test bom não tenta provar tudo. Ele prova o suficiente para impedir deploy às cegas. Então, pessoal, aqui é quando o nosso laboratório vira exercício. Vocês vão ler isso aqui. Eu vou dar pausa aqui no vídeo e eu continuo depois. Eu volto aqui para a gente repassar o laboratório.

---

← [Docker MCP Toolkit](../m05-producao-e-seguranca/fc16-m05-a03-docker-mcp-toolkit.md) · [LAB: Deploy e Gateway parte 2](../m05-producao-e-seguranca/fc16-m05-a05-lab-deploy-e-gateway-parte-2.md) →
