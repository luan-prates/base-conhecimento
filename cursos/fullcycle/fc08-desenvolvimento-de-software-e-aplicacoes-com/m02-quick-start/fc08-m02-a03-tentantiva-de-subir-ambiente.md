---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Quick start"
aula: 3
titulo: "Tentantiva de subir ambiente"
duracao: "04:32"
status: transcrita
conteudo_id: 17391
video_id: "f90c9d07-5f6a-4e27-bd0a-ce9d54de33dc"
temas: []
---

# Tentantiva de subir ambiente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Quick start](fc08-m02-quick-start.md)

← [Pontos essenciais para desenvolvimento](../m02-quick-start/fc08-m02-a02-pontos-essenciais-para-desenvolvimento.md) · [A diferença do README.md](../m02-quick-start/fc08-m02-a04-a-diferenca-do-readme-md.md) →

## Resumo da plataforma

### Bootstrap
Bootstrap é a etapa de descobrir e executar o caminho mínimo para colocar o projeto em condição operacional. Em um repositório com `docker-compose`, `front-end` e `back-end`, esse caminho parece óbvio para um humano experiente, mas não é necessariamente inequívoco para a IA. Quando o ponto de partida não está explícito, a tarefa “inicie o ambiente e rode os testes” deixa de ser apenas execução e passa a incluir uma investigação sobre como começar. Esse desvio consome tempo, contexto e aumenta a chance de ações desnecessárias.

### Ambiguidade operacional
Ambiguidade operacional acontece quando o projeto expõe pistas suficientes para sugerir vários caminhos plausíveis, mas não informa qual deles é o correto. A presença simultânea de `Docker Compose`, `package.json`, `Next` e múltiplas pastas faz o agente considerar que talvez exista mais de uma etapa de inicialização além de subir containers. O problema não é falta de capacidade do modelo, e sim ausência de instrução operacional inequívoca. Sem esse enquadramento, o agente precisa inferir ordem, dependências e critérios de sucesso.

### Exploração excessiva
Exploração excessiva é o comportamento de abrir arquivos, inspecionar diretórios, verificar containers e testar hipóteses antes de executar o fluxo principal. Esse comportamento surge quando o agente tenta ser criterioso em um ambiente cujo bootstrap não foi explicitado. No exemplo, em vez de simplesmente executar algo como `docker compose up -d` e seguir para os testes, a IA começa a examinar `front-end`, `back-end`, `Next` e `package.json` para decidir se existe algum passo oculto. O resultado é uma tarefa simples se expandindo para uma sequência longa de verificações.

### Troca de modelo não resolve contexto ausente
Trocar um modelo “thinking” por um modelo mais rápido ou mais barato altera custo e velocidade, mas não elimina a falta de contexto operacional. Se o repositório continua ambíguo, ambos os modelos tendem a explorar o ambiente antes de agir, apenas com estilos ou ritmos diferentes. Isso explica por que um modelo avançado também pode “fazer tudo errado” no início da execução. O gargalo está no projeto não declarar claramente como o ambiente deve ser levantado.

### Subtarefa oculta: descobrir como começar
Quando o comando pedido parece simples, é comum assumir que a IA só precisa executar instruções. Na prática, se o bootstrap não está documentado, surge uma subtarefa oculta: descobrir como começar com segurança. Essa subtarefa compete com o objetivo principal, que era rodar o ambiente e executar testes, e pode consumir metade do esforço total. O efeito é transformar execução em investigação operacional.

### Aplicação no projeto com Docker Compose, front-end e back-end
Retomando o cenário já conhecido de inicialização do ambiente, o ponto novo aqui é o mecanismo do erro: a IA vê sinais demais e direção de menos. `Docker Compose` sugere um caminho inicial, mas as pastas de `front-end` e `back-end` indicam que talvez existam instalações, builds ou comandos adicionais antes dos testes. Como a clareza operacional não foi fornecida, o agente tenta validar containers, banco de dados e arquivos de configuração para reduzir risco por conta própria. Esse comportamento parece diligente, mas aumenta o custo operacional e atrasa a tarefa real.

