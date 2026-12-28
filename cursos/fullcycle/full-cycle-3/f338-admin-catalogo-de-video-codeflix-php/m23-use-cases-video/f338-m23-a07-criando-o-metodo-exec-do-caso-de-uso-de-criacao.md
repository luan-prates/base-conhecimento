---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 7
titulo: "Criando o método exec do caso de uso de criação de vídeo"
duracao: "08:34"
status: transcrita
conteudo_id: 8468
video_id: "66430590-8285-4e80-8e18-a9df43356ed9"
temas: []
---

# Criando o método exec do caso de uso de criação de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Definindo os processos do caso de uso de criação de um vídeo](../m23-use-cases-video/f338-m23-a06-definindo-os-processos-do-caso-de-uso-de-criacao.md) · [Definindo o processo de armazenamento de mídia do vídeo no caso de uso](../m23-use-cases-video/f338-m23-a08-definindo-o-processo-de-armazenamento-de-midia-do.md) →

## Transcrição

**[00:00]** então vamos trabalhar agora na criação da entidade então para essa entidade aqui, eu vou fazer o seguinte, para esse método aqui, a ZEC não ficar um linguição, eu vou criar por enquanto este cara aqui, em um método private function createEntity aqui que eu vou receber nesse nosso createEntity, eu posso receber o nosso próprio input aqui, eu vou passar esse input inteiro o nosso input inteiro, aí essa é a responsabilidade que eu jogo pra cá na filha, é nem preciso, já que o nome do método está bem claro, que é createEntity então é aqui sim que eu vou fazer esse processo, então para aquela nossa entidade vamos lá, eu faço uma uma criaente que recebe meu vídeo, deixa eu importar o nosso vídeo, que a nossa entidade é vídeo eu vou cobrir o meu nome ali pra asEntity, pra ficar bem claro, que é uma entidade pode chamar de entity vídeo, tanto faz, então newEntity e quando eu crio o vídeo, quais são as informações obrigatórias que eu preciso passar pra ele, eu preciso passar o título, essas informações aqui, deixa eu copiar aqui pra gente não esquecer vamos lá, eu preciso passar o título, qual é o título do vídeo, aí eu pego o nosso input title, lembrando que esse input é o nosso ito, próximo parâmetro, aí eu preciso passar a description aí que eu vou pegar input, description, próximo é o obrigatório, aí nós temos aqui o URL

**[01:41]** e eu pego o nosso input here, plano de lançamento, próximo, duration, eu pego o input a gente podia utilizar o spread também, para o spread dar o certo, duration, mas eu gosto desse lado aqui bem nítido, do jeito que está aqui, e open it, deixar com true, beleza, esse coisa está bugado ou está faltando alguma coisa acho que está ok, esse coisa está bem lenta aqui pra mostrar que está tudo certo como que eu estou criando minha entidade, aí você processa aqui de adicionar as categorias etc por enquanto eu vou simplesmente adicionar, depois a gente faz a validação para adicionar aqui as categorias, no nosso DTO de entrada, esse cara aqui, ele não está preparado ainda para receber as categorias, isso é um parâmetro opcional, então vamos escrever aqui public function categories function, um array com as categorias e um valor opcional aí a gente vai receber os gêneros e os castmembers, gêneros e castmembers, são todos opcionais logo eu já tenho isso aqui, então o que eu vou fazer, para adicionar as categorias eu pego a nossa entidade, aí a gente quer nomear de categoria id, onde eu passo o id da categoria

**[03:23]** aí como que eu pego o id da categoria, eu posso fazer um loop, onde eu pego o nosso input input, pego as categorias, vejo também os ids, e aqui eu jogo essa categoria pra cá vou fazer o mesmo aqui, para gênero vou adicionar o id do gênero, e o mesmo aqui para castmembers pronto, feito, vou ver por que está dando erro falta o rating, o rating eu pego justamente o nosso input, então o input a gente tem lá um rating, que já é do tipo enum, beleza, então aqui já parou de dar erro, então a nossa entidade já está criada e aqui eu vou falar que esse cara aqui vai retornar justamente a int, que é o que eu preciso

**[05:04]** afinal aqui, retorna a nossa int, já com, sem validação, mas com todas as categorias com todos os gêneros, com todos os castmembers, lembrando também que eu poderia ter, por exemplo não seria errado, eu ter um método aqui, que adicionaria todas as categorias, de uma vez considerando que eu validei essas categorias, não teria problema então beleza, a gente já tem aqui a nossa int, então a int recebe dist, com este int onde eu passo pra lá o meu dq de entrada, perfeito e para persistir agora, o que a gente pode fazer, eu pego aqui o nosso repositório faço this, repositor, lá no repositório a gente tem um método chamado, o nosso o que é o create não, é o insert, onde eu tenho que passar a entidade então por enquanto é isso, depois a gente faz aqui o nosso storage, o event manager e o transaction já viu como faz isso, transaction que eu posso jogar tudo dentro de um try catch eu já vou fazer o transaction, que depois a gente trabalha no event vou fazer aqui um try então aqui eu pego o nosso variable, beleza, a gente já pode ter esse variable

**[06:50]** vou estourar esse réption sim, caso tenha, mas se deu tudo certo no final aqui eu pego o nosso dist, transaction, e lá tem o meu commit que vai efetivamente comitar no banco, perfeito e se deu falha, eu vou fazer aqui o nosso rollback aí nesse try catch que também comecei a trabalhar com o storage, eu posso armazenar o storage e já o pf onde foi armazenado, caso esse pf já tenha sido armazenado e teve uma inserção depois aí eu posso deletar, posso deletar a mídia, ou seja, o arquivo que foi armazenado por exemplo, como a gente vai armazenar em nuvem, isso custa grana então se eu consigo reduzir um arquivo que está lá, por algum motivo tem uma falha e esse arquivo ficou inútil lá dentro, porque não tem relação com nada então se eu consigo deletar esse arquivo também neste momento aqui é interessante porque vai me economizar grana beleza, aqui eu faço o commit, aqui eu faço o nosso rollback, e perfeito aí só pra já deixar meio encaminhado aqui, neste momento ele me retorna a entidade vou chamar de EntityDB, ou seja, a entidade que foi persistida aí aqui eu já tenho um ID, na realidade aqui eu também tenho um ID, então dá na mesma eu nem precisaria pegar esse ID aqui, porque na realidade ele me devolve a mesma entidade só que a entidade que foi persistida no banco, que no caso ele tem que persistir exatamente como foi criado aqui então aqui eu também tenho um ID então uma vez que eu tenho esse ID, basta simplesmente já fazer o nosso storage eu vou deixar aqui o nosso storage, mas acho melhor deixar na próxima aula para não confundir aqui mas essa é a nossa dinâmica, tá seguindo aqui, tá ficando tranquilo por enquanto

**[08:31]** e bora continuar

---

← [Definindo os processos do caso de uso de criação de um vídeo](../m23-use-cases-video/f338-m23-a06-definindo-os-processos-do-caso-de-uso-de-criacao.md) · [Definindo o processo de armazenamento de mídia do vídeo no caso de uso](../m23-use-cases-video/f338-m23-a08-definindo-o-processo-de-armazenamento-de-midia-do.md) →
