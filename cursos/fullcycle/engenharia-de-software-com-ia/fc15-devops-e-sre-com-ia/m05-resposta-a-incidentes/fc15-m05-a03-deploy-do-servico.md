---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 3
titulo: "Deploy do Serviço"
duracao: "11:56"
status: transcrita
conteudo_id: 18512
video_id: "a5d401d7-c3f1-407a-bf3e-5266b11fee26"
temas: []
---

# Deploy do Serviço

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Agente de Troubleshooting Operacional](../m05-resposta-a-incidentes/fc15-m05-a02-agente-de-troubleshooting-operacional.md) · [Ferramentas & Prática](../m05-resposta-a-incidentes/fc15-m05-a04-ferramentas-pratica.md) →

## Transcrição

**[00:00]** Então, vamos começar aqui com o nosso deploy do serviço. Vou pegar aqui, vamos no repositório do nosso App API, já está aqui. Ok? A gente tem aqui um deployment, eu já tenho aqui o manifesto dele criado. Esse manifesto eu vou disponibilizar para vocês aí, para vocês conseguirem fazer isso também. Então, temos aqui o nosso manifesto criado. O que a gente vai ter? A gente está adicionando aqui algumas coisas, que é uma imagem de policy aqui, está com o Never. Antes, na verdade, esse mal de policy aqui já estava com o never, só que a gente tirou um security context aqui. Colocamos aqui algumas variáveis de ambiente, como, por exemplo, o app name, o app env aqui. Ajustamos aqui os requests. O service aqui continua praticamente a mesma coisa. Então, vamos salvar esse cara aqui para a gente fazer o ajuste dele.

**[00:57]** Vamos também adicionar aqui a parte do alert -rules, que é um arquivo. Vou puxar ele aqui. Vamos criar ele aqui, na verdade. Ele se chama alert -rules e esse arquivo será consumido pelo Prometheus, tá bom? alert -rules .imo. Tá aqui. Vamos copiar o conteúdo dele que a gente tem aqui embaixo. Será disponibilizado para vocês também. E aqui a gente tem alguns alert roads que a gente vai aplicar lá dentro do nosso Kubernetes, do nosso serviço. Dentro do nosso cluster lá dentro. Ok? Vamos lá. Git checkout -b. Add. Ajuste. Deployment. Mais.

**[01:49]** End, né? Vou colocar end. alert roles, ok? Então git add ponto, git commit menos m, ajuste deployment mais alert roles. Vamos dar um git branch aqui pra gente pegar o nome certinho da branch, copiar ele, ok? Dar um git push origem da branch. Feito isso, vamos aqui no nosso no nosso código, olhar aqui as brands que foram criadas, inclusive já até cliquei sem querer aqui na brand, vamos aqui, brands criadas, a gente já tem aqui o ajuste deployment, vamos aqui no pull request, vamos criar um novo pull request.

**[02:46]** A gente vai pegar esse ajuste deployment e a last worlds, vamos criar aqui um pull request. Ok, pelo request criado, deixa a parte aqui rodar de verificação lá do verificação de segurança, né? Que é o nosso spec plan de segurança. Vai verificar aqui o auto -abstrumentation também, que é aquelas validações que a gente colocou lá. Enquanto isso, vamos dar uma olhada aqui no nosso cluster. Deixa eu dar uma verificada aqui. Está aqui no nosso iTerm, o nosso cluster. Aqui em cima, na aba de K9S, temos aqui os nossos serviços sendo executados. Vamos voltar aqui na nossa interface para ver. Já fez aqui o comentário de segurança, tudo certinho. Vamos fazer o pull request aqui.

**[03:36]** Pull request não, vamos fazer o merge aqui para a main do nosso pull. Feito, a gente vai iniciar aqui o deploy. Vou dar um pause aqui no vídeo até esse deploy ser feito. Assim que estiver pronto lá dentro do nosso cluster, eu volto aqui para dar continuidade com vocês. Ok, estou de volta aqui. Deploy concluído. A gente pode entrar aqui no deploy. Conseguimos ver aqui que ele aplicou tudo certinho lá dentro. Aplicou aqui o que a gente queria do MBA App Alerts. A gente conseguiu aplicar aqui. A gente conseguiu aplicar também o nosso deploy novo aqui. O service. Tudo certinho aqui. Vamos aqui no Kubernetes.

**[04:25]** A gente no K9S, a gente consegue ver que os pods acabaram de iniciar aqui, estão up e funcionando normalmente aqui com o health check bem certinho. Legal? Então, ok. Agora nós vamos para a segunda parte. Vamos atualizar o nosso serviço do MCP do Kubernetes. Legal? Então, hoje nosso MCP do Kubernetes... o nosso servidor de MCP Kubernetes, ele simplesmente faz consultas. Está até aberto aqui já. Então, a gente tem aquele YAML do Kubernetes, esse serviço aqui consegue somente fazer consultas lá dentro do Kubernetes. Então, a gente vai alterar esse serviço e colocar um outro servidor, um outro MCP Kubernetes, um STDIU Kubernetes.

**[05:18]** que a gente consegue, além de fazer consultas, a gente consegue também fazer rollouts, fazer operações de write dentro do servidor, tá bom? Dentro do servidor Kubernetes. Então, dessa maneira a gente consegue ter mais facilidade de pedir para um pod reiniciar, para um pod escalar, tudo usando MCP, tá? Então aqui é bem simples, a gente vai... tirar esse servidor aqui que já existe. A gente vai manter as mesmas configurações aqui, Kubernetes, comando mpx, args, etc. E vamos trocar por esse cara aqui. Ele se chama mcp -server -kubernetes.

