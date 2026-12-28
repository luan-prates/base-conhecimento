---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase atualizar video encoded"
aula: 3
titulo: "Spies no teste unitário"
duracao: "11:37"
status: transcrita
conteudo_id: 9444
video_id: "f627991c-de11-46d8-9d09-43c2aa289c50"
temas: []
---

# Spies no teste unitário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase atualizar video encoded](f338-m36-usecase-atualizar-video-encoded.md)

← [Criar teste unitário do use case de atualizar video encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a02-criar-teste-unitario-do-use-case-de-atualizar.md) · [Mais spies no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a04-mais-spies-no-teste-unitario.md) →

## Transcrição

**[00:00]** Continuando então, o que é que a gente vai fazer agora? É continuar com o nosso use case, o teste unitário, etc. Aqui tá dando erro, obviamente, porque aqui faltou o operador nil. Agora sim. Vou rodar esse teste aqui pra ver. Simplesmente tem um warning, porque não tem nenhuma cerção, beleza? Mas não tem nenhum erro em si. A gente precisa. Próximo passo. Antes de continuar aqui, eu quero falar algo interessante, que é importante. Talvez você tenha algum projeto que está trabalhando com DDD, Cliniac, etc. E os use cases, eles tendem a ter uma interface. Eu projeto uma interface, eu definirei, por exemplo, os métodos padrões. Todos os nossos use cases tem um metaseq. Poderia ter, mas, pensa bem. Todos os nossos use cases, a gente recebe um DTO de entrada. Pra esse caso também, eu teria que injetar uma interface no metaseq da interface.

**[00:50]** Então, perceba que todos os nossos DTOs também precisariam implementar a interface. Então a gente teria um nível de segregação muito maior. Vale a pena fazer isso? Depende. Porque nossos use cases são padrões, então se você tem, por exemplo, um time. É muito fácil você treinar o time e falar, olha, todo mundo que for criar um use case novo. Precisa ter um metaseq. Então não tem necessidade. Porque da mesma forma que tem um método que é um nome pré-definido pela equipe. Então você poderia ter uma interface, que essa interface também poderia não ser implementada. Então, no final das contas, dá na mesma. Vale ressaltar isso? Então vamos criar aqui o nosso use case. Assim como o Tom Zouzo, nós tivemos gente com o use case. Posso passar um DTO pra cá.

**[01:36]** A equipe entra agora também. Como vou ter apenas duas partes, o que é que eu preciso pra atualizar o PF do vídeo? Precisa do ID do vídeo e o PF que o microencoder mandou pra gente. Ele é o URL nova que ele gerou. Certo? Então é isso que eu preciso. Só isso e nada mais. Então, o que a gente pode fazer? Eu poderia separar isso aqui direto, como são poucos parâmetros. Mas, vamos continuar na mesma pegada. Mesmo dando um pouquinho de preguiça. Vamos criar aqui um DTO, um DTO de entrada, um DTO de saída. E daí vai. Vamos criar aqui um new folder. Membro de vídeo. Change encoded. DTO. Então eu vou criar aqui o nosso change encoded. Membro de vídeo. DTO.

**[02:27]** Quem tiver já no PHP 8.2, já pode trabalhar com essa classe como read-on. Então é possível fazer isso. Defino o namespace. Paste o que eu peguei desse outro. E apresenta pra gente. Mudo o arquivo pra não ter erro. E o que o nosso DTO vai ter? O nosso public function. E no construtor, a gente declara todas as nossas propriedades públicas desse DTO de entrada. O que nós vamos fazer nesse DTO de entrada? Apenas o ID do vídeo, como eu disse. Então eu clique. Change ID. O ID do vídeo.

**[03:14]** E um string com o encoded. Só isso e nada mais. Então o DTO de entrada é isso. Pode chamar até de input. Pra gente dizer que é o DTO de entrada. Tudo tranquilo. Estamos em paz. Tá mais ou menos o nosso DTO. Aqui no use case eu poderia mocar esse DTO. Mas sinceramente eu não vejo necessidade. Como eu quero mostrar várias técnicas aqui. Não tem necessidade. Porque se eu criar um novo new DTO aqui. Eu não estou testando o comportamento do nosso DTO. Se o nosso DTO tivesse comportamento. Eu poderia trabalhar com reflection e coisas do tipo. Então, conseguiria uma linha mais fácil. Você vem aqui no nosso metaseq.

**[04:00]** E fala que eu vou passar um DTO. Chamar até o nome desse parâmetro de input. Então o input. Eu passo o nosso new. Change video DTO. A gente já criou a class pra não ter erro. E aqui a gente tem que passar o ID do vídeo. Esse ID eu vou criar aqui em cima. Hoje eu vou mostrar a ideia. Então eu vou criar aqui. New video ID. Qualquer valor. Eu vou passar para o nosso DTO. Lá no ID. Nosso video ID. E no encoder path. Aqui no nosso encoder path.

**[04:50]** Eu vou passar o path do vídeo. Que foi o nosso, no caso. O user case vai tornar pra gente. Micro de encoder. Vai estar aqui, por exemplo, o ID do vídeo. Vai ser o top, o URL do vídeo. Não importa. Path barra video encoder. Ponto extensão. Não importa a parâmetra de extensão também. Beleza, então é isso. Vou só rodar pra dar uma ideia. Porque tem o de implementação. Então vamos criar aqui o nosso metaseq. Fazer o bifunction. Aqui no metaseq. Vamos ver o que tem dentro da entrada. Vamos falar que o retorno é void por enquanto. Não quero dar nenhum feedback por enquanto. Depois no teste a gente muda a gente força o TDD aqui.

