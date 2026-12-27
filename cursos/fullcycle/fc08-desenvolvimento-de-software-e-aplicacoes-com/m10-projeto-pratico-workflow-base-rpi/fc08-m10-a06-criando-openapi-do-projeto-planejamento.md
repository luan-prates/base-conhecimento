---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 6
titulo: "Criando openapi do projeto - planejamento"
duracao: "18:24"
status: transcrita
conteudo_id: 17944
video_id: "0bde2225-4f77-4abf-bba7-31add832eb6c"
temas: []
---

# Criando openapi do projeto - planejamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Adaptando as fases implementadas para o novo formato](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a05-adaptando-as-fases-implementadas-para-o-novo.md) · [Criando OpenAPI do projeto - implementação](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a07-criando-openapi-do-projeto-implementacao.md) →

## Resumo da plataforma

### OpenAPI como contrato operacional entre back-end, front-end e IA
OpenAPI JSON gerado a partir do código-fonte funciona como um contrato fiel da API REST. Esse contrato elimina a necessidade de inferir endpoints, payloads, verbos HTTP e erros diretamente do código, o que reduz ambiguidades tanto para o front-end quanto para agentes de IA. Quando o contrato existe, a IA deixa de “inventar” chamadas e passa a operar sobre uma especificação explícita. Isso melhora o planejamento e a implementação porque a validação passa a ocorrer contra a API real, não contra suposições.

### Tipagem derivada do OpenAPI no front-end
O OpenAPI JSON pode alimentar geração de tipos, como um arquivo `.d.ts`, para tornar as chamadas do front-end fortemente tipadas. Com isso, campos obrigatórios, nomes corretos de propriedades e formatos de erro ficam explícitos no consumo da API. Retomando o workflow já definido para o front, esse artefato passa a ser uma base estável para tarefas futuras sem exigir releitura manual do back-end. O ganho principal é reduzir erro semântico em integrações, especialmente quando a implementação é assistida por IA.

### Task ad hoc para documentação da API
A geração da documentação OpenAPI entra como task esporádica, não como fase completa, porque resolve uma necessidade pontual de infraestrutura do projeto. Retomando a distinção já estabelecida entre fase e task, aqui não há justificativa para abrir um ciclo maior de planejamento funcional. O objetivo é preparar um artefato técnico reutilizável pelo restante do workflow. Isso é típico de iniciativas de suporte, como documentação, refino de contrato ou ajustes de base.

### Triagem inicial com `decide`
A skill `decide` faz a triagem da demanda antes de qualquer implementação e verifica se já existem decisões técnicas correlatas, necessidade de `research` ou vínculo com planejamento existente. Nesse fluxo, o `Decisions Correlator` procura TDs e fases relacionadas para evitar duplicação ou conflito com decisões anteriores. Quando a correlação é fraca e não há TD específica sobre documentação da API, o caminho natural é abrir um `research`. A triagem, portanto, não decide a solução final; ela decide qual processo de decisão precisa ser iniciado.

### `research` com slug consistente
O `research` é aberto com um slug que será reutilizado nas próximas etapas do workflow. Essa consistência permite que contexto, validação, resolução e planejamento apontem para o mesmo problema sem ambiguidade de rastreabilidade. Mesmo quando o comando é dado em linguagem natural, o sistema consegue inferir o mesmo identificador, mas manter o slug explícito reduz ruído. Em tasks ad hoc, isso é especialmente útil porque o fluxo não está ancorado em uma fase maior.

### Escolha tecnológica para documentar a API no NestJS
Entre as alternativas avaliadas, `@nestjs/swagger` aparece como a opção preferida por ser a solução oficial do framework e integrar geração de spec ao código existente. A alternativa manual em OpenAPI aumenta muito o custo de manutenção e perde a vantagem de fidelidade automática ao comportamento da API. Soluções de terceiros podem ser válidas, mas adicionam dependências conceituais e operacionais desnecessárias quando o objetivo é apenas expor a especificação. A decisão técnica, portanto, privilegia aderência ao framework e menor atrito de adoção.