**[06:06]** Deixa eu ver se está certinho. Kubernetes. Está certinho. Só isso. mcp -server -kubernetes. Esse é o nosso... servidor Kubernetes que a gente vai usar agora, que vai funcionar como stdio, rodando em npx lá dentro, ok? Para esse cara, a gente tem uma parte de env, igual a gente tem aqui embaixo no lockmcp. Então vamos adicionar aqui um env, env, dois pontos, abre chave, fecha chave, dá um tabzinho aqui, tab em cima na real, um tab aqui, e a gente, eu vou copiar aqui que vai ficar mais fácil, que é uma env, que a gente vai precisar aqui de yellow non-destructive tools.

**[06:52]** O que é esse yellow non-destructive tools? Ele basicamente vai impedir que tools de delete, tools que podem quebrar o seu cluster, podem destruir o seu cluster, sejam ativadas. Então a gente vai adicionar essa variável. De ambiente para evitar que isso aconteça. E por fim, a gente está falando aqui de um serviço que vai precisar de alguns acessos a mais. Esses acessos são de escrita. A gente tem uma lista de roles novas aqui que a gente vai precisar colocar. Vou copiar elas aqui. E essas roles vão servir para a parte de escrita. A gente continua com a habilidade de leitura para o MCP, mas essas roles aqui a gente vai ter a habilidade de escrita.

**[07:41]** Então aqui é toda a parte de escrita. E aqui, de leitura, desculpa, e aqui toda a parte de escrita. Então a gente consegue fazer um kubectl rollout, um kubectl scale para ele descalar pods, e um kubectl patch, um kubectl apply, e a gente tem várias possibilidades aqui de uso dessa biblioteca que a gente está usando para MCP, tá bom? Para o Kubernetes especificamente. Biblioteca da Comunidade, vocês pesquisarem no Google aí, tranquilo, vocês vão conseguir achar, e vai estar também no material que eu vou disponibilizar de referência, para vocês conseguirem fazer essa configuração aí também no ambiente de vocês, ok? Então vamos aplicar, do mesmo jeito que a gente já aplicou várias vezes aqui, dar uma referência, kubectl k8s deploy .sh, ok? Vamos aplicar aqui.

**[08:39]** Ele criou a imagem lá para mim, do MCP novo, já importou lá para dentro do Kubernetes e já está fazendo a aplicação. Ok, aplicado, a gente já tem o MCP operacional, está aqui, óbvio que não, esse aqui é o serviço. Vamos lá na nossa stack de observabilidade, no nosso namespace de observabilidade, desculpa, do OpenABY, na verdade, que o MCP está deployado lá dentro, e aqui a gente tem o MCP. Lembrando que ele fez o deploy somente... do objeto deploy, do tipo deploy. Ele não fez o rollout do serviço. Então, vamos fazer o rollout do serviço, que é simplesmente deletar, que ele vai reiniciar aqui. E aqui ele já começou a baixar. Iniciando configurações, conexão com o servidor Kubernetes. Então, ele já começou aqui a conexão. Deixa ele iniciar. Ok. Está aqui tudo certinho. Baixou.

**[09:28]** Está reclamando aqui de uma versão antiga, glob supported e algumas coisinhas a mais aqui. Porém, iniciou tudo certinho. Iniciou o Kubernetes. Conexão para Prometheus. Conectou certinho. Conexão para Lock. Lock MCP. Run STD IO. Tudo funcionando. 100% aqui. Temos 3 servidores MCP ativos. Utilizando o MCP para traduzir para o OpenRBI. Beleza? Se vocês quiserem usar, por exemplo, lá no OpenCode. Basta você colocar. dar uma pesquisada no Open Code ali e colocar esse arquivo de configuração completo lá dentro, que vocês já vão ter a habilidade de usar esses serviços usando o Open Code. Usando o próprio Cloud Code, o que vocês tiverem de interface conversacional para LLM.

**[10:21]** Vamos verificar se o serviço subiu certinho com o Open Web UI. Vamos aqui dentro do Open Web UI, vamos pegar o endereço do nosso MCP. A gente vem aqui, painel do admin, configuração. A gente tem aqui na parte de integrações, Kubernetes, que a gente tinha criado na última aula. Ok? Aqui no avançado a gente consegue o endereço completinho. Vamos pegar aqui o endereço completinho e colar aqui na nossa aba. Então vamos lá. Olha, deu problema. Tivemos um problema aqui. Porém, o problema é simples de resolver, tá? Se quer uma chamada interna, como o servidor está dentro do mesmo cluster, está dentro da mesma rede, ele consegue fazer a chamada internamente do pod para o service lá dentro.

**[11:06]** Como a gente está do lado de fora, a gente está no localhost, a gente vai precisar criar, criar não, a gente vai ter lá já criado o ponto ingress que a gente consegue chamar. E o nosso ponto ingress se chama ponto test. E a porta que ele responde é na 8080. Ok, temos o nosso MCP. Aqui está ativo e operacional. Então aqui, se a gente organizar o JSON bonitinho, a gente consegue ver que ele consegue fazer um describe, ele consegue fazer um apply, ele consegue fazer um create, ele consegue fazer log e assim por diante. Então, se vocês notarem, a gente já tem aqui a possibilidade de create, que é uma operação de write, e a gente tem a possibilidade de apply, que também é uma operação de write. Legal? Temos aqui pronto o nosso MCP.

**[11:52]** Então, finalizado essa parte do deploy novo que a gente fez, mais o MCP.

---

← [Agente de Troubleshooting Operacional](../m05-resposta-a-incidentes/fc15-m05-a02-agente-de-troubleshooting-operacional.md) · [Ferramentas & Prática](../m05-resposta-a-incidentes/fc15-m05-a04-ferramentas-pratica.md) →
