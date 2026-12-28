---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Introdução a Engenharia de Prompt"
aula: 2
titulo: "O que e prompt engineering"
duracao: "06:21"
status: transcrita
conteudo_id: 15941
video_id: "ef81adf2-0fba-4fb1-b9d8-3d6eb93bf7de"
temas: []
---

# O que e prompt engineering

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Introdução a Engenharia de Prompt](f430-m02-introducao-a-engenharia-de-prompt.md)

← [Minha historia com engenharia de prompt](../m02-introducao-a-engenharia-de-prompt/f430-m02-a01-minha-historia-com-engenharia-de-prompt.md) · [Utilização](../m02-introducao-a-engenharia-de-prompt/f430-m02-a03-utilizacao.md) →

## Resumo da plataforma

### Especificidade como controle da resposta
Prompt Engineering deixa de ser apenas um pedido melhor formulado quando passa a controlar como a IA interpreta a tarefa. Retomando a ideia de clareza, contexto e intenção já estabelecida, o ponto novo aqui é que a especificidade altera a linha de raciocínio do modelo, não só o formato da saída. Pedir “desenvolva um software para mim” produz uma resposta ampla e genérica; pedir um software que faça “isso, isso e aquilo” já restringe o espaço de decisão da IA. Quanto menos lacunas a instrução deixa, menos a IA precisa completar sozinha com suposições próprias.

### Guiar a linha de raciocínio da IA
Em tarefas de engenharia, muitas vezes não basta obter uma resposta; é preciso orientar como a IA deve pensar sobre o problema. Isso inclui pedir que ela explore alternativas, considere casos de uso, organize critérios técnicos e ajude na tomada de decisão em vez de apenas entregar uma solução solta. Esse direcionamento transforma a IA em apoio de raciocínio, especialmente quando o problema envolve manutenção, implementação ou escolha entre caminhos possíveis. O valor está em reduzir respostas superficiais e aumentar a utilidade operacional da interação.

### Critérios explícitos para comparar alternativas
Uma resposta útil em software frequentemente depende de critérios explícitos, como cobertura de casos, complexidade, adequação ao contexto e qualidade da solução proposta. Quando esses critérios aparecem no prompt, a IA consegue não só sugerir opções, mas também justificar por que uma alternativa é melhor que outra segundo o que foi pedido. Isso é diferente de aceitar a primeira sugestão plausível: a instrução passa a estruturar a comparação. O resultado tende a ser mais confiável porque a decisão deixa de depender apenas da “opinião” implícita do modelo.

### IA como apoio ao desenvolvimento e à manutenção
A mesma lógica vale para desenvolver e manter software: a qualidade da saída depende da forma como o problema é enquadrado. Se o prompt explicita o tipo de decisão envolvida, os casos de uso relevantes e o escopo da tarefa, a IA consegue apoiar desde respostas rápidas até processos mais complexos guiados passo a passo. Esse uso é especialmente valioso quando o desenvolvedor precisa explorar possibilidades antes de implementar. A IA passa a funcionar como instrumento de análise, não apenas como gerador de texto ou código.

### Testes gerados por IA e a falsa sensação de segurança
Pedir apenas “crie os testes para mim” costuma produzir testes superficiais, centrados no caminho feliz e pouco atentos a edge cases, corner cases e cobertura real de comportamento. O risco não é só técnico, mas epistemológico: o time passa a acreditar que o sistema está testado quando, na prática, os testes quase não protegem contra regressões. Testes com IA exigem prompts que explicitem profundidade, casos de uso e expectativas de cobertura. Sem isso, a automação acelera a produção de artefatos frágeis e cria uma falsa sensação de segurança.

### Testabilidade orientada por prompt
Quando a instrução pede exploração de cenários, variações de entrada e cobertura proporcional ao risco, o nível de testabilidade obtido com IA muda bastante. A diferença não está apenas em gerar mais testes, mas em gerar testes melhores, alinhados ao comportamento que realmente precisa ser validado. Isso torna a IA mais útil em fluxos repetitivos do desenvolvimento, desde que o desenvolvedor defina o que deve ser exercitado e com qual rigor. A técnica do prompt, nesse caso, funciona como mecanismo de qualidade.

### Documentação orientada por público e objetivo
Documentar software com IA não significa apenas pedir um texto explicativo; significa orientar a documentação para um objetivo concreto e para um público específico. A mesma base técnica pode virar documentação interna do time, apoio de manutenção ou comunicação mais ampla para a empresa, dependendo de como o prompt enquadra a tarefa. Esse uso importa porque documentação boa é difícil de escrever e costuma envelhecer rápido. Com instruções adequadas, a IA ajuda a produzir documentação mais útil e a sustentar colaboração ao longo do tempo.

### Prompt Engineering como guia de processo
Em problemas mais complexos, a IA pode guiar o desenvolvimento passo a passo quando recebe intenção clara e escopo suficiente. Isso não elimina julgamento técnico, mas organiza a exploração do problema e reduz a chance de seguir um caminho arbitrário escolhido pelo modelo. O ganho real aparece quando a interação deixa de ser um pedido isolado e vira um processo guiado por instruções progressivamente mais precisas. É essa mudança que torna Prompt Engineering uma competência operacional relevante para engenharia de software.

## Transcrição

