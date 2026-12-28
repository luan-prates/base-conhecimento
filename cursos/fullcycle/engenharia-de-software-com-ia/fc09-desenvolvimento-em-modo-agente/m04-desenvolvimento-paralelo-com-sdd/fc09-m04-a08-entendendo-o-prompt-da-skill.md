---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 8
titulo: "Entendendo o prompt da Skill"
duracao: "12:36"
status: transcrita
conteudo_id: 17797
video_id: "5e7496e1-ecd4-4d1b-9fb6-1178a9bec59c"
temas: []
---

# Entendendo o prompt da Skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Skill de implementação](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a07-skill-de-implementacao.md) · [Executando agentes em paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a09-executando-agentes-em-paralelo.md) →

## Resumo da plataforma

### Resolução de inputs e descoberta de contexto
O prompt da skill começa pela resolução explícita dos inputs: localizar `spec.plan.md`, identificar padrões de feature, descobrir a `feature ID` e encontrar referências de PRD em `docs` ou em arquivos apontados diretamente. Essa etapa existe para evitar execução sem contexto mínimo e para permitir que o agente saiba exatamente qual feature implementar. Se a especificação não for encontrada, a execução deve abortar, porque seguir sem esse artefato compromete todo o restante do fluxo.

### Leitura integral de plano, especificação e critérios de aceitação
O agente precisa ler por completo o arquivo de plano e o arquivo de especificação, em vez de inferir parcialmente o conteúdo. No PRD, ele deve reconhecer diferentes formas de expressar critérios de aceitação, como seções nomeadas, siglas como `AC` e estruturas em checklist. Essa flexibilidade importa porque os documentos reais raramente seguem um único formato rígido, e a validação posterior depende de identificar corretamente esses critérios.

### Critérios ausentes e uso de `soft fail`
Quando o PRD não traz critérios de aceitação claros, a implementação ainda pode prosseguir, mas a ausência deve ser registrada como `soft fail`. Esse tratamento separa falta de completude documental de impossibilidade real de execução. O resultado é um agente que continua produtivo sem mascarar que a validação ficou incompleta.

### Exploração lazy da codebase
A exploração da `codebase` deve ser `lazy` e `on demand`, abrindo arquivos apenas quando a fase atual realmente precisa deles. Essa restrição reduz leitura desnecessária e ajuda a conter consumo de tokens, retomando a preocupação anterior com economia de contexto no trabalho com subagentes. Não é uma garantia de eficiência perfeita, mas impõe uma disciplina operacional útil em prompts longos.

### Overrides como camada de controle operacional
`Overrides` permitem substituir comportamentos padrão sem reescrever a skill inteira. Eles controlam, por exemplo, número máximo de tentativas antes de declarar `hard fail`, modo `full autônomo` ou pausado por fase, obrigatoriedade de testes e `linter`, e seleção de fases específicas para implementação. Esse desenho torna o prompt reutilizável: o núcleo permanece estável, enquanto o operador ajusta a execução conforme o cenário.

### Núcleo imutável e checklist rastreada pelo PRD
O `Immutable Core` concentra regras que não devem ser alteradas casualmente durante a execução, especialmente a checklist derivada do PRD. Retomando a lógica de contrato e critérios já estabelecida anteriormente, a skill usa essa checklist como referência persistente para saber o que foi implementado, validado, pulado ou desviado. Isso impede que o agente perca o alvo original ao longo de múltiplas fases.

### `Pre-flight` com verificação de dependências
Antes de implementar, a skill executa um `dependency check` sobre o grafo de dependências da feature. Se a feature depende de outra ainda não concluída, a execução deve abortar imediatamente, porque o estado atual do software não suporta aquela entrega. Essa regra conecta o prompt ao modelo de waves e dependências já definido no capítulo, mas agora como comportamento operacional do agente.

### Execução incremental com `skip` por estado já concluído
Durante a fase de execução, o agente segue o `plan.md` e pode dar `skip` em etapas já feitas ou já commitadas, usando o ID como referência. Isso evita retrabalho e permite retomar execuções interrompidas sem reiniciar tudo do zero. A implementação deixa de ser um fluxo linear cego e passa a ser sensível ao estado atual do repositório.

### Taxonomia de falhas: `hard fail`, `soft fail` e `pre-existing failure`
`Hard fail` é a falha que impede o trabalho de continuar, seja por ausência de dependência, impossibilidade real de executar uma etapa ou estouro do limite de tentativas. `Soft fail` ocorre quando a implementação avança, mas a validação não consegue comprovar completamente o resultado; um exemplo é a indisponibilidade de uma `OpenAI API` necessária apenas para certos testes. `Pre-existing failure` identifica falhas já existentes no sistema e não causadas pelo código alterado, evitando atribuição incorreta de regressões ao agente.

