---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 6
titulo: "Guidance mínima no CLAUDE.md"
duracao: "10:21"
status: transcrita
conteudo_id: 17795
video_id: "6a168f16-219c-47fe-8553-df2f3c8d9c3f"
temas: []
---

# Guidance mínima no CLAUDE.md

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Desafios do desenvolvimento paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a05-desafios-do-desenvolvimento-paralelo.md) · [Skill de implementação](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a07-skill-de-implementacao.md) →

## Resumo da plataforma

### Guidance mínima para paralelismo
Um `CLAUDE.md` mínimo não tenta descrever todo o processo de desenvolvimento; ele antecipa apenas os pontos que tendem a quebrar quando várias features rodam em paralelo. O objetivo é reduzir ambiguidade operacional em recursos compartilhados, como portas, banco de dados, variáveis de ambiente e execução de testes. Em vez de maximizar detalhamento, a guidance define restrições suficientes para o agente trabalhar com segurança.

### Reserva de portas para branches e ambiente principal
Retomando o desenvolvimento paralelo por feature, a porta `3000` pode ser reservada para a aplicação executada a partir do `main`, tratada como referência do estado principal. Com isso, cada feature passa a usar portas a partir da `3001`, evitando colisão entre instâncias locais do Next.js. Essa convenção é arbitrária, mas útil porque transforma um conflito frequente em uma regra simples e previsível.

### Reutilização do Postgres compartilhado
O Postgres pode continuar centralizado na porta `5432`, mesmo com múltiplas features em desenvolvimento, desde que o isolamento não aconteça na porta e sim no banco criado para cada contexto. Nesse arranjo, o agente reutiliza o mesmo container já em execução e só inicializa o `docker-compose.yml` quando o serviço ainda não estiver disponível. A vantagem é evitar a multiplicação de containers sem abrir mão de separação lógica entre os trabalhos paralelos.

### Banco de dados por feature
O isolamento real entre features acontece ao criar um banco dedicado para cada uma, com nome padronizado como `VideoMaxCloud-<slug>`. Essa regra impede que migrações de uma feature alterem o estado persistido de outra, o que reduz interferência cruzada durante implementação e teste. A consequência prática é clara: o agente só pode aplicar migrações no banco que ele próprio criou para aquela sessão.

### Restrição de remoção de dados
A regra de remoção precisa ser tão explícita quanto a de criação: só podem ser removidos databases e schemas criados pela própria sessão, identificados pelo prefixo acordado. Isso protege bancos já existentes do usuário e evita que uma automação destrutiva ultrapasse o escopo da feature atual. Em ambientes compartilhados localmente, essa limitação é uma medida de segurança operacional, não apenas uma convenção de organização.

### Sincronização do `.env.local`
O `.env.local` funciona como ponto de acoplamento entre a instância da feature e sua infraestrutura local. Copiar o `.env.example` antes de iniciar o ambiente e ajustar porta, nome do banco e URL do banco garante que a execução use os recursos isolados definidos para aquela feature. Sem essa sincronização, a convenção de portas e bancos existe no documento, mas não se materializa na execução.

### `launch.json` alinhado ao ambiente local
Quando o fluxo usa Claude Desktop, o `launch.json` em `.claude` precisa repetir a mesma porta configurada no `.env.local`, porque o preview depende dessa consistência. O arquivo não deve ser commitado, já que representa configuração operacional local e já está coberto pelo `.gitignore`. Fora desse ambiente específico, essa regra perde relevância e não precisa contaminar o restante da configuração.

### Skills como guidance complementar
A skill `next.js.bestpractice` concentra guidance técnica que não precisa ser duplicada no arquivo principal. Como o ecossistema do Next evolui rapidamente — no caso citado, com referências ao Next 16 e ao uso de `progressive disclosure` — faz sentido delegar boas práticas mutáveis a uma skill especializada. Isso reduz contradições entre instruções locais e convenções atualizadas do framework.