### Implicação prática: documentação e scripts explícitos
A consequência direta desse cenário é a necessidade de um documento ou mecanismo que diga à IA como subir o ambiente sem inferência excessiva. Um README operacional, scripts de bootstrap ou instruções equivalentes reduzem a exploração porque transformam um conjunto de pistas em um fluxo explícito. Isso não substitui a inteligência operacional do agente; apenas evita que ela seja desperdiçada descobrindo o óbvio do projeto. Com o caminho de início declarado, a IA pode concentrar esforço na tarefa pedida, não em adivinhar o bootstrap.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, tá? Antes de eu voltar na explicação em si e tudo mais, eu quero que você sinta aqui comigo problemas básicos em relação que a inteligência artificial pode ter quando eu vou pedir para ela fazer absolutamente qualquer coisa, tá? No momento que eu estou gravando esse vídeo, eu estou rodando aqui com o Cloud Code, no modelo Opus, mas o ponto aqui não é nem o modelo, não é nem a ferramenta, tá? Provavelmente, muitas vezes, no momento que você vai assistir esse vídeo, a gente já pode estar rodando com outro modelo, com outra versão e etc. Tudo bem. Mas eu acredito que o conceito vai permanecer o mesmo. Então, o que acontece é o seguinte, eu tenho um projeto aqui, algumas coisas bem escancaradas. Eu tenho meu Docker Compose para subir meus containers, eu tenho uma pasta de front-end, eu tenho uma pasta de back-end, e, aparentemente, tudo normal. Agora, o que acontece é o seguinte, eu vou pedir algo extremamente simples e básico aqui pra minha IA, que vai ser o seguinte, olha só, inicio o ambiente, para rodar todos os testes. Beleza? Então, estou rodando aqui com um modelo de pensamento e tudo mais, todo inteligente, poderoso, para ele rodar aqui para a gente. Então, olha só o que está acontecendo agora aqui. Vamos aguardar alguns momentos somente para botar a IA aqui para pensar um pouco para rodar aqui o nosso projeto, beleza? Se começar a demorar muito, eu vou dar um pause aqui no meu vídeo e daí a gente volta. Mas, se você perceber, olha só o que ela está fazendo. Ela está entendendo o nosso ambiente, ela vai instalar as dependências e aqui a coisa começa a ir longe, tá? Eu já vou parar por aqui porque eu sei que, na realidade, ele já está fazendo tudo errado.

**[02:01]** Eu não sei se você já passou por qualquer situação parecida com essa aqui. Provavelmente sim, eu acredito que sim, pelo menos em algum momento ou dependendo do tipo de projeto. O que acontece, pessoal? Olha só, eu estou aqui com um modelo extremamente avançado. para ele subir o meu ambiente. Agora, vamos tentar a gente se colocar no lugar de um desenvolvedor, tá? Vamos fingir que a IA é um desenvolvedor. Se alguém dá esse documento pra você. Bom, eu acho que a primeira coisa que eu faria seria rodar o Docker com POSAP-D, tá? Por outro lado, o que acontece? A IA está tentando ser um pouco mais criteriosa aqui para tentar verificar se tem alguma coisa a mais para rodar o ambiente, não apenas o Docker Compose, porque provavelmente ela já olhou também o Docker Compose, mas ela viu pasta front-end, back-end, então ela resolveu explorar para ver como é que as coisas estavam.

**[02:56]** Eu posso, aqui, tentar fazer alguma coisa um pouco diferente. Eu posso, aqui, tirar o modelo de Thinking, certo? E eu também posso mudar o meu modelo para um modelo mais barato e rápido que eu tenho, somente para a gente rodar. Então, vamos lá. Inicie o ambiente e rode os testes, tá? Vamos lá. Aguardando, verificar o ambiente, super rápido aqui, vou verificar, já leu o Docker Compose, já está olhando aqui o Next, está vendo o package.json e aqui já começou, vou verificar se o container está rodando e está verificando o container, o banco de dados já está rodando. E assim vai, galera. Eu não sei se você está percebendo, mas parece ter um problema com a configuração e as coisas vão longe. Parei já por aqui para a gente não gastar tempo. Então, qual é o ponto que eu estou querendo mostrar aqui para você? O meu ponto é que, se não tiver uma forma ou um documento, de alguma forma, que facilite a vida da IA para ela conseguir subir o nosso ambiente, às vezes, metade da tarefa que você vai pedir para ela, na realidade, vai ser ela tentando subir o ambiente para que ela execute aquela tarefa. No próximo vídeo, a gente vai dar para mais um passo progressivo para que a gente veja, na realidade, até que ponto a gente tem que ajudar a IA com o ambiente de desenvolvimento. Então, vamos nessa!

---

← [Pontos essenciais para desenvolvimento](../m02-quick-start/fc08-m02-a02-pontos-essenciais-para-desenvolvimento.md) · [A diferença do README.md](../m02-quick-start/fc08-m02-a04-a-diferenca-do-readme-md.md) →