### Política de continuidade diante de limitações externas
Nem toda indisponibilidade externa deve interromper a execução. Se faltar uma credencial ou serviço usado apenas em validações secundárias, a skill pode continuar a implementação e registrar o impacto como `soft fail` afetando testes. Essa distinção é importante porque separa bloqueios estruturais de limitações ambientais temporárias.

### Estratégia de commit e cautela com `feature ID`
A convenção de commit deve, primeiro, tentar seguir o padrão dos últimos 10 commits do repositório. Se não houver padrão detectável, o prompt pode cair em um fallback que inclui a `feature ID`, mas isso é uma decisão didática, não uma recomendação universal para produção. Acoplar mensagens de commit, comentários ou rastreamento interno ao identificador do PRD pode gerar ruído e perda de significado para humanos, especialmente em projetos com múltiplas frentes paralelas.

### Verificação final e relatório estruturado
A validação final combina execução de suíte, navegação por componentes, rotas e `schemas`, `recheck` dos critérios de aceitação e um `smoke check` do ambiente em execução. O objetivo não é apenas saber se o código compila, mas detectar regressões e medir aderência à especificação e às integrações `cross-feature`. O `final report` precisa devolver status de conclusão, branch usada, critérios aprovados, regressões encontradas, desvios adotados, problemas pré-existentes, instruções reaplicadas, itens ignorados e, se houver aborto, a razão exata.

### Recap final, redundância útil e casos de borda
As últimas instruções do prompt funcionam como um `recap` de comportamento, porque modelos tendem a dar mais peso ao trecho final. Por isso, vale reforçar regras como nunca declarar sucesso com regressão e nunca pular verificações obrigatórias; essa redundância é deliberada, não descuido. `Edge cases` também devem ser explicitados no fim, com respostas claras para ausência de PRD, `spec` ou dependências, porque comportamento indefinido em bordas costuma produzir decisões inconsistentes.

### Especificidade suficiente sem limitar demais o modelo
Prompts detalhados ajudam a estabilizar comportamento, mas excesso de prescrição pode reduzir a capacidade do modelo de encontrar soluções melhores. O ponto de equilíbrio é descrever restrições, critérios e abort conditions sem microgerenciar cada passo desnecessariamente. À medida que os modelos evoluem, parte dessas instruções tende a ser removida para preservar autonomia útil em vez de impor obediência cega.

## Transcrição

**[00:00]** Bom, pessoal, então é o seguinte. Olha aqui essa skill que eu acabei colocando. Então, a primeira coisa que eu falei é para ele resolver os inputs. Ou seja, para ele procurar o spec .plane.md, procurar esses padrões de features, para ele saber a feature ID, caso passe. Normalmente, por padrão, ele está na pasta docs e para ele procurar referências explícitas de arquivos de PRD. Se você olhar aqui, uma coisa que é importante eu dizer, pessoal, cada vez mais os nossos modelos são mais inteligentes. Da forma como eu estou colocando aqui, eu estou forçando ele a parsear algo. de uma forma mais explícita. Então, você vai perceber que ao longo do tempo, ou provavelmente, eu não precisaria ser tão explícito dessa forma, porque provavelmente o agente já seria capaz de descobrir tudo isso.

**[00:54]** Então, apenas uma observação. Mas eu deixei isso aqui mais forte, mais, como se diz, mais explícito aqui para ele. E por quê? Porque caso ele não encontre a especificação, eu vou pedir para ele abortar aqui para mim também. Então, basicamente, é isso. Outra coisa, eu pedi para ele ler completamente o arquivo de plano e também o arquivo de especificação, falando o que ali esse cara tem dentro. E também, para ele entender que o PRD tem, basicamente, critérios de aceitação. Ou seja, para ele buscar algo como critérios de aceitação, Critérios eu coloquei em português, inclusive. AC, Typical Shape, tipo espécies de checkbox. Então, tudo isso pode ser considerado como critérios de aceitação que ele vai utilizar na hora que ele for fazer verificações.

**[01:49]** Se o PRD não tiver nenhum critério, ele vai, na realidade, seguir. E ele pode colocar isso sobre soft fails, caso ele não consiga passar ali para a gente. E aí eu coloquei algumas coisas bem simples aqui. Você não precisa explorar o codebase mais do que você precisa. Você pode abrir os arquivos de forma lazy, ou seja, on demand. Eu não quero que ele leia tudo ao mesmo tempo. Ou seja, vá trabalhando de acordo com a fase que você vai utilizar. O que eu estou tentando aqui é minimizar a utilização um pouco de tokens. Isso não necessariamente vai garantir. Outra coisa. Apply overrides. Então, por exemplo, algumas coisas eu coloquei ali para ele como padrão. Por exemplo, toda vez que ele tentar algo e que pode dar para ele um hard fail, ele vai tentar três vezes. Se ele não conseguir, ele vai simplesmente parar ali para mim.

