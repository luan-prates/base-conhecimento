---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Pós implementação"
aula: 4
titulo: "Avaliando aspectos importantes pós-implementação"
duracao: "07:56"
status: transcrita
conteudo_id: 17986
video_id: "ff6abe9a-0839-45d9-8e29-411cfb0bd78e"
temas: []
---

# Avaliando aspectos importantes pós-implementação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Pós implementação](fc09-m09-pos-implementacao.md)

← [Entendendo Workflow](../m09-pos-implementacao/fc09-m09-a03-entendendo-workflow.md) · [Seeds e atualizando init.sh](../m09-pos-implementacao/fc09-m09-a05-seeds-e-atualizando-init-sh.md) →

## Resumo da plataforma

### Validação pós-implementação além da interface
Concluir uma feature não encerra o trabalho: é preciso validar se o ambiente, os scripts e o fluxo de desenvolvimento continuam operando corretamente. Em Harness Engineering, isso importa porque a automação só é confiável quando o ciclo completo pode ser reproduzido sem intervenção improvisada. Testar apenas a interface confirma o comportamento visível, mas não revela falhas em migrações, inicialização de serviços ou dependências do ambiente. A verificação pós-implementação precisa começar pela capacidade de derrubar e subir o sistema do zero.

### Reinicialização do ambiente como teste real
Retomando o ciclo implementa-avalia-corrige já usado antes, a reinicialização completa do ambiente funciona como um teste de integridade operacional. Ao executar o script de inicialização após limpar o ambiente, você valida se backend, frontend, banco de dados e logs são provisionados de forma consistente. Esse tipo de checagem expõe problemas que não aparecem quando o sistema já estava parcialmente configurado. Se houver falha em migrações ou dependências, o melhor momento para corrigi-la é imediatamente após a entrega da feature.

### Fluxo manual de autenticação como gargalo
A autenticação funcionou: criar conta, fazer logout e entrar novamente confirma que a feature atende ao fluxo básico esperado. O problema novo não está na regra de negócio, mas no custo operacional de repetir esse processo sempre que alguém — humano ou agente — precisar acessar a área administrativa. Quando o acesso depende de cadastro manual, o teste fica mais lento, menos determinístico e mais sujeito a variações de estado. Em ciclos iterativos, esse atrito se acumula e reduz a eficiência da automação.

### Seed de usuário padrão para acelerar testes
Uma seed administrativa resolve esse gargalo ao pré-carregar um usuário conhecido, como `admin@admin.com`, com credenciais previsíveis. O valor dessa abordagem não é apenas conveniência pessoal: ela também reduz o esforço da IA para validar fluxos que exigem autenticação. Em vez de recriar conta a cada execução, o sistema passa a oferecer um ponto de entrada estável para testes e inspeções. Isso torna o ambiente mais reproduzível e encurta o caminho entre subir o projeto e verificar comportamento.

### Execução de migrações e detecção de falhas no processo
Ao criar a seed, o fluxo precisa rodar migrações e validar se a mudança realmente se integra ao projeto. Esse passo revela incompatibilidades estruturais cedo, antes que o problema se esconda atrás de um ambiente já preparado manualmente. A falha encontrada durante `run migrations` mostra por que scripts auxiliares devem ser exercitados de verdade, e não apenas assumidos como corretos. Em pós-implementação, cada automação nova precisa ser tratada como código de produção do processo de desenvolvimento.

### Organização da seed em `scripts/seed`
Mover a geração da seed de `prisma/seed` para `scripts/seed` é uma decisão de organização do fluxo, não apenas de diretório. Quando a seed passa a ser tratada como script operacional, ela fica alinhada com outras rotinas de suporte, como carga de dados e preparação do ambiente. Essa escolha pode evitar acoplamento excessivo com a estrutura interna do ORM e concentrar automações executáveis em um lugar mais coerente para manutenção. O critério principal é facilitar entendimento e uso recorrente do processo.

### Seeds idempotentes e repetibilidade
Uma seed idempotente pode ser executada várias vezes sem criar estados inválidos ou duplicações indevidas. No caso do usuário administrativo, isso significa garantir que `admin@admin.com` exista com os atributos esperados, como `isAdmin = true`, independentemente de quantas vezes o comando rode. Essa propriedade é essencial em ambientes reinicializados com frequência, porque elimina a necessidade de limpeza manual antes de cada teste. Sem idempotência, a automação degrada o ambiente em vez de estabilizá-lo.

