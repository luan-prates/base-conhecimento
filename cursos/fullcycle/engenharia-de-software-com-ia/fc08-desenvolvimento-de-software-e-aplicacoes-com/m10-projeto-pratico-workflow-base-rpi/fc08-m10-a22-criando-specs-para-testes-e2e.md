---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 22
titulo: "Criando specs para testes e2e"
duracao: "10:34"
status: transcrita
conteudo_id: 17960
video_id: "faa9847e-4e04-4aab-83a7-29dc9d1ff74b"
temas: []
---

# Criando specs para testes e2e

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Criando plano de implementação da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a21-criando-plano-de-implementacao-da-fase-02-de.md) · [Implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a23-implementacao-da-fase-02.md) →

## Resumo da plataforma

### `testSpecsAware` como gatilho de geração
A geração de `test specs` começa no plano, não no código de teste. O campo `testSpecsAware: true` funciona como um sinal explícito de que aquele planejamento contém elementos suficientes para derivar cenários end-to-end. Sem esse marcador, a skill faz `skip` e não continua, o que evita gerar especificações em etapas que ainda não foram preparadas para teste. Esse controle mantém a automação alinhada ao estado real do workflow.

### Rastreamento de `Step Implementations`
Retomando o planejamento já estruturado em `Step Implementations`, a skill percorre os itens e identifica quais devem produzir cenários. O foco principal recai sobre implementações marcadas com `B`, associadas à tela, mas o rastreamento também pode incluir controllers de backend e itens `cross-layer`. Cada implementação fornece contexto funcional suficiente para inferir ações do usuário, como preencher e-mail, informar senha e acionar o botão de autenticação. O resultado é uma especificação baseada em capacidades da tela, não em suposições soltas.

### Geração distribuída por subprojeto
As especificações não ficam concentradas em um único lugar do repositório. A skill cria uma pasta `specs` dentro de cada subprojeto envolvido e grava arquivos Markdown com os cenários correspondentes. Esse arranjo permite que front-end, Nest e outros módulos mantenham seus próprios artefatos de teste próximos da implementação que originou a necessidade. A organização por subprojeto também facilita evolução incremental e rastreabilidade.

### Classificação de specs ao reexecutar o planejamento
Quando a geração roda novamente, o objetivo não é apenas criar arquivos novos, mas reconciliar o estado atual do plano com o que já existe. Por isso, cada `spec` pode ser classificado como novo, preservado, manual, atualizado ou `deleted`. Essa classificação absorve mudanças como inclusão de telas, revisão de critérios ou surgimento de novos `Step Implementations`, sem perder o histórico do que já foi produzido. O plano passa a ser a fonte de verdade para decidir o que continua válido.

### Estrutura de um arquivo de spec
Cada arquivo começa com um front matter que registra metadados operacionais: projeto, runner, escopo, `Step Implementation` relacionado e arquivo de teste que será gerado depois. Esse vínculo é importante porque separa duas fases: primeiro a definição do comportamento esperado, depois a implementação automatizada. Quando o fluxo chega ao `/implement`, a especificação já informa qual arquivo concreto deve nascer, como `auth-login.e2e-spec.ts`. A spec deixa de ser apenas documentação e vira insumo direto de geração.

### Cenários E2E da tela de login
No caso de login, o cenário descreve a navegação para `/login`, a renderização dos campos de e-mail e senha e a interação com o botão `sign-in`. Em seguida, a spec explicita o comportamento esperado da integração: a requisição deve chegar ao BFF com payload tipado, o botão de submit deve ficar desabilitado enquanto a mutation está em andamento e a resposta `200` deve resultar em sessão autenticada via cookie. A ausência de access token e refresh token no corpo da resposta reforça a regra arquitetural já definida para o BFF com sessão baseada em cookie.

### Cobertura de sucesso, erro e validação
Uma boa spec E2E não cobre apenas o caminho feliz. No mesmo arquivo aparecem cenários para erros `401`, `403` e `400`, além de validações que impedem o envio quando e-mail ou password não atendem às regras. Isso força a automação a verificar comportamento de UI, contrato de integração e regras de submissão no mesmo conjunto de testes. O ganho está em transformar critérios de aceite em verificações executáveis.

