---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Fundamentos de IA Generativa"
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "05:18"
status: transcrita
conteudo_id: 16364
video_id: "fc0473d9-f09b-4a0a-aa24-2fe5445bb4ae"
temas: []
---

# Introdução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Fundamentos de IA Generativa](../fc05-fundamentos-de-ia-generativa.md) › [Introdução](fc05-m02-introducao.md)

← [Slides](../m01-materiais/fc05-m01-a01-slides.md) · [Nosso momento](../m02-introducao/fc05-m02-a02-nosso-momento.md) →

## Resumo da plataforma

### Entender fundamentos em vez de apenas usar ferramentas
IA generativa não deve ser tratada apenas como uma interface pronta para prompts. O ganho real aparece quando se entende o mecanismo por trás dos modelos, porque isso permite avaliar limitações, escolher tecnologias com critério e evitar dependência de uma ferramenta específica. Em um ecossistema que muda rapidamente, conhecimento conceitual dura mais do que familiaridade com um produto. Esse tipo de base é o que permite migrar entre plataformas sem perder capacidade de decisão.

### Relação entre IA generativa, LLMs, Machine Learning e Deep Learning
LLMs são uma classe específica de modelos dentro do universo de IA generativa, e IA generativa, por sua vez, se apoia em técnicas de Machine Learning e, com frequência, em Deep Learning. Essa hierarquia importa porque evita confundir aplicação, tipo de modelo e campo técnico mais amplo. Quando alguém usa um chatbot, está interagindo com uma aplicação; quando escolhe um LLM, está escolhendo uma família de modelo; quando discute treinamento e representação, está no nível de ML e DL. Separar essas camadas melhora a análise técnica e reduz decisões superficiais.

### Modelos generativos e o mecanismo por trás
Modelos generativos são sistemas treinados para aprender padrões de dados e produzir novas saídas coerentes com esses padrões. Entender esse mecanismo é essencial para interpretar por que um modelo responde bem em certos contextos, falha em outros e exige diferentes estratégias de uso. O foco não é apenas obter uma resposta, mas compreender de onde vem a capacidade de geração e quais restrições acompanham essa capacidade. Essa visão prepara decisões melhores sobre qualidade, confiabilidade e adequação ao problema.

### Comparação de arquiteturas por critérios de engenharia
Comparar arquiteturas de modelos exige olhar para critérios de engenharia, não apenas para popularidade ou percepção de qualidade. A análise precisa considerar custo operacional, latência, capacidade de especialização, qualidade de saída e aderência ao caso de uso. Um modelo excelente em benchmark pode ser inadequado para produção se for caro demais ou lento demais para a carga esperada. Escolha técnica madura é sempre contextual, nunca baseada só em hype.

### Trade-offs entre qualidade, custo, velocidade e especialização
Não existe modelo ideal em todos os cenários; existem trade-offs. Aumentar qualidade pode elevar custo e tempo de resposta, enquanto buscar velocidade pode exigir simplificações ou perda de precisão. Em alguns casos, especializar uma solução para um domínio específico entrega mais valor do que usar o modelo mais geral disponível. O trabalho de engenharia consiste em equilibrar essas variáveis conforme objetivo de negócio, orçamento e experiência esperada do usuário.

### Construção de soluções reais com IA
Construir soluções reais com IA significa sair do uso passivo de uma ferramenta e projetar aplicações que resolvem problemas concretos do dia a dia. Isso envolve selecionar modelos, avaliar arquitetura, entender impacto no fluxo de trabalho e alinhar a solução ao tipo de tarefa executada pela equipe ou pelo produto. Um profissional que domina esses fundamentos deixa de apenas consumir IA e passa a desenhar sistemas com IA como componente. Esse salto é o que diferencia experimentação de engenharia aplicada.

### Evolução rápida do ecossistema e adaptação contínua
O ecossistema de IA generativa evolui em ritmo acelerado, com novos modelos, ferramentas e abordagens surgindo continuamente. Por isso, acompanhar o mercado não é atividade opcional, mas parte da competência técnica necessária para permanecer relevante. A adaptação contínua depende menos de decorar nomes de produtos e mais de manter critérios estáveis para avaliar novidade, maturidade e utilidade. Quem entende fundamentos consegue absorver mudanças sem recomeçar do zero a cada nova tecnologia.

### Da condição de usuário à linha de frente da criação
Dominar IA generativa significa assumir uma posição ativa na criação de aplicações, e não apenas usar interfaces prontas. Esse domínio combina entendimento técnico, leitura de contexto e capacidade de transformar modelos em soluções úteis. Em times de software, isso se traduz em decisões mais conscientes sobre adoção, integração e retorno prático. O resultado esperado não é só produtividade individual, mas capacidade de construir produtos e fluxos de trabalho melhores.

## Transcrição

**[00:00]** Fala galera, beleza? Sejam bem-vindos a mais um curso do FullCycle. Pessoal, eu tô muito feliz de estar aqui com vocês pra falar de um assunto que eu adoro de verdade e que nos últimos tempos tem ganhado cada vez mais espaço e tá cada vez mais no hype. Cara, eu adoro falar de GNI, eu adoro falar de A já faz bastante tempo e eu acho que esse curso vai ser muito legal para a gente trocar uma ideia, a gente aprofundar e a gente começar a conhecer cada vez mais esse assunto que está tão em alta, que tem tanta gente buscando conhecimento. Então, eu espero que vocês gostem, vai ser uma jornada um pouquinho longa porque a gente tem muito assunto e GNI... É um assunto extremamente importante, interessante e um pouco complexo. Então, a gente vai estar junto aqui pra desmistificar tudo, pra chegar do outro lado com você conhecendo muito sobre GNI. Espero conseguir passar pra você o maior conhecimento possível que eu tenho sobre o assunto pra gente evoluir junto e conhecer cada vez mais, tá bom? Então, seja muito bem-vindo ao curso. Vamos começar a aprender, vamos começar a...

