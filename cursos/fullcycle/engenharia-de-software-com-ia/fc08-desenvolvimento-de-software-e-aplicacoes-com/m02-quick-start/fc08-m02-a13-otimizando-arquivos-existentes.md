---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Quick start"
aula: 13
titulo: "Otimizando arquivos existentes"
duracao: "07:12"
status: transcrita
conteudo_id: 17403
video_id: "d18a23c8-13b5-41d2-8b31-7944e0dc84fb"
temas: []
---

# Otimizando arquivos existentes

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Quick start](fc08-m02-quick-start.md)

← [Evolução](../m02-quick-start/fc08-m02-a12-evolucao.md) · [Dica final](../m02-quick-start/fc08-m02-a14-dica-final.md) →

## Resumo da plataforma

### Detectar conflitos antes de enxugar
Um arquivo legado de inicialização não deve ser podado diretamente; primeiro ele precisa ser validado contra si mesmo. Contradições, regras duplicadas e instruções incompatíveis distorcem o comportamento do agente com mais força do que a ausência de contexto. Por isso, o primeiro uso do prompt é pedir que a IA localize conflitos explícitos e implícitos, apontando onde uma orientação invalida outra. Essa etapa transforma a refatoração em diagnóstico, não em simples redução de texto.

### Extrair apenas os fatos centrais
Depois da limpeza inicial, o arquivo principal deve reter somente fatos e aspectos que participam do core das decisões da aplicação. O critério prático é manter o que altera comportamento recorrente do agente e mover o que é complementar, especializado ou situacional. Retomando a distinção já estabelecida entre contexto sempre carregado e conhecimento sob demanda, o arquivo principal fica com o que precisa influenciar quase toda interação. O ganho não é apenas concisão: é foco operacional.

### Externalizar conteúdo sem perder utilidade
Quando um bloco continua útil, mas não precisa permanecer no carregamento permanente, ele deve ser movido para arquivos auxiliares ou para Skills. Essa externalização preserva o conhecimento sem transformar o arquivo principal em inventário inchado. A ligação entre os artefatos precisa ser explícita, para que o agente saiba onde buscar o detalhe quando a tarefa exigir. Separar não significa esconder; significa reposicionar o conteúdo no nível correto de carregamento.

### Gatilhos e triggers de carregamento
Gatilhos são condições que indicam quando um arquivo auxiliar ou Skill deve ser consultado. Eles existem para evitar tanto o excesso de contexto inicial quanto a dependência de descoberta aleatória pelo agente. Um gatilho útil descreve a situação de uso, como um tipo de tarefa, erro recorrente ou decisão específica que exige aquele conhecimento. Sem esse mecanismo, a externalização pode reduzir o tamanho do arquivo principal, mas também reduzir a chance de o conteúdo certo ser carregado na hora certa.

### Transformar instruções vagas em regras concretas
Frases genéricas como “use boas práticas” não orientam ação verificável e, por isso, não ajudam na execução. O trabalho de refatoração consiste em converter abstrações vagas em regras observáveis, com condição de uso e efeito esperado. Uma forma eficaz de fazer isso é pedir que o próprio agente explicite quando a orientação se aplica, por que ela importa e que decisão concreta ela altera. Quando a instrução responde a essas perguntas, ela deixa de ser slogan e vira política operacional.

### Usar o prompt como ferramenta de refatoração
O prompt não serve apenas para reescrever texto; ele organiza o processo de análise do arquivo legado. A sequência útil é: detectar conflitos, separar fatos centrais, identificar o que deve ser externalizado, propor gatilhos de carregamento e reescrever regras vagas em termos concretos. Esse fluxo produz um arquivo mais curto sem perder informação decisiva. Como o prompt é instrumento de trabalho, ele pode e deve ser ajustado até gerar um resultado compatível com o projeto.