### Critério para obrigar testes E2E
Um critério de aceitação que exige navegação, interação com DOM, formulários, clique, submit ou qualquer comportamento visual deve ser tratado como teste E2E de front-end. A regra existe porque um agente pode “concluir” uma feature sem sequer subir o servidor, validando apenas código estático ou testes insuficientes. Ao vincular esse tipo de aceitação à navegação real, a guidance força o uso do ambiente executável.

### Execução de E2E com fallback operacional
Se o preview baseado em `launch.json` estiver disponível, ele pode ser usado para rodar os testes no ambiente integrado ao Claude Desktop. Quando isso não estiver acessível ou falhar, o fallback é carregar a skill do Playwright CLI e executar em `headless mode`, no qual o browser roda sem interface gráfica. O importante não é a ferramenta visual em si, mas garantir que a interação automatizada com a aplicação realmente aconteça.

### Pré-condições de teste e fixture de vídeo
Antes de qualquer teste, o ambiente precisa satisfazer três pré-condições: banco existente, migrações aplicadas e servidor ativo na porta correta. No domínio de vídeo, ainda existe uma fixture operacional: um arquivo de exemplo como `sample/videoteste.mkv`, usado em upload, simulação e fluxos que dependem de mídia real. Sem essas pré-condições, o teste falha por setup incorreto e não por defeito da feature.

### Reexecução de testes após merge e conflito
Lembra da integração entre features e da necessidade de validar contratos após mudanças concorrentes? Ao resolver merge ou conflito, os testes afetados pela área alterada precisam ser executados novamente, porque a resolução pode quebrar comportamento previamente válido. Se o conflito impactar um critério com interação de front-end, a revalidação deve incluir E2E antes de encerrar o trabalho.

### Manual agora, automação depois
Grande parte dessas instruções poderia ser condensada em scripts de inicialização, como um comando `init` que prepara ambiente, banco e configuração automaticamente. Aqui, a escolha é manter a guidance explícita para tornar visíveis as decisões operacionais do desenvolvimento paralelo com SDD. Essa abordagem aumenta o texto no curto prazo, mas deixa claro quais invariantes depois podem ser automatizados com segurança.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior eu falei para vocês como a gente tem que tomar cuidado na realidade e na hora que a gente for trabalhar com várias coisas rodando ao mesmo tempo. Então, o que acontece? A partir desse momento, a gente vai precisar ter um pouco mais de cuidado, por exemplo, com banco de dados, com portas, com variáveis de ambiente, com Git Ignore e também com o processo de testabilidade. Então, o que eu fiz aqui? Dentro do meu Cloud MD, perceba, eu estou tentando deixar ele aqui o mínimo possível para a gente focar simplesmente no desenvolvimento. Eu não estou querendo aqui passar por um processo tão iterativo de construção, mas eu já tenho uma antecipação de coisas que para mim são comuns que vão acontecer claramente.

**[00:48]** Então, o que são uma dessas coisas? Primeira coisa, Next.js porta. Então, o que eu falo? Normalmente a porta 3000 está em uso. E por que eu estou dizendo isso? Normalmente, quando eu quero testar a minha aplicação ali no main, eu vou utilizar a minha porta 3000. Então, o que eu estou querendo dizer é que toda vez que ele for querer fazer o desenvolvimento de uma feature, para ele pegar a próxima porta a partir da 3001, porque a 3000 eu estou reservando, vamos dizer assim, para o meu... para o meu Next.js, que eu vou rodar no main, que é como se fosse o que estivesse em produção. Então, isso foi uma decisão arbitrária que eu tomei aqui nesse curso, isso não significa que você vai ter que fazer isso no seu projeto.

