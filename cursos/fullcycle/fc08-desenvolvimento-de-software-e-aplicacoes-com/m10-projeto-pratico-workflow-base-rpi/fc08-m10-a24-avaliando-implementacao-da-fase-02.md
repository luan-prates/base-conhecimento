---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 24
titulo: "Avaliando implementação da fase 02"
duracao: "15:53"
status: transcrita
conteudo_id: 17962
video_id: "62c951f0-ecb5-484b-8017-3db39c3d044e"
temas: []
---

# Avaliando implementação da fase 02

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a23-implementacao-da-fase-02.md) · [Avaliando implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a25-avaliando-implementacao-da-fase-02.md) →

## Resumo da plataforma

### Diagnóstico de falhas entre BFF e API em ambiente com Docker
Quando o BFF do Next.js roda dentro de container, `localhost` aponta para o próprio container, não para outro serviço da aplicação. Por isso, uma chamada do BFF para o NestJS usando `localhost:3000` falha mesmo que a API esteja disponível em outro container ou na máquina host. A correção consiste em usar `host.docker.internal` como destino de saída do container e garantir a resolução correta desse nome no ambiente. Esse ajuste elimina erros de conexão que aparecem como falhas de autenticação ou de criação de conta, mas cuja causa real está na rede.

### Resolução de nome com `host.docker.internal`
`host.docker.internal` funciona como um alias para alcançar a máquina host a partir do container, permitindo que um serviço em container acesse outro serviço exposto indiretamente via host. Em ambientes Linux, isso normalmente envolve mapear o gateway do Docker, frequentemente `172.17.0.1`, e complementar com uma entrada correspondente no `/etc/hosts` da máquina para fechar o caminho até o outro serviço. No Windows, o arquivo equivalente fica em `C:\Windows\System32\drivers\etc\hosts` e precisa ser editado com privilégios administrativos. O objetivo não é “fazer o Docker enxergar localhost”, mas criar uma rota previsível entre processos isolados por rede.

### Configuração de ambiente para execução local
Variáveis de ambiente usadas no fluxo local precisam estar presentes no `.env.local` e, quando forem necessárias para qualquer desenvolvedor reproduzir o setup, também devem aparecer no `.env.example`. Isso vale tanto para o host interno usado pelo BFF quanto para segredos exigidos pela sessão, como `SESSION_PASSWORD`, ainda que o valor real não seja versionado. A regra prática é simples: o segredo real fica fora do repositório, mas a necessidade da variável precisa estar documentada no arquivo de exemplo. Sem isso, o projeto compila, mas falha em runtime de forma difícil de diagnosticar.

### Execução do Next.js com inspeção de logs
Quando o tratamento de erro do BFF ainda não expõe mensagens úteis para a interface, executar o processo diretamente dentro do container ajuda a observar o comportamento real da aplicação. Rodar o Next.js via `docker compose exec ... bash` permite acompanhar logs de servidor, identificar falhas de conexão e distinguir erro de infraestrutura de erro de regra de negócio. Essa inspeção é especialmente útil em fluxos de autenticação, nos quais a UI pode mostrar apenas um erro genérico. O log do processo server-side revela se o problema veio do fetch, da serialização do body ou da indisponibilidade da API.

### Validação funcional da tela contra o design
Retomando o inventário de telas e o drift visual já planejados anteriormente, a validação final precisa comparar a implementação com o Figma em comportamento e acabamento. A tela de `signup` pode estar estruturalmente correta e ainda assim conter lacunas pequenas, como `placeholder` ausente, ação não conectada ou estado de erro sem design definido. Esses desvios não invalidam a arquitetura, mas mostram que a fase de fechamento exige revisão de UX além da checagem técnica. O critério de aceite real combina fidelidade visual, navegação funcional e tratamento explícito de estados excepcionais.

### Dependência operacional entre front-end e NestJS
Um erro 500 no front-end nem sempre significa defeito no código do formulário ou do BFF; pode significar simplesmente que o NestJS não está rodando. Verificar se a API realmente subiu, por exemplo observando uma resposta inicial como `Hello World`, evita depuração desnecessária em camadas erradas. Em sistemas com múltiplos containers, a ordem de subida e a disponibilidade efetiva dos serviços fazem parte do comportamento da aplicação. Validar o runtime é tão importante quanto validar o código.