### Revisar o resultado gerado
Depois que a IA atualiza o `.md` principal e cria os novos arquivos, a refatoração ainda não terminou. Esses artefatos passam a influenciar diretamente o comportamento futuro do agente, então precisam de revisão crítica, como já ocorre no code review desse tipo de arquivo. O ponto de verificação aqui não é só qualidade textual, mas também coerência entre arquivo principal, links e conteúdo externalizado. Um conjunto bem escrito, porém mal distribuído, continua produzindo ambiguidade.

### Evitar minimalismo excessivo
Concisão não é sinônimo de esvaziamento. Um arquivo principal pequeno demais pode perder informações que ajudam o agente o tempo todo, o que força inferência desnecessária e reabre erros já conhecidos. O equilíbrio correto mantém o núcleo operacional sempre carregado e desloca apenas o que realmente pode ser consultado sob demanda. A meta é sustentabilidade do arquivo, não austeridade textual.

### Ajustar a distribuição ao momento do projeto
A mesma informação pode mudar de lugar ao longo do tempo. Retomando o exemplo em que certos trechos de código ainda permanecem no arquivo principal, isso faz sentido quando não existe Skill correspondente e aquele detalhe continua decisivo no estágio atual do projeto. Conforme o conhecimento é estabilizado e externalizado, essas responsabilidades podem migrar para outros arquivos ou Skills. A organização ideal, portanto, depende do momento do projeto e dos erros reais que o agente ainda comete.

### Critério final de manutenção
Se uma informação gera erro recorrente e o agente ainda não consegue captá-la sozinho, mantê-la temporariamente no arquivo principal é uma decisão válida. Esse critério vale especialmente enquanto o modelo, as Skills ou os artefatos auxiliares ainda não cobrem bem aquele ponto. A refatoração de um arquivo legado não busca pureza estrutural; busca reduzir erro operacional sem perder previsibilidade. O arquivo continua vivo e deve ser redistribuído conforme o sistema amadurece.

## Transcrição

**[00:01]** Bom, pessoal, e agora a gente vai cair num outro caso, tá? Que é o seguinte, você, nesse momento, já tem um Cloud MD, um Codecs MD, um Agents MD, não interessa qual arquivo, e esse arquivo está bem diferente das recomendações que eu acabei dando aqui. O que você pode fazer? Principalmente se esse seu arquivo estiver muito grande, tá? Eu tenho um prompt aqui que eu criei ao longo do tempo, me baseei em diversos outros prompts também, mas a ideia aqui, no final das contas, é separar o que deveria não estar no seu CloudMD, por exemplo, e que deveria estar em outro local, mas, ao mesmo tempo, tentar simplificar ao máximo o seu arquivo de inicialização.

**[00:53]** Então, o que acontece? Quais são os passos e o raciocínio que está por trás disso? Porque o Prompt você mesmo pode ajustar, pode criar, pode brincar pra ver qual que é o melhor resultado que você vai conseguir extrair aí. Então, primeira coisa e uma dica pra você que vai valer pra tudo sempre. Toda vez que a IA fizer qualquer trabalho crítico, ou mesmo você gerou uma documentação, ou você gerou qualquer instrução, a primeira coisa que eu recomendo você fazer é validar isso. Ou seja, como você valida? Busque por contradições, busque por conflitos. Fale para a IA onde eu tenho problema, que está contradizendo um ao outro. Então, primeiro ponto nesse arquivo, você vai pedir para detectar qualquer tipo de conflito. Outra coisa, a gente vai extrair somente fatos e aspectos extremamente importantes, fazem parte do core das decisões da sua aplicação.