**[02:53]** Então, o que eu estou falando para ele é, olha, se você estiver fazendo algo que não der certo, tente cinco vezes, tente dez vezes. Então, ele fica no ciclo, porque eu não quero que ele fique rodando para sempre dentro de um loop que nunca vai acabar. Outra coisa, eu posso falar que, por padrão, ele é full autônomo, ou seja, Eu não quero que ele fique parando para cada fase que ele terminar. Mas, se eu quiser, eu posso pedir para ele, olha, para cada fase, pare ali para ele. Para cada fase que ele terminar, um commit por fase ali para ele. E depois, para cada key, se eu quiser, eu posso falar para ele, olha, você não precisa testar, você não precisa fazer o linter e etc. E, caso eu fale para ele, por padrão, ele vai implementar todas as fases, mas eu posso falar, olha, implemente a fase 1, a fase 2. Então, são overrides simples que somente para ele ter ali como guia de coisas que eu posso pedir para ser substituído.

**[03:55]** Não que outras informações que eu passe, ele não vai utilizar. Então esse aí é um ponto importante aqui para a gente. Immutable Core, basicamente a checklist. Ela tem que ser sempre traqueada, ali baseado no PRD, e agora aqui tem a parte de pre-flight, que é o dependency check, então ele vai verificar se as dependências, se os grafos de dependência estão todos corretos, ou seja, se eu posso desenvolver realmente aquela feature no momento que o software está, porque às vezes eu estou tentando desenvolver uma feature que tem um outro pré-requisito que não foi feito ainda, então ele vai abortar esse tipo de coisa, e aí... a fase de execução, ou seja, ele vai seguir o meu plano .md e ele vai dar um skip se isso aqui já foi feito, ou se já está comitado, baseado no ID, e a implementação, e ele vai implementar.

**[04:53]** E aqui, toda vez que ele fizer uma fail, algo que não deu certo ali, para ele guardar ali para ele que isso aqui pode ser uma soft fail. Abortar, rodar somente quando tem dependências faltando ou quando tiver um hard fail que passe o limite. Ali ele realmente vai parar de trabalhar. E quando, aqui nesse caso, está faltando uma OpenAI API que não está available, eu falei para ele assim, olha, você não precisa parar de rodar. Isso aqui pode ser um soft fail afetado por teste. Mas você pode, por exemplo, terminar a implementação desse serviço caso ele já esteja escrito, tá? Então, eu não estou falando nesse caso da chave que ele precisa parar porque ele tem testes automatizados.

**[05:40]** Eu pedi para ele continuar de qualquer forma. E eu pedi aqui para ele validar, né? Então, primeira coisa para ele inspecionar os comandos, né? E aqui eu defini para ele o que é hard fail, né? Ou seja, quando você não tem ou você não consegue fazer algo que realmente vai trabalhar ali para ele. O soft fail é quando ele não consegue validar completamente aquilo que ele fez. Então, isso aí é um ponto importante para a gente. E eu tenho uma fail que é chamada pre-existing failure, que é quando uma validação falhou, mas não está atribuída ao código que foi mudado ali naquele momento. Ou seja, pode ser algo que já existia antes ali para mim. E depois eu tenho o commit.

**[06:25]** Estou falando aqui para ele fazer o commit. E nesse caso, pessoal, Novamente, por favor, eu estou pedindo o seguinte, para ele seguir o padrão dos últimos 10 commits da forma como foi feita. Se não tiver nenhum padrão, eu estou pedindo para ele, quando ele for criar uma feature, ele coloque o ID da feature. Isso aqui, na minha opinião, no dia a dia, não é necessariamente uma boa ideia. Porque não faz muito sentido... para nós humanos, ou para tracking, etc., saber o ID de uma feature, sendo que não necessariamente esse projeto... Imagine que eu tenho várias features de várias implementações e eu tenho features com nomes iguais. Isso aí pode gerar algum grande problema. Então, eu teria que ter uma certeza muito grande de que eu sempre vou trabalhar com SDD dessa forma e etc.

