---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 13
titulo: "Finalizando wave 3"
duracao: "07:03"
status: transcrita
conteudo_id: 17802
video_id: "75238b3f-70bc-422e-80de-cb3df77202e4"
temas: []
---

# Finalizando wave 3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Resolução de conflitos](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a12-resolucao-de-conflitos.md) · [Considerações finais](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a14-consideracoes-finais.md) →

## Resumo da plataforma

### Rebase como estratégia de integração final
Quando um branch ainda não foi consumido por outras pessoas, rebase costuma ser a forma mais simples de alinhar uma feature com o estado mais recente da `main` e das demais features já integradas. Nesse cenário, reescrever o histórico não cria impacto externo relevante e produz uma sequência de commits mais linear, o que facilita revisão, merge e rastreabilidade. A escolha muda quando terceiros já basearam trabalho naquele branch, porque o custo de reescrever commits passa a afetar outras cópias locais.

### Conflitos aumentam com entrega paralela
Desenvolvimento paralelo acelera a entrega, mas aumenta a frequência de conflitos porque várias features alteram áreas próximas do sistema ao mesmo tempo. Isso não indica falha do processo; é uma consequência natural de throughput maior e integração mais frequente. O ponto operacional importante é assumir conflito como parte do fluxo e tratá-lo cedo, antes que divergências se acumulem.

### Conflitos típicos em artefatos compartilhados
Retomando o uso de worktrees, bancos por feature e validação isolada, a integração final concentra conflitos em arquivos e artefatos compartilhados, como Prisma, setup de testes E2E e configurações de execução. Mudanças em preferências de visualização, campos como `lastLogin` e ajustes em `global setup` tendem a colidir porque várias features dependem da mesma infraestrutura. Já arquivos que não compartilham caminhos lógicos, como certos módulos isolados, podem passar por auto-merge sem intervenção.

### Regeneração de Prisma e reexecução de migrações após rebase
Quando o rebase altera o estado do schema ou combina mudanças vindas de outras features, regenerar os arquivos do Prisma e rodar migrações novamente deixa o ambiente coerente com o novo histórico. Isso evita validar uma feature com client desatualizado ou com banco em estado incompatível. A reexecução dos testes depois dessa etapa confirma que a integração não quebrou contratos já aceitos.

### Configuração resiliente para ambientes paralelos
Ajustes como substituir porta fixa `3000` por `APP_PORT` em Playwright reduzem atrito em execuções paralelas, porque cada instância do sistema pode subir em uma porta diferente sem quebrar automações. O mesmo raciocínio vale para respeitar arquivos versionados, como `launch.json`, quando a convenção do projeto já define como o ambiente deve ser compartilhado. Em integração paralela, parametrização vale mais do que suposições embutidas.

### Pull request como fechamento auditável da feature
Depois de resolver conflitos, refazer geração de artefatos e rerodar testes, a pull request vira o ponto de consolidação do trabalho: ela registra plano executado, desvios, estratégia de integração e evidências de validação. Isso complementa o relatório estruturado já definido anteriormente e transforma o merge em uma decisão auditável, não em um simples envio de código. Deletar o branch após o merge encerra o ciclo e reduz ruído operacional.

### Limites da autoavaliação do mesmo agente
Um agente que implementa e testa a própria feature tende a validar o sistema com os mesmos pressupostos usados durante a construção, o que reduz a confiabilidade da revisão. Por isso, o próximo nível de maturidade não é apenas gerar código a partir de especificação, mas também controlar janela de contexto, usar harness externo e fazer um agente revisar o trabalho do outro. A automação continua útil, mas precisa de mecanismos de verificação independentes para ganhar robustez.

## Transcrição

**[00:00]** Bom, pessoal, e agora voltamos aqui à nossa última feature que a gente pediu para ele entregar em paralelo, que é o painel administrativo. Ele fez, testou aqui, trouxe e fez, mostrou para a gente os critérios de aceitação, cross-feature integration, desvios que ele fez, ele adicionou wrappers, banner de concorrência pela página, encontrou três bugs, inclusive viu aquela história do get session. Provavelmente a gente vai ter que ajustar essa parte de conflito. Viu que o launch.json tava versionado, não mexeu. Achou alguma coisa, se eu não me engano, no Playwright, onde ele tava forçado à porta 3000, ele mandou pegar da porta app port, por padrão. Então, em tese, ele terminou aqui.

**[00:49]** Mas agora eu vou fazer a mesma coisa, né? Verifique conflitos com o main para fazermos o que aqui. Origin, para criarmos uma pull request. E agora, vamos lá, porque provavelmente lá vem conflito aí, galera. Então, isso aí é algo que, como que eu posso dizer? Conflito existe e sempre existiu, e eu acredito que você sempre passou por isso. O que eu percebo agora é que, como a gente entrega muito, muito mais rápido, e a gente faz muita coisa em paralelo, cada vez mais os conflitos vão aparecendo.

