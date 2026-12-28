---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projetos green field"
aula: 2
titulo: "Abordagem padrão dos nossos frameworks"
duracao: "05:52"
status: transcrita
conteudo_id: 17568
video_id: "7a5f0dd0-4dee-4f2b-b197-b5584dbe6324"
temas: []
---

# Abordagem padrão dos nossos frameworks

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projetos green field](fc08-m05-projetos-green-field.md)

← [Projetos Green Field](../m05-projetos-green-field/fc08-m05-a01-projetos-green-field.md) · [O problema do Hello World](../m05-projetos-green-field/fc08-m05-a03-o-problema-do-hello-world.md) →

## Resumo da plataforma

### Scaffolding nativo antes de geração manual por IA
Scaffolding é a estrutura inicial gerada pelo próprio framework por meio de comandos oficiais, como os usados em Spring Boot, Next.js, Laravel ou Django. Em projetos greenfield, esse caminho costuma ser o ponto de partida mais eficiente porque entrega rapidamente uma base compatível com as convenções da ferramenta. Pedir para a IA recriar manualmente essa mesma estrutura tende a duplicar trabalho que o framework já resolve melhor. A heurística prática é simples: se o framework já inicializa o projeto com um comando confiável, comece por ele.

### FOMO no uso de IA
FOMO, ou Fear of Missing Out, aparece quando o desenvolvedor sente que precisa usar IA o tempo todo para não parecer atrasado. Esse impulso distorce a decisão técnica, porque transforma automação em obrigação simbólica, e não em ganho real de produtividade. Se gerar algo do zero com IA demora mais do que executar o caminho nativo, o uso da IA naquele ponto é inadequado. O critério continua sendo utilidade operacional, não ansiedade por adoção.

### Abordagem vanilla
Abordagem vanilla significa começar da forma mais próxima possível do que o framework oferece nativamente, com o mínimo de customização inicial. Ela existe para reduzir complexidade prematura e aproveitar convenções já estabilizadas pela ferramenta. Quando o projeto ainda não exige adaptações relevantes, rodar o comando oficial e seguir adiante é mais racional do que inventar uma fundação paralela. A IA entra depois, quando houver uma necessidade concreta de ajustar ou expandir essa base.

### Conhecimento do framework como pré-requisito de automação útil
Usar IA com critério exige conhecer o framework o suficiente para distinguir recurso nativo de necessidade real de customização. Sem esse conhecimento, o desenvolvedor corre o risco de pedir para a IA construir algo que já existe pronto ou, pior, substituir convenções corretas por estruturas arbitrárias. O valor da automação depende dessa leitura: primeiro identificar o que a ferramenta já entrega, depois decidir onde faz sentido intervir. A IA não substitui o entendimento da plataforma; ela amplifica decisões boas ou ruins.

### Automação redundante versus automação útil
Automação redundante acontece quando a IA executa algo que você faria diretamente com menos esforço, menor custo de tokens e menor coordenação. Automação útil aparece quando ela reduz trabalho cognitivo ou operacional de verdade, como interpretar contexto, consolidar mudanças ou produzir um artefato melhor do que um comando trivial produziria sozinho. A diferença não está em “usar IA” ou “não usar IA”, mas em evitar delegações sem retorno. Se o pedido à IA só substitui um comando óbvio que você já sabe de cabeça, a automação provavelmente é desperdício.

### Exemplo prático: commit útil, push excessivo
Delegar a criação de um commit pode ser útil quando a IA analisa os arquivos alterados, entende o contexto e propõe uma mensagem consistente. Nesse caso, ela não apenas executa um comando: ela agrega interpretação e síntese. Já delegar o push, quando ele já está imediatamente disponível e não exige raciocínio adicional, tende a ser excesso de automação. Retomando o equilíbrio entre automação e controle já estabelecido, o ponto não é automatizar tudo, mas automatizar o que realmente remove trabalho relevante.

### Customização posterior ao bootstrap
O bootstrap nativo resolve o começo, mas raramente permanece intacto ao longo do projeto. A estrutura inicial costuma mudar conforme surgem padrões internos, exigências operacionais e decisões específicas da equipe. Por isso, o problema real não é escolher entre “comando oficial” e “IA do zero”, e sim definir como customizar depois de partir de uma base confiável. O caminho mais produtivo é iniciar com o esqueleto oficial e tratar a personalização como uma segunda etapa.

### Skills customizadas como segunda fundação
Skill customizada é um mecanismo para orientar a IA a aplicar padrões específicos da empresa ou do projeto após o bootstrap inicial. Ela faz sentido quando a base vanilla já não basta e passa a ser necessário repetir convenções próprias de estrutura, arquivos, regras ou fluxos operacionais. Em vez de pedir geração genérica do zero, a skill atua sobre uma fundação já criada e conhecida. Isso reduz redundância e transforma a IA em ferramenta de customização dirigida, não em substituta do scaffolding oficial.

## Transcrição

**[00:01]** Bom, pessoal, então vamos falar aí, a gente está começando a desenvolver um projeto do zero. Então, a gente está ali, VSCode aberto, não tem nada, e como é que eu inicio um projeto para trabalhar com o IA? Eu acho que eu passei por essas sensações diversas vezes e falando, poxa, o que eu faço agora? Eu chamo a IA para criar para mim e etc., mas a gente tem alguns pontos que são meio óbvios ali na nossa cabeça. Vamos lá. Eu posso ter a tecnologia framework, que eu estou acostumado, e normalmente esses caras têm os scripts de inicialização, então, sei lá, vou iniciar um projeto base com Spring Boot, vou fazer algo com Next.js, com Laravel e etc., e ele já sai gerando a estrutura básica do projeto com apenas um comando.

