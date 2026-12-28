---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 1
titulo: "Introdução a Acoplamento"
duracao: "07:02"
status: transcrita
conteudo_id: 18111
video_id: "354fcf12-0ce5-428d-a76f-4bb758cfb159"
temas: []
---

# Introdução a Acoplamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [A Entrada da IA no Mundo da Arquitetura](../m01-introducao/fc11-m01-a05-a-entrada-da-ia-no-mundo-da-arquitetura.md) · [Tipos de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a02-tipos-de-acoplamento.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Hoje a gente vai falar sobre acoplamento na arquitetura de software. E esse aí é um tema extremamente importante, mas que muitas vezes acaba ficando ali mais na teoria do que na prática. Não porque que ele seja simples ou até mesmo um pouco relevante. Na verdade, é justamente o contrário. Quando a gente começa a analisar acoplamento de verdade, aparecem aí vários conceitos, cálculos, métricas e formas diferentes de interpretar a arquitetura de um sistema. A gente pode olhar... para quem depende de quem, pode calcular o acoplamento aferente, acoplamento eferente, instabilidade, nível de abstração, distância na linha real, ciclo de dependências e outras informações que vão ajudar a gente pra caramba a entender a saúde arquitetural de uma aplicação.

**[00:53]** Só que aí que entra o grande problema. No dia a dia, pouca gente faz isso de forma contínua. E não é porque isso não tem valor. O ponto é que esses conceitos são muito úteis, o problema é que aplicar tudo isso manualmente dá trabalho. Você precisa analisar o código, extrair as dependências, montar um grafo, calcular os números, interpretar o que eles significam, gerar um tipo de visualização e depois ainda manter isso atualizado conforme o software vai evoluindo. Então, se você perceber... Na realidade, o software, ele muda o tempo todo. Então, hoje, você mede o acoplamento de uma aplicação. Amanhã, entra uma nova feature, depois alguém cria uma dependência nova, depois o outro time altera um módulo compartilhado, depois uma refatoração muda completamente a direção de algumas chamadas.

**[01:47]** E, na real, em pouco tempo, aquela análise que fazia mega sentido... começa a ficar super desatualizada. Então, por muito tempo, esse tipo de análise acabou ficando preso em um lugar meio que estranho. Na teoria, ele era extremamente útil, mas na prática era difícil de manter esse negócio, vamos dizer, todas essas informações vivas dentro de um fluxo real de desenvolvimento. Agora, com a IA, esse cenário começa a mudar. Agora fica muito mais viável transformar esse tipo de análise em algo recorrente. A IA pode ajudar a ler o código, identificar as dependências, gerar cálculos, montar gráficos, detectar ciclos, apontar os módulos críticos e até explicar o porquê determinado componente merece atenção.

**[02:37]** Isso muda bastante a forma como a gente olha para a arquitetura. Antes, muitas decisões de refatoração eram guiadas, por exemplo, por experiência, percepção de dor acumulada no dia a dia. E isso continua importante. O olhar do time, no final das contas, continua sendo totalmente essencial. Só que agora a gente consegue complementar esse olhar. Com dados. A gente consegue enxergar melhor onde o sistema está ficando frágil, onde ele está ficando mais rígido e onde o custo de mudança está começando a crescer. Então, é como se a gente passasse a ter uma espécie de mapa da aplicação. Um mapa que mostra os pontos mais críticos, os componentes que a gente mais depende, os módulos que dependem de coisas demais e os Lugares onde talvez exista um risco maior para futuras mudanças.

**[03:36]** Então, pensa num sistema de pedidos. No começo, um Order Service pode parecer apenas um serviço responsável para coordenar a criação de um pedido. Só que, com o tempo, ele começa a conhecer um catálogo, o estoque, pagamento, notificações, cliente, promoções, fretes, auditoria, banco de dados. E quando isso acontece, ele não é mais apenas um serviço de pedido. Ele começa a virar um ponto que puxa boa parte do sistema. E aí, qualquer mudança que essas dependências podem afetar esse serviço, acaba gerando um nível de fragilidade muito grande. Ou seja, porque ele conhece coisa demais. Ou seja, se ele depende de 15 caras, se um desses caras, mesmo pequenos que eles sejam, quebrar esse seu módulo, esse seu componente mais rígido, o seu Order Service, ele pode quebrar. Então, isso aí realmente é complexo. Agora, olha o outro lado. Existem componentes que quase não dependem de ninguém, mas muita gente depende dele.

**[04:41]** Pode ser que, se um arquivo... de tipos compartilhados, um banco de dados global, um logger, qualquer coisa misturada, esses pontos podem parecer pequenos, mas podem virar ali regiões extremamente sensíveis na nossa arquitetura. E é exatamente esse tipo de análise, de acoplamento, que a gente vai conseguir revelar. No final das contas, a IA entra com uma grande facilitadora. Ela não substituiu o julgamento arquitetural, mas ajuda a gente a tornar a arquitetura muito mais, vamos dizer, observável. Em vez de a gente depender apenas de sensação de que algo ali está acoplado demais, a gente consegue ver números. Então, ao longo desse módulo, a gente vai sair... da explicação abstrata e ir para a prática.

**[05:28]** A ideia é olhar para um projeto realista, extrair os dados, calcular métricas e entender como esses números dizem sobre a evolução do software. Então, a gente vai falar sobre acoplamento aferente, eferente, mostrar quando os módulos dependem um do outro. A gente vai falar também sobre... instabilidade, que ajuda a entender se um módulo está mais no papel de depender dos outros do que dependidos. E também a gente vai falar sobre abstrações. Então, esse ponto é muito importante porque não basta sair criando interfaces para tudo. O que importa é entender se aquela abstração... está realmente protegendo o sistema, se a dependência ali realmente foi invertida e se o código ali ficou mais fácil de evoluir. Então, o objetivo não é decorar a fórmula, o objetivo é a gente conseguir usar essas informações para tomar a decisão. Então, onde vale a pena, por exemplo, refatorar primeiro?

**[06:19]** Qual componente merece um alerta? Qual módulo que acaba... acumulando ali mais dependência. Qual parte do sistema está virando um ponto crítico? Então esse aí é o ganho principal. Com a IA a gente consegue trazer isso para o dia a dia e usando esses conceitos que antes eram muito difíceis de a gente colocar na prática. Beleza? Então, o que a gente tem que entender é que arquitetura de software não é só organizar pasta, desenhar caixinha ou escolher tecnologia. A arquitetura é entender o custo da mudança. E o acoplamento, inclusive, é um dos sinais mais importantes para a gente conseguir, inclusive, enxergar esse custo que, no final das contas, pode ficar caro demais. Beleza? Então, vamos nessa.

---

← [A Entrada da IA no Mundo da Arquitetura](../m01-introducao/fc11-m01-a05-a-entrada-da-ia-no-mundo-da-arquitetura.md) · [Tipos de Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a02-tipos-de-acoplamento.md) →