**[00:00]** Bom pessoal, então agora vamos falar aí sobre Prompting Engineer. Eu falei um pouco a minha história quando eu ouvi esse tema pela primeira vez, mas é importantíssimo que a gente esteja na mesma página quando a gente fala desse assunto. A grande sacada do Prompting Engineer é o como que você orienta as soluções de IA para que ela consiga gerar os resultados que você precisa. há soluções de IA para que ela consiga gerar os resultados que você precisa. A IA generativa, basicamente, responde baseado na intenção que ela consegue capturar de você. E se você não consegue determinar claramente a sua intenção, ela vai fazer simplesmente do jeito dela. Então, quando eu falo em intenção e principalmente quando a gente está focando, por exemplo, em deep learning, grande parte de todos esses estudos é qual é a intenção do usuário.

**[00:55]** E quando a gente está falando disso, a gente não está necessariamente falando de inteligência artificial generativa. A gente está falando em qual o que a gente quer com o problema que a gente quer resolver. E quando você consegue pedir isso da forma mais clara e objetiva possível, a IA consegue mudar completamente a linha de raciocínio dela, a forma como ela vai te responder. É mais ou menos como se eu chegue, eu vou chegar e fale assim para a IA, olha, desenvolva um software para mim. E ela vai sair desenvolvendo um software, mas ela vai gerar qualquer tipo de software, independente da complexidade, do tipo de sistema e etc.

**[01:41]** Se você chega para a IA e fala, desenvolva um software que faça isso, isso, aquilo, ela vai desenvolver também. O grande problema de tudo isso é que você não foi tão específico e faltando essa especificidade, ela simplesmente vai, baseada na intenção que você tentou transmitir, fazer o que ela foi mandada para fazer. Agora, a grande diferença nesses casos, principalmente quando a gente está trabalhando com prompt engineering, porque pelo que eu acabei de falar para você, é até mesmo óbvio o que eu acabei de falar, mas é que muitas vezes a gente precisa fazer com que a IA elabore melhor a linha de raciocínio dela.

**[02:28]** Ou a gente precisa que a IA nos ajude a explorar, inclusive, aquela solução que você está querendo desenvolver ou que você quer que a IA te ensine algo para você tomar a melhor decisão possível naquele tipo. Então, com o Prompt Engineering e com as diferenças técnicas que existem, a gente consegue fazer exatamente isso. Então, ela vai te ajudar, por exemplo, a desenvolver e manter um software. Por que ela consegue fazer isso? Porque da forma como você escreve, com a linha de raciocínio que você vai pedir para ela utilizar, com os tipos de decisões e casos de uso que você tem, ela sim, ela vai conseguir produzir resultados muito bacanas para vocês.

**[03:15]** Ela vai te ajudar a explorar diversas possibilidades. Você vai perceber que conforme a gente for caminhando nesse curso, quando a gente fala sobre prompt engineer, existem técnicas de prompt que a IA consegue gerar e explorar possibilidades, tomar decisões, inclusive sugerir baseado em critérios qual é a melhor solução para você, baseado nas próprias sugestões delas. O prompt engineer também vai fazer com que você automatize tarefas repetitivas o que eu quero dizer com isso galera, é que existem muitas coisas no mundo de desenvolvimento, por exemplo testes de software, que são repetitivos o grande ponto novamente é, não adianta chegar para a IA, ali no lado do chat da sua ideia e falar, olha cria os testes para mim.

**[04:06]** Ela vai criar baseado no código que ela tem, mas muitas vezes ela não vai explorar aqueles edge cases, aqueles corner cases, ela não vai explorar todos os casos de uso, ela não vai fazer cobertura de código na proporção que você quer. Então, quando você tem técnicas, prompts específicos para conseguir fazer isso, você vai perceber que o tipo de testes, o nível de testabilidade que a gente tem com IA muda bastante também. Do que eu vejo hoje em dia, softwares que possuem testes que foram gerados para o IA, mas os testes são tão rasos que é como se você quase não tivesse testes no sistema. Então, os desenvolvedores começam a se enganar, dizendo que os softwares deles estão testados, mas na realidade eles não estão.

**[05:00]** Obviamente, o Prompting Engineer vai ajudar você a pegar soluções bem rápidas. Eu preciso disso, eu tenho esse tipo de resposta ao resultado. Mas, ao mesmo tempo, essa exploração e auxiliar nos processos de desenvolvimento complexos, Prompt Engineer também vai te ajudar porque ele vai conseguir, baseado na sua intenção, juntamente com o escopo que você vai dar para IA durante o seu desenvolvimento do software, ele vai conseguir realmente te guiar, muitas vezes passo a passo, para o melhor caminho que você pode desenvolver. E, obviamente, de acordo com o seu prompt, de acordo com a forma como você entra, você consegue gerar documentos, você consegue documentar seu software, você consegue melhorar a comunicação.

**[05:49]** A gente sabe o quão difícil é escrever, por exemplo, uma documentação muito boa, por isso que grandes softwares de várias empresas carecem de documentação, ou principalmente documentação desatualizada. Aí ela vai te ajudar a colaborar com você mesmo, com o seu time, com a sua empresa e com o seu projeto ao longo do tempo. No próximo vídeo eu vou falar um pouquinho mais para vocês sobre utilização e possibilidades de uma forma um pouco mais direta e a gente vai andando então galera. Vamos nessa!

---

← [Minha historia com engenharia de prompt](../m02-introducao-a-engenharia-de-prompt/f430-m02-a01-minha-historia-com-engenharia-de-prompt.md) · [Utilização](../m02-introducao-a-engenharia-de-prompt/f430-m02-a03-utilizacao.md) →
