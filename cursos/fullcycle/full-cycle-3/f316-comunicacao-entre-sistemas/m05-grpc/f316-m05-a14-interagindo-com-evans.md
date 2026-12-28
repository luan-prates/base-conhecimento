---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 14
titulo: "Interagindo com evans"
duracao: "07:31"
status: transcrita
conteudo_id: 9944
video_id: "84f69f1b-290e-43c5-bc49-db43614b9e49"
temas: []
---

# Interagindo com evans

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Criando servidor gRPC](../m05-grpc/f316-m05-a13-criando-servidor-grpc.md) · [Criando categoryList no protofile](../m05-grpc/f316-m05-a15-criando-categorylist-no-protofile.md) →

## Transcrição

**[00:00]** Bom pessoal e agora que nós já interagimos, interagimos não, nós já criamos o nosso servidor gRPC, a gente vai falar sobre um client que é chamado de Evans, tá? Deixa eu mostrar esse cara aqui pra você. Evans gRPC client no Google e é esse repositório aqui, tá? O que esse cara faz? Ele é um programa, tá? Que foi feito em Go e ele nos possibilita interagirmos de uma forma bem simples com o servidor gRPC, tá? Como que você consegue fazer, legal? Basicamente você instala, se você estiver usando o Mac, você vai dar um brew, tap o repositório barra Evans e dá um install, você pode utilizar ele inclusive utilizando o docker, tá? Também dá pra fazer dessa forma ou você também pode fazer a instalação trabalhando com o go install, tá? Ele fala que não é recomendado porque ele está chamando sempre a última versão e você não está setando essa última versão, tá? De forma geral, galera, como é que eu instalei dessa forma? Mas o que você pode fazer é dar um go install mesmo, tá?

**[01:32]** O importante é você ter a versão acima de 1.16, a gente está na ponto, no momento desse vídeo, a gente está na 1.19, você não vai ter problema, tá? Então você dá um go install e você vai poder utilizar essa ferramenta aqui. Como que ela funciona, pessoal? Ela funciona da seguinte forma, ela roda aqui no Ripple mode, tá? Basicamente é onde você consegue interagir e nesse caso a gente vai fazer dessa seguinte forma, deixa eu só garantir que eu não estou rodando nenhum servidor, eu vou fazer o seguinte, eu vou dar um go run cmdgrpcserverman.go e ele vai subir o nosso servidor. Não funcionou porque eu tenho o SQLite o SQLite Tree, eu não coloquei aqui, eu vou colocar aqui o SQLite, go mod type, ele vai ter que criar o banco de dados, vai dar erro, tá galera? Nem criei o banco de dados aqui, mas se você olhar agora, tá? Deixa eu dar um atualizar, se você olhar o nosso banco de dados, o nosso banco de dados, se você analisar agora, você vai perceber que o nosso servidor está rodando. O que que eu vou fazer? Eu vou criar uma nova aba e vou colocar assim, Evans-Ripple, legal? Lembrando que para funcionar dessa forma, você tem que estar rodando na porta 50.0.51, senão você vai ter que especificar a porta passando, acho que é menos p, tá? Vou dar um enter e olha só que bacana, galera, você vai perceber que agora eu estou aqui no, como se fosse num console e ele já

**[03:19]** está trazendo aqui, falando que eu estou no service, categoria service, por quê? Porque eu só tenho um serviço, quando você tem vários, ele não traz nenhum e você tem que selecionar o serviço, colocando assim, service e ele já vai mostrar aqui para mim, categoria service, daí ele vai deixar esse serviço setado, tá? A gente vai fazer isso na prática e agora eu quero fazer uma chamada utilizando o gRPC, como que eu faço? Digito call, create category, quando fizer isso ele vai falar qual que é o nome, por que que ele está fazendo isso? Porque agora, como que ele sabe que é o nome? Porque no nosso protoc, a gente falou que o request é name e description, então ele sabe, tá? Então vamos voltar, vou colocar o nome x, categoria x, porque eu sei que vai dar erro por conta do nosso banco de dados, tá? E ele deu assim, um erro chamado aqui, no such table categories, beleza, era esperado isso, porque eu não criei a minha tabela. Vamos criar a tabela aqui do nosso banco de dados, galera. Vamos aqui, a db.sqlite, sqlite tree, db.sqlite e eu vou colocar create table categories, id string, name string, description string e beleza. Agora sim, vamos aqui voltar no Evans e fazer a nossa chamada de novo. Então eu vou colocar cat1, cat1 description, vou dar um enter e olha só

**[05:05]** aqui pra gente galera, essa é a resposta que a gente recebeu. Se você perceber, ele está tendo uma subdivisão, né? Ele está retornando assim, pra gente, categoria e dentro de categoria essas informações. Por que que está dessa forma? Porque nós, no nosso response, nós colocamos categoria e vai estar dentro de um response. Eu poderia, por exemplo, mudar aqui e falar que eu quero retornar só um categoria. Aí, nesse caso, eu vou ter que mudar lá a minha implementação, mas aí o que que eu vou ter que fazer? Eu vou ter que rodar o meu comando do protoc para ele gerar novamente e agora vai quebrar aqui, porque eu já não estou mais seguindo aquela interface. E agora, para seguir aquela interface, eu vou ter que retornar aqui um, um category mesmo. E agora aqui, eu simplesmente tenho que retornar o nosso category aqui pra gente. Legal? Então, dessa forma, agora eu consigo retornar a categoria direto. Vamos ver essa diferença. Eu vou subir o servidor, acho que eu tenho que iniciar o Evans, eu nunca sei se tem.

**[06:37]** Vou colocar aqui, call createCategory, vou colocar cat2, cat2-desk e olha só, agora ele retorna no primeiro nível a minha categoria, porque eu não tenho mais aquele category response daquela forma. Maravilha, galera? Então, já fizemos a nossa primeira escalada. A gente criou o nosso primeiro service. Nos próximos vídeos, a gente vai fazer a forma de como que eu consigo recuperar todos os serviços, como que eu consigo pegar um serviço, não, uma categoria em específico, como que eu consigo criar, né, as categorias mandando um string de dados e como que eu consigo receber string de dados conforme as categorias são criadas. Então, isso pra gente vai ser importante.

**[07:28]** Vamos seguindo aí nos nossos próximos vídeos.

---

← [Criando servidor gRPC](../m05-grpc/f316-m05-a13-criando-servidor-grpc.md) · [Criando categoryList no protofile](../m05-grpc/f316-m05-a15-criando-categorylist-no-protofile.md) →
