---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Nova feature - desafio inicial"
aula: 1
titulo: "Organizando documentações"
duracao: "05:14"
status: transcrita
conteudo_id: 17989
video_id: "60781ce2-7350-4471-9c20-4cea4c7942ac"
temas: []
---

# Organizando documentações

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Nova feature - desafio inicial](fc09-m10-nova-feature-desafio-inicial.md)

← [Revisando AGENTS.md e criando PR](../m09-pos-implementacao/fc09-m09-a06-revisando-agents-md-e-criando-pr.md) · [Assets estáticos e problemas relacionados no contrato](../m10-nova-feature-desafio-inicial/fc09-m10-a02-assets-estaticos-e-problemas-relacionados-no.md) →

## Resumo da plataforma

### Documentação como artefato de alinhamento
Uma feature nova não começa pelo código quando o objetivo é coordenar implementação, revisão e responsabilidade entre pessoas. O primeiro ganho vem de transformar a ideia em artefatos inspecionáveis, porque isso reduz a falsa sensação de progresso gerada por código iniciado sem acordo prévio sobre escopo e fluxo. No caso do upload de vídeo, documentar antes de implementar deixa explícito o que será construído, quais partes do sistema participam e quais decisões ainda precisam de validação humana.

### Estrutura da feature com plano, Spec e Contract
Separar uma feature em plano, Spec e Contract distribui responsabilidades diferentes entre artefatos distintos. O plano organiza a intenção e o recorte do trabalho; o Spec descreve a solução e o comportamento esperado; o Contract explicita interfaces, integrações e expectativas operacionais que outras partes do sistema precisam respeitar. Essa separação evita que requisitos de negócio, desenho da solução e compromissos de integração fiquem misturados em um único texto difícil de revisar.

### Fluxo da feature de upload de vídeo
O cenário de upload precisa ser descrito como fluxo ponta a ponta, porque a complexidade real da feature está na coordenação entre componentes. O arquivo é solto na interface, enviado ao back-end, processado pelo FFmpeg em modo fire-and-forget, persistido em storage local junto com o thumbnail e depois recuperado por uma rota que lista os uploads recentes, passando por use cases e pelo repositório do Prisma. Quando esse caminho está documentado, o time consegue discutir comportamento, dependências e riscos antes de abrir a implementação.

### Fire-and-forget sem retry como decisão explícita
Declarar que o processamento no FFmpeg é fire-and-forget e não possui retry não é detalhe de implementação; é uma decisão operacional da feature. Isso afeta confiabilidade, tratamento de falhas e expectativa de recuperação automática, então precisa aparecer cedo na documentação. Sem esse registro, o time pode assumir comportamentos diferentes e produzir implementações incompatíveis entre si.

### Status da especificação no PRD
Se a especificação foi gerada, mas a implementação ainda não começou, o status no PRD precisa comunicar exatamente isso: a feature continua pendente. O status não mede apenas existência de documento; ele sinaliza responsabilidade e estágio real de execução. Alterar esse estado quando o desenvolvimento começa evita que documentação publicada em `main` seja interpretada como entrega já em andamento ou já consolidada.

### Publicar cedo em `main` ou subir junto com a implementação
Publicar a documentação cedo em `main` torna a feature visível para todo o time e favorece alinhamento antecipado, especialmente em contextos maiores. Subir a especificação apenas junto com a implementação reduz exposição de rascunhos e pode simplificar o fluxo em equipes pequenas ou em trabalho mais individual. A escolha não tem regra universal: depende de como a equipe coordena descoberta, revisão e execução.

### `main`, branch de desenvolvimento, branch isolada e worktree
O local onde a especificação vive comunica o grau de estabilidade e compartilhamento esperado. Em muitos times, tudo que está em `main` é tratado como referência pública e, frequentemente, como reflexo do que está em produção; por isso, publicar ali exige cuidado com status e clareza. Quando a feature ainda precisa de isolamento, branch própria ou worktree permitem gerar, revisar e iterar sem contaminar a linha principal de trabalho.

### Processo proporcional ao tamanho da equipe
O processo documental precisa crescer com o impacto da feature e com a quantidade de pessoas envolvidas. Um desenvolvedor solo ou uma dupla raramente precisa de um fluxo pesado para cada especificação, porque o custo de coordenação é baixo e a comunicação é direta. Já em times maiores, a documentação em branch principal, combinada com revisão e discussão, reduz ambiguidades e distribui contexto sem depender de conversas informais.

### Features bloqueantes exigem mais cuidado documental
Quando uma feature é core e bloqueia a continuidade de outras, a documentação deixa de ser conveniência e passa a ser mecanismo de redução de risco. Em uma plataforma de upload de vídeos, o upload é uma capacidade central: outras entregas dependem de ele existir e estar corretamente definido. Por isso, decisões de fluxo, armazenamento, listagem e processamento precisam ser estabilizadas antes de o restante do sistema avançar sobre premissas frágeis.

### Geração por agente não elimina revisão humana
Gerar a feature com um agente acelera a produção inicial dos artefatos, mas não substitui validação técnica e alinhamento coletivo. Especificações geradas automaticamente podem servir como ponto de partida, nunca como verdade final aceita cegamente. Revisão, iteração e eventualmente code review sobre esses artefatos são necessários para confirmar que a feature realmente deve ser construída daquele jeito.

## Transcrição

