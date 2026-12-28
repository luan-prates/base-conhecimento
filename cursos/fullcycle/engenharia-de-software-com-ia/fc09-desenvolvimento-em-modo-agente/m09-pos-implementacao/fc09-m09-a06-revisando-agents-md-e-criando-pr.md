---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Pós implementação"
aula: 6
titulo: "Revisando AGENTS.md e criando PR"
duracao: "12:30"
status: transcrita
conteudo_id: 17988
video_id: "6c35183d-659b-4e7d-9ca5-c048a3d25732"
temas: []
---

# Revisando AGENTS.md e criando PR

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Pós implementação](fc09-m09-pos-implementacao.md)

← [Seeds e atualizando init.sh](../m09-pos-implementacao/fc09-m09-a05-seeds-e-atualizando-init-sh.md) · [Organizando documentações](../m10-nova-feature-desafio-inicial/fc09-m10-a01-organizando-documentacoes.md) →

## Resumo da plataforma

### Enriquecimento incremental do `AGENTS.md`
`AGENTS.md` funciona melhor quando concentra instruções operacionais que reduzem atrito recorrente. Se o ambiente exige autenticação para validar uma feature, vale registrar usuário padrão, senha e URL de login, porque isso elimina trabalho repetitivo tanto para agentes quanto para desenvolvedores. O objetivo não é documentar tudo, mas antecipar informações que já são conhecidas e que aceleram a execução. Cada ajuste deve nascer de um gargalo observado no uso real do projeto.

### Nível adequado de detalhe nas instruções
Instruções excessivamente prescritivas podem piorar o arquivo em vez de melhorá-lo. Informações como “extraia a porta” ou descrições verbosas do fluxo de login só fazem sentido quando o agente falha de forma recorrente nesse ponto; antes disso, bastam `url`, credenciais e o caminho `/login`. Em worktrees, fixar a porta 3000 como regra tende a induzir erro, porque múltiplos ambientes frequentemente usam portas diferentes. A regra prática é simples: documente o mínimo que remove ambiguidade, sem engessar o processo.

### Contexto arquitetural como pista de navegação
Retomando o backend já especificado anteriormente, o ganho novo aqui é explicitar no `AGENTS.md` a organização arquitetural do projeto. Informar que `apps/backend` implementa uma `Clean Architecture API`, com `src` dividido em `config`, `domain`, `use case` e `infra`, e ponto de entrada em `src/main.ts`, ajuda o agente a localizar responsabilidades sem precisar inferir tudo por exploração. Isso não substitui uma documentação de arquitetura dedicada, mas funciona como pista de navegação de alto valor. O arquivo passa a orientar onde procurar, não a reproduzir a árvore completa do repositório.

### Clareza estrutural no monorepo
Referenciar diretórios como `apps/web` e associá-los ao papel que exercem no monorepo melhora a legibilidade operacional. O benefício não está em repetir que existe um `package.json` ou que o frontend usa Next.js, mas em tornar explícito onde cada parte relevante vive. Esse tipo de ajuste é pequeno, porém reduz hesitação durante tarefas automatizadas e revisões rápidas. Em projetos com múltiplos apps, localização clara economiza mais tempo do que descrição extensa.

### Validação por reinicialização completa do ambiente
Uma mudança em `AGENTS.md` só se prova útil quando um novo ciclo começa do zero e o agente consegue operar com base nela. Por isso, a verificação correta exige derrubar o ambiente, limpar o estado anterior e iniciar novamente em uma nova sessão. Se o sistema sobe e já informa porta, usuário, senha e tela de login sem intervenção adicional, a instrução adicionada cumpriu seu papel. Essa validação complementa o processo de reinicialização e seed já estabelecido anteriormente.

