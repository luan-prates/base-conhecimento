---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 6
titulo: "Dados descentralizados"
duracao: "04:38"
status: transcrita
conteudo_id: 9026
video_id: "1e65d682-e612-43f6-9039-67c7e7eb1ba7"
temas: []
---

# Dados descentralizados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Governança descentralizada](../m03-caracteristicas/f324-m03-a05-governanca-descentralizada.md) · [Automação de infraestrutura](../m03-caracteristicas/f324-m03-a07-automacao-de-infraestrutura.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora a gente vai falar sobre a descentralização do gerenciamento de dados. Olha só que nome bonito. No final das contas, o que a gente sabe é que quando a gente está trabalhando com sistemas monolíticos, normalmente a gente tem um único banco de dados, onde a gente tem, sei lá, todas as tabelas, todos os documentos que esse nosso sistema precisa. Quando a gente quebra o nosso sistema monolítico em microserviços, a gente sabe que para deixar esse sistema monolítico, eu não digo correto, mas autônomo, a gente precisa fazer com que os dados que ele acessem sejam somente deles. Vamos imaginar que eu tenho o meu microserviço que está compartilhando o meu banco de dados com outros sistemas, um monte, e de repente um outro sistema tem uma necessidade específica e muda uma coluna no banco de dados.

**[00:59]** O meu microserviço vai ser afetado. Ou um outro sistema tem uma chamada muito grande de requisições e tem que fazer muita leitura ou muita escrita no banco de dados. O seu sistema pode ser afetado também. Então, nesse caso, quando a gente trata de descentralização das informações, no final das contas, a gente está garantindo que cada sistema tenha o seu próprio gerenciamento de dados. E daí, nesse caso, você vai ter um milhão de bancos de dados espalhados aí, e muita duplicação da informação. Agora, uma coisa aqui que é muito clara, que você tem que se ligar, é o seguinte, não é porque os dados são duplicados que você vai ter todos os dados duplicados. Eu vou dar um exemplo aqui pra você.

**[01:49]** Imagina que você está numa loja virtual, onde você tem os dados de um produto. Mas, quando esse produto é comprado, pra poder ser vendido pra loja, a gente tem fornecedor manual, por quanto o produto for contratado, o contrato, a gente tem um monte de informação desse produto. Mas, na hora que a gente for vender esse produto na loja, a gente precisa do nome, da foto, do produto e de algumas informações. A gente não precisa de todas as informações. Então, nesse caso, o que pode acontecer? Eu posso ter um banco de dados que vai conter somente as informações importantes pra aquele meu catálogo, e o outro banco de dados, somente com as informações referentes à parte de compra.

**[02:37]** Existem duplicações? Sim. O nome do produto, a descrição ou coisas desse tipo. Mas, perceba que você não precisa duplicar 100% disso. E, normalmente, isso você vai conseguir sempre pensando na divisão, entendendo como você vai mapear os contextos da sua aplicação pra você conseguir trabalhar. Então, descentralizar essas informações são muito importantes e, na real, é o grande desafio. Porque, quando você faz isso, você tem, novamente, aquela história que a gente já falou sobre consistência eventual. Você não garante consistência nas informações 100% do tempo. Às vezes, você vai ter um delay pra que todas as bases de dados tenham alguma atualização, uma informação incomum, ali no caso.

**[03:31]** Imagina a gente mudar o nome do produto. Então, eu tenho que sair mudando na área de suporte, eu tenho que sair mudando em todo quanto é lugar onde esse nome vai aparecer e isso demora um tempo pra essa sincronização. Então, a gente vai ter, eventualmente, um problema de consistência aí pra gente. Então, esse é o ponto aqui que o Martin Fowler fala, ele coloca um desenhinho. A gente tem dados e dados incomuns que ficam um sistema monolítico e esses dados são separados quando você tem micro serviços. Então, esse é o grande ponto que a gente acaba trabalhando. Fechou? Então, eu vou colocar gerenciamento de dados descentralizado. Gerenciamento de dados descentralizado.

**[04:30]** Vou mudar a corzinha somente pra ficar melhor aqui pra gente. Show de bola? Então, vamos lá para o nosso próximo vídeo.

---

← [Governança descentralizada](../m03-caracteristicas/f324-m03-a05-governanca-descentralizada.md) · [Automação de infraestrutura](../m03-caracteristicas/f324-m03-a07-automacao-de-infraestrutura.md) →
