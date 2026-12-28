---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 2
titulo: "TDD e usecase de criação do castmember"
duracao: "08:31"
status: transcrita
conteudo_id: 8064
video_id: "b89a5880-c5a0-4981-b2c7-9acb7ea6d797"
temas: []
---

# TDD e usecase de criação do castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [TDD no usecase de castmember](../m16-use-cases-cast-members/f338-m16-a01-tdd-no-usecase-de-castmember.md) · [TDD no usecase de criação do castmember part 2](../m16-use-cases-cast-members/f338-m16-a03-tdd-no-usecase-de-criacao-do-castmember-part-2.md) →

## Transcrição

**[00:00]** E o que nós vamos fazer agora é criar justamente o nosso GTO de entrada e de saída. Então, eu vou definir através do teste esse GTO. Importar aqui primarmente o nosso GTO. Use Case. O GTO vai pra dentro de Core. Core. E também vamos pôr os outros GTOs. Dentro de Use Case. Aí dentro de Use Case. Deixa eu aproveitar e colocar o restritor e definir o mesmo. Então, coloco dentro de Instructors. Core. Use Case. A gente separou aqui dentro de GTO. Obviamente, porque já está jogado GTO dentro do próprio módulo de Use Case. O que importa aqui não é a organização dos diretórios e pastas, etc. Isso que é o mais relevante. O que importa mesmo quando a gente trabalha com arquitetura limpa é como você lida com cada coisa. Já está tudo no mesmo arquivo ali, ou seja, no mesmo diretório.

**[00:45]** Mas o que importa realmente é como uma classe comunica com a outra. Como uma autoriza a outra. Isso sim que é arquitetura limpa. Isso sim que é organização arquitetural. Isso sim que é respeitar limites arquiteturais. As questões de pastas, diretórios... Às vezes você quer trabalhar com questões de módulos, mais ou menos como tem ali no próprio Zend, como você trabalha no próprio NestJS. A gente poderia criar aqui os... Por exemplo, criaria... dentro de Core aqui. Category. Genre. E, no caso, Cast Member. Aí jogaria Use Case dentro de cada diretório. Mas, enfim, o importante é saber exatamente como a gente está lidando aqui. Não está ficando dentro de Namespace. Não está ficando dentro de Core. Use Case. DTO. E aqui dentro vamos criar um Cast Member. E dentro de Cast Member nós vamos ter um Crate.

**[01:33]** Deixa eu só ver o nome que a gente colocou os outros para seguir a mesma linha. DTO. Vou pegar o de Genre. Ah, tá. A gente colocou dentro de Cast Member. Crate. Dentro de Crate. O de entrada e o de saída. Aí eu coloquei o nome de... só para seguir a mesma linha de raciocínio. Então, a gente está de Genre. Eu coloco Cast Member. Perfeito. Só que não é realmente porque esse cara não existe. Nós vamos crê-lo agora. Nosso Cast Member Input Show. Cast Member Crate Input Show. Então, aqui ó. Vindo agora dentro da implementação.

**[02:20]** O nome de DTO. Vou criar aqui um novo diretório. Novo arquivo. Nome de DTO. Cast Member. Vou criar outro diretório chamado Crate. E aqui eu coloco o nosso Crate Input DTO. O namespace posso cobrir aqui do nosso próprio teste. Namespace Acquire. Use Case. Cast Member. Crate. Perfeito. E o nome da classe é Cast Member Crate Input DTO. E para criar um novo DTO, o que a gente vai ter aqui? Eu vou ter...

**[03:05]** Um constructor. Eu vou receber o nome, que vai ser um string. E... Eu vou ter também... Um inteiro, que é justamente aquele tipo. Então, eu vou ter um inteiro, que vai ser um string. E... Eu vou ter também... Um inteiro, que é justamente aquele tipo. Eu poderia trabalhar com o tipo aqui no DTO, mas não faz tanto sentido. Eu posso receber um inteiro aqui. E se eu tentar mostrar o use case para colocar um tipo em vaga, aí já vai gerar um exception. Porque a gente está trabalhando justamente com o menu. Neste tipo aqui... Vou editar.