### Integração com `package.json` e comandos operacionais
Registrar a seed no `package.json` transforma uma rotina implícita em uma operação padronizada, como `npm run seed`. Esse detalhe reduz ambiguidade, melhora a descoberta do comando e facilita sua invocação por pessoas, agentes e pipelines. O comando deixa de depender de memória ou documentação externa para ser usado corretamente. Em times e fluxos automatizados, padronização operacional vale tanto quanto a implementação da própria feature.

### Extensão do `init.sh` com opção `--seed`
Acoplar opcionalmente a criação do usuário padrão ao `init.sh` melhora a ergonomia sem obrigar todos os cenários a sempre popular dados. Um parâmetro como `--seed` preserva dois modos de uso: inicialização mínima do ambiente e inicialização com dados administrativos prontos para teste. Essa separação é útil porque nem toda execução precisa de dados semeados, mas quando precisa, o caminho deve ser curto e previsível. O script de bootstrap passa, assim, a encapsular não só a subida do sistema, mas também a preparação prática para validação rápida.

## Transcrição

**[00:00]** Bom, pessoal, seguinte, a feature foi escrita, a gente recebeu aquele relatório, mas lembra, a gente está falando de Harness Engineering. Harness Engineering não é algo que é mágico, porque se fosse algo mágico, era qualquer pessoa somente dando comando em diversos workflows e etc. E a nossa ideia não é essa, é conseguir entender esse ciclo de desenvolvimento, inclusive pegar inconsistências e problemas que acontecem no meio do caminho. Quando você olha para software, o que você mais percebe é que grande parte do tempo que você passa trabalhando em desenvolver o software não é necessariamente em gastar esse tempo criando novas features, mas sim arrumando o ambiente, refatorando, corrigindo testes, organizando, ajustando pipelines de CI, CD e etc.

**[00:53]** E quando a gente termina, por exemplo, uma feature que foi o que a gente fez... A gente tem que verificar se tudo realmente está funcionando. Mas quando eu digo funcionando, não no sentido apenas de você chegar e testar a interface do sistema e ver se está ok. É na realidade ver se tudo está funcionando no processo de desenvolvimento em si. Então, se você olhar agora aqui, o que eu tenho? Eu tenho aqui, estou no meu branch main, tá? E eu tenho aqui o meu cloud.md. Nesse momento, são momentos que eu posso testar e revisar e refazer algumas coisas que podem me ajudar nos próximos ciclos. Por exemplo, eu tenho uma estrutura de diretórios agora. Tem algumas dicas que eu posso passar aqui para a gente que talvez possam me ajudar.

**[01:38]** Então, a primeira coisa que eu fiz aqui foi o seguinte. Eu derrubei todo o meu ambiente e eu vou colocar aqui. Inicie o ambiente. E vamos ver se realmente esse script está agora conseguindo iniciar o ambiente. Porque a gente tem migrações que às vezes vão ter que ser aplicadas, ele vai haver banco de dados e coisas desse tipo. E se a gente tiver qualquer tipo de problema nesse momento, aí é o momento de a gente resolver o problema. Aparentemente, está tudo rodando aqui, onde eu posso parar, inclusive dar um clean e tudo mais para colocar. E ele trouxe aqui para mim, backend, web, database, arquivos de log, e de backend e arquivos de log de frontend aqui para mim. Beleza. Então, o ambiente aqui iniciou. Se eu abrir agora o meu web, aqui o meu frontend, o que vai acontecer? Eu tenho que, deixa eu dar um atualizar, tem que aparecer aqui para mim.

**[02:34]** Maravilha, abriu o sistema, ok. Está realmente muito igual ao que a gente tinha colocado, eu não quero chegar em nível de detalhe agora, a gente vai falar de alguns aspectos qualitativos depois. Mas agora, o que que acontece? Eu vou criar uma conta aqui, tá? Vou colocar uma conta chamada Wesley, vou colocar Wesleyadmin, arroba admin.com, vou chamar esse cara de admin, vou colocar aqui admin, apesar de que ele nem vai deixar, né? Eu vou colocar a 1, a 2, a 3, a 4, arroba, a 1, a 2, a 3. A 4, arroba, e criar a minha conta aqui. Então, eu vou criar a minha conta, e ele criou, e ele já fez e caiu autenticado na minha tela de login. Certo? Agora eu vou fazer o logout.

