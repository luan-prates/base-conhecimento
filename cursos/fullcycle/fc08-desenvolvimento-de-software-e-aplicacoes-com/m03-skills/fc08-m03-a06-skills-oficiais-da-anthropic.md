---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 6
titulo: "Skills oficiais da Anthropic"
duracao: "04:09"
status: transcrita
conteudo_id: 17525
video_id: "f8191223-33c9-4c1c-8b76-c58c25ccf0a4"
temas: []
---

# Skills oficiais da Anthropic

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Racionais para Linguagens, Frameworks e Ferramentas](../m03-skills/fc08-m03-a05-racionais-para-linguagens-frameworks-e-ferramentas.md) · [Skills.sh](../m03-skills/fc08-m03-a07-skills-sh.md) →

## Resumo da plataforma

### Skills oficiais da Anthropic
Skills oficiais da Anthropic formam um catálogo reutilizável de capacidades especializadas que podem ser carregadas conforme a tarefa. Retomando a ideia de skills como prompts especializados carregados sob demanda, o ponto novo aqui é a existência de um repositório oficial com exemplos prontos para uso real. Isso reduz tentativa e erro em tarefas recorrentes e oferece referências concretas de estrutura, escopo e aplicação.

### Skills além do desenvolvimento de software
O uso de skills não se limita a escrever código ou operar dentro de um editor com IA. Há skills voltadas a documentos e produtividade, como DOCX, PDF, PowerPoint, Excel, branding e Canvas, o que mostra que a especialização também atende fluxos de trabalho gerais com IA. Essa ampliação importa porque a mesma lógica de encapsular instruções especializadas pode ser aplicada a tarefas técnicas e não técnicas.

### Skills para formatos difíceis, como PDF e DOCX
Formatos como PDF e DOCX costumam gerar respostas inconsistentes quando a IA tenta resolver tudo do zero, improvisando scripts, bibliotecas e estratégias de parsing. Uma skill especializada concentra orientações e caminhos mais adequados para esse tipo de arquivo, aumentando a chance de obter uma solução funcional com menos iteração. Em vez de depender de tentativa aleatória, o agente passa a operar com um contexto já moldado para aquele problema.

### Uso em aplicativos de IA, não apenas em IDEs
Uma skill pode ser carregada também em aplicativos conversacionais de IA, como o Claude, e não apenas em ambientes de desenvolvimento assistido por código. Isso muda o alcance do recurso: a especialização deixa de ser exclusiva do fluxo de engenharia e passa a apoiar qualquer interação em que a ferramenta aceite esse tipo de extensão. O efeito prático é levar comportamento orientado por domínio para interfaces mais amplas de uso cotidiano.

### MCP Builder como skill especializada
Retomando o tema de MCP já citado anteriormente, o ponto relevante aqui é a existência de uma skill dedicada à criação de servidores MCP. Isso faz sentido porque o ecossistema envolve múltiplos modos e convenções, como HTTP Streamable e STDIO, além de documentação dispersa. Uma skill desse tipo organiza esse conhecimento operacional e ajuda a reduzir fricção em uma tarefa que costuma ser trabalhosa.

### Skill Creator: criar uma skill por meio de outra
Skill Creator é uma skill cujo objetivo é orientar a criação de novas skills. Em vez de partir de uma estrutura vazia, você usa uma skill que faz perguntas, oferece guidelines e coleta as informações necessárias para produzir os arquivos finais. Esse padrão transforma a criação de skills em um processo mais guiado, repetível e menos dependente de lembrar manualmente todos os componentes exigidos.

## Transcrição

**[00:01]** Bom, pessoal, vamos sair um pouquinho aqui do Scalidraw e vamos um pouquinho mais para a prática agora para a gente explorar, a gente vai navegar um pouco na internet, eu vou dar algumas dicas, vou passar alguns links para vocês também para você conseguir ter ali como referência para você acessar, tá? Então, o seguinte, galera, eu tenho aqui, primeira coisa que eu queria mostrar, eu tenho aqui um repositório Deixa eu aumentar aqui a minha tela, que é um repositório oficial de Skills da Antropic. Então, aqui está o endereço, é antropics.skills. a organização da Antropic, barra Skills, tá? E aqui elas têm algumas Skills oficiais que elas usam, que eles usam e que você pode utilizar ali também, tá? Então, olha só que interessante, tá? Eu tenho aqui, tá? Uma Skill para eu trabalhar com Docx, para eu trabalhar com arquivos de Word, porque muitas vezes eu preciso parciar, eu preciso criar documentos nesse formato, Às vezes, eu preciso também saber lidar com PDF. Então, tem uma skill específica para você trabalhar com PDF. Você já tentou trabalhar com PDF com o IA e ela ficou se amatando tentando criar script de Python de tudo quanto é jeito, carregar a biblioteca de tudo quanto é jeito, ou tentar ler o negócio de uma determinada forma? Provavelmente, essa skill consegue te ajudar. Mesma coisa com PowerPoint. Agora, o mais interessante de tudo isso é Perceba que as skills não são algo feitas apenas para desenvolvimento de software.

**[01:46]** é para a utilização de inteligência artificial em geral, tá? Se você abrir o seu cloud, não sei se você é assinante do cloud, não estou falando de Cloud Code, estou falando do cloud, do app do cloud, ou se você utilizar outros caras, eu acredito que o ChatGPT também tem e tudo mais, você pode carregar skills nesse cara. E o que isso significa? Você pode ter skills específicas, ou inclusive essas skills aqui, para que você, na hora que você estiver utilizando a sua ferramenta de A, e que não é um editor de código de A, você consiga fazer ele conseguir trabalhar com isso ali. Então, tem até para branding, para criação de marca, canvas, o canvas para você desenhar, a parte de Excel aqui, E tem, ó, MCP Builder. Quem já sofreu tanto para criar um servidor MCP? Cara, dá um trabalho danado, porque tem muita documentação solta e MCPs têm diversos tipos, né? Ele tem HTTP Streamable, eu tenho STDIO, eu tenho os formatos, eu tenho organizações, então aqui eu tenho um MCP Builder aqui como skill também, tá? Então, isso aí...

**[03:03]** o que eu quero trazer pra vocês é que isso tange, ela vai muito além do mundo do desenvolvimento, tá? E uma das coisas que a gente vai, inclusive, experimentar hoje aqui é que a Antropic, ela criou um Skill Creator, tá? E o que é esse Skill Creator? É uma forma de você criar uma skill através de uma skill. Então, isso é interessante porque o Skill Creator pode te dar as guidelines, pode fazer você fazer as perguntas, ele pode ter todas as informações que no final ele vai fazer você gerar os arquivos da skill que você precisa. A gente vai usar esse cara também ainda hoje ali. Então, essas aqui são algumas das skills ali da Antropic. Eu vou mostrar alguns outros sites aqui e depois a gente vai começar a abrir as skills, olhar os arquivos, a gente vai explorar, a gente vai discutir alguns aspectos, eu clonei diversos repositórios e tudo mais. Então, vamos nessa!

---

← [Racionais para Linguagens, Frameworks e Ferramentas](../m03-skills/fc08-m03-a05-racionais-para-linguagens-frameworks-e-ferramentas.md) · [Skills.sh](../m03-skills/fc08-m03-a07-skills-sh.md) →
