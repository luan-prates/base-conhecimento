---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 7
titulo: "Guidelines de UI"
duracao: "04:20"
status: transcrita
conteudo_id: 17972
video_id: "bb73b775-4836-4b51-8597-810cb0f2187a"
temas: []
---

# Guidelines de UI

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [Gates do projeto e scripts de inicialização](../m07-projeto-pratico/fc09-m07-a06-gates-do-projeto-e-scripts-de-inicializacao.md) · [Tokens e Design System](../m07-projeto-pratico/fc09-m07-a08-tokens-e-design-system.md) →

## Resumo da plataforma

### Guidelines de UI como mecanismo de consistência
Guidelines de UI funcionam como um mecanismo de controle para aspectos que os gates determinísticos não conseguem validar. Uma interface pode compilar, passar no lint e ainda assim estar visualmente errada em relação ao produto. O problema não é funcionalidade, e sim consistência de linguagem visual, espaçamento, cores, imagens e composição entre telas. Por isso, a camada de harness no front-end precisa incluir referências visuais explícitas, não apenas validações técnicas.

### O limite dos gates no front-end
Retomando os gates já definidos anteriormente, eles continuam protegendo compilação, regras e arquitetura, mas não detectam se uma tela “parece” pertencer ao sistema. Esse tipo de desvio aparece quando componentes seguem estilos diferentes, quando o espaçamento muda sem critério ou quando a identidade visual se fragmenta entre páginas. O resultado é um produto funcional, porém incoerente. Em front-end guiado por agentes, esse risco aumenta porque a geração tende a preencher lacunas por inferência.

### Inferência visual excessiva em agentes
Um agente de IA sem referência visual suficiente tenta completar o que não foi especificado. Isso faz com que cada tela possa assumir uma direção estética diferente: uma mais moderna, outra mais simples, outra mais carregada, outra fora da mesma linha visual. O problema não está em um erro isolado, mas na ausência de um contexto compartilhado que limite a variação. Fornecer esse contexto reduz a liberdade arbitrária e aumenta a previsibilidade do resultado.

### Artefatos de UI como entrada operacional
No caso do Videomax, a solução é manter uma área com artefatos de UI que o agente possa consultar ao desenvolver o front-end. Essa base pode incluir design system, tokens, imagens, logos e telas de referência. Esses elementos não servem apenas como documentação estática; eles orientam decisões concretas de implementação, como aparência de componentes e alinhamento com a identidade visual existente. O agente deixa de começar do zero e passa a construir a partir de restrições visuais explícitas.

### Harness além de gates técnicos
Harness não se limita a scripts, linters e verificações automatizadas. Aqui ele aparece como guidance contextual: um conjunto de referências que orienta a IA sobre como decidir quando não existe um gate objetivo para bloquear desvios. Em vez de dizer apenas “o código está válido”, esse tipo de harness também diz “a interface deve seguir esta base visual”. A função é reduzir ambiguidade operacional em tarefas onde a qualidade depende de contexto, não só de sintaxe ou arquitetura.

### Instruções visuais explícitas para o agente
A orientação prática para o agente é direta: não começar a interface do zero, usar as referências disponíveis, considerar os tokens, observar screenshots e respeitar a identidade visual. Esse conjunto de instruções transforma percepção subjetiva em insumo operacional. Em equipes humanas, parte desse julgamento costuma ficar implícita na experiência de designers, tech leads e desenvolvedores front-end experientes. Com agentes, esse conhecimento precisa ser externalizado para que o comportamento seja reproduzível.

### Consistência ponta a ponta no processo
Quando a camada visual é tratada com o mesmo cuidado que os gates do back-end, o processo inteiro ganha consistência. O back-end continua protegido por validações determinísticas já estabelecidas, enquanto o front-end passa a ter uma base de referência para reduzir desvios visuais. Essa combinação não elimina revisão humana, mas diminui a chance de o produto virar uma coleção de telas desconectadas. O ganho principal é coerência ao longo do desenvolvimento, mesmo quando parte da implementação é delegada a agentes.

### Ferramenta é secundária; contexto é obrigatório
Figma, screenshots soltos ou qualquer outra ferramenta podem cumprir esse papel, desde que a equipe consiga transformar identidade visual em insumo acessível para a IA. O ponto central não é a plataforma adotada, mas a capacidade de transmitir conceitos visuais de forma utilizável. Se o agente recebe telas-base e referências suficientes, ele passa a operar com menos inferência e mais aderência ao produto. A escolha do formato pode variar entre empresas sem alterar esse princípio.