**[03:20]** Beleza, fez o logout. Vou tentar fazer o login de novo. E eu vou colocar admin, arroba admin .com. A1, A2, A3, A4, arroba. E ele fez o login de novo. Beleza, está funcionando aqui essa minha feature. E beleza, estou feliz da vida. Mas o que eu posso melhorar em relação a ciclos aqui? Bom, a primeira coisa que a gente tem que pensar é... Lembra que a IA tem que ter um processo fácil de testar e utilizar o sistema. Se você perceber, o que eu tive que fazer agora para conseguir entrar na área entre aspas administrativas do sistema? Eu tive que criar uma conta. Então, o que eu posso, nesse momento, melhorar de cara que eu posso chegar e pedir aqui para a IA? Eu posso chegar aqui e falar para ela criar uma SID com usuário e senha padrão para mim.

**[04:10]** Dessa forma, fica mais fácil para eu logar nas outras vezes. Mas não é somente para eu logar, para ela logar também. Então, eu vou colocar assim, ó. Crie uma seed de usuário com o nome admin, email admin, arroba admin .com e senha admin, tá? vou pedir para ele colocar, fazer essa criação dessa seed. Agora, o grande ponto, se você perceber agora aqui, a gente vai começar a pensar em fluxo também de desenvolvimento. O que isso significa? Se eu simplesmente peço para ele sair e criar alguma coisa desse tipo, nesse momento eu estou fazendo isso no branch main.

**[04:58]** Então, eu vou fazer isso no main. Mas você vai perceber que eu vou pedir para ele mudar de branch depois em seguida para mim, para a gente fazer um commit e daí, por exemplo, fazer uma pull request. Então, eu vou dar um enter aqui e vou pedir para ele fazer isso, para ele fazer essa... Provavelmente ele vai criar uma espécie de alguma migration aqui para mim. Mas antes da gente, inclusive, cair nesse aspecto, a gente vai entrar também em outros níveis também de melhoramento que a gente tem que trabalhar aqui para a gente. Então, vamos aguardar ele trabalhar e vamos nessa. E está ele aqui criando a SID para a gente. Então, ele criou aqui, está criando aqui no Prisma e etc. E agora, o que ele vai fazer aqui, se você perceber?

**[05:45]** Ele vai dar aqui para a gente um Run Migrations. Perceba que ele está rodando o Run Migrations para ver se ele encontra algum problema aí no meio do processo. Então, ele achou um erro. Então, vamos aguardar ele ajustar aqui todo esse processo. Aqui tem uma coisa interessante pra gente olhar, inclusive, tá? Ele falou que ele tava encontrando um erro e daí ele resolveu mudar... O script para gerar seed de dentro de Prisma barra seed para scripts barra seed. E aí, nesse momento, eu tenho que refletir porque eu poderia falar, poxa, não, eu não quero misturar seed com script. Mas se você pensar bem, esses scripts me ajudam exatamente nesse tipo de coisa, para carregar coisas e etc. Então, eu acho que, pelo menos na minha interpretação agora, está adequado deixar dentro da pasta scripts.

**[06:34]** Mas esses tipos de detalhes aqui para a gente, ele é muito importante para a gente olhar. Então, ele fez isso, rodou a aplicação e ele trouxe aqui para mim o que foi criado. Então, ele criou seeds e depotente, ou seja, ele consegue criar admin .admin .com. Se ele é admin, it's true. Adicionou isso aí lá no package .json, né? E eu posso dar um npm run seed, prisma seed, e ele vai rodar essa seed aqui para mim, tá? Agora, olha só que interessante. Então, quer dizer que toda vez que eu subir o sistema, Eu posso pedir, inclusive, para ele trabalhar comigo na criação do usuário por padrão. Então, o que eu posso colocar aqui? Eu posso ter algumas opções. Eu posso ter uma opção de, quando eu iniciar o ambiente, que é o meu init .sh, pedir apenas para ele iniciar e estartar o projeto, mas também, se eu quiser, eu posso chegar e falar, cara... Se eu der um init .sh e pedir para ele dar um "-seed", eu poderia pedir para ele já criar os usuários administrativos ali para mim. Então, isso aí é uma opção que eu posso trabalhar.

**[07:48]** Vamos fazer isso e no próximo vídeo a gente faz rapidinho essa implementação. Eu vou pedir para ele fazer para a gente testar.

---

← [Entendendo Workflow](../m09-pos-implementacao/fc09-m09-a03-entendendo-workflow.md) · [Seeds e atualizando init.sh](../m09-pos-implementacao/fc09-m09-a05-seeds-e-atualizando-init-sh.md) →
