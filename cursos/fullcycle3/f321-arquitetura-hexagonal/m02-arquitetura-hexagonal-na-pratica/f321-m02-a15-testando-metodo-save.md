---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 15
titulo: "Testando método Save"
duracao: "04:48"
status: transcrita
conteudo_id: 7007
video_id: "a1519975-8529-4b49-b2f9-0c627c0a627e"
temas: []
---

# Testando método Save

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Implementando método Save](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a14-implementando-metodo-save.md) · [Testando Service com DbAdapter](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a16-testando-service-com-dbadapter.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior a gente implementou aqui o nosso GetSave agora a gente está conseguindo seguir as interfaces que a gente precisava pra utilizar esse cara aqui como um adaptador ali pra gente então por conta disso agora a gente tem que testar esse cara então eu vou criar aqui um outro método aqui pra gente chamado de Func Test ProductDB Save que é o cara que a gente estava querendo fazer e não vai ser muito diferente em alguns aspectos, eu vou fazer o Setup vou fazer aqui o fechamento da conexão db.close show de bola e agora que a gente vai começar realmente a brincar o que eu vou fazer?

**[00:50]** eu vou criar o nosso ProductDB db.newproductsdb passando o nosso db aqui também e agora a gente vai ter que criar um novo produto pra gente fazer os testes então eu vou colocar Product dois pontos igual application.newproduct e agora eu vou colocar Product.name eu vou colocar o nosso querido ProductTest Product.price é igual a 25 maravilha e agora a gente vai trabalhar com Product result vírgula error dois pontos igual a ProductDB Save galera, a gente quer testar pra ver se esse cara vai pro nosso banco de dados então eu criei um produto do zero aqui e agora vou salvar esse produto no banco de acordo como implementa o figurino então quando a gente dá um Save ele tem que executar lá pra gente o método Save que depois cai no nosso método Create então primeiramente a gente tem que garantir que não temos erros o nosso erro não pode ser o nosso erro tem que ser em branco então vou colocar erro em branco pra dizer que não deu erro e agora eu vou dar um require ponto equal onde o nosso expected vai ser o nosso Product.name que vai ter que ser igual ao nosso Product.result ponto GetName agora eu vou ter aqui também o Product.price

**[02:34]** que vai ter que ser esse cara igual ao GetPrice e aqui o GetStatus que vai ter que ser igual ao nosso querido Status também aqui agora galera que a gente já tem isso, se essa parte passar, vamos ver se essa parte está passando os nossos testes senão a gente já para por aqui né, isso aqui tem que passar passou os nossos testes, passamos de primeira galera, tá funcionando agora a gente tem que testar o Update então vou fazer o seguinte, eu vou colocar Product elayaproduct ponto Status, eu vou colocar como Enabled legal e agora a gente vai testar pra ver se ele consegue fazer a alteração então o que eu vou fazer, eu vou fazer o mesmo esquema aqui, Product.result vou jogar aqui pra baixo não tem os dois pontos igual e a gente vai ver se esse cara consegue salvar então 1000 e eu vou querer somente o Status aqui, o resto eu já sei que...

**[03:41]** vamos rodar de novo, vamos ver se vai fazer a alteração do jeito que a gente estava querendo vamos ver passou também galera, quer dizer que nesse momento a gente está conseguindo salvar os dados do banco de dados, criando ou alterando e ao mesmo tempo a gente consegue pegar um registro uma vez que a gente consegue fazer isso, significa que a gente já pode brincar com o nosso adaptador, porque a gente tendo esse adaptador em mãos a gente já consegue utilizar aqueles services que a gente estava querendo maravilha então no nosso próximo vídeo a gente vai fazer o que no final das contas vamos tentar grudar tudo que a gente fez por enquanto pra ver se a gente consegue utilizar o nosso serviço passando aqui no final das contas o nosso querido DB Adapter que a gente criou maravilha um grande abraço até o nosso próximo vídeo

---

← [Implementando método Save](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a14-implementando-metodo-save.md) · [Testando Service com DbAdapter](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a16-testando-service-com-dbadapter.md) →
