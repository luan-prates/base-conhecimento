---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvendo projeto prático"
aula: 5
titulo: "Desenvolvendo Landing Page"
duracao: "08:31"
status: transcrita
conteudo_id: 17980
video_id: "be0fdfd9-84fc-405a-9e8e-147914139eea"
temas: []
---

# Desenvolvendo Landing Page

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvendo projeto prático](fc09-m08-desenvolvendo-projeto-pratico.md)

← [Avaliando arquivos gerados e contract.md](../m08-desenvolvendo-projeto-pratico/fc09-m08-a04-avaliando-arquivos-gerados-e-contract-md.md) · [Evaluator](../m08-desenvolvendo-projeto-pratico/fc09-m08-a06-evaluator.md) →

## Resumo da plataforma

### Implementação orientada por artefatos
A implementação da feature é guiada por três artefatos complementares: `spec.md`, `plan.md` e `contract.md`. O `spec.md` define o comportamento esperado, o `plan.md` organiza as etapas de execução e o `contract.md` estabelece os critérios verificáveis que precisam ser cumpridos. Retomando o fluxo já estabelecido nas etapas anteriores, o ponto novo aqui é que o agente implementador não trabalha por interpretação livre: ele executa a feature sob restrições explícitas de contrato.

### `contract.md` como referência de validação
O contrato não serve apenas para orientar a implementação; ele também define como a própria implementação será validada. Se o agente não cumprir o contrato, ele perde a capacidade de verificar se o resultado está correto, porque os critérios de aceitação deixam de ser objetivos. Isso transforma o `contract.md` em uma fonte operacional de verdade: ele guia a construção e, ao mesmo tempo, sustenta a checagem final.

### Pré-requisitos do contrato
Quando o contrato depende de insumos específicos, como imagens, dados ou configuração de ambiente, esses pré-requisitos precisam existir antes da validação. O agente implementador deve preparar esse contexto para conseguir testar a feature por conta própria e para permitir que outro agente reproduza a avaliação depois. Sem isso, a implementação pode parecer pronta, mas falhar por ausência de ambiente reproduzível.

### Validação por critérios de aceitação e por camadas
A verificação não acontece de forma genérica; ela é feita critério por critério, com separação por camadas do sistema. O contrato pode exigir checagens em API, serviço, worker, CLI ou UI, dependendo da feature. No caso da landing page, a ênfase está na interface, mas a estrutura já suporta features mais complexas com múltiplas camadas técnicas.

### Preparação do repositório antes da implementação
Antes de executar a feature, o repositório precisa estar em um estado controlado. Isso inclui inicializar o versionamento quando necessário, criar commits descritivos e isolar o trabalho em uma branch específica, como `f01-landing-page`. Essa preparação reduz ambiguidade, facilita rastreabilidade e evita que a implementação da feature se misture com mudanças anteriores.

### Acionamento da implementação da feature
A execução da implementação pode ser feita apontando diretamente para a feature, como `F01`, ou para a pasta correspondente. Também é válido reforçar o contexto com referências adicionais, como páginas de design ou artefatos de system design, mesmo quando a skill já possui instruções fortes. Esse reforço reduz margem de interpretação e é especialmente útil quando a tarefa envolve detalhes visuais ou estruturais.

### Pipeline de execução do agente implementador
O fluxo de execução começa com um pré-flight, no qual o agente verifica dependências e confirma se consegue subir o ambiente. Depois, ele percorre as fases definidas no `plan.md`, como `Stage 1`, `Stage 2` e `Stage 3`, e encerra com uma `final verification`. Nessa etapa final, os gates do contrato são checados junto com testes automatizados, como os executados via Playwright.

### Revisão automática e ajuste do resultado
A implementação não termina no primeiro resultado gerado. Durante a verificação final, o agente pode identificar inconsistências visuais ou funcionais, como ícone invertido ou cor incorreta, e corrigir esses pontos antes de concluir a tarefa. Esse comportamento mostra que a validação não é apenas binária; ela também atua como mecanismo de refinamento da entrega.

