---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 16
titulo: "Agents.md vs Skills e Progressive disclosure"
duracao: "08:10"
status: transcrita
conteudo_id: 17544
video_id: "f4e44a8b-f01a-42ab-af86-a912d042c542"
temas: []
---

# Agents.md vs Skills e Progressive disclosure

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Conditional details](../m03-skills/fc08-m03-a15-conditional-details.md) · [Criando nossa primeira skill](../m03-skills/fc08-m03-a17-criando-nossa-primeira-skill.md) →

## Resumo da plataforma

### Progressive Disclosure em arquivos de inicialização
Retomando Progressive Disclosure, a diferença central está no grau de controle e observabilidade do carregamento de contexto. Arquivos como `agents.md`, `cloud.md` e `gemini.md` entram no contexto logo no início da sessão e, por isso, já consomem tokens no momento zero. Eles podem apontar para documentação complementar, mas essa leitura adicional depende da decisão do agente quando a referência não é importada diretamente. Isso torna o mecanismo útil, porém sem garantia de execução.

### Referência simples versus import com `@`
Em arquivos de inicialização, uma referência com `@caminho/do/arquivo` funciona como um import imediato. Na prática, o conteúdo referenciado é anexado ao contexto já no carregamento inicial, como se o arquivo principal incorporasse aquele texto. Isso melhora a organização física dos arquivos, mas não reduz custo de contexto: se os arquivos referenciados forem grandes, todos os tokens entram de uma vez. Por isso, usar `@` exige intenção explícita de carregar tudo desde o começo.

### Referências sem `@` e leitura condicional
Quando a referência é feita sem `@`, o comportamento volta para a lógica de leitura sob demanda já discutida anteriormente. O agente pode ler o arquivo se entender que ele é relevante para a tarefa, mas essa decisão não é garantida mesmo quando o texto tenta induzir a leitura com instruções como “read them first”. Esse padrão serve para manter o arquivo inicial curto e sugerir documentação complementar, especialmente para detalhes muito específicos do projeto. Ainda assim, ele continua sendo apenas uma sugestão operacional, não um mecanismo confiável de carregamento.

### Limite prático de `cloud.md` e `agents.md`
Arquivos de inicialização funcionam bem para contexto-base e para referências internas muito ligadas ao projeto. Eles são adequados para registrar gotchas locais, convenções específicas e pontos em que a IA costuma falhar naquele repositório, mesmo que isso não justifique empacotar uma skill. O ponto crítico é não assumir que toda referência será lida nem que toda instrução referenciada será seguida. Em outras palavras, referência em arquivo de memória não equivale a execução previsível.

### Skills como Progressive Disclosure estruturado
Lembra da leitura em camadas já vista antes: nas skills, esse comportamento deixa de ser apenas uma possibilidade e passa a fazer parte do desenho da solução. Uma skill acionada começa com pouco contexto, decide o que precisa consultar, lê apenas os arquivos relevantes e interrompe a leitura quando já tem informação suficiente. Esse fluxo torna o uso de contexto mais disciplinado e mais transparente, porque o carregamento acontece dentro de um processo reconhecível. A principal diferença não é só ler sob demanda, mas fazer isso dentro de uma unidade operacional explícita.

### Trigger e visibilidade do carregamento
Tanto referências em arquivos de inicialização quanto skills dependem de ativação em algum nível: o agente pode não ler uma referência e também pode não acionar uma skill. A diferença aparece depois do trigger. Quando a skill é acionada, o carregamento e o fluxo ficam mais claros, o que dá mais previsibilidade sobre o que está sendo usado. Em `cloud.md` ou `agents.md`, essa clareza é menor, porque a leitura complementar pode ou não acontecer sem um sinal tão evidente.