**[00:01]** Bom pessoal, agora a gente vai para a nossa feature número 3, tá? Somente para você saber, para a gente poupar tempo, o que eu fiz? Eu pedi para o sistema, usando lá o Spec Writer, gerar para mim a feature número 3 e ele gerou aqui para mim, ó, F3 Upload, onde eu tenho o plano, o Spec e o Contract, basicamente é a feature de vídeo upload aqui, tá? Quando eu vou para essa feature de vídeo upload, basicamente, deixa eu pegar o... o diagrama dela aqui. Basicamente, ele vai, eu vou fazer o drop, né, do arquivo, ele vai fazer o upload, vai bater no back-end, vai cair aqui no FFmpeg, é fire and forget, não tem retry, ele vai verificar aqui se vai guardar.

**[00:52]** local fire storage aqui pra mim e ele também vai fazer o thumbnail aqui também pra mim e guardando no disco, tá? Ou seja, a gente tá trabalhando no disco e aqui tem a parte dos uploads recentes de como que isso aqui é pego ali pra mim, né? Então ele vai pegar, vai consultar a rota, vai trazer os vídeos, vai listar os vídeos. vai passar pelos use cases, vai cair no repositório do Prisma. Então, é basicamente como que ele organizou isso aqui. A grande questão não está muito nesse aspecto. Alguns pontos que eu quero trazer aqui com você. Um ponto que você tem que levar sempre em consideração, e aí vai depender muito da sua equipe, como que você trabalha, ou se essa feature você está desenvolvendo... Não digo para você, mas dentro de um subdesenvolvimento de uma etapa, e depois você vai juntar isso com mais alguma coisa e fazer uma pull request.

**[01:48]** Por que eu estou dizendo isso? Estou dizendo que, nesse momento, se você olhar, eu estou no meu branch main aqui, tá? E no meu branch main... Opa, nossa, cara, que loucura. No meu branch main, eu gerei essa feature, tá? Então, a minha grande questão aqui, que a gente tem que sempre tomar cuidado, é tudo que está em main... de forma geral, está em produção. Então, nesse caso, se eu não comecei a desenvolver a feature, esse meu progresso aqui desse meu PRD, ele tem que estar pendente. Caso eu comece a desenvolver, eu tenho que fazer a alteração desse cara. Uma outra coisa que você tem que levar em consideração é você vai querer fazer o commit disso e já ter isso no main para ficar disponível para todo mundo, ou você vai gerar internamente.

**[02:38]** vai fazer a feature e depois subir já com essa documentação. Então, existem essas questões que você pode levar em conta. Eu já vi esses dois aspectos sendo feitos. Ou seja, coloca todas as features ali no docs, está no main, para todo o time ver. Ou você fala, eu vou fazer a feature 3, você cria o seu branch, a sua work tree ali, gera a especificação da feature. e depois faz a pull request. Isso, para time pequeno, talvez possa ajudar, mas normalmente, quando a gente está trabalhando uma feature maior, Você não vai só gerar a feature cegamente da forma como eu fiz. A gente vai revisar, a gente vai olhar, vai iterar, Talvez isso tenha que passar pelo code review do time para ver se essa feature, Ela realmente vai ser desse jeito, tá? Então...

**[03:30]** Provavelmente isso vai ficar, de forma geral, Num branch main ou num branch de desenvolvimento, Vai depender de como você organiza isso na sua empresa. Mas é importante você saber o que você faz com essas especificações, tá? Se ela fica o tempo inteiro num branch principal, Se ela fica num branch de desenvolvimento, ou se ela não fica, Se ela só aparece depois que ela é feita. Então, isso são decisões que, na minha opinião, Não tem muito certo e errado, tá? Mas o que você tem que levar em consideração é Que depende muito de como a sua equipe vai trabalhar. Ou se você é um desenvolvedor solo, está desenvolvendo algo ali, então... Você não vai criar um processo super gigante para um desenvolvedor, Para dois desenvolvedores. Então, vai depender muito de como vocês vão trabalhar.

**[04:19]** De forma geral, eu recomendo sempre que isso fique no main, Público para todo mundo, para um time grande. E, obviamente, que quando você fizer essa feature, Por exemplo, isso vai passar para um code review. O pessoal vai discutir e tudo mais. Ou seja, A gente não sai fazendo as coisas cegamente. De forma geral, Uma funcionalidade grande e importante, core, aqui dessa aplicação. Se você olhar o PRD, Essa feature é bloqueante para que todas as outras continuem fazendo, Porque se eu tenho uma plataforma de upload de vídeos, O upload de vídeo é uma das features principais Que a gente tem que levar em consideração. Então, esse aí é um aspecto que eu queria trazer. No próximo vídeo, Eu quero trazer um outro aspecto que é em relação a Arquivos ou infraestrutura base que você tem que trazer. Para o agente, para ele conseguir desenvolver a feature. Então, Esse aí é um outro aspecto que a gente tem que Conseguir trabalhar e eu vou falar disso daqui a pouquinho.

---

← [Revisando AGENTS.md e criando PR](../m09-pos-implementacao/fc09-m09-a06-revisando-agents-md-e-criando-pr.md) · [Assets estáticos e problemas relacionados no contrato](../m10-nova-feature-desafio-inicial/fc09-m10-a02-assets-estaticos-e-problemas-relacionados-no.md) →