### Decisões técnicas pendentes como issues de validação
Depois que o contexto é gerado, o `planValidate` transforma decisões ainda não tomadas em issues abertas. Aqui, as pendências não são inconsistências de contexto, mas escolhas explícitas que ainda precisam ser resolvidas, como estratégia de exposição do spec e disponibilidade da UI do Swagger. O status `dirty` indica que o plano ainda não está executável com segurança. Esse uso de validação como mecanismo de explicitação de lacunas reduz decisões implícitas e melhora a previsibilidade do build posterior.

### `resolve` para fechar decisões e atualizar rastreabilidade
O `resolve` fecha as issues abertas perguntando ao usuário apenas o que realmente exige escolha. Uma vez definida a opção recomendada — como usar `NestJS Swagger`, exportar o OpenAPI JSON e restringir a UI a Dev e Stage — o sistema atualiza a decisão técnica, o contexto e os índices de rastreabilidade. O efeito prático é transformar recomendações em decisões registradas. Só depois disso o plano pode voltar para `validate` e buscar o estado `clean`.

### Tratamento de falso positivo de UI
O workflow pode detectar sinais de UI mesmo quando a task é exclusivamente de back-end. Nessa situação, a correção não é aceitar automaticamente um `defer`, mas explicitar que não existem telas nem integração de front-end nesta entrega. Essa clarificação evita abrir artefatos desnecessários, como inventário de telas, e mantém o escopo da task enxuto. O processo continua preciso porque o contexto passa a refletir a natureza real da demanda.

### Subagentes e economia de janela de contexto
Retomando a arquitetura expandida do workflow, os subagentes executam buscas especializadas — decisões correlatas, fases relacionadas, detalhes de bibliotecas — e devolvem apenas o necessário ao agente principal. Isso distribui o custo de contexto em etapas menores e reduz o consumo de tokens por operação complexa. Em vez de concentrar toda a análise em uma única execução grande, o sistema condensa resultados intermediários. O benefício é mais fôlego para o processo e menor carga cognitiva para revisar cada etapa.

### `library-refs` como memória técnica reutilizável
O arquivo `library-refs` registra bibliotecas, versões, origem da pesquisa e vínculo com a decisão técnica correspondente. Na prática, ele funciona como uma memória técnica do projeto para evitar pesquisas repetidas sobre bootstrap, configuração e uso básico de dependências já avaliadas. Isso complementa a TD: a decisão diz o que foi escolhido e por quê; o `library-refs` preserva a referência operacional consultada. Em workflows assistidos por IA, esse acoplamento entre decisão e fonte reduz deriva de implementação.

### Revalidação e estado `clean`
Mesmo após o `resolve`, uma nova rodada de `planValidate` continua necessária porque a IA é não determinística e pode haver lacunas não percebidas na primeira passagem. Quando nenhuma issue permanece aberta, o contexto passa para estado `clean`. Esse estado não implementa nada por si só, mas sinaliza que o plano está pronto para seguir ao `planBuild`. A cadência entre contexto, validação, resolução e revalidação distribui o raciocínio em passos menores e aumenta a qualidade do resultado final.

## Transcrição

**[00:00]** Nesta aula, nós vamos implementar uma tarefa específica, uma tarefa esporádica, usando esse novo modelo que nós temos do nosso workflow, para fazer uma documentação da API REST. Nós temos aqui o nosso back-end e nós não temos nenhuma documentação da API. E um dos problemas quando nós estamos lidando com múltiplos projetos, seja em pastas separadas ou em monorepo, é que a IA muitas vezes não vai entender quais dados têm que ser passados numa chamada, quais verbos têm que ser utilizados. Ela pode fazer essa pesquisa e pode não fazer.

**[00:46]** Se eu não tiver a documentação, ela vai ter que inferir no código. Então, ter uma documentação muda totalmente o panorama. Nós vamos usar o próprio padrão do OpenAPI. Nós vamos criar o OpenAPI JSON aqui do back-end, fazendo com que o front-end... possa usá-lo para até criar um arquivo aqui de tipagem, mas também para a IA se basear. Então, isso vai ser usado no nosso workflow de desenvolvimento das tarefas do front. Olha, você vai ter ali um OpenAPI .d.ts apontando para o OpenAPI JSON. Então todas as chamadas que ele vai programar vão ser fortemente tipadas, nós vamos entender os erros, a IA também vai entender os erros, mas ela não vai ficar inventando.