**[07:18]** Então, eu não amarraria num projeto em produção ou qualquer coisa. Eu não pediria para que ele colocasse... absolutamente nada referente à ID de feature ou qualquer coisa baseado num PRD ou comentários realizados dentro do seu código baseado na feature X que foi colocada. Eu estou colocando aqui muito mais para fins didáticos aqui no nosso caso. E aqui, para ele fazer a verificação final, rodar a switch para verificar se tem regressões. Entrar e navegar ali sobre os componentes, as rotas, os esquemas, e fazer um recheck de regressão nos critérios de aceitação e verificar um smoke check no ambiente, ou seja, ele sobe o ambiente, garante que as coisas estão funcionando ali somente para garantir ali.

**[08:09]** E depois ele vai ter o resultado do que ele vai terminar, se foi tudo certo, se foi... completado, mas com algumas regressões, ou se está incompleto, está faltando isso aqui, que ele não fez, ou se ele abortou na fase tal, por conta de alguma coisa. E aqui tem o final report, que eu coloquei como que ele deve retornar o resultado daquela implementação. Se foi o sucesso, quais são as frases, qual foi o branch que ele colocou, quais os critérios que passaram, quais foram os critérios de integração cross-feature que passaram, o que faltou da especificação. Nesse caso que estava colocando, quais as regressões que ele achou, quais são os desvios, ou seja, ele teve que adaptar porque não estava tão explícito para ele e esses desvios podem ir aos poucos mexendo ali com o nosso software, né?

**[09:00]** Problemas pré-existentes, o que ele reaplicou daquilo que estava nas instruções iniciais, né? E o que ele ignorou e etc. E se ele abortou, qual que é a razão, né? Então eu coloquei algumas regras aqui no final, somente para você saber, tá? Tem algo muito interessante em relação a modelos de comportamento é que normalmente no final de uma skill, de um prompt ou alguma coisa, você pode fazer um resumo do que ele tem que trabalhar. Normalmente o modelo sempre vai dar um bias pelas últimas instruções ali. Então, normalmente você faz um recap aqui. Ou seja, sempre para ele fazer isso e para ele nunca fazer um sucesso. Caso ele, por exemplo, arriscou uma regressão. Para ele nunca pular uma verificação.

**[09:47]** Existem algumas coisas bobas, né? Que podem parecer redundantes, mas às vezes redundâncias ajudam. Como que você vai descobrir essas redundâncias ao longo do tempo? Quando você pedir para ele fazer alguma coisa e mesmo pedindo, ele ainda está se comportando de forma diferente. Então, o que você vai fazer? Você vai lá e vai... ser mais redundante ou mais específico ou colocar um important de uma forma que chame mais atenção do modelo para ele seguir aquele passo, tá? Então, existem alguns pontos aqui de never e always que vale a pena você colocar, mas não necessariamente todos esses itens aqui necessariamente eu precisaria. Eu já coloquei aqui como padrão, como resumo na hora que eu fui fazer esse prompt, tá? Expliquei novamente como... que é freeform, eu posso passar as instruções. E aqui, edge cases, ou seja, são casos de borda.

**[10:44]** O que acontece caso tal situação que não está prevista ali em cima? O que faz? Então, se não achar o PRD, aborta. Se não achar o SPEC, também aborta. Se não achar as dependências ali, etc., mostra com uma mensagem clara. Então, tudo... que ele achar que pode ser inconsistente, ou casos de borda, edge cases, eu acabei colocando aqui. Então, basicamente, essa ideia, você pode ler com calma aqui esse prompt. Normalmente, não é nada perfeito, isso aqui foi feito especificamente para a implementação desse curso, para falarmos de SDD. E o mais importante é o que eu falo para vocês. O importante é que quando você entende essas estruturas, você vai ser capaz de criar o seu próprio, tá?

**[11:35]** A coisa mais bacana do mundo é você ter orgulho de utilizar aquilo mesmo que você criou, porque no momento que a gente tá para trabalhar com a IA, cada desenvolvedor tem o seu jeito, né? Então, eu não acho que vai ter um framework salvador que vai resolver tudo. Eventualmente, tenha para grande parte dos problemas, mas... Para as peculiaridades, é super importante que a gente entenda as coisas, tá? E cada vez os modelos ficam mais inteligentes e cada vez muitas dessas instruções a gente vai ter que ir diminuindo porque senão a gente vai acabar limitando o nosso modelo, tá? Quando você coloca muita coisa do que ele precisa fazer, de como ele tem que fazer, mas ele vai deixar de fazer algo que ele poderia fazer melhor porque você limitou ele.

**[12:22]** E às vezes você é mais limitado do que seu próprio modelo, dependendo do tipo de problema que você vai pedir para ele resolver. Fechou? Então, vamos nessa, porque no próximo vídeo a gente vai pedir para ele começar as implementações. Vamos nessa.

---

← [Skill de implementação](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a07-skill-de-implementacao.md) · [Executando agentes em paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a09-executando-agentes-em-paralelo.md) →
