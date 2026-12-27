---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Pós implementação"
aula: 5
titulo: "Seeds e atualizando init.sh"
duracao: "10:21"
status: transcrita
conteudo_id: 17987
video_id: "6c44184c-cb8e-4535-95a7-d7d10b4abec8"
temas: []
---

# Seeds e atualizando init.sh

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Pós implementação](fc09-m09-pos-implementacao.md)

← [Avaliando aspectos importantes pós-implementação](../m09-pos-implementacao/fc09-m09-a04-avaliando-aspectos-importantes-pos-implementacao.md) · [Revisando AGENTS.md e criando PR](../m09-pos-implementacao/fc09-m09-a06-revisando-agents-md-e-criando-pr.md) →

## Resumo da plataforma

### Classificação da tarefa
A tarefa é prática. O foco está em ajustar scripts de ambiente, validar o comportamento por execução real e atualizar a documentação operacional associada ao fluxo de inicialização.

### Branch e commits pequenos para ajustes de ambiente
Ajustes em scripts de infraestrutura local merecem isolamento em branch própria, mesmo quando são pequenos. Criar uma branch como `seed` evita misturar mudanças operacionais com a linha principal e facilita revisar, testar e reverter. Commits pequenos no meio da interação também ajudam a preservar pontos de restauração, especialmente quando a implementação passa por várias iterações com IA.

### Quando usar planejamento leve em vez de spec completa
Retomando o fluxo de implementação já estabelecido, nem toda mudança precisa de `spec`, `plan` e execução longa do agente. Ajustes de ambiente, como alterar `init.sh`, costumam funcionar melhor com um modo de planejamento curto, desde que a tarefa tenha escopo claro e baixo risco. O critério é o tamanho da mudança: quanto mais central e sensível for o script, mais vale explicitar intenção, flags e comportamento esperado antes de implementar.

### Executar seed no init por padrão
Integrar `scripts/seed` ao `init.sh` transforma a preparação do ambiente em um fluxo mais previsível para desenvolvimento. Quando a seed roda junto com a inicialização, o projeto sobe já com dados necessários para uso e teste, reduzindo passos manuais e inconsistências entre máquinas. Esse padrão é útil quando o cenário comum de desenvolvimento depende de dados iniciais quase sempre presentes.

### Flag `--ignore-seed` para inverter o comportamento opcional
Em vez de exigir `--seed` para ativar o comportamento, a escolha foi tornar a seed padrão e criar `--ignore-seed` para desativá-la. Essa inversão favorece o caso mais frequente: subir o ambiente pronto para uso sem lembrar de parâmetros extras. A flag negativa preserva flexibilidade para cenários em que se deseja iniciar o ambiente limpo ou evitar reexecução da seed.

### Estrutura de implementação no script
A mudança no `init.sh` gira em torno de duas responsabilidades: interpretar argumentos e decidir se a rotina `runSeed` será chamada. A presença de um `if` controlado por flag mantém o fluxo explícito e reduz ambiguidade sobre quando a seed roda. Espelhar o padrão já usado em scripts relacionados, como helpers e organização de argumentos, evita soluções isoladas e melhora a consistência operacional do projeto.

### Validação por cenários opostos
Script de ambiente não deve ser considerado correto apenas porque foi editado sem erro. O teste mínimo aqui é executar dois cenários opostos: subir com seed e subir sem seed, incluindo parada e limpeza do ambiente entre as execuções. Essa validação confirma tanto o caminho padrão quanto o caminho alternativo da flag, que é exatamente onde regressões costumam aparecer.

### Uso de `/simplify` para reduzir AI slop
Depois da implementação, vale rodar uma etapa de simplificação sobre o diff para remover redundâncias e alinhar o script com padrões já existentes. O objetivo não é mudar comportamento, mas reduzir duplicação, flags mal conectadas e trechos copiados manualmente quando já existe helper reutilizável. Como essa limpeza também pode introduzir regressões, a execução dos testes precisa ser repetida após o `/simplify`.

### Atualização de `cloud.md` ou `agent.md`
Quando o contrato operacional do projeto muda, a documentação do agente precisa refletir a nova interface. Adicionar o parâmetro relacionado à seed em `cloud.md` — ou no arquivo real apontado por link simbólico, como `agent.md` — garante que futuras execuções automatizadas conheçam o comportamento correto do `init.sh`. Documentação desatualizada em fluxo agentic não é detalhe: ela altera a forma como o agente opera o ambiente.