**[01:37]** Outra coisa é o seguinte, eu estou falando que o Postgres vai usar a porta 5432, e o Postgres está rodando para mim num Docker. Então, eu tenho um Docker com Post, que ele sobe o Postgres na minha máquina aqui. Mas, novamente, eu só tenho uma porta 5432. Então, todo o desenvolvimento aqui do software vai ter que rodar em cima dessa mesma porta. Então, o que eu estou falando? Estou falando o seguinte, olha, você vai rodar aqui na porta 5432 e você vai reutilizar o Possible Container que já está rodando. Se não estiver rodando, você vai iniciar usando nesse repositório e subindo aqui o Docker Compose YAML. Outra coisa interessante que eu coloquei aqui é Perception Database.

**[02:23]** Então, o que eu falei? Dentro do container, você vai criar um banco de dados nomeado no formato Video, Max, Cloud e uma Slug. Aqui, por exemplo, Video, Max, Cloud, funcionalidade 02, Alt. E o que eu estou colocando aqui para ele é para ele nunca rodar nenhuma migração em cima de outros bancos de dados que não são dele. Por quê? Porque eu não quero ter um único banco de dados e na hora que eu estou desenvolvendo em paralelo, um banco de dados atrapalha o desenvolvimento da outra feature que está sendo desenvolvida. Eu preciso isolar esses caras. Então, eu estou pedindo para ele criar um banco de dados para cada feature naquele momento. Aí eu coloquei aqui, Data Removal. Você vai apenas poder remover databases e esquemas que você criou nessa sessão.

**[03:14]** aqueles que começam com VideoMax Cloud e ali algum prefixo. Qualquer outro banco de dados que o usuário tiver nessa sessão. Aí a gente tem um outro ponto, que é o .env .local. Antes de iniciar o ambiente, copie o .env .example para .env .local e faça a alteração da porta e o nome do banco de dados, a URL do banco de dados. Esse aqui é um ponto importante que eu já estou ensinando ele aqui. Outra coisa também que eu já queria dizer, pessoal, muito do que está nessa instrução aqui pode ser reduzido basicamente por uma, duas ou três linhas, uma vez que você tem alguns scripts de inicialização.

**[04:00]** A gente já falou no passado sobre scripts de inicialização. Como nós não estamos focando nisso, nesse capítulo ou nessa parte especificamente de SDD, Então, eu estou fazendo isso de forma mais manual e eu estou guiando o agente ali passo a passo. Mas eu poderia criar um script que eu dou um init, ele já faz tudo automático ali para mim, certo? E o .env, .local, então ele vai copiar e vai alterar a porta aqui. Outra coisa que eu tenho, e nesse caso, é específico do cloud, tá? Que é o arquivo lanch .json. Esse arquivo aqui, ele é criado na pasta, nesse caso, .cloud, tá? E esse arquivo é um arquivo que simplesmente o cloud cria para mim, para eu rodar aquele preview no cloud desktop.

**[04:51]** Então, isso, nesse caso aqui, é focado somente se eu for usar aquele ambiente. Somente por isso que essa linha existe aqui para mim, porque ele só vai trabalhar aqui nesse aspecto. Então, eu vou falar o que aqui para ele. Se você criar um launch .json, você tem que usar a mesma porta que você está usando no .env .local. E eu falei para ele nunca comitar o launch .json, porque ele também já está no .gitignore. Beleza? Então, esse é um ponto para configurar o minimamente do ambiente para eu poder rodar esses caras em paralelo e etc. Outra coisa que eu coloquei aqui também é carregue a skill next .js .bestpractice e lembrando também, tá?

**[05:39]** no momento que a gente está desenvolvendo, está no Next 16, e o Next 16, quando a gente cria... ele até gera um arquivo falando, olha, esse é o Next que você não conhece, então você pode ler a documentação em tal lugar. Então ele trabalha ali com o Progressive Disclosure para conseguir carregar as novidades para a gente conseguir. Então o próprio Next .js é como se ele já tivesse feito isso, a gente pode depois colocar essa linha, mas como eu estou trabalhando já com essa skill, Eu quero evitar muita contradição e etc. E aqui é a parte de teste. Então, Em relação a teste, eu estou colocando o seguinte, olha, Os testes que você vai rodar, você vai rodar os unit tests ali com o iTest, Os testes E2E, end-to-end, front-end testes, eles precisam, Quando eles estiverem no critério de Aceitação e eles precisarem de navegação, DOM, formulários ou qualquer comportamento visual, comportamento visual, Qualquer coisa que tenha, o usuário pode clicar, ele pode ser, Ele pode dar um submit, ele pode navegar, O critério é navegar. Então, Esse aqui é um ponto.