**[01:08]** conhecer cada vez mais esse assunto e esse mundo gigantesco. Deixa eu dar uma dica, GNI é extremamente rápida, então a gente tá tendo cada dia que passa notícia nova chegando, coisas diferentes acontecendo. Então, mais do que tá atento aqui ao curso, fica atento ao mercado, entenda quais são as ferramentas novas que estão chegando, porque a cada dia que passa a gente tem coisa nova chegando por aí, beleza? Bom, vamos lá. Qual o nosso objetivo aqui juntos, tá? Nosso objetivo vai ser primeiro desvendar os segredos que a gente tem nos modelos generativos. Eu não quero que você saia daqui só sabendo pra optar no chat GPT. Eu quero que você entenda como funciona o mecanismo por trás, como funciona as LLMs, como funciona o Machine Learning, como funciona Deep Learning, pra gente começar a entender o detalhe da coisa, como que as coisas funcionam, qual o potencial que isso traz pra você no seu dia-a-dia, dependendo do tipo de trabalho que você faz. Vou te ensinar a comparar as arquiteturas que a gente tem dos modelos que estão por aí e a criar soluções reais que vão te ajudar no dia-a-dia, tá bom? Então, a ideia aqui é você dominar a generativa e não só ser um usuário.

**[02:16]** é a gente chegar do outro lado aqui com você na linha de frente da criação de aplicações que vão mudar o seu dia a dia, beleza? Então a gente vai atrás desse objetivo, eu conto com você, pega seu cafezinho, já deixa aí do lado e vamos em frente que vai ser uma jornada sensacional. E quem é esse que vos fala? Pra quem nunca falou comigo, quem nunca viu nenhuma aula minha aqui, porque tem bastante aula minha aqui no FullCycle, mas se você ainda não viu uma aula minha, Natan Pasquarelli Freitas, se você já viu, vai ter que ver de novo eu me apresentando. Vamos lá, eu sou Natan Pasquarelli Freitas, sou gerente de engenharia no Itaú. Então tô nessa posição hoje, já tô há mais de 14 anos nessa instituição que eu tanto adoro. Cara, eu sou fundador do Eureka Labs. O Eureka Labs é uma plataforma dedicada a criar líderes que são propositivos, líderes com uma visão de futuro.

**[03:08]** Líderes que querem criar equipes que são responsáveis e sustentáveis. Líderes que não lideram só por liderar e nem só por um cargo ou por um salário. Líderes que acreditam de verdade que essa liderança positiva transforma a vida e transforma a sociedade. Então a Eureka Labs é focada em criar esses líderes que não são só aqueles líderes by the book, são líderes que conhecem as coisas no dia a dia e que tentam transformar a nossa realidade e o nosso redor. Sou criador do natanpf.com, um blog onde a gente coloca vários artigos, está ali no ar há mais de 5 anos com diversos leitores e alguns escritores que colocam artigo lá. Te convido a dar uma lida também, é gratuito, pode dar um pulo lá e ler alguns artigos sobre arquitetura, sobre engenharia, sobre liderança e assim por diante. Eu estou há mais de 20 anos trabalhando com TI, já trabalhei em todas as áreas possíveis e imagináveis, do Assembly ao Java, a Machine Learning... Já fiz de tudo que é possível nas áreas de TI. E mais de oito anos em cargos de liderança. Isso sem contar a parte que eu fiquei ali como Tech Lead, que eu não tinha liderança de time direto, mas eu liderava tecnicamente times. Então, tirando essa parte, mais de oito anos, então tenho obtido experiências interessantes e importantes e aprendido muito com times de alta performance.

**[04:21]** que tem me dado muitas lições ao longo da minha carreira. Pessoal, quer me seguir? Quer me conhecer mais? Porque essa aula não é sobre o Natan, é só pra vocês terem uma noção de quem eu sou. Quer me conhecer mais? Quer me seguir? No link aí de Natan Pasquarelli Freitas eu vou ficar honrado em tê-los na minha rede, em aumentar o nosso networking e te conhecer um pouquinho mais, porque querendo ou não aqui eu falo com a câmera, Te conhecer é super importante pra mim, saber com o que eu tô falando, saber quem tá me assistindo. É legal e eu espero ter esse networking conectado aqui com vocês. Me adiciona lá no LinkedIn, me adiciona no Instagram, arroba na tampa F. Quer conhecer o Eureka Labs? Também tem no LinkedIn, arroba Eureka Labs e no Instagram, Eureka Labs também. Então vocês conseguem buscar em todas essas redes pra gente manter esse contato.

**[05:07]** Beleza? Vamos em frente, vamos começar a aprofundar agora no mundo de GNI. Então vamos começar a entender como isso funciona. A gente volta já já. Te espero na próxima aula.

---

← [Slides](../m01-materiais/fc05-m01-a01-slides.md) · [Nosso momento](../m02-introducao/fc05-m02-a02-nosso-momento.md) →
