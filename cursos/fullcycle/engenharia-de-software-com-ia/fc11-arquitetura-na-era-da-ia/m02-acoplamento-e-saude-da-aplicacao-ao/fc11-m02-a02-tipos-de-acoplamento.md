---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 2
titulo: "Tipos de Acoplamento"
duracao: "08:10"
status: transcrita
conteudo_id: 18112
video_id: "8bfb7e29-3c25-443c-93c1-a39f5f6d5116"
temas: []
---

# Tipos de Acoplamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Introdução a Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a01-introducao-a-acoplamento.md) · [Quando Acoplamento Vira Dor Arquitetural](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a03-quando-acoplamento-vira-dor-arquitetural.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior falamos sobre como a análise de acoplamento deixou de ser uma ideia bonita na teoria e passou a ser algo muito mais viável no dia a dia com o apoio da IA. Agora a gente vai entrar nos conceitos em si, começando por duas métricas fundamentais, que são o acoplamento eferente e acoplamento aferente. A primeira coisa que a gente precisa entender é a direção de uma dependência. Quando um módulo importa, chama, instancia ou precisa conhecer outro para funcionar, existe uma dependência saindo dele. Então, uma regra mental muito importante e bem simples é: setas saindo representam um acoplamento eferente. Setas entrando representam um acoplamento aferente.

**[00:48]** Vamos começar pelo acoplamento eferente, que normalmente aparece como CE. Ele começa quando... Os módulos de um determinado módulo dependem dele. Em outras palavras, ele mede quantas dependências saem daquele ponto. Pense em um Order Service dentro de um sistema de pedidos. No começo, ele deveria coordenar o fluxo principal da criação de um pedido. Só que com o tempo, esse service começa a importar catálogo, estoque, pagamento, notificação, clientes, histórico, auditoria, banco de dados. Quando você olha para um grafo de dependências, percebe que ele tem setas saindo para vários lugares.

**[01:37]** Então, esse é um sinal muito forte. Não necessariamente porque o Order Service tem muitas linhas de código, mas porque ele conhece coisa demais. E quando uma classe conhece coisa demais, ela começa a ficar frágil. Se o módulo de pagamento muda, pode quebrar o pedido. Se o estoque muda, pode quebrar o pedido. Se a regra de promoção vai mudar, pode quebrar o bendito do pedido. Então, na realidade, qualquer função compartilhada pode quebrar o nosso Order Service. Então, ele passa a depender de muitas peças que acabam sendo, vamos dizer assim, móveis dentro do sistema. E esse aí é o risco de um CE alto. O módulo fica muito sensível ao que acontece ao redor dele.

**[02:25]** E nesse caso, ele acaba se tornando instável, porque muitas mudanças externas podem afetar o seu comportamento. Agora vamos olhar para o outro lado, que é o acoplamento aferente, ou o CA. Aqui a pergunta muda completamente. A gente não está mais perguntando quantos módulos eu dependo. A gente está falando e perguntando quantos módulos dependem de mim. Nesse caso, olhamos para as setas entrando. Ou seja, se muitos módulos apontam para o mesmo componente, esse componente tem um CA alto. É muito comum isso acontecer com arquivos compartilhados. Por exemplo, um shared, um types. Ele pode ser usado por quase todo o sistema.

**[03:15]** Então, um shared, um database, pode concentrar o acesso a um banco de dados. Um sistema de logger pode ser usado em vários services. Um sistema de utils ali pode ter funções usadas em módulos completamente diferentes. O impacto aqui é outro. Um módulo com CE alto é frágil porque depende de muita coisa. Já um módulo com CA alto é crítico porque muita coisa depende dele. Então, se você... Se você muda um módulo com CA alto, a chance de gerar impacto em várias partes da aplicação aumenta bastante. É aquele cenário em que você altera uma função, aparentemente simples, em utils, por exemplo, e, de repente, vários testes começam a quebrar em áreas que pareciam que não tinham relação nenhuma com aquela mudança.

