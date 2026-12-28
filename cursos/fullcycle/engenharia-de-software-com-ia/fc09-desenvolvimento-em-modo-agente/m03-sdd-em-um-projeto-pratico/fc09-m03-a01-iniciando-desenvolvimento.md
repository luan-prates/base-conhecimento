---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 1
titulo: "Iniciando desenvolvimento"
duracao: "09:02"
status: transcrita
conteudo_id: 17779
video_id: "95aca0cb-0529-41db-8e9a-359158835aae"
temas: []
---

# Iniciando desenvolvimento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Analisando especificação e planos gerados](../m02-sdd-fundamentos/fc09-m02-a14-analisando-especificacao-e-planos-gerados.md) · [Instalando Skill para Next.js](../m03-sdd-em-um-projeto-pratico/fc09-m03-a02-instalando-skill-para-next-js.md) →

## Resumo da plataforma

### Bootstrap inicial do projeto
Em um projeto Greenfield com SDD, o ponto de partida pode ser a geração completa pelo agente ou a criação manual de um scaffold básico. Escolher o scaffold manual com `npx create-next-app --latest --yes` reduz gasto de token em algo padronizado e já resolvido pelo ecossistema. Isso preserva o esforço do agente para o que depende de especificação e decisão arquitetural. No caso de uma aplicação Next.js, essa escolha acelera o início sem comprometer a abordagem orientada por especificação.

### Separação entre especificação e guidance do agente
A ausência inicial de `CLAUDE.md` é deliberada quando o foco ainda está em entender especificação, geração e fluxo de trabalho. O guidance fino do agente pertence a uma etapa posterior, quando já faz sentido observar erros recorrentes, ajustar comportamento e refinar instruções. Essa separação evita confundir base conceitual com tuning operacional. Primeiro se consolida o processo de desenvolvimento; depois se cerca o agente com controles mais específicos.

### `agents.md` gerado pelo Next.js
Em versões recentes do Next.js, o scaffold pode incluir um `agents.md` com instruções voltadas ao contexto da versão instalada. Esse arquivo existe para alertar sobre breaking changes, diferenças de APIs e mudanças de estrutura de arquivos, especialmente quando há distância entre a versão atual e a usada em referências anteriores. Retomando o cenário de bootstrap automático, esse arquivo funciona como documentação operacional para evitar que o agente escreva código com premissas antigas. O efeito prático é reduzir erros causados por conhecimento desatualizado do framework.

### Relação entre `CLAUDE.md` e `agents.md`
Quando `CLAUDE.md` contém uma referência como `@agents.md`, o arquivo referenciado é carregado no contexto do agente de forma obrigatória. Isso permite reaproveitar instruções mantidas por ferramentas ou frameworks e injetá-las como guidance durante a execução no Cloud Code. A solução é pragmática: o projeto mantém um arquivo nativo do ecossistema e, ao mesmo tempo, garante compatibilidade com a ferramenta do agente. Não é a única forma de organizar isso, mas resolve bem a integração entre convenções diferentes.

### Unificação com link simbólico
Uma alternativa comum é centralizar o conteúdo em `CLAUDE.md` e fazer `agents.md` apontar para ele com `ln -s CLAUDE.md agents.md`. O link simbólico evita duplicação e garante que qualquer alteração em um ponto reflita no outro nome de arquivo esperado pelas ferramentas. Isso é útil quando diferentes componentes do fluxo procuram convenções distintas para guidance. Se o projeto já funciona com arquivos separados, a troca não é obrigatória; ela apenas simplifica manutenção.

### Commit inicial da base do projeto
Depois de ajustar scaffold e arquivos de guidance, o próximo passo é registrar esse estado com um `git commit`. Esse commit fixa a base do projeto, incluindo estrutura inicial, branch principal e arquivos auxiliares que influenciam o comportamento do agente. Ter esse marco cedo facilita rastrear mudanças posteriores e isolar o que pertence ao bootstrap do que pertence às features. Em fluxos com automação e agentes, esse ponto de restauração é ainda mais valioso.

### Repositório remoto e colaboração por pull request
Publicar o projeto em um repositório remoto logo no início prepara o fluxo para colaboração, revisão e integração contínua. A partir desse momento, o trabalho deixa de ser apenas local e passa a suportar push, pull request e merge de forma organizada. Mesmo em um desenvolvimento inicialmente sequencial, essa estrutura cria disciplina para evolução incremental. O repositório remoto também serve como base para histórico compartilhado e auditoria das mudanças.

