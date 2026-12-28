---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Introdução a Engenharia de Prompt"
aula: 1
titulo: "Minha historia com engenharia de prompt"
duracao: "04:01"
status: transcrita
conteudo_id: 15940
video_id: "ece1cfed-b0c4-455c-9ba2-495c984ae42c"
temas: []
---

# Minha historia com engenharia de prompt

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Introdução a Engenharia de Prompt](f430-m02-introducao-a-engenharia-de-prompt.md)

← [Material](../m01-material/f430-m01-a01-material.md) · [O que e prompt engineering](../m02-introducao-a-engenharia-de-prompt/f430-m02-a02-o-que-e-prompt-engineering.md) →

## Resumo da plataforma

### Ceticismo inicial e mudança de percepção
Prompt engineering costuma gerar ceticismo porque o termo soa como mais uma buzzword da indústria, especialmente para quem já está saturado de novos cargos, siglas e modismos em tecnologia. Esse ceticismo é compreensível: à primeira vista, parece exagerado tratar a escrita de instruções para IA como uma competência técnica relevante. A mudança acontece quando se observa um fato prático: pessoas menos técnicas conseguem resultados melhores simplesmente porque pedem melhor. Quando a qualidade da instrução altera drasticamente a qualidade da resposta, o problema deixa de ser terminologia e passa a ser desempenho.

### Prompt engineering como competência prática
Prompt engineering é o uso intencional de instruções para orientar um modelo de IA a produzir saídas mais úteis, precisas e aplicáveis ao contexto desejado. Ele importa porque modelos generativos não respondem apenas ao tema do pedido, mas também à forma, ao nível de detalhe e ao enquadramento da solicitação. Em desenvolvimento de software, isso afeta diretamente tarefas como codificação assistida, automação, documentação e interação com agentes de IA. A diferença entre um resultado genérico e um resultado utilizável frequentemente está menos no modelo e mais na qualidade do prompt.

### Legitimidade técnica e acadêmica
A relevância de prompt engineering não depende de hype de mercado, mas do fato de que o tema passou a receber atenção séria de pesquisadores, papers e universidades. Quando grupos altamente qualificados investem tempo em técnicas para extrair melhores resultados de IA, isso sinaliza que existe um campo real de otimização, e não apenas uma moda passageira. Para desenvolvedores, essa legitimidade importa porque reduz a resistência inicial e reposiciona o tema como disciplina aplicada. Em vez de tratar o prompt como detalhe superficial, passa a fazer sentido tratá-lo como parte do workflow técnico.

### Clareza como fator de qualidade
Clareza é a capacidade de dizer exatamente o que deve ser feito, sem ambiguidade desnecessária. Ela existe porque modelos de IA tendem a preencher lacunas com suposições, e essas suposições nem sempre combinam com o que o desenvolvedor realmente precisa. Um pedido vago produz respostas vagas, enquanto uma instrução clara restringe o espaço de interpretação do modelo. Isso reduz retrabalho, melhora a aderência da saída e aumenta a previsibilidade do uso da IA no dia a dia.

### Intenção e adequação da resposta
Não basta pedir um tema; é preciso explicitar a intenção da resposta esperada. A mesma solicitação pode exigir explicação conceitual, implementação, revisão crítica, comparação de alternativas ou geração de automação, e a IA responde melhor quando essa finalidade está explícita. Intenção bem definida evita respostas tecnicamente corretas, porém inúteis para a tarefa real. Em contexto de desenvolvimento, isso separa uma resposta apenas informativa de uma resposta pronta para apoiar decisão ou execução.

### Contexto e resultado útil
Contexto é o conjunto de informações que delimita o problema: domínio, objetivo, restrições, perfil técnico e situação de uso. Sem contexto, a IA tende a responder no nível mais genérico possível, o que raramente atende bem tarefas de engenharia. Com contexto suficiente, o modelo consegue ajustar linguagem, profundidade e formato da saída ao cenário real. É esse ajuste que transforma a IA de ferramenta curiosa em ferramenta de trabalho.

