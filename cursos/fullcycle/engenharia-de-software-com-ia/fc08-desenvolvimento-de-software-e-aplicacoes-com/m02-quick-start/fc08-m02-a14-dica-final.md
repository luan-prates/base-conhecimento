---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Quick start"
aula: 14
titulo: "Dica final"
duracao: "03:25"
status: transcrita
conteudo_id: 17401
video_id: "b34411cb-b89d-4fc5-bcfa-296bd35592a5"
temas: []
---

# Dica final

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Quick start](fc08-m02-quick-start.md)

← [Otimizando arquivos existentes](../m02-quick-start/fc08-m02-a13-otimizando-arquivos-existentes.md) · [Introdução ao Project Skills](../m03-skills/fc08-m03-a01-introducao-ao-project-skills.md) →

## Resumo da plataforma

### Extrair da IA os pontos em que ela sofreu
Pedir à IA que elenque, de forma extremamente concisa, os pontos em que ela encontrou dificuldade transforma uma sensação difusa de “essa tarefa foi ruim” em insumo operacional reutilizável. O valor dessa prática está em capturar exatamente onde houve hesitação, erro recorrente ou inferência inadequada, sem depender apenas da memória do time. A pergunta precisa ser feita ao final de uma tarefa que funcionou, mas custou mais do que deveria. O resultado esperado não é uma análise longa, e sim uma lista curta de obstáculos que possam virar instruções melhores no arquivo.

### Converter dificuldade em atualização do arquivo
Retomando o arquivo de inicialização já construído, a nova camada aqui é usar a dificuldade real do agente como critério de edição. Se a IA relata que errou porque uma regra estava implícita, porque uma seção estava vaga ou porque faltava contexto inicial, essa dificuldade deve ser convertida em ajuste textual objetivo. Em alguns casos, basta acrescentar uma linha; em outros, é melhor reestruturar seções, enxugar trechos pouco úteis e detalhar pontos que realmente alteram a execução. O arquivo melhora quando cada mudança responde a um erro observado, não a uma preferência abstrata de documentação.

### Redução progressiva de erros recorrentes
Erros recorrentes não devem ser tratados como custo inevitável do uso de IA. Quando o mesmo tipo de falha aparece mais de uma vez, isso indica que o contexto inicial ainda não está prevenindo aquele comportamento. Ao registrar a dificuldade no arquivo, o próximo ciclo começa com menos ambiguidade e menos exploração desnecessária. Esse acúmulo de correções reduz atrito operacional e aumenta a precisão do agente ao longo do projeto.

### Revisão contínua do documento vivo
O arquivo não evolui apenas por crescimento; ele também precisa ser reorganizado periodicamente. Conforme novos detalhes entram, algumas partes ficam grandes demais, outras perdem relevância e certas instruções precisam ser movidas, resumidas ou refinadas. Essa revisão contínua mantém o documento vivo sem deixá-lo inflado. A regra prática é simples: o que continua evitando erro merece permanecer visível; o que deixou de ser decisivo pode ser encolhido.

### Diagnóstico quando a IA sofre demais
Se a IA sofre muito o tempo todo, o problema pode não estar apenas na falta de uma linha no arquivo. Dificuldade excessiva e persistente costuma apontar falhas mais estruturais no workflow, no prompt ou no próprio codebase. Nesse cenário, perguntar “por que foi difícil?” continua útil, mas a resposta deve servir também como diagnóstico do processo, não só como insumo documental. O objetivo não é normalizar sofrimento operacional, e sim identificar a origem do atrito e corrigi-la.

### Melhoria do contexto inicial e custo do modelo
Quando o contexto inicial fica mais preciso, tarefas complexas deixam de depender tanto de modelos mais caros e lentos. Isso acontece porque parte da “inteligência” necessária para executar bem a tarefa passa a estar embutida no contexto operacional acumulado pelo time. Em vez de pagar repetidamente pela mesma inferência, o projeto registra o aprendizado e o reaproveita. O efeito prático é conseguir mais previsibilidade com modelos mais rápidos e baratos, sem sacrificar qualidade nas tarefas recorrentes.

