---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 2
titulo: "Falsa sensação de segurança"
duracao: "02:30"
status: transcrita
conteudo_id: 17575
video_id: "7ecc75a1-5b68-484d-acfc-e77829eb81d4"
temas: []
---

# Falsa sensação de segurança

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Testes no dia ZERO](../m06-testes-automatizados-vs-ia/fc08-m06-a01-testes-no-dia-zero.md) · [Definição e categorização de testes](../m06-testes-automatizados-vs-ia/fc08-m06-a03-definicao-e-categorizacao-de-testes.md) →

## Resumo da plataforma

## Cobertura ilusória

Cobertura ilusória acontece quando a suíte cresce, os relatórios parecem bons e a equipe passa a confiar no sistema sem que os comportamentos realmente importantes estejam protegidos. Retomando o cenário do projeto iniciado com testes, a camada nova do problema é esta: a IA pode gerar muitos casos válidos do ponto de vista sintático, mas ainda assim cobrir apenas o óbvio. O resultado é perigoso porque a aparência de qualidade reduz a percepção de risco justamente quando a proteção real continua fraca. Nesse contexto, um teste enganoso é pior do que a ausência explícita de teste, porque ele induz decisões erradas.

## Melhor não ter teste do que confiar em teste enganoso

Não ter teste deixa a lacuna visível; confiar em teste ruim esconde a lacuna. Quando a equipe sabe que não existe cobertura, ela tende a agir com cautela, revisar mais e priorizar correções estruturais. Quando acredita que a cobertura existe, mas ela só valida cenários triviais, regressões importantes passam despercebidas com aparência de segurança. Por isso, o problema central não é a falta de arquivos de teste, e sim a confiança indevida em uma suíte que não prova quase nada.

## Clareza de instrução para a IA

A IA não decide sozinha o que merece ser validado em profundidade; ela responde ao grau de definição recebido. Se a instrução não explicita comportamentos críticos, limites, exceções e critérios de aceitação, a tendência é gerar testes fáceis, previsíveis e superficiais. Isso explica por que uma suíte extensa pode continuar fraca: o modelo preenche o espaço vazio com o que é mais provável, não com o que é mais arriscado. A clareza da instrução determina se a automação vai verificar o sistema real ou apenas reproduzir o caminho mais óbvio.

## Critério de autonomia da IA

Um critério prático para avaliar a qualidade da estratégia é perguntar se a IA, ao receber a tarefa e nenhuma intervenção adicional, conseguiria testar de fato o que foi desenvolvido. Essa pergunta mede autonomia operacional, não capacidade teórica. Se a resposta for não, faltam definições sobre escopo, prioridade, comportamento esperado ou observabilidade do sistema. Uma IA que depende de correções constantes para encontrar o que importa ainda não está realmente testando; ela está sendo guiada manualmente até parecer útil.

## Testes de UI como zona de maior risco

Testes de UI exigem atenção especial porque combinam alto custo, maior fragilidade e forte tendência a desperdício quando a orientação é ruim. Nesse nível, a IA pode consumir muitos tokens tentando navegar fluxos, interpretar estados visuais e repetir interações pouco produtivas. O problema não é apenas financeiro ou computacional: uma suíte de interface mal direcionada também aumenta manutenção, instabilidade e ruído nos resultados. Por isso, testes de UI não devem ser tratados como extensão automática dos testes mais simples.

## Loops infinitos em testes de UI

Loop infinito em teste de UI ocorre quando a IA fica presa tentando completar uma navegação, repetindo ações sem convergir para uma validação útil. Isso costuma acontecer quando faltam limites claros de fluxo, critérios de sucesso, pontos de parada ou instruções sobre o que observar na interface. Em vez de testar comportamento, a execução vira exploração cega da tela. Esse é um sinal claro de que a definição anterior ao teste está insuficiente para o nível de ambiguidade da interface.

## Necessidade de definição prévia

A definição prévia estabelece o que precisa ser protegido antes que a IA comece a produzir casos de teste. Ela inclui o que é crítico, o que é apenas acessório, quais cenários merecem profundidade e quais comportamentos não podem regredir. Sem essa preparação, a automação tende a maximizar volume, não valor. Essa base prepara o próximo passo do capítulo: categorizar melhor a cobertura, identificar lacunas e auditar se a suíte detecta regressões reais.

## Transcrição

**[00:01]** Bom, pessoal, então vamos nessa. Testes automatizados com o IA. O grande ponto é que muita gente está utilizando o IA para gerar testes de uma forma bem errada. E o que isso significa? Que muitas vezes você faz com que a IA gere tanto teste para você e você fica orgulhoso porque agora aqueles testes automatizados chatos que você gastava o dia inteiro para fazer, ela faz para você. E você fica com uma baita sensação de segurança que o seu código está com um altíssimo nível de cobertura de código. Mas eu vou dizer pra você que muitas vezes pode estar sendo o oposto. Às vezes você tem a falsa sensação de segurança que o seu código está coberto.

**[00:51]** É melhor você não ter teste e saber que o seu código não tem cobertura do que você ter teste achando que ele tem e no final das contas ele não tem, simplesmente porque a IA gerou testes óbvios. Então, a IA precisa ter clareza do que testar e como ela deve testar. E uma outra coisa que você tem que tomar muito cuidado é que os testes de UI, ou seja, os testes de interface gráfica e tudo mais, eles devem ter um cuidado mais do que especial, porque normalmente é onde grande parte dos tokens são gastos e muitas vezes a IA entra num loop infinito. Então, a gente vai falar de uma forma bem específica também nesses testes de UI, porque faz muito sentido quando a gente está trabalhando com IA, tá?

**[01:44]** E uma regra que eu queria que você tivesse e colocasse em mente aí é o seguinte, sempre pense o seguinte, se eu der uma tarefa e eu não intervir, a IA será capaz de testar realmente o que foi desenvolvido, independente de quem desenvolveu, Então, a grande questão é essa, quando ela bate de olho no código, ela vai realmente conseguir testar aquela parada? E aí a gente começa a entrar em conceitos de testes, tá? E esse aí começa a gerar um outro problema, e que eu vou deixar para o próximo vídeo, porque você vai entender como o buraco começa a ficar mais embaixo. Então, vamos nessa!

---

← [Testes no dia ZERO](../m06-testes-automatizados-vs-ia/fc08-m06-a01-testes-no-dia-zero.md) · [Definição e categorização de testes](../m06-testes-automatizados-vs-ia/fc08-m06-a03-definicao-e-categorizacao-de-testes.md) →