**[03:50]** Type. Apenas isso. Cast Member Crate. Vai ter que ativar no RFI. Ah tá. Porque vem de namespace. Vou dar um comprovar aqui. Hoje é o meu namespace. Meu teste. E... O que eu vou ter de cast member? Digito aqui. Importei certinho. Está abrindo. Ok.

**[04:36]** Então, já tem o meu DTO de entrada. Se eu rodo aqui, não vai ter nenhum erro, porque importei certinho. Beleza. Então, eu vou falar que neste nosso... Execute aqui. Eu preciso ter um DTO. Então, eu vou marcar o nosso DTO. Mostras. DTO. Recebe. Marker. Aí eu passo o nosso DTO. E ele espera dois parâmetros. Que é justamente... Um name. E um inteiro. Que é justamente o tipo. Que é o ator ou o diretor. Eu passo... Esse cara aqui é o nosso Execute. Beleza. Agora eu tenho que vir no Execute. Aqui. E falar que no construtor, ou seja, no Execute, a gente vai receber o nosso DTO de entrada.

**[05:24]** Que é o nosso... Vamos dar DTO aqui. Cast Member. Create Input DTO. Importa aqui. Marquei de Input. E beleza. Agora eu vou criar o nosso DTO de saída também. É o nosso... Off. Temos o Output DTO. De repente eu vou usar o nosso... Uma seção real. Porque eu vou verificar agora se esse response aqui, ó. O response. Ele me retorna...

**[06:12]** Aquele DTO de saída. Então eu vou verificar aqui, ó. Se está certo. Instance. Off. O que é que é esperar? O nosso DTO de saída. Vou pegar a classe do DTO de saída. Que ainda não existe. Vamos criar ela. E o VerifxResponse é uma instância disso. Nossa roda agora. Não vai passar por dois motivos. O primeiro é que não existe essa classe. Eu vou criar ela aqui. E o segundo motivo de não passar é justamente porque não é uma instância ainda. O que a gente vai fazer agora para passar. Então vamos criar aqui esse novo DTO. Vamos ver aqui dentro do DTO. Tente Cast Member. Tá certinho.

**[06:57]** Então ctrl-ctrl-s. Salvei ele agora com o nome de Cast Member. Output. DTO. E o meu VSCode está ocupando aquele diretório. Crate. Mas você já está podendo ver aqui, ó. Que está bem certinho. Então o que é que eu vou retornar? Eu sempre vou retornar uma string com o id. Retornar a string com o name. Vou retornar o tipo. Que vai ser um tipo. Posso retornar o inteiro mesmo. Beleza. E vou retornar também a data. Esse string é o nosso createAt. Então eu sempre vou ter essas informações. Eu sempre retorno isso daqui. Perfeito. Então o nosso output. O output agora está perfeito.

**[07:48]** E o meu DTO. O nosso output agora está perfeito. Se eu rodo agora o nosso teste. Não vai passar justamente porque o nosso executor não está retornando esse tipo. Passou a roda aqui. Não passou. Perfeito. Mas se eu ver aqui agora. Eu tenho que retornar um DTO de saída. E que eu retorno. E eu tenho que passar essas informações. No caso é o id, name, etc. Agora vai dar erro justamente porque eu preciso passar aqui os parâmetros. Mas agora que já entra a questão de implementação. Essa implementação eu vou testar na próxima aula.

---

← [TDD no usecase de castmember](../m16-use-cases-cast-members/f338-m16-a01-tdd-no-usecase-de-castmember.md) · [TDD no usecase de criação do castmember part 2](../m16-use-cases-cast-members/f338-m16-a03-tdd-no-usecase-de-criacao-do-castmember-part-2.md) →
