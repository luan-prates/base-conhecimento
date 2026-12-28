---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 7
titulo: "Definindo a estrutura da tabela de mídias do vídeos"
duracao: "06:05"
status: transcrita
conteudo_id: 8824
video_id: "df032c3d-da8c-4e1a-8007-a95fdc5edf2b"
temas: []
---

# Definindo a estrutura da tabela de mídias do vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Definindo a estrutura da tabela de vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a06-definindo-a-estrutura-da-tabela-de-videos.md) · [Definindo a estrutura da tabela das imagens do vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a08-definindo-a-estrutura-da-tabela-das-imagens-do.md) →

## Transcrição

**[00:00]** Então agora nós vamos criar a nossa tabela de mídia, que é a tabela que eu falei na aula passada, justamente para ter referência das mídias do vídeo, que no caso é o próprio vídeo e o trailer. Então, embora vai ficar só estranho agora a gente criar um model, porque eu vou precisar relacionar isso depois, a gente vai precisar criar sim esse model justamente para trabalhar o relacionamento de forma mais simples. Deixa eu criar aqui o nosso model. MakeResponseModel Vamos criar aqui o nosso model de mídia. Deixa eu falar que a mídia é vídeo, mas tá tranquilo. E "-m". Então eu criei aqui o nosso mídia, vou copiar aqui para ficar mais fácil para a gente. E na tabela de mídia o que vai ter?

**[00:46]** Deixa eu pegar a ponta aqui, que facilita, só explica as colunas. Trouxe aqui e pronto, basicamente a gente tem um id da mídia, essa id aqui, perceba que também se agarra no nosso próprio objeto de valor, a gente não tem um id. Se eu precisar desse id aqui para facilitar algum aumento aqui para mim, eu posso ter essa coluna aqui, ou seja, declarar essa propriedade id, eu subo esse cara aqui para o nosso domínio, e se ele me facilitar, eu posso, não estaria errado, não teria problema. Eventualmente precisar a gente vai fazer isso sim. Então tem um id, eu vou ter que ter o id do vídeo na tabela mais fraca, no caso a nossa tabela de mídia. Tabela de mídia vídeo, ou mídias vídeo. Beleza, vamos ter o final path e o encoded path, que é justamente as colunas ali do nosso objeto de valor.

**[01:39]** Beleza, é o que eu preciso. O que mais que eu preciso? Volto aqui também, só olhar o nosso próprio objeto de valor mídia. Esse mídia status, ele é um enum, com essas opções. Vou aproveitar inclusive esse cara aqui para facilitar para a gente. Então eu vou criar aqui o nosso enum com mídia status, que eu preciso colocar isso. Table. Enum. Mídia status. E aqui eu vou passar um array com as opções. Então quais são as opções? Eu posso pegar aqui as opções do nosso próprio enum.

**[02:24]** Então eu passo aqui um array keys para pegar as keys. Array keys e pego o nosso mídia status. Case. Pronto, então qual vai ser aqui, por exemplo, 1, 2, 0, 1 e 2. São os valores permitidos. Se um dia eu precisar adicionar mais um status, vem aqui e adiciona. Vem aqui e adiciona um novo status e está tudo certo. Posso deixar de um status de full também, se eu quiser. Vou passar um status de full. Aqui o Bobal já sugeriu para mim, mídia status. Pendente, posso deixar, por exemplo, com status de full completado.

**[03:12]** Está perfeito. Beleza. Então o valor de full vai ser de 1. Aqui eu tenho que pegar o value. No caso aqui a gente colocou o enum apenas com as keys. Então o value vai ser 1, que é o valor dele. Perfeito. Então aqui dá ok. Aí o que falta também? A gente tem dois tipos de mídia que vai armazenar aqui. Vai ter o vídeo, que é a mídia do vídeo. E vai ser também o trailer. Então eu preciso saber o que essa mídia aqui representa. Se ela é o próprio vídeo ou se ela é o trailer. Então para facilitar aqui para a gente, eu vou fazer essa mesma estratégia de enum aqui. Para a gente passar os dois tipos permitidos. E já pensando até mesmo na modelagem do model depois. Eu vou criar aqui um enum aqui dentro de app.

**[03:57]** Vou criar aqui em direto a chamada enums. Eu vou chamar aqui de, por exemplo, video type. Ou media types. Media faz mais sentido, porque são as mídias do vídeo. Ou media types. Posso colocar o seu fix enum se eu quiser. Ou nem precisa, já que está dentro de enum. Está tranquilo também. E deixa eu implementar esse enum. Temos aqui o nosso enum. Vamos ver se é um enum. Ele está sugerindo aqui para mim, mas não é isso que eu quero. Então o que vai ser os valores? Quais são os tipos de vídeo que a gente tem?

**[04:42]** Então vamos ter aqui um tipo vídeo. E vamos ter. Um tipo. No caso, as mídias que a gente vai ter. Vamos ter vídeo e trailer. Perfeito. Então esses são os dois tipos que a gente tem. Se um dia tiver mais tipos, vá simplesmente incrementando aqui. E aqui na modelagem, vou fazer a mesma coisa. Deixa eu até copiar aqui. E aqui na modelagem, vou fazer a mesma coisa. Deixa eu até copiar aqui. Vou deixar o tipo. Para a gente saber exatamente o que esse cara é. Type. Eu pego um array keys.

**[05:30]** Do nosso. Mídia. Types. E apenas isso. O array keys ele vai pegar aqui sendo, por exemplo, 0 e 1. Então ele considera o vídeo 0. E o trailer 1. Se eu quiser deixar um valor de full. Poderia deixar. No caso não precisa de nenhum valor de full. Já está ok. E é isso. Beleza. Deixa eu ver se não esqueci nada. Vídeo ID. E modelagem ok. Então essa aqui é a modelagem do nosso. Mídias do vídeo.

---

← [Definindo a estrutura da tabela de vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a06-definindo-a-estrutura-da-tabela-de-videos.md) · [Definindo a estrutura da tabela das imagens do vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a08-definindo-a-estrutura-da-tabela-das-imagens-do.md) →