**[06:57]** Toda vez que nós tivermos que fazer isso, Isso aqui, na realidade, Vai ser considerado para a gente um teste de front-end E2E. Então, a gente obriga, nesse caso, o agente a fazer esse teste. Porque o que acontece? Eu acho que você já viu em sessões anteriores, Ele desenvolveu o sistema sem ao menos iniciar o servidor. Então, quando eu estou falando para ele, Quando ele olha os critérios de aceitação e percebe Que nesse critério de aceitação ele vai precisar navegar, Então esse tipo de coisa vai forçar com que ele utilize o ambiente. E aqui eu estou falando como que você roda esse ambiente. Então, eu estou colocando assim, como rodar o teste Z2Z? Então, Se você tentar utilizar o Launch.json com o Preview Start, Novamente, nesse caso, é específico para aquela interface do Cloud Desktop.

**[07:52]** Você pode utilizar com o Preview Start. O que acontece? Não necessariamente a gente vai estar naquele ambiente, Muitas vezes a gente vai estar aqui na IDE. Se isso aqui falhar, você vai carregar o Playwright CLI, a skill, E vai rodar em Headless Mode. O que é Headless Mode? Basicamente, É quando o browser não vai precisar abrir ali na nossa frente. Então, Somente pelo fato disso acontecer, ele vai conseguir fazer os testes ali também. Outra coisa que eu coloquei é, antes de rodar qualquer teste, Tenha certeza que o banco de dados existe e que as Migrações foram aplicadas e que o servidor está rodando na porta correta. E o que eu falei aqui também para ele é, como a gente tem uma plataforma de vídeo, Ele vai precisar ter um vídeo de exemplo para que ele Consiga fazer o upload e fazer o teste ali para a gente. Então, nesse caso aqui, Eu coloquei, olha, tem um vídeo de exemplo, Se você precisar de um vídeo para qualquer tipo de teste ou simulação, Use o vídeo sample / videoteste.mkv, que eu criei um arquivinho aqui, Ó, vídeo sample, que está esse cara aqui para ele poder usar.

**[09:06]** E aqui na parte de Git é, Sempre que você resolver um merge ou trabalhar com conflitos, Você vai ter que rodar novamente os testes que foram afetados naquela área. Se algum critério de aceitação for impactado por esse Conflito e precisar de qualquer interação com front-end, Você vai ter que também rodar o teste E2E antes de terminar. Isso aqui é apenas um reforço do tipo. Eu sei que vai ter conflito. Eu vou pedir para ele resolver conflitos, provavelmente na hora que ele terminar a tarefa, eu vou pedir para ele, veja, olha, tenta ver o que tem no main para você fazer um merge antes de eu gerar a minha pull request. Então, quando eu pedir para fazer isso, ele já sabe que ele vai ter que rodar os testes novamente.

**[09:52]** É um mínimo que eu coloquei aqui. Novamente, dá para a gente reduzir bastante esse CloudMD com alguns desses... Com alguns desses tweaks que a gente pode fazer e etc. Mas eu estou deixando de uma forma mais explícita aqui para você. Então isso é uma parte do que eu queria mostrar. Agora a outra parte vai no próximo vídeo que eu vou mostrar aqui para vocês na parte de implementação. Como é que a gente vai fazer.

---

← [Desafios do desenvolvimento paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a05-desafios-do-desenvolvimento-paralelo.md) · [Skill de implementação](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a07-skill-de-implementacao.md) →
