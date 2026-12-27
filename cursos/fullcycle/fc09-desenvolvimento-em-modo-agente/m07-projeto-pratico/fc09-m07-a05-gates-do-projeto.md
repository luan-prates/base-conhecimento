---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 5
titulo: "Gates do Projeto"
duracao: "09:27"
status: transcrita
conteudo_id: 17970
video_id: "1e49b43a-066e-4ffc-9662-703ccf06d40b"
temas: []
---

# Gates do Projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [AGENTS.md](../m07-projeto-pratico/fc09-m07-a04-agents-md.md) · [Gates do projeto e scripts de inicialização](../m07-projeto-pratico/fc09-m07-a06-gates-do-projeto-e-scripts-de-inicializacao.md) →

## Resumo da plataforma

### Gates determinísticos
Gates determinísticos são verificações automáticas que produzem um resultado objetivo: ou passam ou falham. Eles existem para validar regras que não dependem de interpretação do LLM nem de julgamento humano, como compilação, imports proibidos ou testes quebrados. Em um projeto conduzido por agentes, isso cria um mecanismo confiável para impedir que alterações avancem quando violam requisitos mínimos do codebase.

### Papel dos gates no fluxo com agentes
O projeto precisa reagir às mudanças feitas no código com critérios explícitos, não com avaliações subjetivas como “parece bom”. Em vez de confiar que o agente manterá sozinho os padrões arquiteturais e de qualidade, os gates transformam essas expectativas em checagens executáveis. Isso reduz desvio gradual no código e evita gastar tokens tentando corrigir problemas que poderiam ser detectados por scripts determinísticos.

### TSC como gate de contrato
O TSC valida o código do ponto de vista de tipos sem exigir um build completo. Ele detecta incompatibilidades entre interfaces e implementações, contratos quebrados e inconsistências entre camadas que ainda não apareceram em runtime. Por ser o gate mais básico, ele funciona como a primeira barreira contra regressões estruturais no TypeScript.

### ESLint com tolerância zero a warnings
O ESLint deixa de ser apenas uma ferramenta de estilo quando warnings passam a quebrar o gate. Essa configuração impede que pequenos desvios se acumulem até virar degradação sistêmica do projeto, algo especialmente comum quando agentes iteram rapidamente sobre o código. A regra prática aqui é simples: se há warning, há falha, e o feedback precisa ser tratado imediatamente.

### Dependency Cruiser para proteger fronteiras arquiteturais
Retomando a Clean Architecture já definida anteriormente, o Dependency Cruiser verifica se as importações respeitam as fronteiras entre domínio, aplicação e infraestrutura. O ponto central é que violações arquiteturais podem compilar normalmente e ainda assim corromper o desenho do sistema. Esse gate atua como guardião das dependências entre módulos, detectando acoplamentos indevidos no momento em que surgem.

### Check Architecture para regras específicas do projeto
Nem toda regra arquitetural pode ser expressa apenas como “quem pode importar quem”. Um script customizado como `Check Architecture`, escrito em TypeScript, permite codificar restrições particulares do projeto, como limitar `process.env` ao `env.ts`, concentrar o composition root em `main.ts` ou proibir `try-catch` direto em handlers. Esse tipo de gate existe porque convenções críticas do projeto precisam virar regra executável, não apenas documentação.

### Testes automatizados como gate de comportamento
Compilação, lint e arquitetura validam estrutura, mas não garantem que o sistema continue se comportando corretamente. Os testes entram para verificar regressão funcional e para confirmar que implementações novas atendem ao comportamento esperado dentro do nível de cobertura adotado. Quando a estrutura está correta e o comportamento está errado, esse é o gate que captura o problema.

### Knip e detecção de código morto
O Knip procura exports não usados, arquivos órfãos, dependências obsoletas e tipos sem referência. Retomando o fluxo com agentes já discutido, esse problema aparece quando uma abordagem é iniciada, abandonada e deixa resíduos no repositório. O gate mantém o projeto enxuto e reduz a chance de o agente ou o time interagir com artefatos que já não participam do sistema real.

### Orquestração em um ponto único de entrada
Executar todos os gates por um script único, como `runGate.mjs`, transforma várias verificações isoladas em um pipeline explícito. Isso simplifica a rotina do desenvolvedor, elimina a necessidade de lembrar comandos dispersos e padroniza a ordem de execução. O ganho maior é operacional: o projeto passa a ter uma interface única para validação completa.

### Gates como mecanismo de feedback para o agente
Quando o agente implementa uma feature e o gate falha, o erro retornado vira insumo direto para correção. O gate não apenas bloqueia avanço; ele informa exatamente qual regra foi violada, permitindo uma nova iteração guiada por evidência concreta. Nesse modelo, os gates funcionam como parte do harness porque restringem o espaço de ação do agente com feedback determinístico e de baixo custo.

