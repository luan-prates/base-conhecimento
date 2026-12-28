---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Modularizando"
aula: 4
titulo: "Subdomínio de Hóspedes"
duracao: "05:17"
status: transcrita
conteudo_id: 16802
video_id: "5929fe52-76e1-40f8-8cc7-d7292a1540b7"
temas: []
---

# Subdomínio de Hóspedes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Modularizando](f422-m04-modularizando.md)

← [Subdomínio de Pagamentos](../m04-modularizando/f422-m04-a03-subdominio-de-pagamentos.md) · [Subdomínio de Reservas](../m04-modularizando/f422-m04-a05-subdominio-de-reservas.md) →

## Transcrição

**[00:00]** Pessoal, agora aqui dentro do nosso monolito nós temos ainda dois subdomínios. Nós temos hóspedes e temos reservas. Nós vamos agora separar esses dois subdomínios, tá? Mas nós temos uma particularidade. Se nós observarmos aqui o nosso diagrama, que eu já mostrei para vocês, nós temos a entidade GuestInfo dentro do contexto de reservas, mas nós temos também a entidade Guest dentro do contexto de hóspedes. Eu já expliquei também para vocês que essas duas entidades, que essas duas classes, elas modelam na verdade a mesma entidade no mundo real. Nós temos aqui dentro de reservas somente o ID, o e-mail e o nome completo. Porque dentro de reservas, o que me interessa é saber se aquele hóspede de fato existe.

**[00:48]** E nós queremos ter o e-mail e o nome completo também, porque nós no futuro iremos enviar notificações para o hóspede quando ele, por exemplo, finalizar sua reserva, tá? É por isso que nós temos essas informações. Porém, nós gerenciamos... todos os aspectos relacionados ao hóspede dentro do contexto de hóspedes, tá? E por isso que aqui, por exemplo, nós vamos ter mais informações. Nós temos o primeiro nome, o último nome e nós poderíamos ter muitas outras informações, documentos e assim por diante, tá? Então, nós estamos apontando para a mesma entidade no mundo real, porém em cada contexto nós temos algumas ações que são específicas daquele contexto, tá? Portanto, nós vamos precisar agora ter duas classes nesses dois projetos diferentes, porém que num primeiro momento vão ler as mesmas informações do banco de dados, vão ler a mesma tabela, beleza? Então isso vai dar um pouquinho mais de trabalho para nós refatorarmos, para nós ajustarmos, por isso que eu preciso que você preste bastante atenção. Então vamos lá, nós vamos começar primeiro trabalhando no projeto de...

**[01:57]** de hóspedes, tá? Eu já criei esse projeto de hóspedes, eu já criei essas duas pastas aqui, entidades e repositórios. E o projeto monolito, ele na verdade vai acabar sendo o projeto do contexto de reservas, tá? O que ficar aqui será toda a parte de reservas, depois nós vamos simplesmente mover esse projeto para dentro da pasta Reservations e fazer a alteração no nome do projeto, tá? Vamos lá, primeiro eu vou começar aqui movendo o Gash para dentro de Entities e eu vou mover também o igash repository para dentro de repositórios. Na verdade, não mover, eu estou simplesmente copiando. Bom, eu vou agora fazer o seguinte. Eu vou alterar aqui dentro do monolito, que será o nosso contexto de reservas. Eu vou alterar este gash para gash info, para ficar igual está lá no diagrama de forma temporária. Depois nós vamos alterar aqui, nós vamos mover ou nós vamos renomear para gash novamente. Então, eu vou colocar aqui info, vou renomear somente o nome do arquivo e vou renomear também o nome da classe, tá? Porém sem refatorar. Então no momento em que nós fazermos esse ajuste aqui dentro, nós veremos que nós teremos alguns erros, tá? Beleza? Gash info. E agora aqui nos outros projetos nós vamos ter um problema.

**[03:15]** Aqui dentro de Gash Repository, eu vou simplesmente... Primeiro eu vou alterar o nome, então deixa eu alterar aqui para... Gash... Ou melhor, para iRepository. Ou iReservation Gash Repository. Beleza. Vou alterar também o nome da classe, tá? Para a gente não ter confusão. Então, nós temos aqui esses repositórios nos dois projetos. E aqui agora nós teremos um... GestInfo, tá? GestInfo aqui e GestInfo aqui. Beleza. Mas agora nós temos um erro aqui na nossa camada de aplicação e também na nossa camada de infraestrutura, mas nós conseguimos corrigir isso de uma forma bem simples. Basta nós aqui agora em Application referenciarmos o nosso GestDomain. Então vamos referenciar aqui e agora nós supostamente não teremos mais nenhum problema.

**[04:09]** Perfeito, não temos esses erros aqui. E como os outros projetos se referenciam a esse projeto de aplicação, nós também corrigimos os erros nos demais projetos. Nós vamos executar os nossos testes somente para verificar se a nossa aplicação continua funcionando. Beleza, tudo continuou funcionando. Porém, se nós observarmos aqui dentro do nosso monolito, do contexto de reservas, nós veremos que essa classe aqui acaba que ela não é utilizada em lugar nenhum. Na verdade, ela é utilizada somente dentro da própria classe e no repositório. Porém, esse repositório também não é utilizado em lugar nenhum. Nós observamos aqui que não há nenhuma referência a esse repositório. Isso porque nós precisamos agora trabalhar nesse contexto de reservas, tá? Se nós observarmos aqui, por exemplo, a aplicação, o use case de reserva, na verdade, ele está apontando aqui, dentro de Create Reservation, para o repositório que pertence ao contexto de hóspedes. Então, nós precisamos ajustar. Agora, aqui dentro de reservas, nós podemos apontar somente para o módulo de reservas, tá? Mas nós faremos isso na nossa próxima aula.

---

← [Subdomínio de Pagamentos](../m04-modularizando/f422-m04-a03-subdominio-de-pagamentos.md) · [Subdomínio de Reservas](../m04-modularizando/f422-m04-a05-subdominio-de-reservas.md) →
