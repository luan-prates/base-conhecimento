---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 12
titulo: "Resolução de conflitos"
duracao: "07:07"
status: transcrita
conteudo_id: 17801
video_id: "d3c4063f-aef3-4ed3-afa9-10491dd1e780"
temas: []
---

# Resolução de conflitos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Video library implementada](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a11-video-library-implementada.md) · [Finalizando wave 3](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a13-finalizando-wave-3.md) →

## Resumo da plataforma

### Verificação de conflitos antes da pull request
Em desenvolvimento paralelo com `worktree`, a branch pode estar funcional isoladamente e ainda assim falhar na integração com a `main`. Por isso, a verificação de conflitos precisa acontecer antes da criação da PR, não apenas no momento do merge final. Essa checagem antecipa incompatibilidades estruturais e evita revisar uma branch que ainda não representa o estado integrável do sistema.

### Conflitos por adições paralelas
Conflito não surge apenas quando duas mudanças editam exatamente a mesma linha; ele também aparece quando duas features adicionam estruturas diferentes ao mesmo ponto de composição. Retomando o cenário de features paralelas, uma branch adicionou colunas de preferência e outra adicionou `VideoEvents` com helpers de repositório, gerando conflito no schema e no código associado. Resolver esse caso exige preservar as duas adições quando elas são compatíveis, em vez de escolher uma e descartar a outra.

### Merge sem perder comportamento já integrado
Quando o conflito atinge arquivos centrais, como schema do Prisma ou helpers de acesso a dados, a resolução correta precisa manter o comportamento das duas features. Aqui, preservar o repositório e `getViewWithPipelineRelations` significa garantir que a integração anterior de background continue existindo depois do merge. Resolver conflito, portanto, não é “fazer o Git aceitar o arquivo”; é reconstruir manualmente um estado coerente do sistema.

### Regeneração e instalação após resolver conflitos
Depois de ajustar conflitos em schema e dependências, o projeto pode exigir regeneração de artefatos e instalação de pacotes novos. Isso acontece porque o estado integrado da branch passa a incluir bibliotecas que antes não existiam naquele diretório, como dependências de Postgres ou OpenAI trazidas por outra feature. Sem essa etapa, o código pode até compilar parcialmente, mas o ambiente local não representa o resultado real do merge.

### Type check e testes pós-merge
O `type check` limpo confirma que a composição das features continua consistente no nível estático, mas isso não substitui validação funcional. O estado pós-merge precisa ser testado como um novo artefato, porque a integração cria combinações que não existiam quando cada feature foi validada separadamente. Por isso, os testes executados após resolver conflitos têm mais valor do que os testes rodados antes do merge.

### Critérios de aceitação no estado integrado
Lembra dos critérios de aceitação definidos por feature e da validação cruzada entre integrações? Aqui eles são reavaliados no sistema já mergeado, com aplicação aberta no browser e fluxo renderizando de ponta a ponta. O objetivo não é provar que a branch funcionava antes, mas confirmar que continua funcionando depois de absorver mudanças concorrentes.

### Falha esperada por ausência de credencial
Uma execução que mostra status `failed` nem sempre indica regressão. Se o pipeline mergeado tenta processar sem a OpenAI API key e falha por isso, o comportamento está correto porque a dependência externa não foi configurada naquele branch. A distinção importante é entre falha de integração e falha esperada de ambiente; a primeira bloqueia a entrega, a segunda precisa ser registrada para não gerar diagnóstico falso.

### Pull request como fechamento de um branch integrável
A PR só deve ser criada depois que a branch estiver sem conflitos, com dependências alinhadas, validações executadas e pendências commitadas. Nesse ponto, o texto da PR passa a documentar o que realmente será revisado: escopo, mudanças em persistência, server-side, UI, rotas, testes, conflitos resolvidos e plano de validação manual. Isso transforma a PR em evidência de integração concluída, não em pedido prematuro de ajuda para descobrir problemas.

## Transcrição

**[00:01]** Bom, pessoal, o seguinte, ele implementou e realmente, cara, ele conseguiu fazer, fez o upload, mostrou o vídeo aparecendo, pegou o thumbnail e tudo mais. Mas agora, o que eu quero é, se eu for criar uma pull request, eu provavelmente, eu acredito de uma forma bem forte, que possa ser que eu tenha, que eu possa ter conflitos. Então, eu vou colocar o seguinte, verifique se tem conflitos com o main. Antes de eu criar a PR. Caso tenha, corrija e garanta que os critérios de aceitação estejam funcionando.