### Branch de feature para implementação sequencial
Quando o desenvolvimento ainda está linear, criar uma branch como `feature-01-landing-page` é suficiente para isolar a próxima entrega. O padrão é simples: sair da `main`, implementar a feature e depois abrir uma pull request para reintegração. Retomando o fluxo com repositório remoto já configurado, essa branch vira a unidade de trabalho que organiza commits, revisão e merge. `worktree` entra depois, quando houver necessidade real de paralelismo entre frentes.

### Comandos Bash no contexto do agente
No Cloud Code, executar um comando com a sintaxe apropriada faz com que a ação também entre no contexto do agente. Isso significa que o agente não apenas recebe instruções textuais, mas também observa mudanças operacionais como troca de branch ou criação de arquivos. Esse detalhe reduz desencontro entre estado real do repositório e estado assumido pelo agente. Em ferramentas orientadas por contexto, visibilidade do ambiente é parte da qualidade da execução.

## Transcrição

**[00:01]** Bom, pessoal, finalmente chegou a hora de sair algum código. Mas, novamente, galera, SDD, você tem que entender de especificação e como isso é gerado. Para mim, poderia ser muito mais simples trazer essas skills e ficar dando comando aqui na sua frente, mas a ideia é que você tenha profundidade em relação a isso, mas, óbvio, que a gente tem que ver o nosso sistema sendo gerado e como as coisas funcionam e tudo mais. Então, aqui eu tenho algumas opções, tá? Como vai ser uma aplicação utilizando o Next.js, eu posso fazer algumas coisas aqui. E como o meu objetivo é a gente trabalhar de uma forma mais purista ainda com o SDD, perceba que eu não tenho nem CloudMD ainda, tá?

**[00:51]** Olha só que interessante, eu não tenho CloudMD. E o mais interessante, eu não vou criar o CloudMD agora, tá? Por quê? Porque... Qualquer coisa mais focada na parte de guidance do agente, nós vamos ver na parte de Harness Engineering. E aí sim, o negócio é muito mais prático, porque a gente vai começar a detectar erros do agente, como que a gente melhora o agente, como que a gente vê besteiras que o agente está fazendo, e a gente vai corrigindo ao longo do tempo, aprendendo ao longo do tempo, cercando todo esse cara. Então, eu quero que fique muito claro para você essa separação que a gente está fazendo para você não achar que a gente só está colocando o skill para você ler e digitar. Não. Isso é a base que você tem que saber. Beleza? Então, o que acontece? Eu posso ter algumas opções aqui. Como é um projeto Greenfield, eu posso ter duas opções. Eu posso pedir para ele já sair gerando, né? Baseado nas minhas especificações. Se eu quiser, eu posso ter um scaffold básico, tá? Então, se eu quiser, eu posso chegar aqui, por exemplo, que é o que eu vou fazer, e eu vou dar um npx create-next-app, --latest --yes, aqui para ele criar o scaffolding ali do Next.js aqui para mim, tá?

**[02:10]** Somente para não fazer com que o meu agente fique gastando token à toa. Para um boilerplate que normalmente ele já existe ali para mim. Então, ele gerou aqui para mim o meu Next.js, ele gerou essa parada para mim. Eu poderia, obviamente, ter pedido isso para o meu agente ou até mesmo na especificação, ou provavelmente o meu agente já iria fazer isso. Uma coisa interessante que eu queria trazer aqui para vocês, por exemplo, em uma aplicação Next.js, pelo menos nesse momento, ele está gerando um agents.md. E nesse agents.md, ele está falando, para começar, esse não é o Next.js que você conhece. Essa versão tem breaking changes, APIs, file structure, etc, etc. Então, para saber mais, leia... o NodeModulesNextDistDocsBeforeWriting.

**[03:00]** Por que ele está falando isso? Porque nesse caso eu estou no Next 16 e muitas das coisas Que a gente pode ter feito estavam no Next 15, Nos treinamentos, então para evitar esses tipos de problema. Então ele coloca isso. E no cloud.md, ele coloca um arroba agents.md. O que isso significa? Significa uma gambiarra. Por que eu estou dizendo isso? Toda vez que no cloud.md você coloca um arroba com o caminho de um outro arquivo, isso significa o quê? Que o cloud vai ler obrigatoriamente aquele arquivo e carregar na janela de contexto. O que isso significa é que, claramente, o pessoal da Verso, que faz o Next.js, eles usam por padrão o agents.md, mas eles também criam o cloud.md para quê?