### Impacto no desenvolvimento de software
No desenvolvimento de software, a qualidade do prompt influencia produtividade, qualidade técnica e capacidade de delegar partes do trabalho para sistemas assistidos por IA. Isso aparece quando o desenvolvedor precisa reduzir erros em geração de código, obter ajuda mais aderente ao stack usado ou estruturar melhor tarefas repetitivas. Quanto mais claro estiver o que fazer, como pedir, quando pedir e em quais casos de uso aplicar, maior tende a ser o ganho operacional. O uso da IA deixa de ser tentativa e erro e passa a funcionar como uma prática mais controlada.

### Automação, documentação e agentes de IA
A melhoria no uso de prompts não se limita a conversar melhor com um chatbot; ela amplia o valor de automações, documentação assistida e agentes de IA voltados a codificação. Instruções melhores permitem acionar esses sistemas com menos ruído e com expectativas mais alinhadas ao resultado esperado. Isso ajuda a minimizar problemas comuns no uso de agentes, como respostas genéricas, implementações desalinhadas e baixa utilidade prática. O efeito acumulado é uma interação mais produtiva e menos frustrante com ferramentas baseadas em IA.

## Transcrição

**[00:00]** Bom, pessoal, então vamos falar agora sobre engenharia de prompt para desenvolvedores. Mas antes de eu começar a falar sobre isso, eu vou tentar contar rapidamente uma história sobre esse tipo de assunto. A gente sabe que nessa área de tecnologia, cada hora sai uma buzzword, cada hora sai uma moda, cada hora sai uma sigla, e muitos desenvolvedores, inclusive, ficam cansados de cargos novos, nomes novos e tudo mais. E eu não sou muito diferente desses desenvolvedores. E eu tenho que dizer que a primeira vez que eu ouvi falar em prompt engineering, eu falei, meu Deus do céu, aonde que esse mundo foi parar?

**[00:46]** Agora a gente tem engenheiros de prompt, pessoas que são pagas ou pessoas que ficam ali tentando escrever melhor para a inteligência artificial. E a primeira coisa que me veio na cabeça foi, meu amigo, simplesmente não dá mais simplesmente não dá mais pra saber o que vem, porque, poxa, que besteira isso, porque no final das contas alguém quer me ensinar a escrever, sei lá, pro chat GPT, pra qualquer tipo de inteligência artificial e eu comecei a perceber que ao longo do tempo outras áreas que não eram áreas de desenvolvimento começaram a ter resultados extremamente fantásticos com inteligência artificial.

**[01:36]** As pessoas começaram a fazer automações e coisas, apesar de não serem tão técnicas, mas com resultados finais muito ali melhores que os meus. E quando eu fui me dar conta, o que a pessoa escrevia fazia mudar o jogo completamente. Ou seja, o prompt que ela colocava mudava o jogo totalmente. E foi a partir daí que eu falei, poxa, deixa eu estudar a fundo porque realmente tem alguma coisa por aí. E quando eu percebi que a gente tem diversos papers de universidades famosas, pessoas extremamente inteligentes, gastando não, investindo seu tempo em aprender ou desenvolver técnicas de prompt para que você consiga pegar resultados e explorar o máximo da IA, eu falei o quanto tempo eu perdi simplesmente negando para mim mesmo que esses tipos de técnica realmente fariam tanta diferença.

**[02:42]** E hoje estou eu aqui para a gente falar sobre esse assunto, mas eu vou, eu prometo para você que apesar de ser algo necessariamente teórico, o que eu consigo garantir aqui para vocês é que tudo que a gente vai falar vai ser muito focado para a área de desenvolvimento, mas ao mesmo tempo eu quero que você consiga entender o mundo de possibilidades e trabalhar com o prompt certo pode fazer com que você consiga trabalhar melhor, ser muito mais produtivo e conseguir minimizar muito, mas muito mesmo, os problemas que provavelmente muitos desenvolvedores, e muitas vezes eu, inclusive, a gente enfrenta com agentes de ar, codificação e tudo mais.

**[03:32]** Então, eu não tenho dúvidas que quando você tem clareza do que fazer, de como pedir, quando pedir, em quais situações, quais casos de uso, simplesmente você vai perceber que vai mudar da água para o vinho o seu uso da IA no dia a dia. Fechou? Então, essa é a ideia e vamos seguir em frente porque a gente tem bastante material para a gente seguir. Vamos nessa.

---

← [Material](../m01-material/f430-m01-a01-material.md) · [O que e prompt engineering](../m02-introducao-a-engenharia-de-prompt/f430-m02-a02-o-que-e-prompt-engineering.md) →
