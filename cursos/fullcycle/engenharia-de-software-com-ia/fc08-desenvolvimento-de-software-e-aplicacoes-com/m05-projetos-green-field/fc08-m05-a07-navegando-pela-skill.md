---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projetos green field"
aula: 7
titulo: "Navegando pela Skill"
duracao: "07:13"
status: transcrita
conteudo_id: 17573
video_id: "579085f6-0a24-4945-a60c-031af9a69651"
temas: []
---

# Navegando pela Skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projetos green field](fc08-m05-projetos-green-field.md)

← [Executando projeto e analisando regras](../m05-projetos-green-field/fc08-m05-a06-executando-projeto-e-analisando-regras.md) · [Testes no dia ZERO](../m06-testes-automatizados-vs-ia/fc08-m06-a01-testes-no-dia-zero.md) →

## Resumo da plataforma

### Skill versus boilerplate clonado
Um boilerplate clonado acelera o início, mas não substitui a capacidade de adaptação da skill. A diferença prática está no grau de parametrização: a skill permite decidir, no momento da geração, o que entra ou sai do projeto, como testes, configurações e convenções específicas. Isso evita manter múltiplas variantes de template para cenários parecidos. O valor da skill não está em recriar o scaffold, mas em aplicar regras contextuais sobre uma base já confiável.

### Front matter do `skill.md`
O front matter da skill define quando ela deve ser usada e quais entradas precisam ser coletadas antes da execução. Nesse caso, ele orienta a IA a pedir nome do projeto, descrição e diretório de execução, transformando a geração em um fluxo parametrizado em vez de uma cópia fixa. Essa camada importa porque concentra as decisões variáveis no ponto de entrada da automação. Sem isso, a personalização ficaria espalhada em prompts manuais ou ajustes posteriores.

### Encadeamento `skill.md` → `bootstrap.sh` → `templates`
A skill funciona como um encadeamento em três camadas. O `skill.md` coleta parâmetros e define instruções; o `bootstrap.sh` executa a lógica operacional; a pasta `templates` fornece os arquivos-base que serão copiados ou adaptados. Essa separação reduz acoplamento entre decisão, execução e conteúdo gerado. Quando a equipe precisa mudar um arquivo padrão, altera o template; quando precisa mudar o fluxo, altera o script.

### Papel do `bootstrap.sh`
O `bootstrap.sh` recebe dados como nome, descrição e diretório do projeto e transforma esses parâmetros em ações concretas de geração. Ele cria a estrutura esperada, aplica templates e ainda produz um report final com o que foi feito e com o próximo passo operacional, como rodar `init`. Isso torna o bootstrap auditável e reproduzível, porque a automação não termina na cópia de arquivos: ela também orienta a continuação do setup. Retomando a segunda fundação já estabelecida, esse script é a ponte entre intenção declarada e ambiente realmente utilizável.

### Regras de adaptação do projeto
As regras de adaptação instruem a automação a substituir dados específicos conforme o contexto do projeto, como nome da aplicação e nome do banco. Esse detalhe evita que templates virem artefatos genéricos mal renomeados ou com resíduos de projetos anteriores. Também permite impor restrições úteis, como nunca inserir credenciais reais em `.env.example` e pedir confirmação antes de instalar dependências extras. A skill, portanto, não só gera arquivos: ela codifica políticas de geração.

### Templates de Jest, Prisma e `.env.example`
Templates específicos existem porque certos arquivos carregam convenções que a equipe quer repetir com consistência. Um template de Jest já entrega configuração básica de testes; um template de Prisma pode nascer com esquema inicial, autenticação e Postgres; o `.env.example` pode refletir ranges de porta e variáveis operacionais da equipe. Esses arquivos são boilerplate no sentido útil do termo: não resolvem tudo, mas evitam recomeçar do zero em cada projeto. O ganho aparece quando a base já nasce alinhada ao modo real de desenvolvimento.