### Critérios de aceite e origem da spec
Cada cenário referencia o `AC` coberto, conectando o teste ao item específico do `Step Implementation`. O campo `source: auto` indica que a spec foi gerada automaticamente, mas o fluxo também admite specs manuais quando o time precisa complementar ou ajustar o resultado. A data de última atualização ajuda a identificar quando uma spec pode estar defasada em relação ao plano atual. Esse conjunto de metadados torna a manutenção previsível.

### Dependência do guia de testes e das regras do projeto
A qualidade da geração depende do contexto já preparado em aulas anteriores, especialmente do guia de testes e do `CLAUDE.md`. Como a skill usa essas referências para decidir convenções, escopo e forma de implementação, rodá-la antes de consolidar essas regras tende a produzir specs menos alinhadas ao projeto. O planejamento de testes automatizados, portanto, não começa no runner; começa na documentação operacional que orienta a IA.

### Integração com Playwright CLI
O `plan-test-specs` reutiliza como referência a parte vendor da skill do Playwright CLI. Isso exige que a ferramenta esteja instalada, seja via `Skills.sh`, seja por instalação local com o comando `install --less --skill` na raiz do projeto. A integração entre essas duas peças permite tanto descobrir cenários quanto gerar testes a partir deles. O papel do `plan-test-specs` é especializar essa capacidade para o workflow do projeto, em vez de simplesmente varrer a aplicação de forma genérica.

## Transcrição

**[00:00]** Nesta aula, nós vamos planejar os testes end-to-end do front-end. Temos uma nova skill chamada de plain test specs, que nós podemos passar também o mesmo slug, e ela vai fazer este planejamento. Eu estou com 25% do meu Opus, eu poderia continuar fazendo essa execução, mas... Eu vou criar uma nova seção como essa que já está aí, e vou já deixar rodando essa skill. Vamos voltar para o planejamento, e quando essa skill rodar, ela vai tentar encontrar o plano e verificar se ele tem esse test specs aware igual a true.

**[00:49]** Então significa que tem alguma coisa aqui para ela criar esses testes de end-to-end. Então ela vai em step... Implementation, ela vai em algum, ela vai rastrear todas na verdade, mas ela vai nessas aqui que têm esse Bzinho no final. Então ela vai verificar se tem test specs, se já não tem alguma definição, como ele está pendente, então ela sabe que tem que criar para esse caso. Ela tem acesso às capacidades dessa tela, ela sabe que tem que preencher o e-mail, tem que preencher o password, tem que fazer o clique. no botão ali de logar, entrar ou qualquer coisa assim. Então, esse contexto vai servir para que ela gere esse end-to-end.

**[01:42]** Então, eu não coloquei aqui o modo automático, ela vai começar a fazer um play-write e vai mudar, ela tanto cria esses arquivos, ela vai criar o arquivo dentro de cada subprojeto envolvido, cria uma pasta specs. com o Markdown dessas especificações. Para o Nest, já é a mesma coisa. Ela vai rastrear também os Step Implementations, que são os Controllers, e adicionar esses Test Specs também. Aqui ele vai pedir que eu continue dando Entries. Eu deveria ter colocado o modo automático. Então aqui ela já fez o rastreamento dos três envolvidos.

**[02:35]** Vai começar a fazer a geração. Nós temos três especificações. E aí, isso depende do projeto, porque em alguns projetos nós poderíamos fazer end-to-end para o BFF também. Então, você precisa entender quais são os escopos necessários, o que você quer testar, o que é importante testar, para que você crie esse modelo. Então, ele está fazendo aqui uma série de... E é bom também que você rode essa skill depois que tem o guia de testes, tem o CloudMD tudo bonitinho, porque tudo isso vai acabar afetando.

**[03:22]** Então ela está fazendo aqui uma leitura geral. Vamos ver um diagrama para entender como que isso funciona. Então, depois que nós chamamos a skill, ela vai fazer um pre-write vendo esse teste specs aware. Se ela não vê, ela vai... fazer um skip e não vai continuar. Caso contrário, ela vai classificar todos os step implementations. Então, a ideia é que ela pegue esses que terminem com B, que é a implementação da tela, controllers de backend e cross layers também. Então, tudo isso vai gerar uns cenários.

**[04:09]** Então, para cada cenário... Ela vai ver se às vezes eu estou rodando de novo para ele criar novos cenários. Nós podemos fazer revisões aqui nesse planejamento e ter mais Step Implementations, ter outras telas incluídas. Nós podemos ter uma série de mudanças e já ter criado esses Step Implementations, ou melhor, esses Specs. Então ela vai classificar se é novo, se está preservado, se é manual, se vai ser atualizado, deleted. Então, ela tem esse panorama geral, vai chegar no plano e onde está pendente ela vai adicionar cada spec que foi criado, correlacionado ali com o Step Implementation.

