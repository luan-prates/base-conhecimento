---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 22
titulo: "Deep diving na Skill"
duracao: "07:15"
status: transcrita
conteudo_id: 17550
video_id: "e52b3105-45fa-4e34-8c3d-ef113a5f59cb"
temas: []
---

# Deep diving na Skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Colocando Skill em Pratica usando tmux](../m03-skills/fc08-m03-a21-colocando-skill-em-pratica-usando-tmux.md) · [AgentSkills.io e Finalização](../m03-skills/fc08-m03-a23-agentskills-io-e-finalizacao.md) →

## Resumo da plataforma

### Skill de setup como orquestradora do ambiente
Uma skill de setup para Next.js concentra, no `skill.md`, as regras operacionais necessárias para criar e preparar um projeto em ambientes variados. Retomando o uso de front matter, keywords e Progressive Disclosure já estabelecido, o ponto novo aqui é a skill atuar como um guia executável de setup, não apenas como documentação. Ela define quando agir, o que perguntar antes de agir e quais referências consultar para completar a configuração. Isso reduz improviso do agente e torna o bootstrap do projeto repetível.

### Regras de interação antes da automação
Nem toda automação deve ser disparada imediatamente. A skill pode impor a regra de não executar nada sem antes perguntar ao usuário o que ele quer fazer e inferir o escopo do projeto a partir dessas respostas iniciais. Essa etapa evita criar estrutura, instalar dependências ou assumir autenticação, banco e testes sem confirmação. O resultado é uma automação guiada por intenção, não por suposição.

### Templates de ambiente como assets da skill
O arquivo `assets/env.example` funciona como um template base que substitui o padrão genérico gerado pelo framework quando o projeto exige convenções próprias. Em vez de depender apenas do que o Next.js cria por padrão, a skill injeta variáveis mínimas como `SERVER_PORT` e `PORT_RANGE`, além de campos adicionais quando há autenticação ou banco de dados. Isso padroniza o ambiente desde o início e evita divergência entre projetos. A regra complementar é manter `.env` e `.env.local` fora do versionamento e nunca comitar `env.local`.

### Configuração condicional de autenticação e banco
Alguns trechos do setup só fazem sentido quando certos recursos foram escolhidos. Se o projeto usar autenticação, a skill passa a prover variáveis como `NEXTAUTH_SECRET` e URL; se houver banco com Prisma, entram verificações específicas desse cenário. Esse modelo de decisão condicional reaproveita a organização por contexto já discutida anteriormente, mas aqui aplicada ao bootstrap do projeto. O ganho é não poluir o setup com instruções irrelevantes para projetos menores.

### Scripts operacionais como parte do contrato do projeto
Os scripts `init`, `down` e `check`, já referenciados em aulas anteriores, aparecem aqui como artefatos concretos distribuídos pela própria skill via pasta `assets`. O ponto central não é redefinir esses scripts, mas formalizar que todo projeto deve recebê-los no diretório correto e obedecer ao comportamento esperado. `init` precisa ser idempotente, ou seja, rodá-lo duas vezes não deve duplicar efeitos nem quebrar o ambiente; `down` deve encerrar processos; `check` participa da validação do setup. Assim, a skill deixa de só instruir e passa a entregar os componentes operacionais.

### Checklist e validação do setup
Uma skill de setup confiável não termina na cópia de arquivos. Ela também explicita um checklist para confirmar que o ambiente realmente foi preparado e distingue o que é obrigatório do que é opcional, como testes, autenticação ou Prisma. Essa separação impede falsos positivos: um projeto sem autenticação não deve falhar por ausência de variáveis desse módulo. A validação passa a refletir o escopo real escolhido no início.

### cloud.md como documento vivo do ambiente
Retomando a diferença entre `cloud.md` e skills, a skill aqui assume a responsabilidade de manter o `cloud.md` alinhado ao estado atual do projeto. Sempre que scripts são adicionados, pacotes são instalados ou novas convenções entram em uso, o `cloud.md` precisa ser atualizado para refletir essas diretivas. Os padrões de referência incluem overview do projeto, ambiente, stack, estrutura, testes, banco, worktrees e regras. Isso transforma o `cloud.md` em documentação operacional sincronizada com a automação.