**[04:05]** Só que aqui que existe um detalhe importante. O CA alto não é automaticamente um problema. Se muitos módulos dependem de um conjunto de tipos bem definidos, contratos estáveis ou abstrações de domínio, isso pode ser saudável. Afinal, em muitos sistemas, a gente tem elementos centrais que precisam ser compartilhados. O problema não é muita coisa depender de algo. O problema é muita gente depender de algo concreto, instável conceitualmente ou mal organizado. Por exemplo... Types pode ter um CA alto e ainda assim pode ser um ponto saudável porque ele representa um contrato estável, ele é uma interface. Agora, se Logger tem um CA alto, porque vários módulos fazem um new Logger...

**[04:52]** ou seja, um new Logger diretamente, aí temos uma nova situação. Nesse caso, o sistema não depende de uma abstração, ele depende de uma implementação concreta que está espalhada ali pelo código. Então, isso acaba tornando o sistema ali muito, muito mais rígido. Então, quando a gente olha para... O CA e o CE, a gente não quer apenas decorar números, a gente está querendo entender o que eles estão dizendo sobre o comportamento arquitetural da aplicação. Se o módulo tem CE alto, ele provavelmente conhece coisa demais. Talvez ele esteja acumulando responsabilidades demais, talvez ele esteja ali coordenando fluxos que deveriam estar ali melhor distribuídos. Ou seja, no final das contas, ele acaba ali virando uma classe Deus.

**[05:38]** Vamos dizer assim, tá? Agora, se um módulo tem CA alto, ele virou um ponto de sustentação do sistema. Isso pode ser bom ou ruim, vai depender se ele é uma abstração ou se no final das contas ele é uma implementação concreta. E por isso que a direção dessas setas é tão importante. Quando a seta muda de um módulo, ele depende demais do mundo, tá? Então isso aí é um ponto importante. Agora, quando muita seta sai de um módulo, né?, a gente acaba pensando demais ali no mundo externo e tudo mais, tá? Agora, vamos nessa. Entendendo isso de acoplamento aferente e eferente, tendo essa ideia geral, tá? A gente tem um ponto que acaba sendo mais importante, que é a instabilidade, tá? E instabilidade não é um xingamento, não é algo ali que, olha, vou ser instável, né? Não. Um módulo instável não é necessariamente ruim.

**[06:37]** Às vezes ele está em uma camada mais externa, coordenando detalhes de infraestrutura, integrando serviço, e isso pode fazer sentido. O problema é que quando essa instabilidade aparece junto com baixa coesão, responsabilidade demais e dependências de controle. Da mesma forma, estabilidade não é sempre uma, vamos dizer, uma virtude. Um módulo estável que está sendo usado por todo mundo pode ser ótimo se ele for uma abstração bem desenhada. Mas pode ser muito perigoso se for uma dependência concreta e global que ninguém consegue trocar no final das contas. Então o CA e CE... E a instabilidade são ferramentas para a gente enxergar melhor. Elas ajudam a gente a transformar a sensação em dados. Em vez de a gente apenas falar, eu acho que esse service está acoplado demais, a gente consegue olhar para um grafo, por exemplo, e ver quantas dependências saem dele e discutir ali com mais clareza. Então, esse é o tipo de análise que ajuda muito na priorização de refatorações.

**[07:36]** Então, antes da gente sair mexendo no sistema inteiro, a gente consegue identificar quais os componentes estão puxando dependências demais, quais componentes... eles se concentram, vamos dizer, dependências demais. Então, no próximo vídeo, a gente vai avançar em cima disso e a gente vai falar sobre abstração, zona de dor, interfaces que existem que não estão protegendo o sistema, duplicação de regras, ciclo de dependências, e aí que a gente começa a ligar os números com as decisões arquiteturais mais profundas. Então, vamos nessa.

---

← [Introdução a Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a01-introducao-a-acoplamento.md) · [Quando Acoplamento Vira Dor Arquitetural](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a03-quando-acoplamento-vira-dor-arquitetural.md) →