### CloudMD como template evolutivo
CloudMD como template deixa de ser apenas um arquivo estático e passa a ser parte da automação de bootstrap. Ele pode conter mais informação do que uma versão mínima, justamente porque incorpora regras, contexto e instruções recorrentes que a equipe quer persistir desde o início. Como template, ele também pode variar conforme o setup pedido, em vez de permanecer idêntico em todos os projetos. Isso permite que o contrato operacional acompanhe a forma concreta como o projeto foi gerado.

### `seed.ts` e artefatos auxiliares
Arquivos como `seed.ts`, scripts de inicialização e recursos de estilização mostram que o bootstrap útil não se limita à estrutura principal da aplicação. O `seed.ts` injeta dados básicos de exemplo para reduzir atrito nas primeiras execuções; os scripts copiados mantêm a rotina operacional previsível; arquivos visuais sustentam um Hello World funcional. Esses artefatos encurtam a distância entre “projeto criado” e “projeto exercitável”.

### Limite do bootstrap no dia zero
Resolver o bootstrap elimina grande parte do sofrimento inicial da IA, mas não resolve decisões arquiteturais nem corrige automaticamente um estilo de desenvolvimento confuso. A partir do momento em que o código começa a crescer, problemas de estrutura, acoplamento e organização passam a influenciar diretamente a qualidade das respostas do agente. O bootstrap prepara o terreno; ele não substitui modelagem, critérios arquiteturais e disciplina de evolução do sistema. Esse limite precisa ficar explícito para não confundir automação inicial com solução completa.

### Testes no dia zero
Retomando a preparação operacional já estabelecida, testes no dia zero não são um detalhe opcional do template, mas uma condição para colaboração confiável com IA. Se a base já nasce com Jest e com regras claras de validação, o agente recebe feedback objetivo desde as primeiras mudanças. Se isso fica para depois, os erros começam a se acumular quando já existe muito código gerado e o custo de correção aumenta. Por isso, as regras de teste também precisam entrar na automação inicial, não apenas os arquivos de teste.

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior eu fiquei mostrando, e eu sei que eu fico mostrando um monte de coisa aqui, mas era basicamente para que você conseguisse tangibilizar aqui. A partir de agora, eu tenho a minha estrutura pronta para eu já sair programando com o IA. Eu já não tenho mais aqueles monte de impedimentos de sair criando o cloud.md, sair criando script inicialização e tudo mais. Ou seja, eu já tenho o meu boilerplate pronto. E aí você deve estar pensando, Wesley, mas e se eu tivesse um repositório Git que já trouxesse tudo isso pra mim, não daria da mesma ao invés de eu criar uma skill? Eu posso falar, mais ou menos. Por quê? Porque na hora que eu estou criando uma skill, eu posso falar com a IA e falar, cara, não bota o Jest.

**[00:46]** não faça isso, não faça aquilo, escolha isso, escolha aquilo, e ainda assim, aí ela vai conseguir personalizar muito mais essa geração. Por isso que eu recomendo você utilizar uma skill, mesmo que você já tenha um boilerplate feito que você possa clonar, entendeu? Então, a skill faz sentido porque ela permite você customizar e trazer algumas regras interessantes no meio dessa história. Por exemplo, se eu falasse para não trazer nada de teste, pra ele não criar, não fazer o meu setup de testes. No meu CloudMD aqui, por exemplo, provavelmente eu não ia ter nada de teste. A pasta aqui não ia ter nada de teste. E assim por diante. Então a skill permite você organizar as coisas, tá? Agora, como é que funciona, como é que é essa skill? Novamente, eu não tô aqui pra ensinar você a fazer skill, a gente já falou bastante sobre skill, mas eu preciso mostrar aqui pra você qual que foi a ideia e o racional aqui pra você ver.

