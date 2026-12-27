---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projetos green field"
aula: 4
titulo: "Skill personalizada"
duracao: "05:18"
status: transcrita
conteudo_id: 17570
video_id: "40c19928-639b-41ef-9354-2f2573ae57ab"
temas: []
---

# Skill personalizada

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projetos green field](fc08-m05-projetos-green-field.md)

← [O problema do Hello World](../m05-projetos-green-field/fc08-m05-a03-o-problema-do-hello-world.md) · [Fazendo o bootstrap de um projeto](../m05-projetos-green-field/fc08-m05-a05-fazendo-o-bootstrap-de-um-projeto.md) →

## Resumo da plataforma

### Skill como wrapper híbrido de bootstrap
Uma skill personalizada pode encapsular dois caminhos de início de projeto: executar o scaffold nativo do framework, como `create-next-app`, ou clonar um boilerplate já mantido pela empresa. O ponto central não é substituir esses mecanismos, mas orquestrá-los sob uma camada única de geração. Isso evita tratar bootstrap nativo e template corporativo como escolhas excludentes. A skill vira o ponto de entrada que decide qual base usar e como adaptá-la ao contexto do projeto.

### Limitação do scaffold puro e do boilerplate puro
Retomando o bootstrap já conhecido, o comando oficial do framework entrega uma base confiável, mas genérica. O boilerplate corporativo resolve parte disso ao trazer convenções e arquivos já customizados, porém continua sendo uma base fixa. Quando o projeto varia em autenticação, ORM ou necessidade de testes de UI, nem o scaffold puro nem o clone puro respondem bem sozinhos. A lacuna aparece justamente na personalização contextual da geração.

### Skill como wizard de geração
A skill funciona como um fluxo guiado de criação, semelhante a um wizard, porque transforma decisões recorrentes em um processo estruturado. Em vez de pedir para a IA criar arquivos manualmente um a um, ela aciona comandos e scripts já existentes e aplica customizações sobre o resultado. Isso reduz automação redundante e concentra a IA em decisões que exigem interpretação do contexto. O ganho não está em “gerar mais”, mas em gerar com critério operacional.

### Variação de setup por contexto do projeto
O mesmo projeto base não serve igualmente para todos os cenários. Um projeto pode exigir autenticação, outro pode precisar de ORM, e outro pode dispensar certos componentes; da mesma forma, testes de UI fazem sentido em aplicações com interface, mas não em um back-end puro. A skill absorve essas variações como parâmetros de geração, em vez de empurrar a equipe para ajustes manuais repetitivos depois do bootstrap. Isso transforma diferenças de contexto em escolhas explícitas e reproduzíveis.

### Boilerplate como base, não como produto final
Boilerplate ou template é a fundação reutilizável que já incorpora padrões da empresa, mas ele não elimina a necessidade de adaptação por projeto. Clonar um repositório base acelera o início porque evita reconstruir convenções conhecidas, porém ainda deixa aberta a questão de quais partes devem entrar em cada caso. A skill resolve essa última milha ao usar o boilerplate como insumo e não como resultado final imutável. Assim, a reutilização continua alta sem congelar a flexibilidade.

### Preparação do projeto para IA no dia zero
Lembra da segunda fundação para IA: aqui ela entra como requisito de saída do processo de geração, não como ajuste posterior. A skill não apenas cria ou clona a aplicação, mas também a entrega mais organizada para que a IA consiga operar desde o início com menos descoberta manual. O valor está em fazer o projeto já nascer pronto para colaboração com agentes, em vez de depender de uma sequência posterior de correções estruturais. Isso aproxima bootstrap técnico e bootstrap operacional em um único fluxo.

### Evitar geração manual redundante
Pedir para a IA criar arquivos manualmente quando já existem scripts ou comandos confiáveis costuma desperdiçar tempo, revisão e tokens. O caminho mais eficiente é delegar à skill a execução desses mecanismos e reservar a IA para compor, parametrizar e ajustar o processo. Em termos práticos, a skill chama `git clone` ou `create-next-app`, aplica as escolhas do projeto e entrega uma base mais alinhada ao uso real. O trabalho deixa de ser montagem artesanal e passa a ser orquestração reproduzível.