### Arquivos de referência para estruturar o projeto
Além do `skill.md`, a skill pode apontar para arquivos de referência com estruturas mínimas de projetos Next.js, organização de componentes e uso de rotas dinâmicas. Essas referências não executam ações por si só; elas servem como base para o agente escolher uma organização coerente com o que o usuário pediu. O valor está em reduzir ambiguidade arquitetural no momento da criação. Em vez de inventar uma estrutura, o agente deriva a decisão de padrões previamente aprovados.

### Verificação automatizada com shell script
A pasta `scripts/verify-scripts` adiciona uma camada objetiva de conferência após a execução do setup. Esse shell script verifica se arquivos como `.init`, `.down`, `.check` e `cloud.md` foram realmente criados ou copiados, confirmando que a skill cumpriu seu contrato. Se algo estiver faltando, o erro volta para a IA, que pode tentar corrigir o problema. A skill, portanto, não apenas orienta e executa: ela também audita o próprio resultado.

### Adaptação da skill a ambientes limitados de IA
O valor real dessa abordagem aparece quando o projeto precisa rodar em ambientes com restrições severas, como sandboxes sem Docker ou sem acesso a Postgres. Nesses casos, decisões que funcionam localmente podem precisar ser substituídas por alternativas como PGLite. A skill encapsula essas adaptações para que o agente não trate todos os ambientes como equivalentes. Customizar o projeto para a realidade operacional do agente aumenta a chance de execução bem-sucedida e reduz retrabalho.

## Transcrição

**[00:01]** Bom pessoal, pra gente fechar então aqui com chave de ouro, vamos dar uma olhada aqui nessas skills e etc. Somente pra gente concluir o raciocínio, mas eu espero que eu tenha conseguido dar uma visão geral aqui pra vocês, né? Então, quando eu tô dentro da minha skill, eu tenho o Next.js, a Project Setup, no arquivo principal de skills é esse aqui. Então, aqui está o meu front matter, e aqui eu acabo colocando o conhecimento para fazer o setup de uma aplicação Next.js para ambientes de envolvimento, estrutura de arquivos, convenções, etc. Então, quando eu quero criar um novo projeto, quando eu quero fazer o setup do ambiente, quando eu quero fazer o setup do projeto, iniciar, criar um Node.js, fazer um scaffold project, gerar um CloudMD para Next.js, Daí tem algumas keywords. E aqui, basicamente, o que acontece? Eu tenho algumas regras. Então, não faça nada automaticamente. Ele tem que perguntar para o usuário primeiro, mesmo que ele saiba o que ele tem que fazer. E aqui eu falo, olha, quando você quer começar, o que você quer fazer? Sabe aquelas perguntas iniciais? Está aqui.

**[01:10]** E eu quero que ele infira o escopo, ou seja, eu quero que ele entenda um pouco melhor sobre o que o cara está fazendo para sugerir, inclusive, o que ele vai trazer. E aqui eu tenho, na realidade, como uma skill não pode ser muito grande, eu trouxe os principais comandos. Como é que eu crio um projeto aqui, um create app? Aqui eu tenho o comando. Como é que eu faço o setup da variável de ambiente? Então, eu tenho um template base de assets env.example. Então, se eu for aqui em assets, env.example, eu tenho aqui um exemplo de env.example que eu vou utilizar porque é baseado naquilo que eu estou querendo durante o meu setup, não o tradicional que o Next pode gerar. O que vai ter ali pelo menos? O server port e o port range. Ok.

**[02:02]** caso tenha banco de dados estendido. Como é que vai funcionar? Como é que vai funcionar a sessão de autenticação? Porque eu poderia ter falado, vou querer usar autenticação. Aí, ele vai prover aqui também o Next Out Secret e o URL. O .env e o .local tem que estar no git ignore. e tem que ser criado o init.env.example na hora que for colocar, nunca comitar o env.local. Aí, os scripts de desenvolvimento. Então, eu explico, todo projeto tem esses scripts. Então, se eu for aqui em assets, eu tenho os scripts prontos que ele pode utilizar aqui para mim, para ele fazer a cópia, porque são os meus assets dos meus scripts. Os behaviors, o que eu estou esperando? Todos os scripts têm que estar no projeto do diretório. O init é idempotente, ou seja, se o servidor já estiver funcionando, se eu rodar o init, nada vai ter que acontecer, o sistema tem que cair, o down vai ter que matar o processo. Basicamente, ele explica tudo o que acontece.