## Transcrição

**[00:01]** Bom, pessoal, seguinte. Nesse vídeo, a gente vai falar sobre uma parte menor, mas ela é muito importante em relação à parte do nosso harness, que são as guidelines para UI. Até agora, a gente falou sobre gates determinísticos, ou seja, os mecanismos que ajudam o projeto a validar se o código continua compilando, se as regras foram respeitadas, se a arquitetura não foi quebrada e etc. Mas... Quando a gente olha para o front-end, por exemplo, existe um outro tipo de problema. Nem tudo que importa na interface aparece como um erro. de compilação. Ou seja, uma tela pode compilar, pode passar no lint, pode até funcionar, mas ainda assim parecer totalmente desconectada do restante do produto.

**[00:48]** Pode ser que a gente usou espaçamento diferente, cor errada, componente com aparência inconsistente, imagem fora do padrão, ou uma estrutura visual que não está conversando com as outras telas. E quando a gente usa agente de IA para desenvolver front-end, isso fica ainda mais sensível. Se o agente não tiver uma referência visual suficiente, ele vai tentar inferir, e quando ele infere demais, cada tela pode sair com uma cara completamente diferente. Uma página pode parecer mais moderna, outra mais simples, outra mais carregada, outra com componente que não seja na mesma linha visual. Então por isso, por exemplo, no nosso caso aí do Videomax, a gente também vai preparar uma área com artefatos de UI. A ideia é a gente ter uma pasta contendo os materiais que o agente pode usar como base para desenvolver o front-end.

**[01:34]** Isso vai incluir principalmente o design system com os tokens, com imagem, logo, de tela, para que ele utilize isso como referência para criar os componentes. Perceba que isso também é harness. Por quê? Porque você está dando uma forma de ele... conseguir seguir algo. Harness é qualquer coisa que ajuda, dá guidance ali pra nossa IA, tá? Só que esse controle, ele não tá vendo, ele não tá vindo, vamos dizer assim, pra um meio, pra um gate tão técnico. Ele tá vindo muito mais pro contexto. Então a gente tá dizendo pro agente, quando você for construir uma interface, não comece do zero. Use essas referências. Considere esses tokens. Observe esses screenshots. Respeite essa identidade visual. Isso vai reduzir bastante a chance do front-end virar uma coleção de telas totalmente desconectadas.

**[02:25]** E esse é o ponto importante, porque no desenvolvimento tradicional, muitas vezes um designer, um tech lead, ou um desenvolvedor front-end experiente, carrega esse padrão visual na cabeça. Ele sabe quando uma tela está estranha, ele percebe quando um botão não está combinando, quando o espaçamento está inconsistente, ou que a cor saiu do padrão. Já com os agentes, a gente precisa fazer com que isso... como que eu posso dizer, isso se torne um contexto de uma forma mais explícita. Então, Não basta esperar que o modelo adivinhe a identidade visual do produto. A gente tem que fornecer isso aí para ela. Então, no caso do VideoMax, a gente vai ter ali as guidelines de UI e isso aí vai funcionar como referência para que o agente, ele utilize, tá? De forma geral, como que ele vai trabalhar, tá?

**[03:11]** Outros pontos importantes são, então, isso aí, tendo essa parte visual, conectada com o backend onde a gente tem esses gates também, a gente já começa a avançar para algo que vai gerar mais consistência ao longo de todo o processo. Então, a gente tem que lembrar que as guidelines de UI vão ajudar principalmente a reduzir os desvios visuais e de consistência de interface. Então, basicamente, a gente vai preparar... o agente para ter acesso a esses aspectos, tá? E a gente vai poder ter logo, a gente pode ter screenshot, a gente pode ter referência, vai depender de como cada equipe, como cada empresa trabalha, qual ferramenta utiliza, se utiliza Figma, se utiliza ferramenta XYZ, eu não tô preocupado com isso, eu tô preocupado com o quê?

**[04:00]** que você consiga passar esses tipos de conceitos ali para IA. E eu vou mostrar agora no próximo vídeo como é que eu fiz aqui, apenas por exemplo, mas não significa necessariamente que você precisa fazer dessa forma. O que eu precisava era ter as telas que eu vou utilizar ali como base. Fechou?

---

← [Gates do projeto e scripts de inicialização](../m07-projeto-pratico/fc09-m07-a06-gates-do-projeto-e-scripts-de-inicializacao.md) · [Tokens e Design System](../m07-projeto-pratico/fc09-m07-a08-tokens-e-design-system.md) →