### Aplicação prática do fluxo
O fluxo prático fica assim: primeiro, a skill recebe a intenção de criar a aplicação; depois, escolhe entre scaffold nativo e boilerplate clonado; em seguida, aplica as variações necessárias, como autenticação, ORM e testes de UI conforme o tipo de projeto. Por fim, entrega a estrutura já customizada e preparada para colaboração com IA. A teoria e a prática se conectam porque a skill centraliza decisões que antes ficavam espalhadas entre comandos manuais, templates fixos e ajustes posteriores.

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior eu falei aqui pra vocês, né? Temos o nosso script que gera as coisas da forma como a gente está acostumado, mas a gente precisa de um hello world da IA também pra ela começar a trabalhar no dia zero. Como que eu recomendo que você faça, tá? E não estou dizendo que é a única forma de fazer, mas é uma forma que eu tenho trabalhado e eu acredito que está funcionando muito bem, tá? Que é o seguinte, você pode trabalhar e criar uma skill customizada para que, na hora que você peça para gerar a sua aplicação, ela já saia preparada para você trabalhar com o IA. Ou seja, você pode optar por skill personalizada para fazer o bootstrap do seu projeto. Outra coisa, evite fazer com que a IA fique gerando arquivos manualmente. Utilize scripts de geração. Esses scripts podem clonar, inclusive, um repositório.

**[01:11]** Beleza? Ou seja, ah Wesley, mas eu não fico mais rodando aqueles comandos lá de Next.js, não, eu tenho um repositório da empresa que é um boilerplate que eu já baixo e já estou acostumado. Perfeito, você ainda pode utilizar e eu recomendo ainda que você utilize. Mas o que acontece? Mesmo que você utilize, que você já tem um boilerplate feito lá no GitHub, e a empresa já tem, tá? Talvez fazer isso com o IA, será que faz sentido? Pode até, necessariamente, fazer sentido. Por quê? Porque essa skill pode flexibilizar e personalizar a experiência no processo da geração. Logo, talvez faça sentido trabalhar de forma híbrida. Então, o que eu estou querendo dizer aqui para você, somente para ficar claro? Eu tenho dois mundos, tá? Um mundo que eu tenho aqui é eu dou o meu comando de geração, o meu create-next-app aqui para mim, por exemplo, e ele vai gerar aquela estrutura aqui para mim. Mas, como eu não sou contente com isso, o que a minha empresa ou eu faço? Agora, eu não fico mais também dando esse comando, Wesley. O que eu faço é eu dou um git clone do meu projeto base, do meu projeto X, do meu template.

**[02:37]** E aí, quando eu faço isso, o que acontece? Eu tenho todos esses arquivos aqui, mas customizados da forma como eu gostaria. Isso é ótimo, e eu acredito que você já deva trabalhar aqui dessa forma. Por outro lado, novamente, mesmo que você trabalhe da forma mais customizada possível, Ainda assim, você pode ter mudanças no seu projeto. Ou ainda assim, dependendo do projeto, você quer autenticação. Dependendo do projeto, você quer um ARM. Dependendo do projeto, eu não quero dessa forma. Dependendo desse projeto, eu quero testar de um jeito. Por exemplo, se é um projeto back-end, eu não vou precisar de testes de UI. É um projeto front-end só, eu vou precisar de testes de UI. Então, se você começa a perceber, ainda assim, eu tenho variações e eu posso utilizar o quê?

**[03:28]** Uma skill, tá? E a gente já falou bastante sobre skill. O que ela pode fazer? Uma skill pode... Deixa eu só juntar esse cara aqui pra ficar melhor pra gente olhar. O que uma skill pode fazer? Deixa eu apagar esse cara aqui. A skill, ela simplesmente pode abranger... Deixa eu jogar esse cara aqui pra trás. Send to Back. E eu vou mudar essa cor aqui. Vamos imaginar que a skill vai fazer o seguinte, ela vai utilizar esse meu git clone, ou ela vai gerar um create-next-app aqui pra mim, não interessa, mas o que vai acontecer? Essa skill vai chamar e usar esses comandos, mas ao mesmo tempo, o que ela vai fazer? Ela pode fazer toda a parte de customização, desse seu projeto para ele sair um pouco mais organizado da forma como você quer e precisa, mas, ao mesmo tempo, ela cria aquela base para ir a conseguir trabalhar. Certo? Então, essa skill vai fazer com que eu tenha tudo o que eu preciso customizado de uma forma muito mais, sei lá, como se fosse um tutorial ou um next, um wizard, né, pra eu sair criando da forma como eu quero. Mas, além disso, ela já traz, né, eu pronto para uso daquela aplicação trabalhando com o IA. E isso eu vou mostrar para vocês agora aqui no próximo vídeo porque vai ficar muito mais fácil de explicar e que vocês consigam ver isso na prática. Fechou? Então vamos nessa aqui no próximo vídeo porque a gente começa a colocar mais a mão na massa e aí começa a fazer mais sentido.

---

← [O problema do Hello World](../m05-projetos-green-field/fc08-m05-a03-o-problema-do-hello-world.md) · [Fazendo o bootstrap de um projeto](../m05-projetos-green-field/fc08-m05-a05-fazendo-o-bootstrap-de-um-projeto.md) →
