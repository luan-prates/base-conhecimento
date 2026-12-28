---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Conceitos básicos"
aula: 3
titulo: "Monolito em primeiro"
duracao: "08:58"
status: transcrita
conteudo_id: 8370
video_id: "51511302-fd9d-4017-9ee4-52108a6a7865"
temas: []
---

# Monolito em primeiro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Conceitos básicos](f323-m01-conceitos-basicos.md)

← [As polêmicas por trás dos monolitos](../m01-conceitos-basicos/f323-m01-a02-as-polemicas-por-tras-dos-monolitos.md) · [Tipos de monolitos](../m01-conceitos-basicos/f323-m01-a04-tipos-de-monolitos.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, normalmente uma coisa que eu costumo falar é o seguinte, sempre quando você está ouvindo um argumento e que te mostra algo no extremo, raramente esse argumento está extremamente correto, sempre as coisas tem dois lados no final das contas, e nesse caso dos argumentos passados que a gente acabou de falar sobre sistemas monolíticos, tem muita coisa ali que você acaba ignorando, não pelo fato de estar errado, mas sim pelo fato de estar extremo, e agora eu quero falar contigo em relação a quando a gente pode utilizar um sistema monolítico, desenvolver um sistema monolítico, em qual caso realmente isso aí pode ser uma boa para você que está pensando em planejar seu próximo sistema, legal?

**[01:01]** Então vamos lá, seguinte, novos projetos onde o modelo de negócio não está claro. Pessoal, o negócio é o seguinte, toda vez que você está criando uma empresa nova, um projeto novo está sendo lançado, tem muita incerteza por trás de todo o modelo, e isso aí faz o que? Faz com que tenha muita mudança no core do código, a gente vai falar um pouquinho mais sobre isso, ou seja, eu não sei se quando você pensa em arquitetura de software e se você olhar coisas de mais para fora para dentro do software, você vai perceber que o que está mais para fora do software tende a estar mais instável.

**[01:51]** Pensa bem, se você olhar pelas regras de negócio no coração da sua aplicação, você vai perceber que essas regras elas não ficam mudando todo o tempo, as suas entidades elas não mudam o tempo inteiro, por quê? Porque é algo mais consolidado, vou dar um exemplo, o cara fez um pagamento, pagamento aprovado ali, mudou aquele status ali na minha regra de domínio, mas por exemplo, o framework que você vai usar para se conectar pode mudar, a biblioteca de validação pode mudar, a forma de comunicação, sei lá, de REST para GraphQL, ou até mesmo o fluxo de como um processo vai acontecer ali no seu use case pode mudar, então perceba que quanto mais para fora você está na sua aplicação, mais tende a ter mudança, e quanto mais no core da aplicação você está, mais essas mudanças são difíceis de acontecer, porque se trata de regra de negócio, e quando você tem um negócio estável, essas regras elas estão mais consolidadas.

**[03:01]** O grande ponto é que quando você está começando um negócio novo, tem muita regra que nem existe, que o projeto nem sabe que essa regra, aquela situação existiria, e o coração da aplicação fica mudando o tempo inteiro, porque o projeto, falando em negócio mesmo, está ainda se consolidando. Agora, já pensou algo que ainda está se consolidando, e essa parada está espalhada entre 10, 20, 30 micro serviços? A dificuldade que iria ser para a gente conseguir organizar todo esse fluxo de comunicação mudando o tempo inteiro as regras, mudando a assinatura, mudando a regra de negócio, mudando formas de comunicação, é muito complexo.

**[03:53]** Então nesse ponto, quando você está trabalhando com sistemas monolíticos, está tudo aqui no mesmo lugar, você não tem problema de latência, não tem problema de rede, não tem problema de contrato, está muito mais fácil você conseguir trabalhar. Então nesse ponto, quando você tem um projeto novo, uma estabilidade no core do negócio, e você também quer evitar processos de complexidade no deploy, trabalhar com sistemas monolíticos pode ser uma boa. Vamos imaginar, eu tenho um negócio que ainda está se consolidando, eu vou fazer o deploy, eu subo tudo e resolveu, eu tenho uma esteira de pipeline, eu tenho um Sonar Cube rodando, eu tenho um repositório, eu tenho uma imagem de máquina, eu tenho um processo de observabilidade, eu tenho um sistema apenas para operar.

**[04:56]** Então olha como fica mais fácil para algo que está extremamente instável, ou algo que está começando. E quando eu falo que está começando, eu não estou falando na startup da esquina. Isso pode estar sendo um projeto que está acontecendo em um banco, por exemplo. O grande ponto é que tudo tem o seu momento de maturação. E sistemas monolíticos, nesse estágio, eles são realmente importantes. Ou seja, operação, galera, dá trabalho. Operação distribuída é 10 vezes mais trabalho. Se você tiver apenas uma aplicação, nesse momento você realmente está conseguindo otimizar as suas forças para fazer o que realmente importa, que é atacar a complexidade no coração do software.

**[05:48]** É bem assim que o Eric Evans fala quando a gente está trabalhando com o domênio de driven design. Legal? Existe, inclusive, um artigo, ele é bem conhecido na comunidade, mas é um artigo do Martin Fowler, e esse artigo ele fala o seguinte, monolith first. O que ele está querendo dizer aqui? É que, basicamente, o que ele fala é que todas as vezes que ele viu um sistema começando do zero, utilizando microserviços, alguma coisa quebrou, alguma coisa deu de errado. E todas as vezes que esse sistema, que foi criado usando microserviços, foi criado totalmente do zero, a galera que estava desenvolvendo ali entrou num grande problema.

**[06:40]** Legal? E se você continuar lendo esse artigo, eu recomendo que você leia, você vai perceber que, muitas vezes, iniciar por um sistema monolítico e depois fazer uma eventual, porque não necessariamente é necessária, uma migração para um outro tipo de arquitetura, normalmente, na maioria das vezes, isso vai fazer mais sentido. Então, monolito importa, monolito primeiro. Agora, vamos ser honestos, galera, vamos imaginar que eu estou montando um banco, e eu já tive uma experiência, já trabalhei em banco por muitos anos, eu sei como é que o negócio funciona, eu entendo os modelos, eu sei como é que a coisa já está consolidada na minha frente, e eu sei que vai ser um sistema de missão crítica, eu sei como que esse negócio vai ter que escalar, eu tenho equipe, eu tenho dinheiro, poxa, nesse caso, eventualmente, você pode já ir começando com uma arquitetura mais distribuída, talvez ainda com uma granularidade não tão pequena quanto com milhões, milhares de microserviços, mas você já consegue sair.

**[08:01]** Agora, para algo que está começando e você ainda está procurando seu lugar no mercado, monolito primeiro. Beleza? Então, no próximo vídeo, a gente continua essa história para falar, não só como 95% das vezes, galera, esse 95% das vezes eu estou tirando da minha cabeça. É uma análise empírica, é uma forma como eu estou falando para você, que 95% das vezes você vai perceber que sistema monolítico é a melhor opção para você conseguir trabalhar no seu projeto. Legal? Próximo vídeo, a gente vai começar a falar sobre tipos de sistemas monolíticos, e quando você entender os tipos de sistemas monolíticos, a gente vai entender o porquê tem muita gente que fala mal de sistemas monolíticos, porque realmente tem coisa ali que dá para falar mal mesmo.

**[08:52]** Então, vamos nessa, vamos para o próximo vídeo e falar sobre tipos de sistemas monolíticos.

---

← [As polêmicas por trás dos monolitos](../m01-conceitos-basicos/f323-m01-a02-as-polemicas-por-tras-dos-monolitos.md) · [Tipos de monolitos](../m01-conceitos-basicos/f323-m01-a04-tipos-de-monolitos.md) →