### Skills como comandos e unidades reutilizáveis
Skills não servem apenas para documentar contexto; elas também podem executar ações como comandos em ferramentas compatíveis. Isso amplia o papel da skill de “guia de leitura” para “pacote operacional” com fluxo consistente e acionável. Como já foi mostrado em exemplos anteriores, esse formato favorece distribuição, compartilhamento e reaproveitamento entre projetos. Já os arquivos de inicialização tendem a permanecer presos ao contexto interno de um único repositório.

### Quando preferir skill em vez de referência no arquivo inicial
A escolha depende da natureza do conhecimento. Se a informação é local, altamente específica do projeto e pouco reutilizável, uma referência no `cloud.md` pode ser suficiente, desde que você aceite a falta de garantia de leitura. Se o conteúdo precisa ser compartilhável, reutilizável, acionável e organizado como fluxo de execução, a skill é a estrutura mais adequada. A dúvida “por que criar uma skill se posso referenciar arquivos no inicializador?” se resolve justamente nessa diferença entre sugestão contextual e mecanismo operacional reutilizável.

## Transcrição

**[00:01]** Bom, pessoal, e ainda falando sobre Progressive Disclosure, existe um ponto que acaba gerando, eu não vou dizer uma confusão, porque não tem muito o que tem certo, o que é errado, mas é importante você ter clareza. Eu acho que quando a gente entende o que acontece por trás, a gente tem clareza em qual contexto vale mais a pena você utilizar. A gente passou um tempo muito falando sobre agents.umd ou cloud.md, gemini.umd e etc. E a gente sabe que esses caras vão guiar basicamente o nosso projeto no momento zero, quando a nossa sessão iniciar. Ou seja, ele vai fazer... Quando você iniciar a sessão, aquilo ali já vai entrar na nossa janela de contexto e, automaticamente, ele já vai ocupar os nossos bons tokens para trazer essas informações importantes. Agora, o que acontece? Existe uma diferença, mas ela é uma diferença boba, mas ela muda completamente o jogo, tá? Então, vamos lá. Quando fazemos uma referência a um documento no arquivo de memória, e quando eu estou falando em arquivo de memória e inicialização, eu estou querendo dizer o agent.md, o cloud.md, gemini.md, etc. O que acontece? A gente pode trabalhar no formato de progressive disclosure, informando as referências mais aprofundadas aos arquivos, porém, com diversas limitações. O que eu estou querendo dizer isso em relação a limitações? Quando eu falei, inclusive, acho que no capítulo anterior, sobre quando você tem seu Cloud MD, para ele não ficar muito grande, você consegue colocar suas referências embaixo? O que isso garante para a gente na realidade? Garante que

**[02:03]** Aquelas informações estão ali e, se o seu agente resolver ler, ele vai ler. Caso ele resolver não ler, ele não vai ler e acabou. É zero garantia ali pra você. Da mesma forma que isso acaba acontecendo ali com skills. E o porquê que eu digo em relação às skills? Porque o seu agente pode resolver não fazer o trigger da sua skill. Mas, uma vez que a sua skill é trigada, vamos dizer assim, o que acontece aí no meio da história? Simplesmente, a gente sabe que houve aquele carregamento. A gente está vendo aquele carregamento ali na nossa frente e a gente sabe o que está acontecendo.

**[02:49]** No caso do CloudMD, Agents.MD, é um pouco mais difícil a gente ter essa clareza em relação a esse Progressive Disclosure, apesar que muitas vezes faz sentido. Então, muitas vezes, a gente pode tentar induzir sempre o agente a ler. Mas, vamos aí a algumas observações que você pode cair em algumas pegadinhas, que é o seguinte... Toda vez que você vai, por exemplo, fazer uma referência ali no seu CloudMD, AgentMD, etc., o que acontece? Se você fazer a referência utilizando o arroba na frente do caminho, significa que isso basicamente vai ser um import, ou seja, ele vai ler esse arquivo e ele já vai carregar na sua janela de contexto. Então, o que eu estou querendo dizer é que se você botou 200 linhas ali, 100 linhas no seu CloudMD, tudo pequenininho, super conciso, e daí você fez um monte de referência com arroba, e esses arquivos têm 500, 600, 700 linhas, todas essas linhas vão ser importadas juntas e vão entrar automaticamente na sua janela de contexto.