### Verificação do fluxo de criação de conta
A criação de conta só está realmente validada quando o fluxo completo funciona: submissão do formulário, persistência do usuário, envio do e-mail e confirmação da conta. Ferramentas como Mailpit permitem inspecionar o e-mail gerado localmente e seguir o link de confirmação sem depender de infraestrutura externa. Consultar o banco depois confirma se o usuário foi criado e se o estado esperado, como conta confirmada, foi persistido. Esse encadeamento transforma um teste superficial de UI em validação end-to-end do caso de uso.

### Sessão stateless com cookie criptografado
A estratégia de sessão já definida anteriormente aparece aqui em operação: o login gera um cookie criptografado, sem armazenar sessão no banco nem em memória de servidor. Isso caracteriza uma sessão stateless do ponto de vista da aplicação web, porque o Next.js consegue reconstituir o estado ao descriptografar o cookie com `SESSION_PASSWORD`. A vantagem é escalabilidade horizontal sem afinidade de sessão entre instâncias. A consequência prática é que qualquer erro na chave de sessão ou no fluxo de criação do cookie quebra autenticação mesmo com credenciais corretas.

### Encadeamento de login entre UI, BFF e NestJS
No login, o formulário envia dados ao BFF, o BFF encaminha a requisição ao NestJS e o resultado volta para a interface, que apenas atualiza o estado da página. Como essa decisão de refresh já estava estabelecida, o foco aqui é verificar se o encadeamento inteiro responde corretamente tanto em sucesso quanto em erro. O `mapLoginError` representa a camada de tradução entre erro técnico da API e mensagem útil para a UI. Se essa tradução falha, o usuário recebe um 500 genérico mesmo quando a API retornaria um 401 esperado.

### Incompatibilidade de versão do Node como causa de erro falso
Nem todo erro observado durante a validação vem de planejamento, contrato ou implementação da feature. Um caso importante é a incompatibilidade entre a versão do Node e a versão do Next.js, que pode produzir sintomas enganosos, como body vazio ou erro 500 em cenários que deveriam retornar 401. Nessa situação, voltar para uma versão LTS compatível corrige o ambiente sem exigir mudança na lógica da aplicação. Esse tipo de problema só aparece na execução real e reforça a necessidade de validar stack e runtime, não apenas código.

### Estados de erro e fluxos auxiliares também fazem parte do produto
Se `forgot password`, erro de credencial inválida ou redirecionamento pós-confirmação não têm design definido, a implementação tende a ficar funcional, porém incompleta. Quando esses estados passam a ser tratados como elementos de primeira classe no Figma e no Design System, deixam de ser “ajustes finais” e passam a integrar o escopo normal da tela. Isso melhora consistência visual, previsibilidade de implementação e qualidade dos testes. O fechamento de uma fase depende tanto dos caminhos felizes quanto desses estados marginais.

### Planejamento estruturado reduz tempo, mas não elimina ajustes
Retomando o workflow já construído no capítulo, o ganho principal não é produzir código perfeito de primeira, e sim chegar rapidamente a uma base coerente, testável e fácil de corrigir. Tasks estruturadas, revalidação de contexto e apoio de ferramentas como Playwright CLI permitem transformar problemas encontrados na revisão final em novas unidades objetivas de trabalho. O resultado é um ciclo de implementação mais curto e mais controlado do que a construção manual dispersa. A velocidade vem da estrutura do processo, não da ausência de erros.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer a análise da implementação da nossa fase 2 de front -end. Eu já tinha feito alguns testes anteriormente, mas para que você entenda o final do processo que eu fiz na última aula, eu deixei ele rodando até o final, passou todos os testes, rodou tudo bonitinho, e depois ainda eu fiz um barra simplify que não achou muitas coisas serem modificadas. Ele pegou um componente de fio de erro que não estava sendo reutilizado, E criou num arquivo separado e fez outras correções pontuais. E eu coloquei o projeto para rodar e fui fazer uma chamada para criar uma conta. Ele estava retornando um erro 400 e eu fui ver que nós estávamos fazendo uma chamada localhost na porta 3000 pro Nest.

**[00:52]** Então o BFF do Next estava fazendo localhost. Localhost não sai do container. Então eu fiz essa configuração aqui de host docker interno, que é uma forma de fazer os dois containers que estão rodando em rede separada se comunicarem, e a gente adiciona essa instrução aqui. Então quando o container for fazer uma chamada para fora, que nós vamos querer que bata no outro container, nós colocamos o endereço host docker interno. Vai adicionar no etc .hosts do container algo do tipo 127 .0 .0 .1, equivale a host docker interno.

