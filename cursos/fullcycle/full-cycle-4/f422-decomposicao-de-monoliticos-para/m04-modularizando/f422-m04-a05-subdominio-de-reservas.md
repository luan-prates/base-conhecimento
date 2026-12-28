---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Modularizando"
aula: 5
titulo: "Subdomínio de Reservas"
duracao: "07:02"
status: transcrita
conteudo_id: 16803
video_id: "816969c8-025a-424d-958f-72c9fc9c151d"
temas: []
---

# Subdomínio de Reservas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Modularizando](f422-m04-modularizando.md)

← [Subdomínio de Hóspedes](../m04-modularizando/f422-m04-a04-subdominio-de-hospedes.md) · [Camada de Aplicação - Catálogo](../m04-modularizando/f422-m04-a06-camada-de-aplicacao-catalogo.md) →

## Transcrição

**[00:00]** Bom, pessoal, para nós agora finalizarmos a modularização na camada de domínio da nossa aplicação, basta nós fazermos os ajustes aqui no modelo do subdomínio de reservas, tá? Bom, eu já fiz alguns ajustes aqui antes que foram os seguintes. Eu movi o projeto de domínio que estava dentro de source, que representava o modelo do domínio do nosso monolito. Eu movi ele agora para dentro da pasta Reservations aqui dentro de Modules, porque agora o que nós tínhamos naquele projeto era de fato somente o subdomínio do contexto de reservas. E eu também fiz o ajuste do nome do projeto, claro. Então, agora nós temos aqui FC4 até Reservation, Reservations, Domain. Mas observe que as classes não foram alteradas. Aqui em Guest Info nós temos as mesmas quatro referências, duas referências internas aqui, internas à própria classe, e outras duas referências na interface do repositório. Aqui no nosso repositório, nós temos aqui também o mesmo repositório sem nenhuma referência. Nós vamos fazer os ajustes agora aqui em Guest Info, porque nós não estamos interessados dentro desse contexto, no primeiro nome e no último nome do nosso hóspede. Nós não estamos interessados também em criar um novo hóspede. Então, esse create aqui já não faz mais sentido para nós. Vamos remover. Agora nós temos somente um nome completo. Eu vou colocar aqui um get e um set privado, como nós temos para e-mail. E agora aqui nós vamos receber somente um name. Então, vamos colocar aqui full name, beleza.

**[01:39]** E nós teremos aqui a atribuição desse full name. Temos agora, então, a nossa entidade já ajustada. Agora, aqui dentro do nosso repositório, nós também não vamos precisar de criar um novo hóspede, porque a criação de um hóspede vai acontecer somente dentro do contexto de hóspedes. Então, nós teremos aqui somente o getById async. Bom, agora nós precisamos primeiro ajustar a nossa camada de aplicação. Deixa eu cancelar aqui. Vamos até a camada de aplicação. Precisamos garantir que o nosso módulo está importado e está importado. Eu já fiz a importação aqui do módulo de reservas. Beleza. Agora, aqui dentro do use case de reservas, nós não podemos apontar para nenhum dos outros módulos que não sejam relacionados a Reservas. Então, nós temos aqui em Create Reservation que é alterar o nosso repositório. Nós estamos apontando para um repositório que está dentro de... Dentro de guests. Então, nós vamos remover aqui este... Este guest repository. E nós teremos Reservation Guest Repository. Eu vou chamar aqui somente de Guest Repository.

**[02:47]** E agora nós vamos fazer este ajuste. Na verdade, nós nem precisamos ajustar aqui, porque nós temos exatamente o mesmo método dentro desse repositório. Então, aqui, supostamente, tudo continua funcionando. Nós vamos agora implementar esse repositório. Nós não temos a implementação desse repositório, então nós precisamos aqui, em infraestrutura, de criar um novo repositório. Eu vou chamar de... reservation, guest, repository, só para nós diferenciarmos uma coisa da outra. Aqui eu vou implementar reservation, guest, repository. Vou implementar aqui o getById. Vamos colocar aqui somente um async. A lógica é a mesma que nós temos aqui dentro do contexto de hóspedes, tá? Então, eu vou, na verdade, copiar esse trecho aqui. E agora eu vou obter o meu guest. Então, Guest, beleza. Eu preciso de um contexto, né? Não posso esquecer do contexto aqui. Então, hotel db context, context, vamos importar as referências, beleza. E agora nós vamos precisar criar uma nova instância, né? Se o guest for igual a nulo, nós vamos se tornar nulo. Caso contrário, nós criamos uma nova instância de guest info, porém agora passando full name.

**[04:06]** Então observe que o nosso repositório acaba que ele é... Ele está acoplado com dois módulos distintos, dois módulos diferentes, porém nós vamos ajustar isso no futuro. Por enquanto nós não estamos preocupados em fazer a segregação, a separação dentro da camada de infraestrutura. Bom, nós precisamos também de adicionar aqui esse carinha dentro das configurações de injeção de dependências. Eu vou, neste momento, somente... Na verdade, eu vou deixar assim mesmo. Eu vou agora só colocar aqui, criar uma cópia e colocar reservation-gash-repository e aqui reservation-gash-repository. Beleza. Agora vamos verificar se nós temos algum erro aqui, alguma coisa apontada pela nossa IDE. Aparentemente não. Nós vamos executar os nossos testes para verificar se tudo continua funcionando.

**[05:04]** Bom, os testes foram executados com sucesso. Agora nós vamos verificar uma coisa aqui em gashes, que eu imagino que eu tenha esquecido, tá? Se nós olharmos aqui o repositório de gashes, nós veremos que nós temos este método getById. Porém, nós não precisamos dele dentro desse contexto. Então, basta nós removermos, tá? Então, eu vou remover aqui. E eu posso navegar, inclusive, até a implementação do repositório e remover essa implementação. Nós já não temos mais nenhuma referência para essa implementação. Então, observe que quando nós temos essas entidades, que elas acontecem em dois contextos distintos, nós às vezes vamos ter um pouco mais de trabalho, porque no primeiro momento nós vamos precisar compartilhar o banco de dados. Quando nós compartilhamos o banco de dados, acaba que nós temos um certo acoplamento ali na camada de infraestrutura, o que faz com que a gente tenha que fazer alguns mapeamentos, fazer alguns ajustes, porém, nada muito complexo, tá? E observe que aqui agora no nosso domínio, nós temos total independência entre os módulos. Dentro de catálogo, nós não temos aqui nenhuma referência para nenhum dos outros módulos. Dentro de gash, a mesma coisa. Nós temos somente uma referência para o projeto compartilhado, que depois nós vamos ainda ajustar. Aqui dentro de pagamentos, a mesma coisa. E aqui dentro de reservas, novamente a mesma coisa. E com isso nós temos já um certo ganho, né, porque agora os times dentro de cada um dos contextos conseguem trabalhar dentro dos seus respectivos domínios sem precisarem se preocupar com os domínios dos outros contextos, né, com os outros subdomínios e com isso nós já temos aí uma certa vantagem e sem muita complicação.

**[06:50]** sem nova infraestrutura, sem ter que provisionar novos recursos, sem ter que trabalhar com múltiplos bancos de dados. Então, essa modularização é realmente algo interessante.

---

← [Subdomínio de Hóspedes](../m04-modularizando/f422-m04-a04-subdominio-de-hospedes.md) · [Camada de Aplicação - Catálogo](../m04-modularizando/f422-m04-a06-camada-de-aplicacao-catalogo.md) →