**[01:35]** Então, isso aí é um ponto importante. Agora, vamos deixar ele rodar aqui. Ele vai tentar fazer um merge com o main e vai tentar pegar ali os principais conflitos e eu acho que a gente vai passar mais ou menos por todo aquele processo que a gente passou antes ali com a feature anterior. Ele falou que encontrou dois conflitos ali. Um conflito é do Prisma, conteúdo... em relação à preferência de visualização da biblioteca, com o Last Login, E2Z Global Setup, onde ele criou uma parte para testes E2Z, e Auto Merge Limpo sem intervenção do Storage.ts, que vem também dos outros contextos, nenhum toca nos caminhos, próximos passos, opções aqui, vou colocar, corrija os conflitos para darmos...

**[02:31]** Merge. Eu vou botar para ele fazer merge mesmo, ao invés dele querer fazer rebase. Ele poderia ter feito um rebase que já estaria resolvido. Mas pensando bem, galera, o seguinte, nunca ninguém deu pull ou usou esse meu branch que eu estou utilizando antes de mim. Concordam comigo? E como a feature 04 e 07 já estão implementadas, é muito melhor eu partir do princípio que eu estou fazendo o rebase em cima dessas features, ou do que, como se eu tivesse partido do bem. Então, é melhor eu fazer o rebase, fica muito mais fácil, a não ser que eu tivesse um risco de outras pessoas, que nesse momento eu sei que eu não tenho, terem utilizado o meu branch.

**[03:21]** Porque daí teria que sair reescrevendo os commits. Então, na realidade, Eu vou falar o seguinte, vou pedir para ele assim, faça o rebase aqui para mim. E depois, vou colocar, faço o rebase. Vamos lá. Então, agora ele vai pegar o conflito ali do rebase para conseguir fazer o ajuste. Prontinho, ele fez o rebase e ele está falando que a minha Ocurrity está limpa e que o meu Prisma, que ele está fazendo a geração dos arquivos do Prisma novamente, rodando as migrações e provavelmente vai rodar os testes novamente, que foi aquilo que eu pedi lá naquele Cloud MD.

**[04:17]** Mas assim fica muito mais linear os nossos merges na main com o rebase. Então, nesse caso, faz mais sentido para a gente. Então, vamos aguardar esse cara fazer isso. E agora, ele falou que fez o rebase, rodou os testes aqui, fez os testes que ele queria. E agora, eu vou dar um commit com o push .pr para ele fazer o push para mim e gerar a pull request que eu estou querendo. E vamos lá, galera. Temos três features que a gente conseguiu fazer ali de forma paralela. Eu não sei se vocês perceberam, mas como que a gente chega com um nível de, como que eu posso dizer, com um poder muito maior nesses aspectos quando nós estamos, como que eu posso dizer, rodando as coisas em paralelo.

**[05:11]** A gente poupa muito tempo e tudo isso baseado em uma especificação. Mas é aquilo que eu te falei, não tem mágica, você vai ter conflito, vai encontrar erro, você vai ter que continuar testando e etc. Obviamente, o nosso objetivo aqui nesse curso não é que você... a gente desenvolva um software e a gente fique vendo os detalhes de implementação, da qualidade, isso acaba entrando numa outra seara. Nosso principal ponto nesses capítulos aqui é entender como fazer uma especificação gerar código. Depois a gente vai entender como que com uma especificação e com código e com harness que não seja apenas do nosso agente, sei lá, do Cloud Code, do Codex e etc., a gente consiga, de forma geral, colocar essas rédeas aí na nossa IA.

**[06:07]** Conseguir controlar melhor a janela de contexto, fazer um agente revisar o trabalho do outro, porque o próprio agente que desenvolveu está fazendo o próprio teste. Isso aí é algo que não funciona na maioria das vezes, como posso dizer, não é algo tão confiável aí nesses casos. Então ele criou aqui a minha pull request, botou tudo o que ele fez, o plano, falou que inclusive fez o rebase e etc. E eu vou dar um merge na minha pull request, vou dar um delete aqui no meu branch. E aí galera, finalmente a gente terminou essa Wave 3 do desenvolvimento das nossas features. Então, no próximo vídeo eu quero trazer alguns outros esclarecimentos que eu acredito que são importantes.

---

← [Resolução de conflitos](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a12-resolucao-de-conflitos.md) · [Considerações finais](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a14-consideracoes-finais.md) →