### Atualização do tracking da feature
Quando a implementação satisfaz o fluxo de validação, o status da feature pode ser atualizado no arquivo de progresso, como `PRD Progress`, para `Implemented`. Lembra do tracking estruturado já definido anteriormente: aqui ele deixa de ser apenas planejamento e passa a registrar o avanço real da execução. Isso fecha o ciclo entre definição, implementação e acompanhamento do estado da feature.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente passou pelo camarada que vai escrever, que escreveu a feature para a gente e que criou o contrato, a gente tem que passar pelo camarada que vai implementar essa feature. Então, se a gente for aqui nesse camarada, e deixa eu abrir aqui, ele implementa a feature. Esse cara aqui é uma skill que ele vai fazer o quê? Ele vai implementar a feature ali para a gente. E o grande ponto de tudo isso é o seguinte, ele vai ser guiado para fazer a implementação lendo o spec.md, o plan.md e o contract.md. E um dos pontos aqui importantes em relação à execução dos steps é, ele vai ver qual é a feature, em qual pasta que ele vai buscar e etc. Mas, uma vez que ele carregue o controle, você vai perceber que o tempo todo aqui vai ter um contract.md.

**[00:59]** E a ideia desse contract.md, no final das contas, vai ser o quê? No seguinte, no final do dia, você vai ter que usar o plano, usar as especificações que eu fiz, mas eu preciso garantir que você cumpra o contrato. Porque se você não cumprir o contrato, você mesmo não vai conseguir validar se aquilo que você está fazendo está certo. Então, essa aqui é a ideia. Se você olhar, ele vai olhar os pré-requisitos do contrato. Por quê? Porque se esse contrato... precisar de algum pré-requisito, ele vai ter que criar esse pré-requisito desse ambiente, por quê? Para ele mesmo rodar, mas para quando outro agente for avaliar o resultado, esses pré-requisitos já existam para que esse outro agente consiga utilizar. Por exemplo, eu preciso de uma imagem, então ele tem que garantir que ele vai ter uma imagem ali, porque se ele não tiver uma imagem...

**[01:52]** ele não vai conseguir testar, mas o outro cara que está de fora talvez também não consiga testar. Então ele sempre vai tentar gerar o material necessário para que quem for testar isso aqui, inclusive ele, tenha todas as partes necessárias aqui. Então aqui basicamente ele traz tudo isso e vai... bater cada critério de aceitação para ver se ele acabou passando. E daí tem diversas formas que ele vai trabalhar e diversas camadas. Ele pode ver a camada de API, a camada de serviço, a camada de worker, a camada de CLI. Ou seja, basicamente no contrato, ele vai verificando quais são as camadas que existem no seu sistema. E ele separa os testes e as camadas conforme cada feature, né? Na feature que a gente viu, tinha ali mais a parte de UI, mas você vai perceber que conforme vai passando as coisas, a gente começa entrando em aspectos ali mais complexos no meio de toda a história, fechou? Então, essa que é a ideia principal aí. Lembrando que o nosso projeto, ele é um projeto onde eu posso fazer upload de vídeos...

**[03:00]** onde ele faz a transcrição do vídeo, onde eu consigo clicar no meu vídeo, Onde eu consigo ver o resumo e coisas desse tipo. Então, essa que é a ideia do meu Videomax para que eu consiga subir essas minhas informações. Então, aqui está o meu camarada que faz a implementação no meio de tudo isso. Como que eu rodo para ele implementar isso? Então, eu vou aqui no meu Cloud.md, meu Cloud.md não, eu vou aqui nesse cara. E eu vou digitar aqui nesse caso para ele implementar essa feature. Pessoal, só para vocês saberem, ninguém fica com preconceito aqui para mim. Esse cara inicial, tá? Eu vou fazer tudo no main, tá?

**[03:46]** Na realidade, eu vou até pedir para ele mudar de branch, mas eu vou dar aqui para ele, para mim, primeiro para ele fazer um commit aqui para mim. Para ele commitar todas as features aqui para mim. Deixa eu ver. Aqui ele não tem nenhum... ele nunca deu um git init, então eu vou colocar faça o primeiro commit descritivo desse das features e scar folding separados estou pedindo aqui apenas para ele criar aqui para mim dois commits para ele conseguir botar todo esse cara aqui e vamos lá para ele conseguir trabalhar em cima de tudo isso Bora. Ele está comitando todos os caras.