**[01:41]** Ela tem que passar e-mail e senha, não é username e senha, é POST, vai ter tais erros, etc. Nós conseguimos documentar tudo. Então esse é um padrão que eu tenho usado para os meus projetos, de ter uma documentação. Não é a única forma, mas o OpenAPI JSON gerado a partir do código-fonte é algo fiel à sua API. É uma documentação muito robusta, um padrão que já existe e que já está muito bem treinado dentro da inteligência artificial. Então, tanto para poder planejar as implementações quanto na hora de implementar, ter esse contrato entre os dois faz com que a IA consiga ter a validação. E essa é a questão. Então, como que as coisas começam aqui no nosso desenvolvimento?

**[02:27]** Vamos abrir aqui o Cloud Code. Nós temos aquela skill decide. Vamos colocar aqui decide. Eu quero implementar a Doc OpenAPI no projeto NestJS. A princípio, vamos fazer tudo com mais calma. Não quero fazer o front aqui logo de cara, porque o front ainda nem... definimos algumas coisas da fundação que ainda nós vamos definir. Então, a partir disso aqui, ele vai ver, será que eu tenho que fazer um novo research? Será que eu tenho que adicionar um PD correlacionado? Então, eu vou começar a triagem, segundo o que nós vimos, você pode voltar lá na aula das skills, ele vai fazer aquela triagem dos três pontos, Ele vai ver se tem alguma coisa conectada com o PMPI.

**[03:29]** Provavelmente não, mas o que ele vai lançar aqui? Um subagente que é esse Decisions Correlator, que vai pegar para ver se o que eu estou fazendo tem decisões correlatas com outras decisões já implementadas. Então, a triagem retornou dois candidatos com correlação fraca. Então, nós temos alguma coisa aqui com contratos de REST, alguma coisa com configuração base. Não, não temos nada. Eu poderia colocar, mas... Não temos nada. Ele vai ter que instalar a biblioteca, adicionar decorators no meio do código. Então, temos aqui um Greenfield sem TD sobre documentar. Então, o próximo passo vai ser gerar o research.

**[04:19]** Então, ele já coloca aqui esse research da forma que ele está. Pode ser exatamente dessa forma, porque esse slug vai ser parciado. Então, nós vamos ter uma... uma análise, e a decisão técnica já vai ser feita dessa forma. E aí depois ele dá a dica, porque quando nós estamos fazendo algo que não é em relação à fase, ele fala quais vão ser os próximos passos, sempre nós vamos usar o mesmo slug, mas se eu não passar esse slug, é só passar do API do Next.js, ele vai inferir da mesma forma, eu deixei tudo isso aberto. Mas aqui ele já fala sobre o que nós deveríamos fazer.

**[05:19]** Agora ele vai lançar a pesquisa e vamos aguardar qual vai ser o resultado. Então ele vai consultar, o Nest G é a Swagger, que é uma das opções, né? Vamos ver quais as alternativas que vão estar disponíveis. Ok, temos aqui então a nova decisão, então essa Decisions, vamos abrir aqui no mesmo lado que é melhor. Então ela é de backend. Então, a necessidade de documentar, API REST, etc. Então, temos o Nest G Swagger, que é oficial do framework, o Nest aqui é de terceiros, e o manual OpenAPI. Na verdade, isso aqui seria bem mais complicado.

**[06:11]** Então, ele sugeriu aqui a opção A, aqui sobre o spec artifact strategy, definir como é exposto aos consumidores justamente o endereço. Temos um API /docs JSON. Vamos ver o que ele sugeriu, que é a opção C. API /docs. Aqui eu não vejo problema. Como vai ser exposto em produção. Decidi se a UI do Swagger fica exposta em produção. Já quero olhar o que ele decidiu. Apenas em DevStage, ok. Já está de bom tamanho aqui. Então, num cenário... anterior, nós teríamos que tomar essas decisões, mas agora não precisamos mais tomar essas decisões.