## Transcrição

**[00:00]** Bom, pessoal, e antes de a gente seguir, eu quero falar sobre gates, né? E a primeira camada onde a gente vai colocar esses gates no nosso projeto aí do Videomax, tá? Primeiro ponto que eu já falei pra vocês, gates, nesses casos, eles são determinísticos, tá? Então, a ideia aqui é a gente conseguir, de forma geral, de forma bem objetiva, saber que, ao executar... um script no nosso projeto, a gente consegue garantir que algumas falhas ele não vai corrigir. Então, vamos pensar que daqui para frente a gente está falando sempre uma palavra-chave, que é... Ou seja, resolver um problema que dá para resolver de forma objetiva, sem depender ali do LLM.

**[00:47]** Então, não é uma análise subjetiva, tipo, acho que o código ficou bom. Parece que está dentro do padrão. O gate precisa rodar e desenvolver um resultado claro. Ou seja, ou passou ou falhou. E isso é muito importante no cenário, porque a gente vai mexer no projeto, a gente vai criar código, a gente vai alterar arquivo, a gente vai implementar um monte de funcionalidade. E só que, depois disso, o próprio projeto precisa ter alguns mecanismos para dizer se aquela alteração ainda respeita aqueles requisitos mínimos que a gente espera. Então, no nosso caso do Videomax, a gente vai trabalhar com gates determinísticos. Então, na realidade... a gente não vai depender de opinião nenhuma. Ou seja, os gates sempre vão rodar ali do mesmo jeito.

**[01:34]** Então, a gente tem coisas do tipo, se o TypeScript não compila, falhou. Se o lint não encontrou, se ele teve um warning ali no lint, por exemplo, ele falhou. Se uma camada acessou uma dependência que não deveria, vai falhar. Se um script arquitetural encontrou uma regra quebrada, também. Se os testes não passarem, vai falhar. Se encontrou um código morto ali que não está servindo para nada no projeto, ninguém está importando ele, ele não está importando ninguém, também a gente pode falhar ou a gente pode colocar isso como uma melhoria e daí vai depender muito de como que a gente quer trabalhar. Então, Falando especificamente dos gates do Videomax, a gente vai ter o nosso primeiro gate, que é o famoso TSC. A ideia aqui é rodar verificação de tipo sem a necessidade de fazer um build, ou seja, a gente quer saber se o código compila do ponto de vista dos tipos, sem nenhum erro de contrato, se alguma camada está quebrada, se alguma interface deixou de bater ali com a implementação.

**[02:31]** Então esse é o gate mais básico de todo mundo. Opa, todo mundo já faz TSC, não tem problema. Faz parte de um gate, legal? Outro ponto aqui é o ESLint, tá? Aqui a gente entra com o estilo, a qualidade e a consistência do código, mas no nosso caso, o ponto mais importante é que ele vai rodar com tolerância zero ao warnings, ou seja, não é aquela ideia de, ah, tem uns warnings e depois a gente vê. Não, aqui a gente consegue fazer quebrar o gate. Isso aí é importante para que os projetos ali com os agentes, né, eles comecem a saber que quando... tem um warning, Ele vai começando aos poucos a ter desvios e quando a gente vê o projeto, ele já descambou, né? Então a ideia é a gente conseguir seguir de forma bem estrita ali no meio do caso, tá?

**[03:19]** Terceiro gate que nós vamos ter aí, Dependency Cruiser, tá? Basicamente é o Dep Cruiser. Esse é um dos caras mais importantes na nossa arquitetura, na realidade, pelo menos na minha opinião. Como o nosso back-end está seguindo muito a Clean Architecture, a gente precisa proteger as fronteiras, vamos dizer assim, entre as camadas. Ou seja, o domínio não pode depender da infraestrutura. O use case não deve importar o detalhe externo de forma indevida. A camada de infra não pode começar a vazar para onde ela não deveria. Então, esse tipo de problema muitas vezes não aparece como erro de compilação. O código pode estar até compilando e funcionando, mas a arquitetura já foi quebrada. Por isso, esse Dependency Cruiser vai ajudar a gente como uma espécie de guardião das dependências entre os módulos.

**[04:04]** Então, ele vai verificar se as importações estão respeitando as regras que a gente definiu. Então, se alguém ou a gente tentar fazer uma camada depender de outra de forma errada, esse gate vai apontar ali logo o problema. O quarto gate é um gate customizado de arquitetura, tá? Então, esse aí, ele é um script próprio do próprio projeto que ele é feito em TypeScript, tá? Ele vai se chamar ali Check Architecture. E por que a gente precisa desse script customizado? Já que a gente tem, vamos dizer ali, o Dependency Cruiser, né? Na realidade, é porque já existem regras que são muito específicas para o nosso projeto. Algumas regras, elas não são apenas de quem importa quem. Às vezes a gente vai querer garantir que o process .env, por exemplo, só seja usado em um arquivo específico, como o env.ts.