**[01:42]** Ou melhor, esse endereço aqui vai ser o gate do docker, que normalmente é 172 .17 .0 .1. Então, como nós colocamos o endereço, ele vai sair da rede do docker e vai bater na nossa máquina. Aí nós vamos também no nosso etc .hosts, só que aí nós adicionamos 127 .0. 01, host docker interno. Então, como ele vai bater na nossa máquina, vai virar o local host, e aí acaba batendo no outro container. Só que cuidado, por causa do Windows, não é esse caminho, é o C dois pontos, Windows system 32, drivers, etc, host. Isso tem que editar aqui em administrador. Todo mundo tem, mas no caso do Windows, talvez seja mais fácil fazer com bloco de notas em modo administrador. Enfim, então...

**[02:32]** Eu tinha feito essa configuração aqui no env local, e ela pode até ficar no example, porque senão vai ser ruim. Ele tinha até colocado aqui na JS API. Eu vou acrescentá -la para que depois não tenha nenhum problema, e ele acabou não acrescentando também o session password, porque eu não vou compartilhar no controle de versão esse env local. Então, quando você criar o arquivo, já vai estar certo. para que você possa fazer os testes. E aqui estão as telas. Na verdade, eu já tinha parado o servidor. Vamos pedir para ele levantar novamente. Então, levante...

**[03:18]** Aqui eu estou usando o Sonnet. Levante o servidor do Next .js. Então, deixa que ele suba tudo. Se ele não rodar o npm run, deve o PSP executar. Ele está falando que o container... O container está rodando, mas os logs estão vazios.

**[04:08]** Aqui eu vou parar, porque ele já subiu. Então, eu já estou aqui no Next Front-End. Como nós não fizemos nenhum tratamento ali no BFF para mostrar os erros, eu vou usar esse comando para, na verdade, docker compose exec Next Front-End bash. Eu vou rodar o Next daqui. Porque aí nós vamos ver os logs do que vai acontecer. Então, aqui nós temos a página de signup. Veja só. Será que ficou igual o signup do Figma? O que você acha? Ficou, né?

**[05:01]** Então, aqui nós temos a parte do password, etc. O botão de voltar. O login. Talvez por conta dessa parte... do e-mail, apesar de a gente ter planejado isso, mas acabou o placeholder, não ficou atribuído, e o forgot password ficou idêntico. Aqui não está funcionando, então temos alguns pequenos ajustes para fazer. Mas vamos voltar aqui para o signup.

**[05:52]** E eu vou deixar o Developer Tools para que a gente veja a chamada. O campo de full name nós não temos. Eu vou passar ele aqui apenas por conveniência. Então, eu vou colocar aqui um usuário e uma senha. Tem que ser uma senha forte com caracteres especiais. Na verdade, deixa eu colocar a senha de novo. Pronto. E ao fazer a chamada que deu um erro 500, vamos ver se a gente consegue pegar o erro. Aqui do código, eu já rodei justamente para que a gente veja o que está acontecendo. Então, aparentemente aqui é erro de conexão.

**[06:56]** Vamos ver se o Nest está rodando, porque eu tinha subido o Nest antes, Port 3000, não está subindo, então, não subiu na verdade, não. Então, é isso. Suba o Nest.js e rode o servidor dele. Esse aqui eu vou deixar rodando porque nós já testamos essa parte de autenticação, não tem nenhum problema. Então, agora ele vai entender como subir, os containers já estavam rodando, eu vou subir o Nesting Background. Então, pronto, ok, deu Hello World ali, então vamos tentar novamente fazer a chamada.

**[08:02]** Aí, conta criada, nós não... Fizemos o design disso, ali no meio do processo, ele identificou esse gap e nós simplesmente adiamos, então, ele colocou alguma coisa só para que a gente pudesse testar. Então, nós podemos pegar aqui, localhost, na porta 8025, que é o Mailpit, tem aqui o e-mail, então tem o link de confirmação que aponta... Na verdade, acho que eu tinha colocado a primeira vez, e como tem um 204, Já deve ter ativado com sucesso. Nós podemos colocar aqui, listar os usuários do banco de dados. É muito bom não ter que ficar fazendo SQL na mão.

