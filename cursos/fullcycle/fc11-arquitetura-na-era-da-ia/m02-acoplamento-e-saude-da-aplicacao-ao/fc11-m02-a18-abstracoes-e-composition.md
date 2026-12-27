---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 18
titulo: "Abstrações e Composition"
duracao: "04:43"
status: transcrita
conteudo_id: 18128
video_id: "b1f75c8b-b5ef-4d2d-a354-daccfc6e049e"
temas: []
---

# Abstrações e Composition

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Refatoração Após Saída da Zona de Perigo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a17-refatoracao-apos-saida-da-zona-de-perigo.md) · [Removendo Todos Os Itens da Zona de Perigo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a19-removendo-todos-os-itens-da-zona-de-perigo.md) →

## Transcrição

**[00:01]** Bom, pessoal, a gente conseguiu fazer, de forma geral, o que a gente estava querendo, tá? Que é o quê? O meu in-memory database agora, refatorado, ele não depende mais de uma classe concreta, ele depende ali de abstrações, e isso me ajudou, porque se eu for no meu index.ts agora, na hora de eu criar o meu banco de dados, eu consigo passar as classes concretas. que eu estou querendo, e elas são intercambiáveis agora. Então, facilita muito a minha vida no meio de toda essa história. Por outro lado, o que acontece? Eu tenho aqui uma classe que eu estava utilizando e o sistema utiliza aqui, que é o composition.ts. O composition é um local, basicamente, onde ele instancia todos os objetos que você precisa para evitar que na hora que eu estiver no meu main aqui, no final das contas, eu tenha que ficar chamando um a um. Basicamente, ele ajuda a criar os meus serviços e ele pode vir ajudar a criar os meus bancos de dados.

**[01:04]** Tem diversos design patterns, você pode ter uma série de opções para trabalhar com isso. Nesse meu caso, o que eu vou querer fazer aqui no meio de toda essa história é eu vou querer continuar esse meu refactoring tirando esse cara daqui e utilizando o Composition. para que eu consiga trabalhar tudo aqui dentro dele. Então eu tinha falado, olha, você quer trabalhar, né? Então eu vou pedir para ele centralizar tudo no Composition para que eu não precise fazer isso aqui dentro. Mas daí é lembrando, o Composition vai ser sim uma classe Deus, onde ela vai ser extremamente... Vai ter bastante componentes instanciando dentro dela, mas eu sei porque o objetivo dela é exatamente esse. Então, eu vou dar um enter aqui para ele fazer e terminar esse meu processo de refatoração.

**[02:01]** E prontinho, pessoal, ele terminou aqui. Então, se eu for olhar agora aqui no meu index, eu tenho no meu DB chamado Create in Memory Database. Se eu for nesse Create in Memory Database... Na realidade, eu estou no meu arquivo composition.ts e esse cara aqui está fazendo a criação do meu objeto. Então, basicamente, ele está fabricando esse objeto pronto para mim, para que eu não precise ficar fazendo isso em diversos locais do sistema, por exemplo. Todo lugar que eu quiser instanciar, eu posso trabalhar esse cara, criar esses caras para mim. Da mesma forma que ele está fazendo isso aqui com os serviços, para criar cada um dos serviços e etc. Então, o ponto principal, eu acho que eu queria trazer aqui para vocês, é que todas as vezes, né?

**[02:50]** Deixa eu rodar o script aqui de novo do nosso gráfico, mas apesar de eu achar que ele não vai mudar muito agora, é aqui, né? Eu saí da zona de perigo, eu tenho vários carinhas agora aqui, né? Porque são os caras concretos. E eu tenho alguns caras aqui, como o Database. Parece que é uma classe Deus, mas ele utiliza muito mais interfaces. E a gente tem aqui o Composition. Esse Composition, sim, ele é uma classe Deus. Ele depende de um monte de caras. Ou seja, ele realmente domina. Mas o ponto é, eu sei que ele está fazendo isso. É o objetivo da classe de como eu creio nesse momento.

**[03:37]** Então eu tô aceitando isso, eu tô feliz, vamos dizer, com isso aqui, né? O que eu não estou feliz é com esses caras aqui nessa parte de zona de dor, né? Isso vai acabar sempre deixando o meu sistema cada vez mais difícil de manter em relação à parte de acoplamento, tá? Então era isso que eu queria trazer nesse vídeo. No final, num próximo vídeo, eu vou rodar um prompt. para ver se ele consegue tirar quase todos os caras da zona de dor daqui para frente. Mas, de forma geral, eu espero que você tenha entendido a ideia e depois eu vou falar aqui para vocês como que você pode gerar um gráfico desse no seu projeto. Porque esse gráfico foi gerado para esse projeto e aí você pode trabalhar da sua forma. A minha ideia não é te dar necessariamente uma receita de bolo pronta, cada projeto é um projeto diferente, tem quantidade de arquivos diferentes, tem realidades diferentes.

**[04:30]** Mas o importante é que você consiga entender que você consegue trabalhar dessa forma através desse entendimento de acoplamento, instabilidade e abstração no seu software.

---

← [Refatoração Após Saída da Zona de Perigo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a17-refatoracao-apos-saida-da-zona-de-perigo.md) · [Removendo Todos Os Itens da Zona de Perigo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a19-removendo-todos-os-itens-da-zona-de-perigo.md) →
