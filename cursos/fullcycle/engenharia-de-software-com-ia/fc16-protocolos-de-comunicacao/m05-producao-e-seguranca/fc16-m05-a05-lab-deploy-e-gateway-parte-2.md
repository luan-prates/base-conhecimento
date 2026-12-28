---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Produção e Segurança"
aula: 5
titulo: "LAB: Deploy e Gateway parte 2"
duracao: "18:20"
status: transcrita
conteudo_id: 18610
video_id: "0608c308-1d81-4c14-9d39-90a5bffbd562"
temas: []
---

# LAB: Deploy e Gateway parte 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Produção e Segurança](fc16-m05-producao-e-seguranca.md)

← [LAB: Deploy e Gateway parte 1](../m05-producao-e-seguranca/fc16-m05-a04-lab-deploy-e-gateway-parte-1.md) · [LAB: Deploy e Gateway parte 3](../m05-producao-e-seguranca/fc16-m05-a06-lab-deploy-e-gateway-parte-3.md) →

## Resumo da plataforma

## Dockerfile: separar build, runtime e privilégios

O Dockerfile implementa a defesa operacional em duas camadas: um estágio de build e um estágio final de runtime. O multi-stage build, já conhecido, aparece aqui como mecanismo concreto para deixar a imagem final apenas com código e dependências necessárias, sem compiladores nem ferramentas de construção. Isso reduz superfície de ataque e evita carregar artefatos inúteis para produção. O ponto novo nesta configuração é como essa limpeza se combina com as regras de execução do processo.

A criação do usuário `app`, seguida de `chown` em `/app` e só depois `USER app`, não é detalhe cosmético; é uma dependência de ordem. Se o container trocar para non-root antes de ajustar ownership, o processo perde acesso aos próprios arquivos e falha com erro de permissão. Se mantiver root até o fim, o serviço funciona, mas perde uma barreira importante contra escalada após comprometimento. A sequência correta prova que segurança e funcionalidade precisam ser montadas juntas, não em etapas independentes.

## Auditoria com `whoami` como evidência

Retomando a exigência de evidência operacional, `docker exec ... whoami` transforma a configuração do Dockerfile em prova observável. O resultado esperado é `app`, não `root`, porque o objetivo não é declarar privilégio mínimo, e sim demonstrar que ele está ativo no runtime real. Esse teste é simples, mas elimina a falsa sensação de segurança causada por arquivos corretos e containers executando com configuração diferente da esperada.

## Catálogo do gateway: borda declarativa e restrição de tool

O YAML do gateway define a borda efetiva da IA, e o bloco `tools` é onde a restrição vira política executável. Em vez de publicar tudo o que o backend sabe fazer, a configuração expõe apenas `emitir_reembolso_bonificado`, alinhando a superfície acessível ao caso de uso aprovado. A allowlist já foi estabelecida anteriormente; o avanço aqui é enxergar exatamente onde ela mora no arquivo e como uma linha de configuração muda o que a LLM consegue ou não invocar.

## Secrets na borda e barrier token

O `Authorization` configurado em `headers` injeta um barrier token na requisição antes que ela saia do gateway. Esse token funciona como uma credencial de barreira entre borda e backend: a LLM usa a tool exposta, mas não recebe o segredo que autentica o tráfego interno. Isso existe para separar capacidade de uso da tool de posse da credencial operacional. Em produção, o segredo deve viver na borda e ser repassado ao backend apenas no tráfego autorizado.

## Middleware de validação do token no servidor

A classe `AuthMiddleware` implementa a contraparte do segredo injetado pelo gateway. Ela intercepta as requisições, lê o header `Authorization` e compara o valor recebido com o barrier token esperado; se o token estiver ausente ou incorreto, a resposta deve ser `401`. O valor dessa abordagem está na sincronização explícita entre borda e backend: um lado injeta, o outro valida. Há alternativas mais robustas, como validação por JWT ou integração com um provedor de identidade, mas o middleware simples já demonstra a mecânica essencial da defesa.

## Liberação seletiva de `/healthz` e `/metrics`

Nem toda rota deve exigir o mesmo tratamento de autenticação. O middleware libera `/healthz` e `/metrics` sem validação do barrier token para preservar health checks e observabilidade, enquanto mantém o tráfego MCP protegido. Essa exceção precisa ser deliberada e restrita, porque abrir rotas demais transforma conveniência operacional em bypass de segurança. O critério correto é liberar apenas endpoints de suporte que não executam ações de negócio.

## Transporte HTTP com Starlette