### Teste funcional da informação documentada
Documentar credenciais não basta; é preciso confirmar que elas permitem completar o fluxo esperado. O teste prático consiste em usar o usuário padrão, como `admin@admin.com`, realizar login e verificar que o agente conseguiu descobrir a porta correta sem depender de um valor fixo. Quando isso funciona após limpeza completa do ambiente, a documentação deixou de ser apenas descritiva e passou a ser operacional. O critério é utilidade executável, não completude textual.

### Fechamento da alteração com pull request
Depois de validar a mudança, o fluxo correto é registrá-la em commit, publicar o branch e abrir uma pull request para merge em `main`. Retomando o workflow já visto, a diferença aqui é aplicar esse processo também a ajustes de documentação operacional, não apenas a features de produto. Isso preserva rastreabilidade, mantém revisão consistente e evita o hábito de empurrar alterações diretamente para o branch principal. Mesmo sem pipeline de CI/CD, o PR continua sendo a unidade adequada de integração.

### Limpeza de branches locais e remotos
Após o merge, o branch remoto pode ser removido e o repositório local deve ser sincronizado com `main`. Ferramentas ou plugins que marcam branches como `gone` ajudam a identificar referências remotas já excluídas, permitindo apagar cópias locais que ficaram obsoletas. Esse cuidado evita acúmulo de branches mesclados, reduz confusão em worktrees e mantém o ambiente pronto para a próxima feature. Higiene de repositório também faz parte do pós-implementação.

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior a gente fez essas mudanças do init, etc. Mas agora está na hora de a gente botar as barbas de molho e dar uma refletida no que a gente pode melhorar aqui no meio do processo. Bom, como eu tinha colocado aqui para vocês, essa city vai nos ajudar. a fazer com que o agente e nós mesmos não precisemos ficar criando contas o tempo todo. Então, o que eu vou pedir aqui para mim? Eu vou pedir para no meu cloud.md, no meu cloud.md, eu vou colocar assim, adicione, agora no meu arroba aqui, agent.md, uma nota passando o usuário e senha padrão para login.

**[00:51]** E a URL. Por que eu já coloquei passando a URL? Pode parecer lógico, né? Mas o grande ponto aqui no meio da história é que, já que eu já estou passando usuário e senha, não custa ter a URL ali no meio do processo, porque daí fica mais fácil ainda para a gente trabalhar. É óbvio que ele poderia processar, olhar as rotas e tudo mais, mas já é uma coisa que está tão na mão que já fica mais fácil. Então, aí que está o negócio. O grande ponto aqui é que a gente tem que tomar cuidado com o quê? Com a parte de informação a mais que ela coloca, aqui nesse caso, que eu acho que eu não preciso ter no meu Cloud.md, tá?

**[01:37]** Por exemplo, sign in at the web URL, printed, etc., colocando, por exemplo, extract the port. Cara, eu não preciso entrar nesse nível de detalhe, entendeu? sign in, eu posso simplesmente nesse ponto colocar aqui, posso colocar nesse caso aqui sign in url, posso colocar sign in url, eu não vou colocar printed by, eu posso colocar já direto aqui url e aqui eu posso colocar port aqui para ele, barra login, para mim e acabou.

**[02:26]** e eu vou contar com o bom senso dele aqui em relação à porta. Mas o que acontece? Quando esse cara inicializar, ele vai ter esse conhecimento em relação às portas. Caso ele não tenha, e a gente vê que ele começa a ter problema, aí eu posso colocar qual é a porta que eu quero trazer. E eu não quero, eu poderia colocar a porta padrão é a porta 3000, mas como na maioria das vezes a gente vai trabalhar em WorkTree, eu não quero ficar dando um padrão para ele, já que grande parte das vezes a gente não vai rodar na 3000. Então, eu vou trabalhar dessa forma aqui com a gente. Então, vou deixar aqui. Então, uma vez que nós já temos esse detalhe em relação à parte de seed, o que a gente pode melhorar aqui para a gente em relação aos nossos...

