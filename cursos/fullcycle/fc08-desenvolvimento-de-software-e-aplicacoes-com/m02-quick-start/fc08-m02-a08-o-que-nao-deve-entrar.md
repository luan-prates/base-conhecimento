---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Quick start"
aula: 8
titulo: "O que NÃO deve entrar"
duracao: "05:11"
status: transcrita
conteudo_id: 17396
video_id: "c9280b9b-ee12-46cc-91cc-d24c5e62ae6f"
temas: []
---

# O que NÃO deve entrar

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Quick start](fc08-m02-quick-start.md)

← [O que devemos ter nos arquivos de inicialização](../m02-quick-start/fc08-m02-a07-o-que-devemos-ter-nos-arquivos-de-inicializacao.md) · [Entendendo nos detalhes](../m02-quick-start/fc08-m02-a09-entendendo-nos-detalhes.md) →

## Resumo da plataforma

### Critério central de exclusão
O arquivo de inicialização do agente deve conter apenas informação que muda a decisão do agente e que ele não consegue obter com segurança por conta própria. Se o conteúdo é dedutível pela estrutura do repositório, pelo código existente ou por convenções já visíveis, ele tende a ser redundante. A exclusão não é estética; ela reduz ruído, custo de tokens e manutenção desnecessária. O arquivo fica melhor quando funciona como filtro de decisão, não como espelho do repositório.

### Informações que o agente já consegue deduzir
Nomes de arquivos, funções, classes e outros elementos estruturais normalmente não precisam ser fixados no arquivo. Modelos atuais conseguem navegar pela árvore de diretórios, reconhecer padrões de nomenclatura e localizar os pontos mais prováveis de interesse sem receber esse inventário pronto. Quando essa informação já é recuperável pelo próprio agente, repeti-la no contexto inicial consome espaço sem aumentar muito a precisão. O ganho real aparece apenas quando há algo não óbvio naquele ponto do projeto.

### Conteúdo genérico demais não orienta ação
Frases como “use boas práticas” ou “não escreva código inseguro” são amplas demais para orientar comportamento concreto. O agente já tende a seguir os padrões que encontra no código e, sem especificidade local, esse tipo de instrução pouco altera a execução. Se houver uma preferência real da equipe, ela precisa ser expressa de forma mais específica, como uma convenção técnica ou restrição verificável. Regra vaga ocupa contexto, mas não reduz ambiguidade.

### Volatilidade e risco de desatualização
Informação volátil é um mau candidato para o arquivo de inicialização porque envelhece rápido. Quando você fixa nomes de arquivos, funções ou classes que mudam com frequência, o arquivo passa a carregar instruções potencialmente incorretas. Isso é pior do que omissão, porque o agente pode confiar em um caminho errado e tomar decisões baseadas em contexto falso. O critério aqui é simples: quanto maior a chance de mudança, menor a chance de esse dado merecer contexto pré-carregado.

### Documentação extensa e custo de tokens
Documentação longa de API, bibliotecas ou detalhes amplos do sistema raramente deve entrar diretamente no arquivo principal. Além de aumentar o custo de tokens, esse volume pode não ser relevante para a tarefa atual e competir com instruções mais acionáveis. Retomando a estratégia de importação de arquivos de referência, detalhes estáveis e extensos pertencem melhor a documentos separados, consultados quando necessário. O arquivo principal deve permanecer curto o suficiente para priorizar o que afeta a primeira decisão.

### O que remover: longo, mutável e autoexplicativo
Um bom teste de poda é perguntar se o conteúdo muda com frequência, se é grande demais ou se já se explica sozinho pelo código e pela estrutura do projeto. Se a resposta for sim, a tendência é remover. Isso inclui conhecimento cotidiano de desenvolvimento que não representa uma regra local importante. O objetivo não é empobrecer o arquivo, mas preservar apenas o que realmente orienta ação em vez de repetir o óbvio.

### Exceções importantes: arquivos marcantes
A regra de não listar arquivos tem exceções legítimas. Alguns projetos possuem arquivos marcantes: pontos específicos que concentram uma pegadinha conhecida pelo time, um comportamento vital ou uma armadilha recorrente que o agente dificilmente inferirá apenas lendo a estrutura. Nesses casos, mencionar o arquivo no `cloud.md` faz sentido porque a informação não está ali para catalogar o repositório, mas para evitar erro recorrente. A exceção se justifica quando aquele arquivo altera risco, não quando apenas existe.

### Como distinguir exceção de excesso
Listar muitos nomes de arquivos ou funções transforma o arquivo em inventário frágil. Destacar um único arquivo crítico, por outro lado, é uma intervenção cirúrgica: você aponta um lugar cujo impacto operacional é desproporcional ao seu tamanho. A diferença está no motivo da inclusão. Se o dado entra porque é vital e não dedutível, ele merece estar ali; se entra apenas porque existe, provavelmente deve sair.