**[04:58]** Então, nós vamos ter os novos arquivos e podemos implementar depois. Ele vai acabar executando esses end -to -ends conforme nós especificamos nas nossas regras. Pronto, ele executou. E tem esses três cenários criados, que é, na verdade, para as três telas. Então, vamos ter aqui a pasta de specs. Vamos pegar aqui o caso do login. Então, tem o front matter aqui em cima. Veja que ele fala qual é o projeto, qual é o runner que vai ser utilizado, playwright, o escopo, qual é o step implementation envolvido e qual é o arquivo que vai ser gerado.

**[05:45]** No momento que eu fazer o barra implemente, ele vai gerar um ALF login e2e -spec .ts. Então tem a tela de login, um contexto sobre ela e aí vem os cenários de teste. Autenticar o usuário com o e -mail sem iniciar a sessão. Tem o arquivo de fixtures envolvido, que vai ser ali o... O MSW que vai acabar criando a API fake, ele está apenas colocando um setup. E aí no cenário de teste número 1. Login sucesso, sessão iniciada. O usuário navega para a barra login. Eu espero que o card de login renderize os campos e -mail, senha e o botão sign -in.

**[06:34]** O usuário preenche credenciais válidas e clica em sign -in. Eu espero que a requisição seja feita para o BFF. com o payload tipado. Enquanto a multação está em vôo, essa tradução acaba sendo engraçada, o botão de submit fica desabilitado. Então o backend responde com 200 e o BFF sela o cookie da sessão para ele ser armazenado localmente. Então nenhum access token, fast token aparece no corpo da resposta, porque o BFF está fazendo a filtragem. Esperamos que a UI reflita o estado autenticado. Aí tem o cenário que vai acontecer os erros 401, 403 e 400.

**[07:27]** Cenário da validação que vai bloquear o submit, se eu colocar o password que não está dentro das regras, o e -mail também não vai subir. Veja que cada cenário temos qual é o Critério de aceite, o AC. O critério de aceitação está sendo coberto pelo terceiro do Step Implementation B. O source é alto, significa que foi gerado aqui pela skill, nós podemos gerar os nossos manuais. E a última atualização dele, quando foi a última data que ele foi atualizado. Então eu posso rodar várias vezes, pode ter resultados diferentes, ele precisa ser atualizado, então a ideia é essa. Mas para gerar um arquivo...

**[08:19]** Então, bacana desse de criar tintim por tintim as etapas, porque a gente, de fato, afira... Isso aqui pode ser passado até para outras pessoas que não são técnicas, ela conseguiria fazer algo desse tipo. Nós trabalhamos com a skill do Playwright CLI. Ela está instalada aqui. E ela faz muitas coisas. Nós já falamos muito de Playwright aqui nessa disciplina. Então, essa skill permite que tanto... nós tenhamos um guia para criar esses cenários, você pode usar para fazer esse tipo de situação, como também para criar os testes, ela descobrir os testes end-to-end a serem feitos.

**[09:05]** Ela tem aqui uma instrução de, ah, vai varrer o código, vai lançar o projeto, que não é o nosso caso, a gente nem tem front-end, aí ela vai navegando e ela cria esses cenários de teste e cria os testes também. Então, esse plane... teste specs, ele vai usar a parte de vendor dessa skill como referência. Então você precisa instalá-la. Você pode instalar via Skills.sh, coloque aí Playwright CLI e faz a instalação dela, ou usando o próprio Playwright CLI instalado, se você tiver o executável na sua máquina, faz o install --less --skill na raiz do projeto, ele vai acabar.

**[09:58]** fazendo a instalação do Cloud Code, CodePilot e outros. Nós temos essa duplinha trabalhando em conjunto. Nós vamos ver agora que no teste specs temos este arquivo, mas nós podemos ter vários. Isso está dentro das regras do jogo. Pode ser que esteja relacionado com vários arquivos, então todos eles... Agora tem os seus testes specs. Nós podemos implementar todo o nosso plano.

---

← [Criando plano de implementação da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a21-criando-plano-de-implementacao-da-fase-02-de.md) · [Implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a23-implementacao-da-fase-02.md) →