**[05:36]** Eu já falei que eu tenho que dar um parâmetro chamado input. E vai ser do tipo. No caso vai ser do tipo DSTO. Pronto. Vou rodar aqui. Não vai ter nenhum erro mais. Porque já está certinho. Em run time a gente está vendo o feedback. Beleza. Agora o que a gente tem que espiar é o seguinte. Aqui no nosso mock do repositório eu quero ter certeza que ele está chamando o método findById pra encontrar este vídeo aqui que eu passei. Ele tem que verificar no repositório se tem este vídeo. Se não tiver tem que instalar um exception. E tem que subir esse exception pra cima. E depois eu preciso verificar se chamou o nosso updateMedia.

**[06:24]** Ou seja, que vai atualizar a mídia do vídeo. Então é isso que a gente tem que testar. Então vamos mockar aqui nesse nosso mock do repositório. O nosso método. Vou pegar aqui de outro lugar só pra facilitar. Vou pegar aqui no list onde a gente mockou o repositório. Isso. Vou pegar aqui. Vou pegar aqui de um list vídeo. Mais fácil. Mock o repositório. Isso. Coloca aqui. Onde a gente está criando o nosso método findById. Vou verificar que ele foi chamado a única vez. Pode chamar até de menos aqui. Passar que vai ter chamado uma vez.

**[07:10]** E ele vai retornar a entidade pra mim. Pra mim tanto faz. Embora eu nem vou utilizar. Na realidade eu vou utilizar sim. Então eu vou criar esse método desEntity. Pra mim reaproveitar ele. Então deixa eu criar esse método aqui. Simplesmente eu posso criar um nil da entidade. Porque eu não estou testando o comportamento dela. Vou ter que copiar daqui também. Veja que aqui ele criou o básico do básico da entidade. O mínimo que precisa. Aqui. Então o nosso vídeo. Vídeo. No caso a nossa entity vídeo. Nomei ela pra entity. PeopleReading.

**[07:56]** Beleza. Simplesmente criou uma entidade só pra gente testar. Entidade básica. Podia mocar isso? Poderia. Mas tem necessidade? Não. Porque eu não estou testando o comportamento dela em si. Beleza. Então nós já temos aqui o nosso findById. Verificando que chamou pela mesma vez. Se eu rodo agora já vai falhar. Vou usar um mockery close aqui pra não esquecer. Então eu vou rodar isso aqui e vai falhar. Já falhou. Por quê? Primeiramente porque ele não encontrou o nosso endingCoded.id. Acho que no msp ele me ficou errado. Então a gente já confere isso. Aqui eu não importei ele. Na verdade é porque o namespace desse cara tá errado.

**[08:44]** Ele tá dentro de tirou. Agora sim. Namespace do nosso tiro tá o correto. Importei ele aqui. Prontinho. Nossa eu esqueci que tá certo. Agora no teste unitário ficou errado o namespace. Faltou aqui. Perfeito. Vou rodar isso aqui agora. Vai falhar. Tem que falhar mesmo. Veja. Espera que chamou uma vez. Mas ele não foi chamado. Tem que ser chamado uma vez. Mas foi chamado zero vezes. Então veja que tá bem caminhado. Então só pra encerrar aqui. O que a gente vai fazer?

**[09:30]** Vou vir aqui e garantir que vai chamar. Ou seja, eu vou fazer o teste passar. É o que eu tenho que fazer. Vou pegar aqui o nosso repositor. Amarrar o nosso método findById. findById. Aí o legal eu posso garantir também que tá passando o ID correto. Nenhum dos outros testes a gente não verificou isso. Nesse aqui interessa a gente verificar. Por exemplo. Tô passando aqui através do nosso GTO. Deixa eu até crer esse GTO aqui em cima. Eu nem preciso crer esse vídeo ID. Aqui ó. Chama de input. O nosso input é o GTO. Aí o vídeo ID eu passo o ID aqui.

**[10:20]** Eu passo então o input no nosso input. Beleza. Não mudou nada. O que muda agora? Além de garantir que vai chamar o nosso findById, eu quero garantir que passou o ID correto. Então eu pego aqui o nosso GTO. Aí vi. Então eu tô garantindo que passou o parâmetro ID também. Não só simplesmente o meu método. Poder chamar o método e passar qualquer coisa. Por exemplo, se eu não coloco esse if aqui. E venho aqui. E passo qualquer coisa. Isso vai passar. Embora esteja errado. Aqui eu não tô passando o ID do GTO. Com CTRL-R. Veja que passou.

**[11:06]** Mesmo passando qualquer merda lá dentro. Agora, eu faço o nosso if. Se eu rodo agora, ele já vai falhar. Ele vai falhar porque o argumento que eu passei qualquer coisa não está correto. Mas agora se eu volto aqui e faço o ID correto. Agora ele vai passar. Então é pra isso que serve o nosso teste unitário. Aqui, rodo de novo. E passou. Simplesmente não tem nenhuma acertão, mas passou. Então é isso. É isso que a gente precisa.

---

← [Criar teste unitário do use case de atualizar video encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a02-criar-teste-unitario-do-use-case-de-atualizar.md) · [Mais spies no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a04-mais-spies-no-teste-unitario.md) →
