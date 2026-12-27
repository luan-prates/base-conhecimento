---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 6
titulo: "Acessando feature e entendendo problemas"
duracao: "05:56"
status: transcrita
conteudo_id: 17784
video_id: "cf400f47-56bd-4e56-b6ff-d04b7939890c"
temas: []
---

# Acessando feature e entendendo problemas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Playwright-cli e potenciais problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a05-playwright-cli-e-potenciais-problemas.md) · [Claude Desktop e Testes E2E com preview](../m03-sdd-em-um-projeto-pratico/fc09-m03-a07-claude-desktop-e-testes-e2e-com-preview.md) →

## Resumo da plataforma

### Guidance insuficiente gera código sem execução real
Guidance zero produz um agente que escreve código, mas não necessariamente valida o que implementou no ambiente real. O sintoma mais claro é a ausência de passos operacionais básicos, como criar `.env.local`, subir dependências com Docker, aplicar migrações e iniciar a aplicação. Um modelo forte não compensa a falta de limites, critérios e instruções de comportamento. Sem isso, a implementação pode parecer correta no diff e ainda assim falhar no primeiro acesso local.

### O problema não está só no prompt, mas no sistema ao redor
Retomando o uso de `Next Best Practice`, isso ajuda na qualidade do código, mas não cobre o ciclo operacional completo da feature. O agente precisa de boundaries explícitos para saber que “implementar” inclui preparar ambiente, executar comandos e verificar se a aplicação realmente sobe. Quando esse contrato não existe, ele tende a parar no nível mais barato: gerar arquivos e encerrar a tarefa. O resultado é desperdício de token com tentativas reativas e correções manuais.

### Harness reduz atrito operacional recorrente
Harness é a camada de automação que encapsula tarefas repetitivas de execução, inicialização e recuperação do ambiente. Ele existe para evitar que o agente precise improvisar comandos como `docker compose up -d`, cópia de variáveis, migrações e gerenciamento de processos a cada rodada. Quando essa infraestrutura está pronta, o agente opera com menos ambiguidade e menos chance de travar em detalhes periféricos. Isso desloca o esforço do improviso operacional para a validação da feature.

### Scripts de ambiente precisam tratar portas, processos e estado prévio
Um ambiente local raramente está limpo entre uma execução e outra, então conflitos com processos antigos fazem parte do fluxo normal. O caso de um servidor Next já rodando em background mostra por que scripts de subida e descida precisam detectar portas ocupadas, matar processos anteriores e reiniciar com previsibilidade. Sem esse tratamento, o agente entra em tentativas sucessivas, gasta contexto e consome token em problemas que deveriam estar automatizados. Robustez operacional é parte da definição de pronto da feature.

### Validar a feature exige acessar o fluxo real da aplicação
A confirmação de que a feature funciona vem da execução do fluxo de usuário, não apenas da leitura do código gerado. Aqui, a validação passa por abrir a aplicação, criar uma conta, preencher as restrições de senha esperadas e observar o comportamento após o envio. Esse teste confirma simultaneamente interface, backend, banco e navegação. Se o agente só “digitou código”, esse tipo de evidência simplesmente não existe.

### O redirecionamento para `/app` prepara a integração com a próxima feature
Lembra das rotas de autenticação e do redirecionamento já definidos anteriormente: aqui o ponto novo é verificar que essa costura foi implementada de forma utilizável no sistema em execução. Após criar a conta, o usuário é enviado para `/app`, que funciona como ponto de entrada previsto para a próxima feature do dashboard. Isso mostra que a feature atual não foi construída isoladamente; ela já entrega a superfície de integração que outra feature vai consumir. Em SDD, esse tipo de preparação reduz retrabalho entre etapas consecutivas.

### Login e registro precisam ser avaliados como fluxo autenticado
A presença da página de login só faz sentido quando observada junto do estado de sessão. Se o usuário já está autenticado, o sistema pode redirecioná-lo diretamente, o que altera a forma de testar a navegação manualmente. Esse detalhe evita falsos diagnósticos, como achar que uma rota não existe quando, na verdade, a sessão ativa está mudando o comportamento. Testar feature autenticada exige controlar explicitamente o estado do usuário.

### Agente maduro desloca a revisão para a pull request
Quando o agente está bem domado por guidance e harness, o foco humano sai da operação manual e vai para a revisão do resultado. Nesse estágio, o fluxo esperado é o agente executar, validar, commitar e abrir a pull request, deixando para a pessoa a inspeção final do código e dos artefatos gerados. Isso não elimina revisão humana, mas muda o ponto de intervenção. O ganho principal é transformar execução assistida em pipeline repetível.