**[04:56]** Ou a gente quer garantir que o composition root esteja concentrado em um lugar específico, como o main.ts. Ou ainda a gente quer impedir que certos padrões, como handlers, tenham try-catch diretamente quando isso devia ser, por exemplo, tratado de outra forma no projeto. Essas regras são particulares do projeto. Então, isso aí só faz sentido a gente ter um script nosso. E isso eu recomendo, inclusive, para você nos seus projetos. Comece a perceber peculiaridades que o projeto que você tem, que você gostaria de reforçar essas regras e não algum script um pouco mais genérico. A gente também tem o quinto gate aqui, que são os testes automatizados, e a ideia é simples, depois que o agente implementa uma coisa, o projeto precisa conseguir validar o comportamento, não apenas o lint e a arquitetura.

**[05:47]** Os testes entram para verificar se o que já existia continua funcionando, se as partes novas têm algum nível de cobertura dentro do que foi definido. Esse gate também é importante porque muitos problemas não aparecem somente na parte estrutural. Às vezes a arquitetura está certa, o código compila, o link passa, mas o comportamento está errado, então o teste vai ajudar bastante com isso. A gente tem também o sexto gate ali, que é o NIP. O NIP vai procurar código morto no projeto. Então isso inclui o quê? export que não foi utilizado, arquivos que ficam sobrando, dependências que não estão sendo mais usadas, os tipos que foram criados, mas não são referenciados por ninguém. Esse gate é bem útil no fluxo. Onde que os agentes, né, eles começam a tentar desenvolver em determinada abordagem, eles criam alguns arquivos, depois as coisas mudam de caminho e a gente começa a ficar com aquele monte de resto de código morto no projeto.

**[06:44]** Não sei se você já passou por isso, eu já passei e mesmo assim, às vezes, a gente acaba pegando um monte desses tipos de código ainda, principalmente nesses dias de hoje, tá? Então, o NIP vem aí para ajudar e deixar o nosso projeto mais enxuto. Então, se você perceber, esses gates têm naturezas diferentes. Alguns olham para compilação, outros olham para código, outros olham para arquitetura, outros olham para comportamento, outros olham para código morto. E quando você pega essa combinação, a gente começa a ter uma camada interessante de proteção. E para não deixar isso espalhado, o que a gente faz? A gente acaba tendo um script único, que quando a gente executa lá, sei lá, um runGate .mjs, o que vai acontecer? Ele simplesmente vai rodar tudo isso. Então, é uma função que acaba orquestrando todos esses gates em sequência.

**[07:36]** Então, ao invés de eu depender de... lembrar todos os comandos, a gente ter um ponto, a ideia é você ter, no final das contas, um ponto único de entrada. Então, rodou o run gates, ele executa tudo na ordem que a gente colocou. E para a gente, como desenvolvedor, facilita bastante a rotina, e para a gente, deixa esse processo completamente mais explícito. E é aqui que entra um detalhe mega relevante para o fluxo que a gente vai construir depois. Porque esses gates, eles também podem ser usados pelos agentes como feedback. Por exemplo, eu implemento uma feature com o RunGate, ele falha e ele passa a ter um erro concreto para corrigir. Então, basicamente, olha, deu erro aqui. Quando ele vê que deu erro, ele sabe qual o erro que o gate retornou e ele já consegue, baseado nesse erro, corrigir a aplicação. Então, isso aí é importante, porque os gates, eles não só bloqueiam, os gates, o que eles fazem, eles também dão feedbacks ali pelo agente.

**[08:32]** Então, isso aí também é importante pra gente trabalhar, tá? Obviamente... que isso aí não vai resolver tudo, tá? Não vai substituir a gente revisar código ou coisas desse tipo. Muitas vezes substitui, tá? Mas, de forma geral, É uma camada fundamental para harness, Tá? Então, eu acredito que muitos de vocês, Talvez na hora que estejam vendo esse vídeo, Já têm alguns gates e etc., mas saiba que isso aí é harness puro. Porque você realmente vai tentar manter o agente dentro daquele quadradinho para que quando um código seja gerado, Algumas decisões mínimas você vai conseguir ter e de forma novamente determinística. Você evita gastar um monte de tokens e ainda assim você garante que algumas regras claras aí não estão sendo ali quebradas.

**[09:21]** Fechou? Então vamos nessa aí para o nosso próximo vídeo.

---

← [AGENTS.md](../m07-projeto-pratico/fc09-m07-a04-agents-md.md) · [Gates do projeto e scripts de inicialização](../m07-projeto-pratico/fc09-m07-a06-gates-do-projeto-e-scripts-de-inicializacao.md) →