### Interação assistida versus autonomia prolongada
Existe uma diferença prática entre usar IA como parceira em ajustes curtos e deixá-la operar de forma autônoma em tarefas longas. Em mudanças pequenas, interação direta, confirmação de plano e pedidos pontuais de teste costumam ser suficientes e eficientes. Já em implementações maiores, depender de supervisão constante indica que o processo, o escopo ou o nível de especificação provavelmente não estão adequados.

## Transcrição

**[00:00]** Bom, pessoal, seguinte, aqui nós temos a nossa seed criada. Então, o que eu vou pedir aqui para ele nesse momento? Eu vou pedir, a primeira coisa que eu já vou fazer aqui, eu vou criar um novo branch aqui para mim. Não vou trabalhar com WorkTree, então eu vou colocar um asterisco, vou colocar git checkout -b e eu vou colocar seed aqui para mim. Então, ele criou um novo branch aqui para mim chamado seed, apenas para não ficar misturando muito com o main, tá? E o que eu vou pedir para ele fazer aqui já de cara para mim é dar um commit. Estou usando o Cloud Code, então eu vou dar um commit, commit, que é uma extensão. E o que esse cara consegue fazer? Ele olha os padrões dos meus commits, faz o diff aqui para mim e ele já vai gerar o commit com a ideia, com a mensagem e tudo mais.

**[00:52]** Beleza? Então, ele acabou de fazer... esse ajuste aqui para mim. Agora, qual que é o meu grande ponto aqui nesse momento? Vai depender muito do que eu quero fazer e o nível de detalhe que eu quero passar e o nível de complexidade da task. Por que eu estou dizendo isso? Quando a gente está trabalhando, sei lá, com SDD, a gente vai fazer sempre... aquela parte maior, onde o agente fica um tempão, na realidade, trabalhando ali para a gente. Porém, esses ajustes no meio do caminho são necessários para a gente conseguir fazer com que o agente fique rodando um bom tempo. Então, por exemplo, nesse tipo de coisa, eu poderia fazer o quê? Eu posso criar um modo de planejamento aqui para mim e posso chegar e falar aqui para ele, olha, a partir de agora eu quero que você faça a implementação do meu init quando eu passar por --seed.

**[01:45]** Ele vai trabalhar. Ou eu posso fazer o contrário. Quando ele entrar, ele der um init, eu posso dar um "--ignore-seed", para ele não aplicar seed. Porque, por padrão, eu quero com seed no meu processo de desenvolvimento. Então, o que eu vou fazer aqui, nesse momento, galera? Eu vou fazer o seguinte. Eu vou criar aqui, eu poderia criar uma nova sessão, mas... Aqui nesse caso, eu tô com uma janela de token grande, eu não tô me preocupando, mas eu poderia e eu acho que não teria problema nenhum criar uma nova, ou até criar uma nova sessão para a gente não ter rolo aqui, tá? Então eu vou colocar aqui em modo de planejamento, tá? Atualmente, tenho o meu arroba seed.ts, o meu arroba seed, em qual página que ele tá?

**[02:41]** Scripts... barra seed aqui. E desejo que ele seja executado ao iniciar o ambiente. Ou seja, na execução do arroba init.sh. Quero também criar uma flag que quando passada a seed não será executada, que é o "-ignore -seed". E vou dar um enter agora aqui no meu modo planejamento, ou seja, pessoal, estou fazendo isso da forma mais simples, porque você não precisa o tempo todo ficar...

**[03:47]** criando especificação, criando isso, aquilo, dependendo do tipo de tarefa, principalmente tarefas de ajuste de ambiente, a não ser que seja uma tarefa muito grande, aí sim eu vou criar uma spec, etc. Caso contrário, eu vou usar os recursos fáceis que têm em DAIA. E aí vai depender, se eu for fazer uma mudança num script que é bem importante como o init, eu vou criar um módulo de planejamento aqui para ele olhar aqui para mim e entender melhor esses aspectos. Se for algo muito simples, como criar simplesmente uma seed, o que eu fiz? Criei, pedi direto sem módulo de planejamento. Aí depende muito do seu bom senso, do tamanho de tudo que vai acontecer. Ele trouxe aqui para mim como que ele pretende fazer. Aqui para mim, ele trouxe o problema do usuário, quando ele roda, a SID já é depletente, as mudanças, onde ele está basicamente colocando um IF, a função runSID para espelhar o Prisma, e aparentemente chamar o runSID aqui nessa sequência.