**[07:00]** Nós podemos rodar, aqui ele está fazendo até o Randolph, posso rodar essa mesma sugestão, que o próximo passo é criar o arquivo do contexto. Então ele vai bater na decisão técnica, vai olhar se tem outras correlacionadas também, e aí a partir desse arquivo, Tendo o contexto e essas decisões, ainda que não vamos tomar decisões. No momento em que nós estivermos resolvendo os problemas encontrados, ele vai criar uma rodada já automática para que a gente possa tomar essas decisões. Então, isso também está automatizado. Veja só, ele detectou aqui sinal de UI.

**[07:49]** Então, nós não temos UI nesse caso. Ele está dando a opção de fazer um defer da UI API Sync, porque quando eu tenho UI, ele está querendo que eu faça um inventário da UI que nós não chegamos ainda nesse ponto. Ele até me dá a sugestão de rodar o Screen Inventory que nós vamos fazer depois para desenvolver a fase 2, mas não agora. Eu vou colocar aqui que isto é apenas uma... documentação da API que vai gerar o JSON.

**[08:35]** Não tem telas nem front-end. Nesse caso aqui é bom deixar mais claro, ao invés de escolher alguma. Eu não quero fazer um defer, não tem defer aqui, não tem adiamento. Sem telas, não tem nada disso. Aí agora ele vai lançar algum sub-agente, inclusive essa aqui é a nova... forma do Cloud Code, de mostrar esses subagentes, você consegue navegar entre eles, é bem legal, por isso que ele está mostrando aqui embaixo, mas eu vou lançar esses subagentes, que são esses carinhas que estão aqui, nós vamos falar um pouquinho mais deles depois, porque aí eu tenho mais liberdade para usar a janela de contexto.

**[09:21]** Então, esse primeiro aqui usou 10 mil, esse segundo aqui 10 mil, então eu pesquiso, as decisões, pesquiso o detalhamento delas, decisões correlatas, leio outras fases, condenso somente o que eu necessito e retorno para o agente principal para que ele formate todo o contexto necessário. Em decisões correlatas, na verdade em fases correlatas, ele achou dois documentos que estão correlacionados. que vai entrar aqui na parte de decisões herdadas, detalhes de decisões herdadas. Então ele está recomendando que eu coloque essa fase 2 como relacionada, isso aqui eu concordo com isso, porque vai envolver fazer algumas mudanças ali na autenticação, então ok, e vamos continuar o trabalho. E aqui temos o nosso contexto final. Então, veja que tem a pasta tasks com o nosso novo arquivo.

**[10:29]** Então, nós vamos ter aqui a pasta tasks com o contexto que foi gerado. Aí, o source and time, apontando para o documento de decisão técnica que nós criamos nessa aula, o da fase 2, o do contexto da fase 2, como ela está correlacionada, e até aqui o da skill, que isso aqui não é até necessário, que ele acabou colocando. Então nós vamos implementar a documentação do OpenAPI. Aí tem as decisões técnicas. O arquivo é até pequeno porque não temos muitas decisões. Então ele vai pegar as decisões herdadas ali da fase 2.

**[11:15]** Então temos as convenções herdadas também. Não temos nada de tela como nós tínhamos colocado. E questões aqui dos testes. Algumas convenções já que vão ser como... serve como base, né? Aqui ele já está pegando o formato atualizado, porque nos outros que nós fizemos a refatoração, ele fez uma referenciação apenas às skills. Isso aqui não tem problema. Isso aqui vai ser usado apenas na fase. Então, pronto. Temos aqui tudo que é preciso. Agora, qual seria o próximo passo? Ele já está fazendo o handoff, que é criar a validação disso. Eu vou continuar na mesma sessão.

**[12:04]** Mas considerando tudo que a gente está fazendo, temos só 13%, ou seja, 130 mil tokens. Ele vai utilizar muitos poucos tokens porque nós temos esses subagentes, temos as etapas, não é um monte de coisas acontecendo ao mesmo tempo. Então ele vai lá ler o contexto e vai começar a analisar. as decisões e obviamente nós não temos nenhuma decisão escrita ainda, só temos as recomendações. Então ele vai pegar também essas decisões feitas e colocar que isso tudo está em aberto.