**[03:11]** aos nossos... aos nossos... o nosso... como se diz no meu agent.md? Bom, seguinte. Quando eu estou... aqui falando sobre o meu backend development, aqui, né? Onde eu falo, onde eu tenho o monorepo e etc. E tudo mais. Eu poderia agora começar a melhorar um pouquinho esses tipos de detalhe, né? Eu posso agora fazer o seguinte. Eu posso colocar, né? Eu tenho apps barra web, onde eu falo que eu tenho o Next.js, eu tenho um package.json, mas eu posso, na realidade... dar uma melhorada e colocar algo desse tipo aqui, ó. Inclusive eu preparei isso aqui pra gente, tá?

**[03:58]** Eu posso colocar apps barra web aqui pra mim e tentar deixar um pouco mais claro dessa forma. Onde eu posso passar já a pasta pra tentar deixar um pouquinho mais claro ali pra ele. Mas o grande ponto não é isso, na realidade, tá? Isso aí é só uma frescura. Mas o ponto principal tá aqui. Em relação ao back-end, porque isso aqui que eu acho que acaba mudando bastante aqui. E aí vai depender muito de cada pessoa e de cada... e do entendimento de cada um, tá? Mas eu acho, pelo menos no momento que a gente está do projeto, vale a pena a gente colocar apps back-end, passando qual que é o back-end, e colocando Clean Architecture API, tá? Eu vou colocar aqui, na realidade...

**[04:49]** eu vou colocar da seguinte forma. É, Clean Architecture API, e eu vou colocar aqui, ó, src split into config, domain, use case, infra. Entry, o ponto de entrada é src, src main.ts, tá? Então, isso aqui pode ajudar a IA se identificar um pouquinho melhor em relação à arquitetura de como que isso está rodando, tá? Significa que eu vou colocar isso no restante do projeto? Acredito que não, mas a gente já tem essa estrutura de pastas hoje. Eu não quero colocar aquela árvore inteira onde eu poderia, mas eu já estou dando um indicativo aqui pra ela. Aí provavelmente, o agente provavelmente iria achar isso.

**[05:38]** no nosso ambiente, dando um grep, entendendo esse tipo de coisa? Sim, mas eu só estou querendo reforçar aqui pra ele a forma de como eu estou trabalhando com arquitetura. Depois disso eu posso até criar um documento só sobre a parte de arquitetura em relação ali pra ele, e daí talvez a gente possa remover essa linha e fazer apenas uma ligação depois com isso. Eu acho que isso aí é um ponto importante. Outra coisa que a gente poderia colocar... Mudanças em relação ao banco de dados, eu acho que por enquanto está ok. Eu acho que a gente está de boas. Então, o que a gente pode pensar daqui pra frente, galera?

**[06:24]** Que a cada mudança, a cada parte que a gente evolui, a cada feature que a gente faz no projeto, nós podemos... e melhorar e fazer algumas atualizações ali no nosso cloud.md. E é o que eu vou fazer agora aqui, que eu fiz essas alterações muito básicas, mas elas já vão nos ajudar nas próximas iterações ali com a IA. A gente tem que ficar de olho nessa alteração aqui pra gente. Então, como que eu consigo fazer essa verificação agora? Meu agents.md está salvo. Então, pra gente fazer uma validação, o que eu posso fazer aqui nesse momento? Vou colocar assim, derrube o ambiente e limpe, né? Ou seja, ele vai dar um stop, vai dar um menos clean ali para a gente.

**[07:12]** E agora, o que eu vou fazer? Eu vou criar uma nova sessão, tá? E eu vou fazer o seguinte, tá? Inicie o ambiente aqui para mim. Vamos aguardar. Está iniciando o ambiente. Vamos lá. Pronto. E aqui ele falou, ah, o ambiente já estava rodando e etc.