**[09:11]** Olha, está confirmado. Então, esse que foi criado está ok. Nós podemos fazer aqui o sign-in. Então é teste1.com mais a senha. Agora a questão é se ele realmente vai redirecionar a gente para algum lado. Aqui é o erro de antes. Ele está fazendo a chamada. Então ele fez o post. E o que deveria acontecer para a gente ver se está ok?

**[10:00]** É justamente isso aqui. Eu vou matar esse cookie e vou chamar de novo. Então ele cria esse cookie criptografado, eu não tenho sessão armazenada no banco de dados, nem no servidor, isso me permite escalar, é chamado de session stateless. Toda vez que o Next recebe, ele vai descriptografar porque ele tem essa session password. Nós vamos dar uma olhada aqui na página de login. Vamos ter o formulário de login. E o que acontece depois? Ele só faz refresh.

**[10:46]** Isso também estava decidido. Então, nós não revisamos nada, não fizemos nenhuma interferência. Ele faz a chamada para o BFF, o BFF faz a chamada para o Nest. Se não tiver ok, ele tem aqui o map login error. E eu fui colocar uma senha errada para poder fazer um teste, retornou um erro 500 sem nenhuma resposta. E foi o achado interessante. Eu cheguei a colocar um console.log, ver o que estava sendo retornado, peguei o erro que estava acontecendo, esse erro aqui. Ele está falando que espera um... Não no Bory, parece que ele está recebendo um Bory vazio, porque se eu estou colocando o password inválido, ele vai me retornar um 401.

**[11:41]** Então, o problema é uma versão do Node, olha só que interessante. Então, ele está falando para eu retornar aqui para uma versão LTS, porque não tem no momento, Rod, a versão 25 não está compatível com a versão do Next.js, eu não quero mudar a versão do Next, porque nós já tínhamos... iniciado nessa versão e pode ter outros problemas. Então, olha só o que pode acontecer. Não tem nada a ver com o nosso planejamento. É uma questão técnica que não tinha como pegar, a não ser que a gente tivesse uma auditoria intensa antes de começar a desenvolver. Então, essas coisas são coisas que nós vamos passar no dia a dia.

**[12:34]** Agora pronto, deixa que ele rode novamente, aí nós vamos atualizar aqui, vamos colocar uma senha inválida, e -mail para senha inválido. Nós não colocamos design para isso. E agora não tem mais desculpa, uma vez que nós temos um cidadão de primeira classe dentro do Figma ou de qualquer outra ferramenta, nós temos que fazer todo... o Design System disso. Então está funcionando. Tem o Forgot Password também. Vou colocar aqui Forgot Password.

**[13:30]** Aí verifica que isso é um e-mail. Está aqui o outro e-mail com o link. Enfim, ele tem aqui o link do Nest. Nós não tivemos nenhuma configuração para o que ele teria que abrir o Next.js. Então são... Detalhes que nós temos que ajustar para fechar essa parte. Mas o que importa aqui é justamente o resultado. É incrível quando você planeja o que você consegue fazer. E aqui é para desmistificar que a gente vai ter coisas perfeitas.

**[14:18]** E não vai, porque a não ser que você tenha um planejamento perfeito. o que é muito difícil, aí você produziria algo de primeira. Então, você vai ter esses ajustes. E a ideia é justamente não ficar aqui num prompt. Vai lá, faz a task estruturada, revalida as coisas, implementa. Nós podemos... usar um Playwright CLI para navegar, pegar os problemas, enfim, até melhorar os testes, condensar todos esses problemas, e aí eu abro uma task de solução desses problemas.

**[15:03]** O ponto é que nós temos aqui um código bem implementado, nós estamos vendo aqui o que foi feito ao longo de todo... Olha só o sign-in, com esquema... com a parte do React Hook Form, quanto tempo que a gente não demoraria para desenvolver algo assim? Demoraria muitos dias, e aqui em alguns minutos a gente conseguiu fazer, coloca assim, em duas horas a gente consegue desenvolver algo assim, mas nunca que a gente conseguiria desenvolver algo desse tipo de forma manual. Então, concluímos aqui a nossa fase 2.

---

← [Implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a23-implementacao-da-fase-02.md) · [Avaliando implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a25-avaliando-implementacao-da-fase-02.md) →
