---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "C4 Model"
aula: 3
titulo: "Instalando PlantUML no VSCode"
duracao: "07:01"
status: transcrita
conteudo_id: 9387
video_id: "246f2c18-c51a-4e2b-8d6a-d6a177a825ea"
temas: []
---

# Instalando PlantUML no VSCode

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [C4 Model](f324-m07-c4-model.md)

← [Entendendo os 4 níveis](../m07-c4-model/f324-m07-a02-entendendo-os-4-niveis.md) · [graphviz](../m07-c4-model/f324-m07-a04-graphviz.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de a gente colocar a mão na massa e você entender melhor como que nós vamos poder iniciar nossa jornada aí com o diagrama C4, trabalhar com o C4 módulo. E para que a gente possa gerar aqueles diagramas, a gente vai fazer isso digitando o código. E esse código é uma linguagem aqui que a gente chama de Plant UML, ou Plant UML. Então se você for aqui no seu VSCode, clica aqui, digita Plant UML e dá um install. Você fazendo isso, você já fez aí 90% do que você precisa para trabalhar com esse processo. E o porquê 90%? Porque é o seguinte, para que a gente consiga fazer a geração do gráfico, nós precisamos de duas coisas.

**[00:53]** Uma outra coisa é o Java, pelo menos o Java 8 instalado. Então se você não tem Java no seu computador, meu amigo ou minha amiga, vai no java.com, download Java, instala e esse problema está resolvido. E o outro problema, a outra coisa que você tem que instalar é essa lib chamada de Graphics. Essa lib aqui, ela é a lib que consegue fazer aquela monte de junção ninja ali que os caras conseguem trabalhar. Entrando aqui no site, você vai na parte de download e faz a instalação. No caso de Linux, sudo apt-get install, ou com o Yarn, ou com o Debian, que é apt também, etc.

**[01:46]** Para Windows você faz a instalação normal e para Mac, o Mac eu utilizo o homebrew, então você digita brew install graphics. Uma observação para você não se assustar, demora pra caramba a instalação desse cara, pelo menos no Mac. Até hoje eu só instalei isso no Mac, eu uso o Mac, sou usuário de Mac, e quando eu dei um install aqui, nossa, parecia que eu podia tomar 10 cafés e não ficava pronto ainda. Tem bastante dependência que esse cara puxa, mas de uma forma ou de outra, você tendo Java instalado e esse cara aqui instalado, nós estamos prontos para trabalhar com o Plain2ML.

**[02:32]** Como que nós podemos saber se essa parada está funcionando? O que nós vamos fazer aqui é o seguinte, eu vou criar um arquivo aqui chamado de teste.puml, que é o Plain2ML, e aqui dentro do Plain2ML, a gente vai colocar assim, arroba startuml, e no final desse cara aqui, você vai colocar, adivinha, enduml, e aqui em cima, a gente vai chamar alguns caras que são bem interessantes, que a gente vai utilizar, vamos dizer como se fossem plugins, e esse cara aqui é esse endereço, e eu já vou falar pra vocês da onde que esse cara vem, mas basicamente é uma lib, que ele já vai incluir para que nós possamos escrever somente o restante das coisas aqui.

**[03:37]** Então vamos imaginar que eu vou digitar aqui, por exemplo, um system, que eu vou chamar system system system, aqui vai ser o nome, como se fosse um identificador, um ID, aqui é o título, e aqui é meio como se fosse descrição, basicamente é isso que rola. E aí, como que eu vejo o bendito do diagrama? Você vai dar um ctrl, ou um command se você estiver no Mac, shift p, e aí você digita aqui o Plain2ML, e aí ele vai mostrar uma opção ali para você, chamado de preview current diagram, e então se você dá um enter, ele vai abrir aqui do lado o diagrama que você acabou de criar.

**[04:28]** E apareceu aqui, falando que é um tipo de sistema, aqui o nome do sistema, e aqui a descrição do sistema que a gente queria. Se você conseguiu fazer isso, ótimo, está tudo funcionando, estamos bem pra caramba aqui. Essa URL eu também tenho que deixar aí embaixo para você conseguir acessar, mas eu acredito que se você for no Google, vamos lá, Plain2ML, GitHub, você vai cair aqui no próprio site daquela standard library, que é exatamente esse conjunto aqui, desse repositório.

**[05:14]** E aqui basicamente, galera, ele vai mostrar todos os elementos e as documentações e as possibilidades que você tem para trabalhar com Plain2ML, trabalhando com o diagrama C4. Então aqui tem todos os detalhes, ah Wesley, eu não sei se eu entendi isso aqui, cara, a documentação está aqui, de forma geral. Então assim, tem bastante coisa interessante, tem como você colocar ícone, deixar bonitinho, tem bastante coisa interessante, mas no final do dia, galera, o mais importante de tudo não são os íconezinhos, mas sim o que representa cada pedaço ali pra gente, legal? Então está aqui o que a gente tem de documentação para que você possa, no dia a dia, trabalhar ali com o Plain2ML.

**[06:07]** Eu não sei se você percebeu aqui, mas ele tem aqui, Context, Container Component, se eu for em Context aqui, ele vai trazer todo o código para a gente conseguir trabalhar com Context. Então você dá um raw aqui no GitHub, tá vendo? E ele pega essa URL, e essa URL aqui, essa URL que você pode estar colocando aqui como Include, entendeu? É basicamente essa pegada aqui. Aqui está no Context, aquela hora eu estava com Container, o Context e o Container basicamente os elementos não mudam muito, então vai dar basicamente a mesma coisa aqui pra gente, tá? Galera, basicamente é isso, se você tem isso rodando já no seu computador, se prepare porque agora a gente vai começar a falar do nosso sistema.

**[07:00]** Abraços!

---

← [Entendendo os 4 níveis](../m07-c4-model/f324-m07-a02-entendendo-os-4-niveis.md) · [graphviz](../m07-c4-model/f324-m07-a04-graphviz.md) →
