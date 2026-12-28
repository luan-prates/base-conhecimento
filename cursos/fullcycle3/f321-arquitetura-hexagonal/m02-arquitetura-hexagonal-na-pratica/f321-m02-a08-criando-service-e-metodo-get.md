---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 8
titulo: "Criando service e método Get"
duracao: "04:40"
status: transcrita
conteudo_id: 6976
video_id: "11e4e5a7-1fdb-4009-8cb5-b6356947c2a3"
temas: []
---

# Criando service e método Get

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Definindo interfaces de serviços e persistência](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a07-definindo-interfaces-de-servicos-e-persistencia.md) · [Trabalhando com gomock e mockgen](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a09-trabalhando-com-gomock-e-mockgen.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Aqui no vídeo anterior a gente definiu a nossa interface do nosso service, legal? E a gente definiu a interface também para quando, como que a gente vai persistir esses dados no banco de dados, tá? Então, isso aqui é algo extremamente importante, por quê? Porque a gente está dentro de application, a nossa application ela não tem que conhecer o meu banco de dados, legal? Ela não tem que conhecer o meu mecanismo de persistência. Então, por isso que a gente está trabalhando focado em interfaces e a gente não está trabalhando focado em implementações concretas, legal? Então, nesse momento eu vou criar um novo arquivinho aqui pra gente chamado de product service e esse nosso product service ele vai fazer exatamente o que essa nossa interface manda, tá? Então, o que eu vou fazer? Eu vou criar aqui uma struct, estou viajando, type product service, é uma struct e agora eu vou colocar assim, persistence, legal? E eu vou falar que eu recebo um product persistent interface, ou seja, a gente vai trabalhar aqui com algo que a gente chama de injeção de dependência. Eu não vou fazer com que o meu service utilize uma persistência em específica, ela pode receber qualquer tipo de struct aqui, que implemente essa product interface, persistence interface, legal?

**[01:34]** Então, olha só que legal, isso vai nos ajudar demais pra gente trabalhar. Então, olha só que interessante, nós, para nós podermos implementar esse nosso service, o nosso product service interface, a gente precisa trabalhar com esses métodos aqui, get, create, enable e disable. Então, vamos começar a trabalhar com esse cara aqui. Então, eu vou fazer o seguinte, eu vou ter uma func, que é um s de service, product service, tá aqui, product service, e aqui eu vou dar um get, que recebe um id string e que retorna um product interface e retorna um erro aqui pra mim, legal? Agora, eu tenho que implementar esse meu service, como é que vai funcionar esse meu service? Esse meu service vai funcionar o seguinte, eu quero pegar meu product, ou um erro, e aí eu vou pegar um s.persistence, ou seja, eu estou acessando o meu mecanismo de persistência, eu não sei qual banco de dados, eu não sei como ele está fazendo isso, só estou sendo orientado à minha interface, e olha só, ponto get, e eu vou passar o meu id, e agora eu vou verificar o erro aqui, ou seja, se retornar algum erro, eu já vou retornar esse erro aqui pra mim, então eu vou retornar o product interface como new, e o erro que eu recebi, caso contrário, eu vou retornar o que? Eu vou retornar o meu product e o new como erro. Então galera, olha só que massa, eu não sei qual é o nosso banco de dados, eu não sei como ele vai pegar as informações,

**[03:17]** eu sei que tem um método get, que se eu chamar, ele vai trazer os dados do produto que eu preciso, e se ele retornar algum erro pra mim, eu reencaminho esse erro, caso não, eu retorno o produto que ele vai me dar aqui pra mim. Então olha que maravilha meu povo, a gente está trabalhando dessa forma, e agora o que eu vou fazer também, eu vou criar um arquivo chamado de product service test, pra gente testar essa parada, no final das contas a gente precisa testar o nosso código, então olha só que interessante que a gente vai fazer daqui a pouco. Pra esse vídeo não ficar muito grande, eu vou parar ele por aqui, porque no próximo vídeo a gente vai falar de testes de unidade, e o teste de unidade, ele testa o que? A unidade, ou seja, ele não depende de classes, de objetos externos, pra que isso aí possa ser testado. Então a gente vai trabalhar com esses testes de unidade, e você vai ver como que a gente vai fazer isso utilizando Golang. Legal? Então até o nosso próximo vídeo.

---

← [Definindo interfaces de serviços e persistência](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a07-definindo-interfaces-de-servicos-e-persistencia.md) · [Trabalhando com gomock e mockgen](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a09-trabalhando-com-gomock-e-mockgen.md) →