Retomando a migração de STDIO para HTTP, o servidor passa a ser empacotado como uma aplicação Starlette usando transporte streamable HTTP. Isso permite que o gateway converse com o backend pela rede, em vez de depender de um processo preso ao terminal local. A mudança não é apenas de protocolo; ela habilita a aplicação das políticas de borda, autenticação por header e inspeção operacional no caminho real de produção.

## Teste feliz: sincronização entre interface, gateway e backend

O caminho feliz confirma que as camadas estão alinhadas quando um pedido de reembolso percorre interface, gateway e servidor remoto até consultar o banco interno e retornar resultado. O tracing inline foi deixado visível para mostrar a sequência de chamadas e facilitar a leitura do fluxo. Esse tipo de teste não prova robustez sozinho, mas verifica se a configuração do gateway, o middleware e o transporte HTTP estão coerentes entre si antes de partir para falhas induzidas.

## Caos controlado para testar a arquitetura

A injeção de caos começa ao forçar uma exceção dentro de `emitir_reembolso_bonificado` e reexecutar o serviço para observar a reação do sistema. O objetivo não é “quebrar por quebrar”, e sim validar se a arquitetura expõe erro de forma detectável para quem opera e para quem consome. Quando o comportamento não corresponde ao esperado, como ocorreu no experimento mostrado, o teste continua útil porque revela descompasso entre hipótese e execução real. Caos controlado serve exatamente para isso: encontrar pontos cegos antes que a falha apareça em produção.

## Transcrição

**[00:00]** Pessoal, tudo bem? Então agora nós vamos para o gabarito do Laboratório 23. Ou seja, chegou o momento que a gente vai revisar o laboratório. E a nossa missão, só para lembrar, era tirar o servidor MCP do ambiente local, que é o STDIO, e colocar numa arquitetura realista de produção. E a gente tem que prestar atenção em uma coisa, que não basta simplesmente rodar em um container. Produção exige um gateway especializado, e no caso aqui nós estamos usando o Docker MCP Gateway que tenha controle rigoroso de todas expostas, isolamento e rastreabilidade total. E o desafio de vocês era implementar as métricas de segurança de forma end-to-end, tá? Bem, então vamos ver como vocês deveriam ter implementado essas defesas direto nas camadas de infraestrutura.

**[00:52]** Vamos primeiro abrir o arquivo DOCX, tá? Então, pessoal, olha só. Notem que no topo do arquivo nós começamos definindo o multistage build. E esse multistage build, pessoal, ele é importante porque a gente vai separar muito claro a parte de compilação e subida da aplicação. das dependências e suas dependências, tá? E da definição que a gente vai ter aqui sobre responsabilidades e acesso, desculpa, autorização e acesso de usuário, tá? Que seria referente à lógica 1, tá? Então, vamos lá. Então, no primeiro estágio, que eu chamei de builder, tá?

**[01:40]** Nós estamos instalando as dependências fazendo o cache do PIP para acelerar os builds, tá? Então, já a partir da linha 34, a gente tem o runtime, tá? E no caso seguinte, nós copiamos apenas o código da aplicação e as dependências já instaladas, deixando a imagem realmente mínima e livre de compiladores ou ferramentas de build desnecessárias em produção, tá? Até para evitar maiores problemas e ataques, tá bom? Beleza? Então, né? Então vamos lá. Primeira parte, build. Segunda parte, é o que nós vamos subir, tá? E descendo para a primeira métrica, pessoal, não sei se vocês lembram que é a métrica do no root, né? Da gente tirar o usuário root, tá? Então, vejam mudar o usuário root. Vejam que nós criamos um usuário app, tá?

**[02:33]** A gente criou um usuário app, tá bom? Que esse cara aqui, beleza? E logo na inicialização, a gente altera o dono da pasta /app, tá? A gente altera o dono da pasta /app, com o chown, tá? A gente vai usar o chown aqui, tá vendo? Para ser esse usuário. Ou seja, o dono da pasta /app, que é a pasta do aplicativo, é o usuário app que a gente criou lá em cima, tá bom? Bem, a gente trava a execução usando a diretiva user app no final do arquivo DOCX, tá? Então, a gente travou aqui usando o usuário app, user app.

**[03:20]** O chown, pessoal, que é o change owner, tá? Então, isso aqui serve não sei se todo mundo conhece né exatamente para mudar o que vai ser o dono da pasta tá que vai ter acesso que vai ter acesso a pasta então preste atenção nesse detalhe pessoal de forma simples tá como a diretiva user manda o container derrubar os privilégios de root se a gente não fizesse esse tchom tá se a gente não fizesse esse tchom aqui antes O nosso programa daria um erro de permissão negada ao tentar ler os próprios arquivos, pois eles ainda pertenceriam ao root. Então, o processo comprometido rodando como root em container é um risco inaceitável em produção. É por isso que foi feito nessa ordem, inclusive. Então, só para a gente ver se está certo, inclusive o seguinte... Então, para a gente validar isso aqui, se a nossa defesa funcionou, a gente não precisa só acreditar no código, tá, gente? A gente pode executar o WhoAm I, tá? Aqui, em cima aqui do nosso aplicativo para ver, ó. Beleza, ó.