**[00:48]** Vou colocar aqui para mim. Lembrando, pessoal, poderia estar criando uma nova sessão aqui e seria super recomendável, inclusive, principalmente por conta de janela de contexto. Eu estou com uma janela de contexto enorme aqui, então estou trabalhando dentro da mesma sessão. A gente vai focar muito mais em compactação, janela de contexto e coisas desse tipo na parte de harness, que ali a gente vai ter que ser muito mais estrito em diversas partes. Então vou dar um enter aqui para mim e vamos ver esse pensamento dele, onde ele vai verificar se tem conflito em relação ao main. Então, apesar de que um tem a parte de background, o outro é em relação a... Library. Não sei quantos arquivos esses caras compartilham em comum pra eles encontrarem conflitos, né?

**[01:40]** Mas eu acredito que vai ter conflito porque ele fez uma correção de uma feature 2 ali em relação à parte de cookies, né? Então, ele tá pensando aqui, rodando, e agora ele vai começar a comparar o branch ali, o orange man com o branch que a gente tá dentro dessa nossa work tree aqui e verificar se ele encontrou algum conflito. E olha aqui, ele andou, dois conflitos, são ambos de adições paralelas, eu adicionei colunas de preferência, e a Feature Set adicionou Video Events com Helpers de repositório, eu vou resolver mantendo as duas adições. Então agora ele vai mexer no esquema do Prisma aqui para a gente.

**[02:25]** Então vamos lá que agora dá -lhe ele resolver conflitos, se você olhar aqui eu não consigo nem criar uma PR mais aqui para a gente. Então, o repositório está preservado e a parte do getViewWithPipelineRelations também está preservada. Ou seja, ele manteve daquela feature de background, porque provavelmente teve alteração dentro de uma mesma tabela, dentro de um mesmo esquema, provavelmente ali. Então, ele está verificando se tem mais conflito e etc. E vamos lá, vamos aguardar esse cara trabalhar. Bom... Ele arrumou o conflito aqui e agora falou que não tem mais conflito e agora ele vai, como se diz, verificar, está gerando os arquivos de novo e ele falou que foi adicionado também as dependências Do Postgres e da OpenAI que ele precisa instalar, ou seja, que ele não tinha antes.

**[03:31]** Provavelmente agora ele tem que fazer novas instalações para pacotes que não existiam. Na video library porque o background, Aquela feature background provavelmente instalou a lib da OpenAI para conseguir trabalhar, Então agora ele está fazendo essas instalações, vamos aguardando aí galera, e Agora ele falou que o type check está limpo e que está tudo ok que o banco de dados agora está pronto para entrar novas tabelas e agora ele vai rodar ali os testes post-merge, ou seja, porque ele já fez, vamos dizer ali, um merge em tudo que ele tinha feito para que ele possa testar aí no meio da história. E agora ele falou que vai fazer o restante dos testes, só para você saber, eu estou dando pausa e continuando para a gente não ficar um tempão esperando, mas ele abriu a aplicação agora, entrou lá no browser e ele está verificando se os critérios de aceitação ainda ali funcionam.

**[04:35]** Aparentemente, a aplicação entrou e ele está verificando se aqueles critérios de aceitação ainda estão passando. Então, é interessante porque ele tinha rodado internamente e agora tudo renderizou. E o vídeo agora mostra o status failed porque o pipeline 07 mergeado tentou processar sem a OpenAI key, comportamento correto, porque... Esse branch específico, na hora que ele deu o merge, ele realmente não tem a API key da OpenAI. Então, esse aí é um ponto importante para a gente colocar, mas ele não teria mesmo, porque eu não coloquei, ele acabou de fazer o merge. Então, esse aí é um ponto importante. Então, esse aí é uma coisa que impede para que ele continue trabalhando.

**[05:25]** Mas ele colocou quais os conflitos que ele encontrou e... as dependências, o que ele fez e tudo mais, e beleza. Então, bom, ele rolou essa parada, então eu vou aqui e vou pedir para ele dar um create, uma pull request para mim, vai verificar se tem coisa que não está comitada, está verificando, e finalmente ele gerou a pull request, então eu vou clicar aqui, apareceu a minha pull request, com escopo, persistência, server side, a UI, as rotas, os testes que ele fez, mudanças que ele teve, ele falou aquela parada do cookie, o merge que ele teve que fazer ali com a main para conseguir resolver os conflitos e o plano de teste, aqui caso eu vá fazer isso aí manual, trouxe os commits e eu vou dar um merge aqui para a nossa main e eu vou dar aqui um delete branch agora aqui, beleza? Feito isso aqui, essa etapa aqui está concluída.

**[06:57]** Próximo vídeo a gente vê como é que fica o nosso outro processo do painel de administração do usuário. Vamos nessa.

---

← [Video library implementada](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a11-video-library-implementada.md) · [Finalizando wave 3](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a13-finalizando-wave-3.md) →