**[04:00]** Ou seja, usar o arroba, meu amigo, é como se você estivesse fazendo um link simbólico e fazendo um append dentro do arquivo. Então, você tem que pensar dez vezes antes de você fazer isso. Quando você quer fazer isso? Quando você quer organizar um pouco melhor os seus arquivos, mas saiba que você está carregando todos eles dentro da sua janela de contexto. Agora, quando nós não colocamos o arroba e fazemos a referência, aí a gente cai novamente no Progressive Disclosure, porque a IA tem a chance de, quando ela perceber, fazer a leitura daquele arquivo. Normalmente, existem algumas tentativas de tentar induzir a IA a fazer isso. Por exemplo, você coloca ali logo embaixo.

**[04:48]** Important, before starting any activity, understand what docs below are relevant for your task and read them first. Então, basicamente, o que ele está querendo dizer é o seguinte, olha, eu tenho o meu CloudMD, ele está pequenininho aqui, tá? Mas, na hora que você for começar uma tarefa, dá uma olhada nos arquivos aqui embaixo e, se eles fizerem sentido para você, leia esses arquivos. É uma tentativa de fazer com que a IA tenha um trigger para ler. essa situação, e o que não é garantido. O que mais faz sentido nesses tipos de situação atualmente, uma vez que você tem skills, não é necessariamente fazer isso, é você ter uma skill. Significa que você não pode fazer isso? Não, não significa. Você pode e, eventualmente, você deve. É bom colocar essas referências. Realmente, ainda mais quando são referências extremamente correlatas ao seu projeto, em um nível específico do seu projeto, aqueles gotchas do seu projeto, onde a IA acaba emperrando só naquele projeto, e que às vezes não justifica você criar uma skill, tá? Mas o importante é você ter uma clareza muito grande do que é você colocar um arroba na frente, do que é você fazer uma referência e você ter ciência, que não é porque você fez essa referência no CloudMD que ele vai ler e que ele vai seguir aquelas instruções, tá? Então, esse aí é um ponto importante para você se ligar. Agora, quando a gente está trabalhando com Skills, a gente entra na pegada do Progressive Disclosure, porque elas são desenhadas para quê? Começar com pouco contexto, decidir o que ela precisa ler, buscar somente os arquivos certos, parar de ler quando ela já tiver o suficiente, ou seja, ela pegou aquela informação que precisava e não precisa continuar lendo.

**[06:47]** e ela possui um fluxo consistente de como ela deve seguir. E o que acontece? Hoje em dia, você pode fazer com que as skills rodem como comandos, ou seja, você pode fazer a skill executar uma determinada ação para você. Algumas ferramentas de codificação, sei lá, um Cloud Code da vida faz isso, por outro lado, existem diversas formas que você consegue trabalhar assim. Então, tem uma diferença muito grande de um Agents.md e de um Skills. Skills são distribuíveis, compartilháveis, podem conter informações específicas e etc. Já um CloudMD, Agent.MD, mesmo com as suas referências, normalmente são referências internas do projeto, de pontos específicos daquele projeto, e que normalmente não são compartilháveis em outros contextos. Então, a skill acaba virando algo compartilhável, reutilizável e etc. Então, talvez, algumas pessoas possam ter um pouco dessa dúvida, para que eu tenho uma skill se eu posso trabalhar com Progressive Disclosure no meu próprio arquivo de inicialização, tá? E, basicamente, eu acredito que a resposta está aí e isso é muito importante você entender. Fechou?

---

← [Conditional details](../m03-skills/fc08-m03-a15-conditional-details.md) · [Criando nossa primeira skill](../m03-skills/fc08-m03-a17-criando-nossa-primeira-skill.md) →