### Não existe fórmula fixa, existe critério
A estrutura exata do `cloud.md` não precisa seguir um modelo rígido de tópicos numerados ou seções padronizadas. O que precisa permanecer estável é o raciocínio de seleção: incluir o que orienta decisões e excluir o que o agente já consegue descobrir, o que muda demais ou o que é genérico demais. Esse critério produz arquivos diferentes entre projetos, mas com a mesma qualidade operacional. A consistência vem da lógica de poda, não do formato visual.

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior a gente falou sobre o que entra normalmente nesses arquivos. Aí uma coisa importante, tá, pessoal? Isso aqui são somente tópicos que eu coloquei, tá? Você não precisa criar esse arquivo desse jeito como eu coloquei, com um, dois, três, exatamente dessa forma. Aqui são os assuntos que podem ter nesse arquivo. Você é livre para colocar o que você quiser, mas desde que fique claro, tá? o que faz sentido entrar nesse arquivo? Eu acho que uma das formas de você saber o que faz sentido é saber o que não faz sentido ter nesse arquivo. Então, primeiro ponto aqui, para ficar mais claro aqui para você, o que não deve ter em um arquivo, em um x.md, para o agente. Ou seja, informações que o agente consegue deduzir. Por exemplo, nome de arquivo, função, classe, documentação extensa de API ou bibliotecas, qualquer coisa que fique mudando toda hora e tudo que é um conteúdo muito longo ou que é auto-explicativo. Ou seja, por exemplo, não escreva código com problema de segurança. Utilize boas práticas de desenvolvimento.

**[01:25]** Cara, esse tipo de coisa, de forma geral, não adianta você meio que escrever, porque aí ela vai tender a sempre tentar realizar o desenvolvimento baseado no padrão que ela está encontrando já no seu código, tá? Agora, se eu quiser ser mais específico, é, utilize conceitos do Clean Code, Blá, blá, blá, blá, blá, aí você já começa a ser um pouco mais específico do que é uma boa prática para você. Agora, coisas extremamente abertas dessa forma, você simplesmente está gastando tempo, tá? Outra coisa que é interessante é, cada dia mais os modelos evoluem e melhoram muito em entender os padrões de nomes, em navegar na nossa árvore de diretórios, a conseguir filtrar 50 mil arquivos e deixar 50 que sejam de interesses deles, etc.

**[02:16]** Por outro lado, o que acontece? Toda vez que você fica fixando o nome de arquivo, função, classe, esse tipo de coisa, a chance, inclusive, desses caras mudarem ao longo do tempo é muito grande e esse seu arquivo de inicialização fica errado. Ter algo errado no arquivo desse é pior do que não ter. E outra coisa interessante é que toda vez que você vai querer colocar uma documentação muito extensa, o que vai acontecer? você vai gastar mais token e, às vezes, aquela documentação não vai servir ainda para o problema que ele está procurando. Então, se você muda o que muda toda hora, o que é grande, ou as coisas que fazem parte do dia-a-dia de desenvolvimento, mas não são aquelas regras tão gerais e grandes, você tira desse arquivo. Então, se você usar essa linha de raciocínio, eu acho que vai ficar cada vez mais claro o que você tem que entender é que existem sempre exceções, tá? E é por isso que eu tento falar com cuidado essa parte aqui em relação à informação que o agente consegue deduzir. Por que eu estou colocando isso aqui? É o seguinte, Às vezes, a gente tem alguns arquivos no projeto, que são aqueles arquivos marcantes. Não sei se você sabe do que eu estou querendo dizer. Aquele arquivo que realmente é muito importante para o projeto inteiro, porque todo mundo do time sabe que nele tem aquela pegadinha, e aquela pegadinha ali acaba atrapalhando o processo de desenvolvimento. Esse tipo de coisa, você vai colocar no cloud.md da vida.

**[04:04]** Por quê? Porque ele é exceção. Entende? Uma coisa é você sair colocando um monte de nome de arquivo. Outra coisa é você colocar um monte de nome de função. Outra coisa é você colocar aquele arquivo que sempre faz o que é vital ali pro projeto funcionar, tá? Então, esse aí é um ponto importante. Agora, o porquê que eu tô dizendo isso, galera? Porque... não existe uma fórmula mágica para resolver esse problema. Em relação a Wesley, qual é a melhor forma de como eu colocar as coisas escritas no meu cloud.md, por exemplo, tá? A melhor forma é usando esses conceitos que eu te passei, tá? Agora, o como você vai fazer isso, aí vai depender muito de você. Eu vou te dar um exemplo aqui de um CloudMD, que eu tenho em um projeto, eu tenho diversos outros CloudMDs, mas eu acho que esse aqui vai deixar alguns pontos mais claros aí pra vocês, beleza? Então, deixa o próximo vídeo, eu vou trazer isso aí.

---

← [O que devemos ter nos arquivos de inicialização](../m02-quick-start/fc08-m02-a07-o-que-devemos-ter-nos-arquivos-de-inicializacao.md) · [Entendendo nos detalhes](../m02-quick-start/fc08-m02-a09-entendendo-nos-detalhes.md) →