**[03:53]** Para que quem estiver utilizando o Cloud Code tenha esses dados entrando ali como guidance do agente na hora que ele trabalhar. Então, isso é uma forma que ele fez. Normalmente, eu não trabalho assim, mas meio que dá na mesma. Uma alternativa que eu vejo muita gente fazer. Eu posso, por exemplo, pegar o que está... Aqui, por exemplo, no meu agents.md, posso colocar o que está aqui no meu cloud.md, né? Depende de quem você quer dar preferência, isso aí tanto faz, eu estou invertendo somente para que você consiga ver. E eu posso, por exemplo, apagar o meu agents.md, tá?

**[04:40]** Eu estou colocando isso, pessoal, porque está sendo muito comum no mercado e eu queria que você soubesse disso, tá? E eu posso dar o quê? Um ln -s. cloud.md agents.md Ou seja, eu criei aqui um link simbólico. É basicamente isso que eu fiz. Ou seja, tudo que eu escrever agora no cloud vai aparecer ali no agents.md para mim. Então, é basicamente isso que eu acabei fazendo aqui. Mas, do jeito que estava, também funciona. Tanto faz, nesse caso. Mas é somente alguma dica ali para quem sabe te ajudar, ou se você ver algum momento, link simbólico, alguma coisa apontando ali, provavelmente você já deve entender o que está rolando aqui.

**[05:32]** Por padrão, na hora que eu fiz isso, ele já criou o nosso repositório, o nosso main aqui para a gente. E uma vez que ele fez isso, o que eu vou trabalhar agora aqui? Eu vou dar um git commit. Aqui nesse caso, você pode escrever commit para mim e tudo mais. E para quê? Para ele pegar essas alterações ali do cloud.md, agents.md e etc. aqui para mim. Legal? E agora, perceba que ele comitou e trouxe aqui para mim. Ou seja, o meu main está pronto aqui para funcionar. Mas nós somos pessoas muito interessantes.

**[06:18]** Então, eu vou trabalhar também em conjunto com o repositório remoto para a gente conseguir utilizar. Então, nesse nosso caso aqui, o que eu vou fazer? Eu vou pedir aqui para ele o seguinte, crie um repositório remoto chamado devfullcycle .com .br o push. Legal? Então eu estou pedindo para ele criar um repositório remoto aqui para mim e ele já está jogando ali para a gente. Então esse repositório já está disponível ali para qualquer pessoa acessar e a gente já tem isso aqui organizado.

**[07:10]** Por que eu estou colocando isso? Porque a partir de agora a gente consegue trabalhar com pull requests para que a gente consiga ir fazendo merge e ir trabalhando dentro de todos esses aspectos. Temos duas opções agora, tá? A primeira opção que eu vou trabalhar, porque nesse momento a gente vai fazer as coisas de forma mais sequencial, é simplesmente criar um branch e depois pedir para criar uma pull request, tá? Então, essa aí é uma forma de a gente trabalhar, beleza? A outra forma de a gente trabalhar é trabalhando com o worktree, mas a gente vai falar de worktree um pouquinho depois, quando a gente for fazer lá. e fazer as coisas de forma paralela. Beleza? Então, o que eu vou fazer aqui nesse momento? Eu vou dar um git checkout "-b", e eu vou chamar de feature -01 landing page.

**[08:19]** Somente para quem usa especificamente Cloud Code, toda vez que você dá um exclamação, você está digitando... um comando no Bash, tá? Mas quando você digita esse comando no Bash, ele joga no contexto do agente também. Então, ele sabe que você fez isso e você não fez isso num terminal. Então, ele sabe o que você acabou de fazer. O que eu estou fazendo aqui, no final das contas, é mudando de branch aqui para mim. Se você olhar agora aqui, eu estou no branch F01 landing page aqui. Uma vez que eu estou aqui, na realidade, vamos para o próximo vídeo, para não ficar esse vídeo muito grande, e a gente vê agora a parte de implementação. Vamos nessa.

---

← [Analisando especificação e planos gerados](../m02-sdd-fundamentos/fc09-m02-a14-analisando-especificacao-e-planos-gerados.md) · [Instalando Skill para Next.js](../m03-sdd-em-um-projeto-pratico/fc09-m03-a02-instalando-skill-para-next-js.md) →