**[01:57]** Outra coisa, todo o restante que a gente vai separar, nós vamos criar, por exemplo, arquivos para fazer aquela linkagem lá no final, porque você pode instruir isso para a IA. Agora, tem um ponto que é importante, que é o seguinte, a gente sempre vai criar alguns gatilhos, alguns triggers para fazer com que a IA carregue aqueles arquivos conforme ela vai precisar. Por outro lado, hoje em dia, nós temos Skills, e as Skills fazem exatamente como isso. Então, eventualmente, esses arquivos ou os conteúdos desses arquivos, você pode criar ou colocar ou atualizar as suas Skills. Outro ponto também é faça com que conceitos que são muito, mas muito importantes mesmo, se tornem, vamos dizer assim, decisões, regras muito claras para IA. Por que eu estou dizendo? Utilize boas práticas de desenvolvimento do meu software. Então, todas essas coisas extremamente vagas não vão fazer sentido algum e só vai encher linguista no meio de toda essa história. Então, o que você faz? Você vai fazer com que isso se torne pontos concretos para que a IA tome as decisões. E como você vai fazer isso? Provocando o agente.

**[03:22]** Então, pergunte para o agente fazer o raciocínio ele mesmo. Quando eu devo usar isso? Por que isso aqui vai fazer sentido para eu trabalhar? O que isso aí, na realidade, vai fazer a diferença para a minha aplicação? Quando você coloca o agente para refletir nisso, você vai fazer com que instruções vagas vão se tornando regras do seu sistema. E por último, você vai pedir para a IA fazer o quê? Atualizar o seu arquivo .md e gerar os novos arquivos. Assim que ela gerar os novos arquivos, a linkagem vai estar feita, mas aí que é o grande ponto, revise esses arquivos gerados. Pode parecer bobeira, mas lembre-se, esses arquivos vão mostrar qual é o comportamento da IA ao longo da sua aplicação, tá? Outra coisa importante, verifique sempre se o seu arquivo de inicialização não ficou muito, mas muito pequeno também. A ideia é que ele seja pequeno, a ideia é que ele seja muito claro, muito breve e etc, mas também você não vai querer um arquivo muito minimalista que vai perder também informações que vão ajudar o tempo todo. Novamente, eu não vejo ao longo desse tempo nenhum arquivo desse tão parecido um com o outro ao longo do projeto. Mas eu acho que quando você coloca esses conceitos em prática, é um bom ponto de partida. Eu vou dar um exemplo, o arquivo que eu mostrei para vocês, eventualmente, muita gente que poderia olhar falaria, poxa Wesley, eu jamais colocaria aqueles exemplos de código ali no meu arquivo

**[05:17]** MD, tá? E eu posso falar assim, cara, eventualmente faz todo sentido você não colocar, né? Por exemplo, aquele projeto especificamente, eu não tenho uma skill criada e naquele momento, para mim, faz sentido aquela informação estar no meu arquivo MD, principalmente porque durante o desenvolvimento do projeto e no momento que eu estou daquele projeto, aquela informação é importante. Mas, ao longo do tempo, esse arquivo vai tender a querer ficar grande. Então, você vai separando essas responsabilidades, jogando isso em outros arquivos, jogando isso em outras skills, para que, ao longo do tempo, esse arquivo se mantenha sustentável, mas também que ele faça diferença. Então, se tem algo que é muito comum e que está dando erro o tempo inteiro, e aí ela não está conseguindo pegar, eventualmente vai valer a pena, pelo menos naquele momento do projeto, ou enquanto o modelo não melhorar, enquanto as skills que você vai criando ao longo do tempo não melhorarem, vale a pena, com certeza, você manter nesse arquivo de inicialização. Fechou? Então, aqui está um prompt de exemplo para que você consiga utilizar como referência, tá? Então, você pode utilizar esse prompt, pode criar um prompt parecido para que ele gere mais informação, menos informação, mas a ideia está aí no final das contas. Separar o que é importante, jogar o resto em outros arquivos e fazer essa linkagem tentando deixar as coisas mais concretas possível. Beleza? Então, espero que você tenha gostado. Utilize e faça esse teste desse prompt na sua aplicação, que pode ter um arquivo gigante de inicialização e, eventualmente, você vai ficar bem surpreso. Beleza? Um grande abraço e é isso aí!

---

← [Evolução](../m02-quick-start/fc08-m02-a12-evolucao.md) · [Dica final](../m02-quick-start/fc08-m02-a14-dica-final.md) →