### Plataformas com execução integrada ampliam esse modelo
Depois que o ambiente e o harness estão organizados, a execução pode migrar do terminal local para plataformas que já oferecem shell, processos e automação integrados. A lógica é a mesma em ferramentas diferentes, como soluções da própria cloud ou apps com recursos semelhantes: o valor está em delegar não só a escrita do código, mas também a operação controlada do ciclo de desenvolvimento. O requisito continua sendo o mesmo: instruções claras e infraestrutura previsível.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, tá? Qual que é o grande problema que nós temos agora aqui, tá? E esse é uma das coisas que mais acontece quando você dá guidance zero pro agente. Ou seja, quando você pede pra ele implementar uma coisa de forma superficial, que nem eu fiz, tá? Mas também quando você não tem um monte de boundaries, e critérios de como que o seu agente tem que se comportar e quais são os limites do que ele tem que fazer. Tanto que você está vendo que no meucloud.md só tem isso. Só tem para ele usar o Next Best Practice. Mas o que acontece? O meu agente pode ser muito bom.

**[00:46]** O meu modelo pode ser muito bom. Mas se você perceber... Ele pediu para rodar localmente, você roda o Docker Compose, você copia esse cara para o env.local, roda o migrate, dá um npm run dev test. O que significa quando ele está fazendo isso? Quando eu olho para cá e não vejo nem que ele criou o .env.local, significa que basicamente ele nem executou a minha aplicação. Ele só digitou código. E esse tipo de coisa é muito ruim, entendeu? Então, eu vou aqui, nesse momento, pedir para ele fazer isso aqui. Então, faça você.

**[01:35]** Pode localmente para eu acessar. Eu estou com preguiça de ficar rodando esses comandos. Então, ele está dando um docker com post-up -d. Está subindo a aplicação. Ele está com o shell ativo. Está aqui. Então, ele deve estar procurando agora o usuário e senha e tudo mais. Ele achou. Duplicou o meu env.local. Está rodando as migrações. Vai iniciar o servidor em background. E aqui, se você olhar, já tem outro servidor em background que era do meu processo número 1, inclusive.

**[02:22]** Vamos ver o que vai rolar nessa parada. Falou que não deu para rodar. Provavelmente, ele não está conseguindo rodar porque tem um Next rodando já no processo anterior. Olha ali. Então ele vai matar o processo anterior e vai rodar. Está vendo que todos esses engasgos que ele está dando e que a gente está gastando token à toa, é porque falta de guidance, harness, scripts que fazem inicialização, sobe e desce o ambiente, gerencia portas e tudo mais isso aqui para a gente. Então ele colocou aqui, tudo rodando, landing page, cadastro, login e register aqui para mim, colocou o banco de dados ali com as migrações aplicadas. Então, eu vou chegar agora aqui, tá?

**[03:11]** E vou olhar aqui na minha porta 3000 e vou botar esse cara para rodar agora, tá? Então, voltamos aqui ao meu projeto. Vou aqui criar uma nova conta. Caiu aqui para eu criar minha conta. Então, eu vou colocar Wesley Silva. Vou colocar www.com e Vou colocar uma senha. Se eu não me engano, tem que ter oito caracteres. E uma letra maiúscula, né? Que eu pedi. Vou colocar. Vou dar um create account aqui pra mim. E pronto. Ele criou a minha account. Mas olha só que interessante. Ele já me redirecionou pro barra app. E por que ele me redirecionou pro barra app?

**[03:59]** Porque eu sei que ele provê pra minha feature trace. Trace, né? Provê pra minha feature trace. Tô querendo falar trace em inglês. O link que aquela feature vai ter que usar para entrar no meu dashboard aqui. Então, realmente, ele conseguiu fazer essa minha preparação. Então, esse ponto aqui é interessante de a gente conseguir ver. E, provavelmente, a gente tem a página anterior, que é a página de login que ele criou aqui também. Tem o login que deve mandar para essa página. É que eu já estou logado, né? Então, por isso que ele já caiu direto, porque ele está me redirecionando. O que eu vou pedir para ele fazer agora aqui é, vou colocar aqui, mate o processo.

**[04:53]** O que eu quero mostrar agora aqui para vocês, vou mostrar inclusive no nosso próximo vídeo, para mostrar uma alternativa do que é a tendência, e eu acredito que daqui para frente muita gente já vai estar desenvolvendo nesse tipo de esquema, principalmente... Se você... Como que eu posso dizer? Se você já conseguiu domar o seu agente. Se você conseguiu organizar toda a parte de harness em volta dele. Quando você faz isso, basicamente você já não vai mais olhar o código dele. Você vai olhar o código dele na pull request apenas. Porque ele já vai fazer os commits e a pull request em seguida.

**[05:38]** Então, o que eu vou fazer? Eu vou... Parar esse vídeo e eu vou mostrar uma outra forma utilizando a própria plataforma da cloud aqui, mas a gente pode fazer isso também utilizando o Codex App, por exemplo, que tem esses tipos de recurso também.

---

← [Playwright-cli e potenciais problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a05-playwright-cli-e-potenciais-problemas.md) · [Claude Desktop e Testes E2E com preview](../m03-sdd-em-um-projeto-pratico/fc09-m03-a07-claude-desktop-e-testes-e2e-com-preview.md) →