**[03:03]** quais são as convenções que vão ser utilizadas e qual é o checklist. Então, para garantir que o setup aconteceu, você fez tudo isso aqui? Então, maravilha! Mas tem casos que são condicionais. Se o database Prisma está instalado, tem que ver isso. Se tiver autenticação, se tiver teste, porque tem coisas aqui que são opcionais. E aqui tem a seção que fala a manutenção do cloud. Toda mudança que você fizer no projeto, adicionando scripts, instalando pacotes, você vai ter que verificar o cloud.md para ver se ele reflete as diretivas do que está sendo colocado nessa skill. E aqui eu tenho os padrões como referência do cloud.md. Então, se eu for em referência, eu tenho padrões do cloud.md. Então, o padrão é, eu estou dando um overview do projeto, eu tenho o ambiente, eu tenho a tech stack, a estrutura, o teste, o banco de dados, padrões de envolvimento, work trees e regras. Então, ele vai detectar o que tem no projeto e vai adicionar no projeto baseado nessas guidelines, nesses padrões que tem aqui no Cloud MD. Mesma coisa a gente tem aqui para o Aqui para o CloudMD, então, o ponto mais importante, né? Mudou, o script foi adicionado, muda o CloudMD. Prisma foi instalado, muda o CloudMD. O Jest foi instalado, muda o CloudMD. Entrou novas convenções, muda o CloudMD. Basicamente, é isso que acaba acontecendo. Qual que é a estrutura do projeto e etc.? Eu tenho aqui uma estrutura

**[04:44]** de mínima de projetos com Next.js. E aqui, caso, como é que funciona a organização, componentes, etc, rotas dinâmicas, ou seja, eu tenho diversas formas de organização de projetos Next.js, e etc, que ele pode usar como base na hora de fazer a criação do projeto, de acordo com o que o cara escolheu. E eu tenho uma pasta scripts, que se chama Verify Scripts, tá? Basicamente, é um shell script que ele vai verificar se o .init, o .down, o .check e etc, eles foram realmente copiados, se o Cloud VMD foi feito... Então, ele verifica se tudo que o Skill tinha que fazer, ele realmente fez. Ou seja, ele faz a execução desse cara para garantir que o job dele está feito. Senão, ele vai retornar para a IA que teve algum erro e a IA vai tentar resolver esse problema. Ou seja, eu tenho Assets que ele copia, eu tenho Scripts que verifica a instalação, eu tenho arquivos de referência que ele usa como base e eu tenho o meu arquivo Skill. Nesse meu Skill, ele está com quantas linhas? Cento e poucas linhas, né?

**[05:55]** e sempre fazendo as referências, e daí a gente tem aquela história do Progressive Disclosure ali para a gente. Então, basicamente, isso acaba mudando muito o jogo e os superpoderes. Agora, imagina você ter coisas dessas parecidas, mas no contexto da sua empresa. Cada empresa, cada desenvolvedor tem uma necessidade diferente. Eu tive a minha necessidade diferente de trabalhar com Next.js, pelo fato dos tipos de ambientes diferentes que eu rodo o Next.js. Quando eu vou rodar na nuvem, a nuvem que eu digo é dependendo do tipo de... Sei lá, na OpenAI com o Codecs, ele não me permite, por exemplo, rodar containers docker, ou ele não permite eu me conectar com Postgres. Então, eu tenho que trabalhar com, sei lá, o PGLite. Então, essas coisas que acabam funcionando Na nossa máquina funciona, com o Docker funciona, em alguns ambientes onde você roda AI para codificar para você e você pode ir acompanhando pelo celular, isso não acontece muitas vezes. Você está em um sandbox extremamente limitado. Então, nesse caso, o que acontece é que você tem que customizar muita coisa. Então, o que eu posso dar de dica para vocês, galera, é adapte os seus projetos para uma realidade que você vai facilitar a vida do agente.

---

← [Colocando Skill em Pratica usando tmux](../m03-skills/fc08-m03-a21-colocando-skill-em-pratica-usando-tmux.md) · [AgentSkills.io e Finalização](../m03-skills/fc08-m03-a23-agentskills-io-e-finalizacao.md) →
