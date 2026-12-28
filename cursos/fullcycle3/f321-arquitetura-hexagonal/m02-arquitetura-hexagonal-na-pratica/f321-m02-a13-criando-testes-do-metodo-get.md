---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 13
titulo: "Criando testes do método Get"
duracao: "09:07"
status: transcrita
conteudo_id: 7005
video_id: "571efe80-c635-43be-81ef-a66d0f427f53"
temas: []
---

# Criando testes do método Get

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Preparando testes de banco de dados](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a12-preparando-testes-de-banco-de-dados.md) · [Implementando método Save](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a14-implementando-metodo-save.md) →

## Transcrição

**[00:00]** bom pessoal vamos continuar agora aqui porque essa parada está muito bacana o que a gente vai fazer simplesmente a gente vai querer fazer o nosso teste pra gente conseguir utilizar todo o nosso processo então o que eu vou fazer eu vou criar o nosso primeiro teste que é pra testar esse nosso get aqui tá e você vai perceber que agora a gente não está testando mais necessariamente unidade não a gente já está testando algo que vai conectar com o banco de dados e tudo mais então eu vou colocar o seguinte, func testproductdb get ok olha que legal ele já pega essa parada aqui pra gente e uma das coisas que eu vou querer sem dúvidas aqui no meu teste é eu conseguir usar o testify aqui pra simplesmente me ajudar aqui com os meus requires e todas aquelas coisas ali que você já deve ter se ligado que ajuda bastante aqui agora vou colocar o seguinte eu vou executar meu setup para ele criar o banco de dados para ele criar a tabela uma das coisas que eu não posso esquecer isso é importante tá galera é o defer o que é o defer? o defer é um statement que a gente tem no go que ele faz com que aquela aquela função que a gente vai passar aqui que nesse caso o db.close ele seja postergado o que isso significa? significa que tudo que vai rodar tudo que tem nessa função e por último ele roda esse então ele espera todo mundo terminar pra daí ele acabar então isso ajuda demais aqui pra gente trabalhar legal e agora eu vou criar aqui o nosso product db dois pontos igual a db.newProductdb

**[01:48]** e eu preciso criar esse nosso método aqui pra gente vamos criar essa função aqui porque ela nos ajuda a gente conseguir trabalhar com esse cara aqui maravilha então vamos lá criar o nosso new product db vamos lá funk new product db onde esse cara vai receber um db que é um sql.db e vai nos retornar um conteúdo aqui de product db aqui pra gente então vamos lá return product db onde esse cara recebe db e o db que vai entrar aqui maravilha show de bola vamos aqui ao nosso aí eu fechei o nosso teste vamos lá no nosso teste agora aqui tá então deixa eu colocar aqui pra ele importar new product db onde a gente vai passar o nosso db aqui pra gente e vai tá tudo certo eu não gostei dessa importação que ele está fazendo aqui que eu vou pedir ok mas vamos lá vamos lá qualquer coisa a gente altera o Wesley isso aqui é o Wesley pensando alto na realidade eu vou fazer o seguinte galera eu quero testar essa função esse esse nosso método aqui esse nosso conjunto de testes de fora do nosso pacote tá pra isso eu vou colocar aqui o db on the line test então quer dizer que está num outro pacote agora e pra eu ter acesso ao db eu

**[03:31]** vou precisar realmente colocar o db aqui pra gente tá porque que isso vai nos ajudar porque a gente tem uma visão de fora da classe tá e quando a gente tiver uma visão de fora da classe não vai ter acesso inclusive aos métodos internos dela porque eu não quero testar eles eu quero testar aqui nosso caso nosso resultado final beleza então assim pra mim fica melhor eu acho que vai ficar melhor a gente agora o que eu vou fazer eu vou colocar a produt virgula error dois pontos igual a produt db ponto get e aqui eu vou colocar o nosso querido abc legal se nós tivermos algum erro e que vai acontecer na realidade nada não vou testar o erro assim né eu vou testar o erro de require.new e o nosso erro agora aqui ele tem que ser em branco ele não pode retornar erro porque ele tem que realmente trazer o registro aqui pra gente e agora eu vou ter que querer fazer o seguinte vou dar um require.equal onde a gente tem o t aí ele tem que esperar um produt test aqui pra gente é produt test mesmo que a gente criou produt test maravilha a e pra isso a gente tem que a gente está esperando um produt test e no nosso produt test a gente vai pegar aqui então o nosso produt ponto get name show de bola

**[05:12]** maravilha então agora a gente tem um produt get name e eu vou fazer a mesma coisa aqui eu vou pegar e vou colocar o nosso expected tá que é o nosso produt.price então vou colocar aqui 0.0 para dizer que ele é um float eu vou colocar aqui produt.getprice aqui pra gente e aqui no final da nossa história eu quero testar o nosso disabled né então a gente vai colocar aqui disabled e aqui é um get status get status aqui pra gente show de bola meu povo agora que a gente tem esse teste aqui a gente consegue fazer essa verificação porque a gente vai testar ele criando um objeto fazendo a busca no banco de dados né e pegando o resultado vamos ver se esse cara realmente funciona no final das contas eu vou dar aqui um run test vamos lá tá devagar em, tá aqui compiling, tá vendo, vamos lá vamos lá vamos lá a ele tá fazendo o download do psicolite 3 aqui dessa versão aqui na vamos lá vamos rodar de novo nosso teste aqui

**[06:55]** vamos lá ainda ele tá como compiling eu não sei o porquê que ele está como compiling nosso camarada aqui mas vamos aguardar enquanto isso meu povo acho que é um bug momentâneo aqui da nossa ideia tá de qualquer forma o que eu posso fazer se eu quiser testar eu posso chegar aqui eu posso rodar um teste ele vai baixar aqui os nossos caras opa rodou agora rodou o nosso teste né agora sim foi nosso teste aqui vamos aqui vamos aqui voltar a nossa ideia ele deu um erro aqui pra gente vamos ver qual que é o erro ele está falando que o float ele está esperando 0.00 e retornou um float 64 de 0 então galera esse meu 0.00 foi besteira minha vamos rodar aqui novamente o nosso teste e ele estava esperando um float 64 e lá é a GetPrice eu estava esperando realmente um float 64 é isso mesmo e pra ser um float 64 é só colocar um 0.00 sem estar como string né doutor Wesley e agora sim passou show de bola galera então temos o nosso primeiro teste aqui passando né com alguns percalços mas faz parte né até bom que vocês vejam essas coisas acontecendo aqui aquele teste aqui falhou naquela hora

**[08:39]** vamos rodar de novo aqui em geral está todos os testes passando agora que nesse momento aqui pra gente passou maravilha então no próximo vídeo a gente vai implementar o que o método de save que a gente precisa e nesse método de save a gente também vai ter que fazer a parada de testar aqui também pra gente maravilha então até o nosso próximo vídeo

---

← [Preparando testes de banco de dados](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a12-preparando-testes-de-banco-de-dados.md) · [Implementando método Save](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a14-implementando-metodo-save.md) →