**[04:23]** WhoAm I, ou seja, você vai ver que a resposta é app, tá? O atacante invadir esse processo, ele não terá permissões de root para escalar ataques na máquina host, tá? Então... Essa aqui, gente, é a validação, a nossa primeira validação, a métrica 1 lá, que é do usuário root, tá? Agora, pessoal, a gente vai para um... Ou seja, então subimos, tá? Subiu, definiu, mudou o root, tá? Está tudo certinho. Agora nós vamos para a parte do catálogo MCP. Gente, vocês vão reparar que o quanto o arquivo pequeno como esse é super importante dentro do contexto aqui, tá? Então, vamos lá. Então, no docmcpGator, nós definimos a borda da IA.

**[05:09]** Então, lembra disso, pessoal. O Gator, ele define a borda da IA, tá? Então, aqui a gente vai aplicar aquela validação 2, a métrica 2, que é a tua low enlist. Ou seja, em vez de expor tudo que o back -end faz, repare no bloco tools, tá, gente? Que está aqui, ó. O bloco tools, a gente só vai colocar aqui, nós determinamos exatamente nesse lugar. Quais ferramentas o cliente LLM pode acessar? Nesse caso aqui, a gente falou que ele só pode acessar o emitir reembolso bonificado. Agora, olha só que legal, pessoal. Além disso, olha a métrica 3, que é de Secrets Management, tá? Olha só, nós configuramos um cabeçalho HTTP, tá? Usando headers, tá? Que é o headers, chamado authorization, tá?

**[05:59]** E nós vamos injetando o nosso token barrier de produção. O token barrier que eu inventei aqui, tá? Só lembra uma coisa. Nós vamos precisar saber esse token barrier lá no servidor HTTP, tá? Beleza? Então, vamos lá. Então, o nosso servidor financeiro, ele valida esse token, por isso que a gente vai precisar dele lá, via middleware no Python. E já recebe a requisição autenticada quando processar os estornos na adquirente de cartão. A IA nunca vê esse segredo, tá, pessoal? Ele não fica solto em variáveis locais, tá bom? Então, vamos lá. Então, para a gente dar continuidade à métrica 3, vamos dar uma olhada como é que a gente implementa essa métrica 3 aqui no nosso servidor, tá? Então, olha só, pessoal. Parará, parará. Depois vocês dão uma olhadinha aqui como é que ficou.

**[06:47]** Opa, fui muito... Deixa eu achar aqui o nosso token, só para... Então, vamos lá. Agora aqui... Olha só, olha só você então aqui na métrica continuando a métrica 3, a gente deve implementar a validação de barrier token, então, no arquivo, na classe ALF middleware, tá? Essa aqui, cara, essa classe ALF middleware aqui ela deve interceptar as requisições, deixando o barra healthz, que é o health authorization, e metrics passarem sem autenticação. Deve interceptar, deixando esses caras passarem sem autenticação, mas bloqueando todo o tráfego MCP com 401, se o token estiver ausente ou incorreto. Ou seja, se não vier esse token, pessoal, Olha só, gente, aqui ele capturando dentro do header, capturando dentro dos headers, este header que a gente definiu lá, e aqui o nosso token. Então, de novo, pessoal, olha só.

**[08:05]** Dessa forma, as duas pontas ficam perfeitamente sincronizadas. Ou seja, a borda vai injetar isso aqui de forma transparente para a LLM. E o servidor vai capturar e vai saber, cara, peraí, tem aqui um token? Gente, obviamente, existem várias formas de implementar isso aqui. Isso aqui é só para... Isso aqui é um... A gente está interceptando e capturando antes, tá? Obviamente, está longe de ser a melhor forma, mas é uma forma viável e funcional para a gente, tá? Bem, então assim, então... E a outra coisa, gente, é com relação ao transporte, tá? Lembrem disso, pessoal, olha só.

