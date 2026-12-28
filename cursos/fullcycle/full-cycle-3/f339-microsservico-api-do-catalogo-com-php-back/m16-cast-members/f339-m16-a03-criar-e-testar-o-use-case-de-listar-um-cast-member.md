---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Cast members"
aula: 3
titulo: "Criar e testar o use case de listar um cast member"
duracao: "09:57"
status: transcrita
conteudo_id: 11442
video_id: "5ac9d12a-6e50-4cec-b35d-c786a411774b"
temas: []
---

# Criar e testar o use case de listar um cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Cast members](f339-m16-cast-members.md)

← [Criar a entidade de cast members](../m16-cast-members/f339-m16-a02-criar-a-entidade-de-cast-members.md) · [Criar e testar o use case de listar vários cast members](../m16-cast-members/f339-m16-a04-criar-e-testar-o-use-case-de-listar-varios-cast.md) →

## Transcrição

**[00:00]** Então vamos continuar com a modelagem do nosso modelo de Casp Member, você já vê o que está faltando nele aqui. Então primeira coisa, eu vou dar uma olhada aqui em categoria só para a gente ver que não esqueceu nada, especialmente na parte de domínio. Ainda falta o repositório, vamos trouxer nesse cara aqui o repositório e joga esse repositório aqui para Casp Member. Dentro de Domain, joga aqui o repositório. Vou renomear esse cara para Casp Member. Vou copiar o nome da class, ou seja, o nome da interface. Então a gente tem o findAll que retorna, no caso, um Casp Member. Beleza? E o findAll que retorna um array com Casp Members. Pronto. Então a nossa interface está definida. Com isso, a gente pode agora ir lá para o nosso useCase, definir o nosso useCase. Começar pelos testes, obviamente.

**[01:03]** Vou definir aqui o que a gente fez. A gente tem a nossa interface que diz exatamente como o repositório vai retornar as nossas entidades. Então, feito. Então agora aqui para os nossos useCase é bem simples. Eu posso ir nos nossos testes. A gente tem aqui, dentro de Core, vamos começar a categoria. Só copiei aqui para ficar mais fácil. Dentro de Domain. Vamos ver se faltou algum, não faltou nada. Agora a gente vem para dentro de Application e aqui nós temos nossos useCase. Deixa eu copiar esse cara aqui, esse diretório. E aqui dentro. Aqui dentro de Casp Member, a gente vai criar aqui o nosso diretório chamado Domain, Application e dentro de Application eu dou um Ctrl V no useCase. Esse cara aqui eu vou chamar ele de Find. Primeiramente. Vamos começar a trabalhar por esse aqui, o mais simples. Mas eu já vou deixá-lo com o nome certo. Os dois aqui. Então, GetCaspMember.

**[02:10]** No plural, que retorna mais de um Casp Member. E vamos trabalhar, primeiramente, nesse carinha daqui. Vamos ver o que a gente tem aqui. Primeira coisa, vou dar um Ctrl H. Ctrl V Categories, a gente coloca CaspMember. Onde tiver Categories, não tem nenhum. Deixa eu ver se tem algum minúsculo. Tem alguns. Eu faço um Replace, CaspMember. Perfeito. Vamos ver o que a gente tem. A gente tem aqui o nosso GTOs, de entrada e saída. CaspMember, perfeito. CaspMember Postal Interface. E vamos focar, primeiramente, nesse carinha daqui. GetCaspMember. Ele é bem fácil esse cara aqui. A gente gera um UID. Aqui nos valores, como a gente está mocando aqui a nossa entidade, eu preciso passar, obrigatoriamente, o nome e esse carinha daqui, que é o nosso enum. Eu passo o nome. Tem que ser exatamente na ordem que está aqui. Deixa eu até deletar tudo aqui, para não confundir a gente. Fábrica a nossa entidade.

**[03:34]** Passo o nome, o nosso tipo. Segundo item é que eu vou, aqui. Primeiro passo é o diretor ou autor. Segundo item que eu vou marcar da nossa entidade é o nosso ID. A gente passa este ID. E, por último, o menos importante, a gente passa o nosso Date. O que eu tinha que passar no Date antes? Sobre aqui o nosso UnitTest desse cara aqui. Então, vamos pegar aqui o nosso Date. Vamos pegar o case UnitTest. Não cheguei a passar a data. Perfeito. Não vou passar a data não. Está no mesmo padrão. Beleza? Vamos passar pelas informações obrigatórias que eu preciso ter aqui. A gente já está trabalhando com o SPI, tudo mais, tudo certinho. Receive, ID, nosso QueryText. Beleza? E a gente está mocando o repositório.