**[04:45]** Verificação, e eu vou dar um sim aqui para ele, tá? Porque não é uma mudança aparentemente complexa aqui para mim. Quando a gente cai em mudanças mais complexas, eu vou passar algumas dicas que normalmente eu utilizo muito quando eu vou trabalhar também em modo planejamento. Então, ele já está adicionando isso aqui para mim. Maravilha. Vamos aguardar. E ele falou que implementou essas mudanças aqui para mim. Agora, você quer que eu rode o script para confirmar? Eu vou colocar assim. Pare e limpe o ambiente. Depois... Suba com acids, derrube e suba sem acids.

**[05:43]** Realmente para ele fazer esse teste aqui para mim. Perceba, quando é coisa bem simples, galera, não tem muito segredo. Você não precisa ficar que nem um mágico querendo rodar um trilhão de coisas. Você vai interagir com a IA. E eu acho que isso não tem problema nenhum quando você está trabalhando com a estrutura do harness, de forma geral. Agora, se você vai ficar de babá da IA no momento da implementação de coisas grandes, principalmente, aí provavelmente tem algo meio que errado no meio da história. Então é isso que você tem que tomar cuidado e entender essa zona meio cinzenta de quando que você usa a IA como um parceiro, ou seja, eu estou interagindo, estou trabalhando aqui com ela.

**[06:31]** mas ou quando ela vai rodar de forma autônoma mesmo, por um bom tempo criando as features, que é o que a gente está fazendo. Então ele falou que aplicou e etc. e tudo mais. O ambiente está atualmente rodando e beleza. Uma coisa que eu costumo fazer muito aqui nesses aspectos, galera, eu não mostrei, eu acho, no ponto anterior, mas no caso, Cloud Code falando, mas normalmente é prompt, você pode usar isso em outros, eu gosto de rodar um simplify. Quando você dá um barra simplify aqui, ele vai ver o diff das mudanças que houve, e ele vai ver se consegue simplificar aquele script, tirando pontos redundantes e coisas desse tipo, para garantir que você evite aquele monte de AI slot, aquele monte de código duplicado e coisas desse tipo.

**[07:18]** Esse tipo de script, esse tipo de plugin ajuda pra caramba, onde ele roda alguns agentes e fica verificando o reuso, ele fica verificando a... reuso, qualidade e etc. Ele acha aqui que provavelmente é muito pequena essa diff para ficar rodando a gente, então nesse caso aqui, ele só fez alguns ajustes aqui, pronto do resumo aplicado. Tinha uma flag desconectada, a mão copiada do stop .sh que não tem helper. Movi o loop de argumentos, as definições e troquei por uma flag, reutilizando o helper e etc. a avaliar de mantido e etc. E agora eu vou pedir refaça os testes novamente.

**[08:09]** Somente para garantir se esse meu Simplify não fez algum problema aqui para mim. Então ele está parando o ambiente, vai subir e vamos aguardar isso aqui. Vou editar um pause aqui rápido no vídeo para você não ficar gastando muito tempo. Beleza, então ele rodou aqui e falou que até subiu o ambiente rodando, subido sem sigs. Tem seeds na porta 40, 75 e tudo mais. Agora, a gente tem o seguinte. O nosso script de init mudou, né? Então, o que eu vou pedir aqui para ele fazer? Atualize o cloud.md trazendo mais esse novo parâmetro ali para mim. Vamos ver e o meu cloud.md está aberto aqui.

**[09:01]** Então, vamos ver. Para ele fazer essa atualização, obviamente, né? Eu poderia simplesmente mudar uma linha aqui. Aquela preguiça de AI ali para mim. Vamos lá. Então, ele editou algo real. Bom, aqui o cloud.md é um link simbólico na realidade, né? Então, aqui deixa eu reabrir meu cloud.md. Cadê meu cloud.md? É o agent.md na realidade, né? Então, ele colocou 'use to start the project with running seeds'. Agora, isso aí é um ponto importante e beleza, tá? Agora, um ponto importante aqui também é o seguinte.

**[09:49]** Uma vez que a gente tem isso e eu fiz essa melhora no Cloud.md, o que eu vou fazer agora aqui? Eu vou dar um commit. Vou criar mais um commit. Normalmente, eu gosto de fazer pequenos commits no meio dessas interações para eu poder voltar e aí entender, inclusive... esses aspectos, commit criado e tudo mais. Próximo vídeo, eu vou olhar e a gente vai dar uma revisada nesse cloud.md Porque a gente já está no momento que a gente pode melhorar esse cara aí. Então, vamos nessa.

---

← [Avaliando aspectos importantes pós-implementação](../m09-pos-implementacao/fc09-m09-a04-avaliando-aspectos-importantes-pos-implementacao.md) · [Revisando AGENTS.md e criando PR](../m09-pos-implementacao/fc09-m09-a06-revisando-agents-md-e-criando-pr.md) →