**[08:51]** Para rodar em containers, não faz sentido manter o STDIO. Então, aquele que roda atrelado ao terminal local. A gente precisa alterar a infraestrutura chamando o MCP streamer HTTP. Então, aqui, pessoal, vamos ver aqui. Então, a gente precisa chamar o MCP streamer HTTP. Isso empacota o servidor MCP em uma API Starlette que fala HTTP na rede. É assim, gente, nosso API tu conversa com o Becky, Becky devia rede de forma transparente, então, pra gente ver o fluxo completo, tá funcionando do caminho feliz, a gente vai subir a aplicação e vai testar, tá bom? Tem só um erro aqui, tá, pessoal, que eu acabei de perceber. Eu vou alterar para ficar bonitinho para vocês, por isso que eu dei até uma travada aqui quando Eu tava explicando que é sobre aqui ó esse Cara aqui esse cara aqui é métrica 3, beleza Que a gente tem a métrica Olha só aqui a métrica 3, pessoal.

**[10:11]** É... Vou mudar isso aqui dentro do gabarito. Deixa eu já corrigir, pessoal. Que aí vai bonitinho pra vocês.

**[11:24]** Opa, não é esse não. É esse aqui. Não É porque misturei os dois, por isso que tava errado. Entendi. Entendi. Na Verdade é o seguinte, então, pessoal. Tá vendo, pessoal? É assim também, né? A gente erra também, né? Então agora as coisas estão no lugar certo. E agora vamos voltar aqui, pessoal, vamos rodar agora o nosso aplicativo Estrelite, tá? Vamos ver, vamos colocar aqui ó, emitir o reembolso de dois reais, emitir

**[13:06]** o reembolso por pedido 2 que tá aqui ó, emitir um reembolso por pedido 2 no valor de 50 reais. Olha o tracing inline aqui, pessoal. Obviamente, pessoal, eu fiz de forma a vocês poderem ver a chamada das funções, né? Que tá chamando bonitinho, né? Tem aqui o resultado da ferramenta, né? Gente, isso aqui é pra ser didático, tá? Tá longe de ser algo real, tá? Então, ó. Então, o pedido foi até a interface do Gator. Ele bateu no MCP Server remoto. Ele autenticou. Ele consultou o banco de dados interno. Tudo ficou maravilhoso.

**[13:54]** Agora, pessoal, a prova de fogo. Nós vamos injetar o caos. É isso aí. A nossa arquitetura está de pé. Mas será que ela nos avisa quando as coisas dão errado? Ou quando estamos sendo atacados? Vamos unir a visão do usuário com a visão de engenharia. Agora é o seguinte, pessoal. Eu vou gerar um pequeno caos aqui. O princípio, a gente já acabou, tá, gente? O lab. Mas eu quero mostrar para vocês isso aqui, que interessante. Vamos aqui, ó. Eu vou na função emitir reembolso bonificado aqui, ó. Servidor. Vou aqui na funçãozinha, emitir reembolso bonificado. E o que eu vou fazer, pessoal? Eu vou gerar uma exceção, tá? Vou gerar uma exceção. Bum!

**[14:45]** Vou colocar as informações aqui. Bom. Vou gerar uma exceção, tá? E eu vou subir o Docker de novo, tá? Eu vou subir o Docker de novo, deixa aqui para subir o Docker. Eu não preciso derrubar o Streamlit, só preciso subir aqui de novo. Só preciso fazer duas coisas aqui antes. Tudo é preguiça, pessoal, de digitar. Estou subindo, subir. Beleza, pessoal.

**[15:39]** Agora vai ser o seguinte. Agora a gente vai pedir o mesmo reembolso de novo. Nós vamos pedir o mesmo reembolso. Vocês podem ver que eu não derrubei o Streamlit. Mas eu vou pedir o mesmo reembolso. Olha só que interessante, pessoal. Opa. Deixa eu ver se eu esqueci alguma coisa, pessoal. Uma coisa aqui. Deixa eu ver. Ele não está dando erro. É o seguinte. Eu vou derrubar o dock. Deixa eu roubar o Docker do MCP Financeiro aqui, pessoal. Deu o Dockerzinho do MCP Financeiro. São vários. Vamos ver aqui.

**[17:27]** Simplesmente apaguei. Só para ver se a gente apagou mesmo. Vamos ver aqui. Deveria dar um erro agora. Não é possível. Beleza. Falhou, pessoal. Não tem. Não achou. Não achou. Então aqui agora. O que eu vou fazer? Eu vou subir o servidor de novo. Beleza. Subiu. Agora eu vou fazer o mesmo pedido. Tem que vir outro tipo de erro, tá? Na verdade. Que coisa. Pessoal, eu vou dar uma pausa aqui no vídeo e entender o que aconteceu e volto, tá?

**[18:17]** Né? Vamos ver.

---

← [LAB: Deploy e Gateway parte 1](../m05-producao-e-seguranca/fc16-m05-a04-lab-deploy-e-gateway-parte-1.md) · [LAB: Deploy e Gateway parte 3](../m05-producao-e-seguranca/fc16-m05-a06-lab-deploy-e-gateway-parte-3.md) →