**[04:42]** É tudo dando erro, porque essas classes não existem. Por exemplo, o nosso input de entrada não existe, o nosso UseCase também não existe. O teste em si, acredita certo, porque já tem todos os SPIs tudo certinho aqui, tudo bonitinho. São bem simples, na realidade. Então, agora o que eu vou fazer? Vamos criar estes GTOs, estes dois aqui, da CastMember, e vou criar também o nosso UseCase. Vamos criar estes dois lá no Core mesmo. Então, o teste, teoricamente, está certo. Então, vem aqui dentro de Categor, vou copiar aqui o Application, vou copiar esta Application inteira. Vem aqui dentro de CastMember, vem aqui e cola o nosso Application. Não estou fazendo nada aqui. Vem aqui dentro de Categor, vou copiar esta parte da Application. Vem aqui e dou um test. Perfeito. Então, aqui os GTOs. Vamos começar arrumando estes daqui. Os nomes, no InputCategor, que é InputCastMembers, renomeio o arquivo, renomeio a class. Vou daqui, namespace. Posso fechar este. Vamos para o próximo. No Categor eu coloco CastMember. Tente atenção nestes nomes, porque pode confundir depois. Depois a gente verifica o que é que eu tenho que passar realmente

**[06:26]** de valores. Especialmente saídas são mais importantes. A gente tem que um em um. A gente vai colocar CastMembers. Beleza? Depois eu valido aqui estes valores. Não esqueça este namespace, pode complicar muito. Perfeito. No Categor a gente coloca CastMember. Legal.

**[07:25]** Só para deixar esquisaradinho, para evitar erro, o que a gente vai fazer aqui? Vamos validar um por um. No InputEntry eu recebo um IDString. Perfeito. Neste daqui, um filtro também do tipo String. Perfeito. Posso fechar este. Mais estes de saída. Este aqui de saída, ele está ok também, porque aqui a gente retorna um dentro deste item de array. Um outro GTO com cada item, um outro GTO. Então este aqui é o que pega, o singular. Retorno um ID, um Name, um Created, o executivo não retorna. E este aqui também não. O que é que eu vou retornar aqui? O que é que a gente tem a mais? A gente tem, neste caso aqui, aquela opção do Type. Se eu retornar apenas um String, posso retornar apenas o valor. No caso ele é um Int. BridgeOn, Int do tipo Type. Perfeito.

**[08:18]** Retorno um ID, um Name, um Type e um Created. Eu recebo aqui o CastMember. E no CastMember eu passo um ID, aqui o Type. Eu pego aqui o próprio Type. E como ele é um Int, eu pego o VALUE. Perfeito. Está pronto o nosso GTOs. Agora o que é que eu vou fazer aqui? Agora eu vou criar o nosso UseCase. GTOs estão OK. Vem aqui o nosso UseCase. Vem neste GetCastMember. UseCase. Ela vai ficar um pouquinho grande, mas vale a pena.

**[09:08]** Eu nomeio aqui. E agora eu dou o nosso ContraH. Como a gente vê aqui até agora, eu nomeio para CastMember. Está tudo certo. InSpace está OK. Os GTOs estão OK. Nossa interface está OK. Injetando aqui o nosso interface. Perfeito. Aqui a gente está recebendo o nosso GTO de entrada. Retalhando o GTO de saída. Chamando o nosso FindOne. Está perfeito. O UseCase é bem simples mesmo. Eu roto este teste que provavelmente vai passar. Vou dar um Alt F aqui. Passou. Perfeito. Então o nosso UseCase aqui recupera um único CastMember. Está perfeito. Agora a gente vai criar o nosso teste e também o nosso UseCase para recuperar todos os CastMembers.

**[09:55]** É isso aí e bora continuar.

---

← [Criar a entidade de cast members](../m16-cast-members/f339-m16-a02-criar-a-entidade-de-cast-members.md) · [Criar e testar o use case de listar vários cast members](../m16-cast-members/f339-m16-a04-criar-e-testar-o-use-case-de-listar-varios-cast.md) →