**[00:51]** Uma outra coisa que eu tenho percebido muito é quando a gente solicita para IA criar a nossa estrutura do zero. A gente tem que ter um cuidado aqui nesse aspecto, nesse nosso item 2. Por que eu estou dizendo isso? Porque eu não sei o quanto tempo você tem ali, que você está praticando, utilizando IA. Mas, muitas vezes, a gente tem uma sensação de que, se nós não estivermos utilizando a inteligência artificial para fazer alguma coisa, é porque a gente está para trás ou é porque tem alguma coisa errada. A gente começa a ter aquele FOMO, aquele Fear of Missing Out, ou seja, como se a gente estivesse fazendo algo errado, como se todo mundo estivesse fazendo uma coisa e só a gente está fazendo as coisas, a moda antiga. Mas a gente tem que, na realidade, usar o bom senso.

**[01:40]** Se, às vezes, pedir para criar algo do zero para você pode demorar muito mais, provavelmente não vai valer a pena. Porém, sempre tem as suas exceções e as coisas que a gente vai perceber que, no mundo real, funcionam de forma diferente. Uma outra abordagem que eu acho que é a mais interessante, e a gente vai focar mais nela daqui a pouco, é skill customizada para seguir um determinado padrão da empresa ou qualquer coisa desse tipo, tá? Mas vamos lá. Primeira coisa, eu tenho a tecnologia, eu tenho o framework que eu vou utilizar, sei lá, estou usando o Laravel, estou usando o Django, estou usando o Next.js e etc. Então, seguinte, Se eu já tenho esse script, esses arquivos, esses caras que inicializam o meu projeto, aquele scaffolding inicial, para que eu vou pedir para o IA? Então, não significa que eu vou utilizar o IA para fazer isso ou eu posso até pedir para o IA rodar esse comando para mim.

**[02:39]** mas não significa que pedir para ela sair criando as coisas um a um, isso aí não vai fazer sentido ali para vocês. Um outro ponto é que, obviamente, você tem que entender e conhecer o framework, a ferramenta que você trabalha, para que você entenda o que é um recurso nativo daquilo que pode fazer sentido para o meu projeto e eu não preciso de nada mais. ou daquilo que realmente eu vou precisar customizar. Ou seja, se eu for trabalhar da forma mais vanila possível e eu não precisar ter muita customização, eu vou rodar um comando e vou depois pensar em como eu vou trabalhar com a IA. Agora, O que começa a acontecer ao longo do tempo é que a gente sabe que, na maioria das vezes, essa estrutura ou esse esqueleto inicial vai mudar, e às vezes ele acaba mudando bastante ao longo do projeto. E é aí que a gente tem que começar a pensar.

**[03:35]** Eu não quero partir do total zero, ou seja, eu vou rodar um comando para me gerar uma estrutura, mas e depois? Então, é isso que a gente tem que ter e levar em consideração, como que a gente equilibra para a gente não sair nem de um aspecto e nem do outro. Um outro ponto importante que eu queria até comentar e acabei colocando aqui nesse terceiro item é Se o comando que você solicita para IA for exatamente o mesmo que você vai digitar no terminal e que você já sabe de cabeça, meu, você digita o bendito do comando. E o porquê que eu estou falando aqui para você se você já sabe de cabeça? Porque eu tenho percebido e assumo isso claramente que alguns comandos básicos que eu estava extremamente acostumado a digitar no dia a dia, eu tenho esquecido e muitas dessas coisas eu tenho pedido agora para a IA fazer para mim. Em alguns momentos, eu sinto que estou fazendo um desperdício ridiculamente de token por preguiça.

**[04:37]** Algumas vezes eu vejo que a Yala faz algumas coisas um pouco melhor para mim. Por exemplo, existem comandos de commit, que você dá um //commit, por exemplo, ela olha todos os arquivos soltos, ela entende o contexto, cria o commit para você com uma mensagem bem decente e tudo mais, e depois, se você der um tab e dar um enter, ela vai fazer o push. Então, se você pensar bem, O commit é um comando interessante, o push você poderia dar, mas já está ali na sua frente. Então, a tendência de você, hoje em dia, pedir para ir até fazer um push e você gastar token com isso, pode ser muito grande. E eu acredito que isso cada vez vai ser mais natural. Então, a gente tem que ficar ligado nisso. Mas, o principal ponto aqui é em relação à abordagem de iniciar um projeto. Bom, está trabalhando com framework, Obviamente, usar aquele esqueleto inicial para você começar o seu projeto, eu acho que isso não muda nada. Porém, a gente vai perceber que não resolve o nosso problema com o desenvolvimento em relação à IA, e por isso que no próximo vídeo eu vou começar a provocar você agora para a gente pensar o quanta coisa tem por trás na hora que a gente vai começar a criar um projeto do zero com IA.

---

← [Projetos Green Field](../m05-projetos-green-field/fc08-m05-a01-projetos-green-field.md) · [O problema do Hello World](../m05-projetos-green-field/fc08-m05-a03-o-problema-do-hello-world.md) →