### Passo a passo de aplicação
Ao terminar uma tarefa que exigiu muito esforço da IA, peça que ela liste de forma extremamente concisa os pontos em que encontrou dificuldade e que poderiam entrar no `cloud.md` para evitar erros futuros. Revise essa lista e transforme cada item em uma atualização concreta: nova regra, ajuste de redação, reorganização de seção ou detalhamento de contexto inicial. Depois, use o arquivo atualizado no próximo ciclo e observe se o erro desapareceu ou diminuiu. Se o problema persistir, trate isso como sinal de que a instrução ainda está vaga ou de que a causa real está no workflow, no prompt ou no codebase.

## Transcrição

**[00:01]** Bom, pessoal, para a gente concluir, acredito que, a partir de agora, eu espero que você crie o seu arquivo .md ou que você revise esse cara, sente com o seu time para você revisar. Agora, eu tenho uma dica que eu utilizo constantemente. e faz muito sentido, tá? Você pode fazer isso por comando, você pode fazer isso escrevendo, você pode usar recursos da sua própria ideia, da sua ferramenta, que é o seguinte, quando você, por exemplo, terminar uma tarefa e você viu que foi difícil essa tarefa, ou você viu que aí errou pra caramba, mas depois Ela conseguiu acertar? Terminou a sessão e funcionou? O que você pode escrever algo do tipo? Percebi que você achou alguns pontos complexos durante esse processo de desenvolvimento. Elenque esses pontos de uma forma extremamente concisa para que eu coloque no meu Cloud MD, por exemplo, para evitar erros futuros.

**[01:13]** Quando você fizer isso, você vai ficar surpreso com o quê no final das contas? Ele vai pegar exatamente aqueles pontos que ele apanhou e vai trazer ali pra você. E daí você pode colocar ou pedir pra ele editar e reestruturar ou ajustar as sessões. Mas, toda vez que você sentir que teve algo muito difícil que a IA fez, você pode perguntar pra ela o porquê que foi difícil. E aí, quando ela desabafar com você, o que você vai fazer? Você vai pegar essa parada e vai colocar no seu arquivo. Você vai perceber que, ao longo do desenvolvimento, mais e mais detalhes você vai pegar. e daí você vai perceber que você vai ter que recomeçar a reestruturar as seções do arquivo, algumas coisas você pode encolher um pouco mais, algumas coisas você tem que detalhar um pouco mais, mas esse desenvolvimento é vivo, entende? Então, sempre pergunte pra IA.

**[02:08]** Sempre pergunte, por que você sofreu tanto? E se ela estiver sofrendo toda hora muito, aí provavelmente ou é o seu workflow, ou é o seu prompt, ou é o seu codebase, tem alguma coisa muito errada. E a não é para ficar apanhando muito para desenvolver uma determinada coisa. Se ela erra muito em algum aspecto, esse erro dá para ser evitado na próxima vez, se você conseguir pontuar isso para ela. E por isso que esse... Esse feedback loop é importante porque cada vez mais você vai passar menos raiva e a IA vai ficando cada vez mais precisa porque aqueles erros que ela sempre foi cometendo cada vez mais vão desaparecer e cada vez mais você vai poder utilizar o modelo mais barato, o mais rápido, para fazer coisas que às vezes são até complexas e que normalmente você precisaria de um modelo mais inteligente, mais caro e mais lento para fazer isso, beleza? Então, galera, sigam essas dicas. Espero que você tenha curtido esse capítulo.

**[03:12]** Acredite que ele é um dos capítulos mais importantes, eu acho, do curso, apesar de parecer algo muito básico, mas não é, tá? Então, leve muito a sério, espero que você tenha curtido e vamos embora, porque tem bastante coisa aí pra gente ver.

---

← [Otimizando arquivos existentes](../m02-quick-start/fc08-m02-a13-otimizando-arquivos-existentes.md) · [Introdução ao Project Skills](../m03-skills/fc08-m03-a01-introducao-ao-project-skills.md) →