**[04:38]** E depois, em cima disso, eu vou pedir para ele criar uma nova branch. Depois, a gente vai na branch e coloca uma branch de landing page. Feature 01, landing page, para ele conseguir trabalhar. E esses bugs aqui são os bugs malucos aqui do Cloud. Mas não tem problema. Vamos nessa aqui para ele fazer esses nossos commits iniciais aqui para a gente. Bom, pessoal, ele terminou os meus commits aqui. Então, o que eu vou fazer é... Eu vou rodar aqui um git checkout -b f01-landing-page. Somente para quem quiser saber, quando eu coloco uma exclamação aqui no Cloud e digito um comando bash, ele executa, mas joga esse comando ali para o Cloud, ali para a gente. E agora, o que eu vou fazer? Eu vou rodar um implement feature. Então, eu vou dar aqui um /implement-feature. Eu vou colocar o meu PRD, só para ele saber. E eu posso colocar... um F01, ou eu posso apontar, inclusive, para a pasta da minha feature, que eu, às vezes, eu prefiro mais. F01 aqui em relação à minha landing page.

**[05:45]** Se eu quiser reforçar ainda mais, eu posso ainda até colocar siga a siga a página a landing page de arroba, eu posso passar o meu das minhas pages, dos meus system design. a VideoMax page eu posso reforçar e etc. Galera, uma das coisas que eu já desencanei na minha vida em relação com o IA é não custa reforçar. Eu sei que comandos funcionam de uma forma extremamente forte. Eu sei que as skills estão bem. Mas, cara, não custa às vezes escrever um pouco mais de linha, a não ser que você queira fazer algo extremamente automatizado. Isso funciona? Funciona. Mas se eu estou aqui nesse momento, Não custa nada eu fazer isso e dar um Enter.

**[06:32]** Então, agora, o que ele vai começar a fazer? Ele vai começar a fazer a implementação dessa minha feature número 1, Beleza? E depois, né, de algum tempo aí rodando isso aí, a gente vai ver como é que ficou o resultado aí dessa feature. Então, eu vou esperar ele terminar isso aqui pra gente conseguir ver o resultado e a gente já volta. Se você verificar aqui, ó. Ele está dando um pré-flight, ou seja, ele verifica tudo que ele tem de dependências para ver se ele consegue subir. E depois ele bota as fases que ele encontrou no plano. Stage 1, Stage 2, Stage 3. E depois a final verification, que ele vai ver os gates mais o Playwright, que é porque ele vai estar olhando o contrato. Aqui ele terminou as três fases e agora ele está na final verification. Que é provavelmente quando ele já está iniciando o ambiente aqui, né?

**[07:22]** E provavelmente vai começar a fazer os testes ali com o Playwright. Vamos ver como é que ele vai se sair. E bom, pessoal, ele finalmente terminou aqui. Ele passou pelo processo de revisão dele e começou a perceber que ele tinha feito ícone invertido, com cor diferente e tudo mais. E eu acessei aqui e aparentemente está razoável. Eu não vou... Clicar aqui para dizer que tem que estar pixel perfect, mas de forma geral ele fez a nossa tarefa aqui número 1, a nossa feature número 1. Então, se em tese eu olhar para cá, onde que está? Docs, PRD Progress aqui para mim. Se a gente olhar aqui, está como Implemented. Então, em tese agora, isso aqui foi implementado e...

**[08:12]** terminamos uma etapa aqui com o nosso camarada da nossa primeira tarefa, tá? Então, eu acho que esse aí é um ponto importante que a gente tem que levar em consideração. Agora, o ponto é o que a gente faz daqui pra frente em relação a isso. Então, isso a gente vai ver no nosso próximo vídeo.

---

← [Avaliando arquivos gerados e contract.md](../m08-desenvolvendo-projeto-pratico/fc09-m08-a04-avaliando-arquivos-gerados-e-contract-md.md) · [Evaluator](../m08-desenvolvendo-projeto-pratico/fc09-m08-a06-evaluator.md) →