**[07:58]** Eu vou falar assim, não. Derrube todos os ambientes e limpe. Não tem essa. Eu tenho que testar da forma certa. E é isso. São pontos que a gente gasta aquele nosso tempo precioso com a IA. Mas lembrando, é pelo um bem maior aqui para a gente. Vou colocar agora. Eu vou limpar e vou pedir para ele subir. O ambiente de novo aqui para mim, para garantir que vai estar tudo funcionando. Vamos aguardar, rodando, Docker, e etc, e beleza, e agora aqui ele já está trazendo aqui para mim, já estava rodando no Docker, o branch seed, e agora aqui ele trouxe o usuário e uma porta, e já com a tela de login. E agora, o que eu vou fazer?

**[08:50]** Eu vou tentar fazer o login aqui, com o meu admin, arroba admin.com, sem espaço, e conseguir fazer... o login aqui, beleza, aqui pra mim. Então, beleza, rodou, ele já trouxe e ele já sabe o usuário e senha, ele não teve problema em descobrir a porta, né, então pra gente já é um ponto importante. Então, agora, o que eu vou fazer? Vou dar um commit aqui pra mim e maravilha, ele já fez as alterações. Alguns fluxos comuns, tá, pessoal? Sei lá, usando o cloud, ou você poderia escrever manualmente, ou usar qualquer skill pra fazer isso, eu posso trabalhar com pull requests, então eu posso dar um commit a push .pr e aqui ele já vai criar pra mim uma pull request pra que eu possa fazer o merge ali no meu branch main, tá? Então só tô fazendo algumas vezes, eu vou fazer esse processo, somente pra gente alinhar o tempo todo.

**[09:55]** Que normalmente, né, no dia a dia, a gente não faz push direto no master, como que a gente fez nas interações anteriores, tá? Mas de qualquer forma, somente pra gente olhar aqui, pra gente, ou seja, adicionar as credenciais, Monohap, arquitetura, e eu vou dar um merge nessa pull request, não temos ainda pipelines, ICA e CD, beleza, e eu vou dar um delete branch remoto, tá? Uma vez que eu dei esse delete remoto, esse branch remoto, o que eu posso fazer é o seguinte, eu posso dar aqui um git checkout main, tá? Somente para você saber, toda vez que eu dou uma exclamação aqui na frente, significa que eu estou digitando um comando bash e esse comando entra no contexto aqui do agente.

**[10:44]** Então, eu posso colocar aqui, eu posso falar para ele dar um pull, ou seja, vai pegar as alterações novas. E aqui, o que acontece agora? Eu posso dar também um commit clean gone. Eu não sei se você conhece esse plugin, Isso aqui é bem útil porque ele verifica se o repositório que eu tenho local na minha máquina existe remoto. Se ele não existe mais remoto, ele fica marcado como clean gone, ou seja, a gente já até removeu ele lá de cima, então eu quero que ele remova local aqui na minha máquina. Então quando eu faço isso... ele já vai matar todos os meus repositórios locais que já estão mesclados e que nem já existem mais lá no GitHub ou lá no seu repositório, tá?

**[11:36]** E ele trouxe aqui pra mim, ó, Deleted ali o seed ali pra gente. O seed aparece como gone, então ele mandou esse cara trabalhar. E o feature01 landing page é a mesma coisa, eu vou colocar também pra ele remover, remova. O F01 landing page. Esse cara a gente não fez por request, por isso que tá trabalhando, né? E óbvio, eu poderia digitar, né? Git rm, git branch -d, mas ele já foi. Então tô com um repositório aqui e eu tô feliz em tê-lo porque eu tenho a minha primeira parte das minhas features desenvolvidas. Agora a gente vai entrar numa outra fase. que vai ser a nossa fase do desenvolvimento do nosso feature número 3.

**[12:24]** E aí tem alguns aspectos que a gente vai ter que levar em consideração. Vamos nessa.

---

← [Seeds e atualizando init.sh](../m09-pos-implementacao/fc09-m09-a05-seeds-e-atualizando-init-sh.md) · [Organizando documentações](../m10-nova-feature-desafio-inicial/fc09-m10-a01-organizando-documentacoes.md) →