**[01:43]** Então, basicamente, eu tenho um skill.md. Esse meu skill.md, o que ele faz? Ele tem aquele front matter dele, falando exatamente quando eu estou querendo criar algo aqui do zero. E aqui, basicamente, eu pedi para ele perguntar o nome do projeto, a descrição do projeto e aonde que o projeto deve estar rodando. E aí, eu tenho o passo 2, rodar um Bootstrap Script. E aqui, como é que funciona esse Bootstrap Script? Basicamente, eu passei qual é o caminho, ou seja, o script onde está a skill, a pasta scripts e o arquivo bootstrap.sh com o nome do projeto, a descrição do projeto e o diretório do projeto. E aí, esse script vai criar isso aqui por padrão e ele vai usar os templates que estão na pasta templates, aqui para mim, e depois ele vai, no final de tudo, trazendo um report do que foi feito e ainda falando para rodar um init para ele inicializar o projeto. E eu criei aqui também algumas regras de adaptação, ou seja, Mude todas as instâncias e os dados específicos do projeto de acordo com o nome do projeto, com o nome do banco de dados e etc. Então, eu trouxe algumas regras e também siga os padrões que vieram no cloud.md.md para ele seguir esses padrões de acordo com o Bootstrap, tá? Daí tem algumas regrinhas aqui embaixo de .env.example para nunca trazer credenciais reais, sempre perguntar antes de instalar alguma coisa a mais do que não estava colocado e etc. Mas aqui é um texto pequeno com uma skill de 50 linhas, basicamente. Mas o grande ponto é que aqui eu tenho alguns templates que para mim são úteis, tá? E o porquê que eu estou dizendo isso? Porque eu já tenho, por exemplo, nesse meu caso, coisas prontas de configurações básicas do Jest.

**[03:52]** Eu tenho algumas coisas prontas de configuração do Prisma e o esquema básico do Prisma que eu precisava que ele já viesse com autenticação e com Postgres, por exemplo. Eu tenho o meu env.example que eu queria, mas já com as credenciais do Postgres, já com esse cara e com esse range de portas, que é algo customizado, que eu utilizo, ou seja, é algo específico meu, que eu gosto da forma como eu organizei e que provavelmente você não utiliza, né? Outra coisa importante aqui é que eu tenho também o CloudMD, mas o CloudMD aqui como um template. Esse template pode ser mudado de acordo conforme as coisas forem pedindo. Se você olhar aqui, provavelmente esse CloudMD tem mais informação do que o CloudMD original. E aqui, tem alguns arquivos que ele utiliza, ou seja, ele tem um seed.ts que ele traz alguns dados básicos de exemplo, ele tem os scripts que vão ser copiados de inicialização, e ele tem alguns arquivos de estilização, onde ele fez aquele olá mundo e coisas desse tipo. Ou seja, eu tenho o meu template aqui para mim e que ele vai me ajudar, no final das contas, a fazer com que eu tenha a geração do meu projeto. Ou seja, a skill é uma das formas bem úteis, obviamente podem ter outras formas, mas que é para você levar em consideração na hora de você começar um projeto do zero, independente da linguagem de programação. Então, o meu ponto principal a partir desse momento é

**[05:39]** Estou em um momento onde, se eu começar a pedir as coisas para a IA desenvolver para mim, eu vou conseguir? Então, a minha resposta aqui para você é... Ela vai sofrer para sair desenvolvendo as coisas? Grande parte do sofrimento ela não vai ter mais por conta dessas inicializações. Por outro lado, existem pontos arquiteturais e pontos que dependem muito de como você programa que vai mudar completamente como a IA vai agir. Inclusive, como que vai ser gerado esse CloudMD ou qualquer outro arquivo, mas que nós temos que prestar atenção, porque a gente só começa a perceber as besteiras e as coisas ruins que começam a serem geradas aqui com o IA quando...

**[06:36]** a gente já tem um monte de código criado a partir desse momento e eu vou dar exemplos para vocês nos próximos capítulos porque uma coisa que eu tenho certeza que a gente tem que partir do dia zero na hora de a gente programar são testes automatizados e assim se testes automatizados ele vem no dia zero né provavelmente as regras e como que você vai testar as coisas tem que estar também organizado com a IA também no dia zero, senão você vai ter alguns probleminhas que eu vou mostrar aí pra vocês no próximo capítulo.

---

← [Executando projeto e analisando regras](../m05-projetos-green-field/fc08-m05-a06-executando-projeto-e-analisando-regras.md) · [Testes no dia ZERO](../m06-testes-automatizados-vs-ia/fc08-m06-a01-testes-no-dia-zero.md) →
