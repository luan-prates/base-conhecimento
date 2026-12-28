---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 3
titulo: "Definindo os atributos da entidade de vídeo"
duracao: "07:06"
status: transcrita
conteudo_id: 8203
video_id: "5d554ab3-d296-4bfc-bf5f-7c17cbe0282a"
temas: []
---

# Definindo os atributos da entidade de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Iniciando com o teste unitário e a modelagem da entidade de vídeo](../m20-entidade-video/f338-m20-a02-iniciando-com-o-teste-unitario-e-a-modelagem-da.md) · [Testar atributos da classe e usar o objeto de valor de uuid](../m20-entidade-video/f338-m20-a04-testar-atributos-da-classe-e-usar-o-objeto-de.md) →

## Transcrição

**[00:00]** então agora a gente vai continuar fazendo a modelagem da nossa entidade de vídeo, que é justamente a entidade mais importante do nosso projeto, porque agora tem conceitos muito mais complexos aplicados tanto na nossa camada de domínio e também de forma geral nos recursos que essa entidade aqui, ou seja, que vai ter envolvido relacionado a esse domínio. Então até o nosso use case vai ser bem mais complexo. Então eu definho o id, o title e o description, o próximo que eu vou definir também. O teste que tem que ter lá é justamente a propriedade yearLong, ou seja, ano de lançamento. E ela vai ser um inteiro, vou passar aqui, em 2029. Ok? Está dando errado a minha mente que esse cara não existe, e aqui eu estou definindo o title.

**[00:47]** Esse é um inteiro com o ano de lançamento. Eu devia ter feito o teste antes, ou seja, para falhar, mas se eu rodo aqui, está ok. Só para tirar esse amarelinho, por enquanto, vou fazer um disassert. Onde eu passo um to, só para ficar verde e bonitinho. Aí, fica melhor. O próximo que eu tenho que ter aqui é justamente a duração, duration, que também vai ser um inteiro. Se eu rodo vai falhar, tem que falhar mesmo, e é isso aí.

**[01:35]** E aqui eu então passo o nosso beijo. Volta aqui, rodo, passou. O próximo é o open, que vai ter um valor booleano, para indicar se está aberto ou não, disponível ou não, e um publicado. Esse publicado é por exemplo, às vezes você vai lá e publica um vídeo, e você fez o cadastro certinho, mas talvez você não queira deixar ele disponível ainda para o usuário final. Então você deixa esse publicado como falso. Então o valor de full pode ser falso. Então publish, o valor de full pode ser falso. Eu posso passar um grupo aqui, para depois a gente testar. Ambos aqui estão com erros, porque a gente não tem aqui.

**[02:23]** Só para fazer o nosso ciclo de TBD, vem aqui, falhou. Agora a gente vem cá e implementa essas duas propriedades novas, esses dois atributos. Vamos criar um boolean. Já esse daqui, já vai ter um valor de full. Porque por de full, vai ser falso, ou seja, vai ser não publicado. E a partir de agora, que eu coloquei todas as nossas propriedades não de preenchimento obrigatório, quando eu crio, ou seja, toda vez que eu faço um new vídeo, automaticamente precisa ter esses valores. Já esses outros daqui são opcionais, mas também com a tipagem bem definida.

**[03:14]** E só para finalizar aqui, o que a gente vai ter? Eu vou ter agora um enum. Esse cara vai ter os tipos, ou seja, aquela classificação. Por exemplo, o filme ele é para maiores de 18 anos, ele é para 16 anos, ele tem uma classificação livre. Então a gente tem que definir esse cara também. Para não passar um string de forma jogada, e ter um tipo bem definido, a gente pode trabalhar com o enum. Felizmente no PHP 8, trabalhar com o enum ficou lindo. Eu vou ver aqui, a gente já tem uma implementação para isso. Vamos olhar aqui, e a gente tem o Zemuns, aqui tem de domínio. Então dentro do src, temos aqui o Zemuns. Eu vou criar um novo enum, que vai ser do tipo Rating, ou seja, o nome dele é Rating. Eu vou definir essa class, vou copiar desse aqui.

**[04:01]** Ele vai ser do tipo String. E eu vou definir esses queijos aqui. Deixa eu copiar aqui, porque fica mais fácil para a gente, porque são muitos os tipos e não tem erro. Eu sugiro que você faça o mesmo, copia lá do GitHub esses tipos, e que não esqueça de mudar o nome da class. O nosso enum, Rating. Então estou copiando aqui, e vou jogar aqui. Perfeito, perfeito. Agora sim, temos todos os nossos tipos. Livre, para quando a faixa está de 10 anos, 14, e assim por diante. Logo, eu poderia ter feito aqui para falhar, ou seja, de forma que nem seria esse cara, de forma que eu primeiramente falei o teste, defini esse tipo, não teria ele, aí depois eu teria que fazer, mas aí ficaria mais complexo para a gente testar aqui e tudo mais. Como a gente está trabalhando na nossa entidade, definindo os atributos dela, então eu vou trabalhar nessa linha.

**[04:52]** Agora eu vou vir aqui em Rating, ela tem que ter um atributo Rating, que vai ser do tipo String. Esse é o atributo Rating, que vai ser do tipo Rating, que é o que a gente acabou de definir. Importa ele para cima, e aqui eu peço qualquer uma das classificações que a gente tem. Eu peguei esse aqui de 12 anos. Está tendo um erro, obviamente, porque esse atributo não existe, e a gente já setou que ele tem que ser do tipo Enum. Então está lindo. Então eu vou vir aqui. E como esse Rating vai ser obrigatório, então eu deixo ele aqui antes desse publish. Importante isso, pegar pelo item me exige isso. O tipo vai ser Rating, que é o nosso Enum. Bastante cuidado aqui para importar certinho.

**[05:39]** Como a gente está em Largo, eu dei muitas classes, não pode acabar que você importa e me esquece errado. O name vai ser Rating mesmo. E ok. Vou deixar só ele aqui, de acordo com os atributos lá. Modo aqui de novo, está passando. Maravilha, é isso que eu preciso. E para os demais agora, a gente vai entrar com outros objetos de valor mais complexos. Então para essa aula aqui não ficar tão longa, eu vou pausar ela aqui. E a gente continua testando, ou seja, definindo a nossa entidade com os testes a partir da próxima aula. Agora a gente tem um outro VO, ou seja, um outro objeto de valor muito mais complexo. Eu defini o tipo de Mídia e Imagem.

**[06:25]** Então não vou simplesmente importar a imagem com uma String, ou seja, porque no final das contas eu vou ter simplesmente ali o path onde armazenou a imagem lá na Google Cloud Storage. Beleza, eu poderia simplesmente ter esse atributo aqui. Mas como a gente quer trabalhar com uma entidade bem rica, bem definida, com uma opção bem avançada, eu vou trabalhar então com um VO, ou seja, um objeto de valor, para imagem e outro para vídeo. Vai ficar bem legal. Não para vídeo, porque vídeo é para a nossa própria entidade, mas para mídia. Mídia é o vídeo. Vídeo em si é o nosso Guaranteed, mas a mídia é um VO, ou seja, o nosso objeto de valor que está dentro dele. É isso aí e bora para as próximas aulas.

---

← [Iniciando com o teste unitário e a modelagem da entidade de vídeo](../m20-entidade-video/f338-m20-a02-iniciando-com-o-teste-unitario-e-a-modelagem-da.md) · [Testar atributos da classe e usar o objeto de valor de uuid](../m20-entidade-video/f338-m20-a04-testar-atributos-da-classe-e-usar-o-objeto-de.md) →