**[12:55]** Então ele vai falar aqui resultado, não temos nenhuma inconsistência, temos algumas questões em aberto, que são as três decisões. do nosso arquivo de decisões técnicas, não temos outras coisas, não tem nada de UI, então ele vai criar aqui o arquivo de validação. Então tem as três decisões técnicas e ele está no formato DURY com três issues abertas. Então nós temos aqui as três decisões que vão ser feitas. Isso aqui são esses tipos de implementações que são a princípio simples, que não valeria a pena... colocá-los numa fase. Então agora nós vamos fazer o resolve.

**[13:43]** Lembrando que não é necessário passar exatamente isso aqui, se você explicar o que você quer, ele vai acabar puxando uma task ou uma fase específica. Então aqui agora estamos na hora de resolver. O statement é ok, ele vai checar aquele source and time, não temos nenhum problema, ele vai abrir aqui o askUserQuestion, para que nós façamos a nossa escolha, já que nós não fizemos. Então, eu vou escolher o recomendado que eu nasci a Swagger. Ele vai gerar ali o export do OpenAPI JSON e é somente para Dev e Stage. Ok.

**[14:31]** Como não tem nenhuma outra questão em aberto, ele vai acabar falando que está tudo certo. E aí, depois que ele falar que está tudo certo, O próximo passo seria o plan build. Mas nós não vamos fazer logo de cara. Olha só o que vai acontecer. Isso aqui serve para qualquer processo que a gente fizer. Então, ele vai lá no arquivo de decisão técnica, vai colocar as decisões atualizando ali o índice. Então, o arquivo agora está decidido. E no arquivo do contexto, ele vai atualizar o índice das decisões que foram feitas.

**[15:22]** Aí atualiza também o SourceMTI, porque nós mudamos o arquivo. E agora vai passar aqui mais uma rodada com dois agentes. Vai ler as decisões e os detalhes das decisões. Depois nós vamos ver isso aqui, vamos entender por que esses... Já entendemos que os subagentes vão tirar esse trabalho sujo do agente principal, mas nós vamos entender a ideia por trás de cada um deles. Resolve já está terminando o procedimento, ele criou... Ele já colocou o write, aqui nós já temos o library halves, que era também o arquivo que eu tinha mencionado. Então ele vai colocar aqui as libs, as versões, qual é o ID do Contact7 que foi utilizado, quando ele foi pesquisado.

**[16:08]** E também com qual decisão técnica que está correlacionada. Então nós temos a lib, a versão, temos aqui como fazer bootstrap e outras coisas. Isso aqui tudo já serve como referência para que depois não seja necessário pesquisar. A referência é como se nós tivéssemos criado uma documentação das bibliotecas. Isso aqui ajuda também depois a evitar que o Contact7 acaba puxando muita coisa também. Então aqui no final foi tudo resolvido, ele coloca o panorama geral. Então nós vamos rodar mais uma vez o Validate, porque às vezes pode encontrar...

**[16:55]** algo que não foi visto anteriormente. A IA é não determinística, então nós temos esse rerun do plan validate, que obviamente vai passar porque não temos mais nada. Mas é esse processo que dá essa cadência. Imaginando que nós podemos fazer revisões aqui no contexto, podemos fazer mais revisões no Validation. Então, diminui essa carga cognitiva que nós temos que avaliar logo de cara. O processo vai sendo feito aos poucos. Então, pronto. Validation OK, status clean. O próximo passo é gerar o plano de implementação da fase, que é justamente o plano que nós já tínhamos gerado anteriormente.

**[17:43]** Então, rodamos aqui o barra planBuild, passando um texto, passando o slug, e ele vai fazer a geração. Mas nós vamos fazer na próxima aula para já gerar o documento e fazer a implementação. Que com esse processo sendo feito, cadenciado também, mostrando-se cada etapa na aula, nós já estamos entendendo essa mudança que aconteceu. Todo o processo agora permite que a IA tenha fôlego, que nós tenhamos fôlego também. E é isso que vai fazer com que nós tenhamos um resultado com mais qualidade, reduzindo essas fricções da IA.

---

← [Adaptando as fases implementadas para o novo formato](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a05-adaptando-as-fases-implementadas-para-o-novo.md) · [Criando OpenAPI do projeto - implementação](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a07-criando-openapi-do-projeto-implementacao.md) →
