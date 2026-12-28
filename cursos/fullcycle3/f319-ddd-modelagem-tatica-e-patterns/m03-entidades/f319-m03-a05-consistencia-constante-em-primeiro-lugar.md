---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Entidades"
aula: 5
titulo: "Consistência constante em primeiro lugar"
duracao: "07:36"
status: transcrita
conteudo_id: 7639
video_id: "8b23b654-4976-484d-b6b9-4daf9f5eab41"
temas: []
---

# Consistência constante em primeiro lugar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Entidades](f319-m03-entidades.md)

← [Regras de negócio](../m03-entidades/f319-m03-a04-regras-de-negocio.md) · [Princípio da autovalidação](../m03-entidades/f319-m03-a06-principio-da-autovalidacao.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, a gente falou sobre regras de negócio, a gente falou sobre a expressividade e é essa expressividade, principalmente semântica, é o que muda um simples get-resetter do que fazer com que o software expresse o que ele precisa fazer como as suas regras de negócio. Porém, existe um conceito muito importante quando a gente está trabalhando com as nossas entidades, que é o seguinte, a entidade, ela sempre vai ter que representar, ela sempre obrigatoriamente, ela sempre vai ter que representar o estado correto e atual daquele elemento.

**[00:58]** Como assim? Muita gente, eu não sei se alguma vez já aconteceu algo com você desse tipo de coisa, tá? Vamos imaginar que aqui, esse meu construtor, que eu não tenha mais construtor, não sei se em algum momento já aconteceu algo desse tipo, vamos imaginar que o meu construtor seja apenas o meu ID, legal? Então eu tenho aqui meu ID, beleza, e tudo mais. E aí, o que vai acontecer no final dessa brincadeira aqui? Eu coloco essa cara aqui, igual em branco, esse cara aqui igual em branco, deixo o padrão dele em branco, bonitinho, e aí o que vai acontecer?

**[01:47]** Eu faço aquela parada ali, set name, que eu quero trabalhar, e daí coloco o valor que eu vou querer trabalhar, vou colocar ali, sei lá, a name, dois pontos string, que não precisa nem retornar uma string, ele pode retornar void, não tem problema, e aqui pra mim. Então isso aqui é o meu set name aqui no final das contas, né? Algo desse tipo. Só pra você entender, eu criei um set name. Agora o que acontece? Você concorda comigo que se eu chegar agora aqui e fizer assim, let customer é igual a new customer, um, dois, três, o que vai acontecer aqui nesse meu caso?

**[02:39]** Agora, se esse meu cliente, nesse momento, ele tem nome em branco, endereço em branco, o active ok, ele tá como true. Agora a grande questão aqui pra mim é, isso aqui é errado, raramente eu digo que algo tá certo ou algo que está errado no mundo da programação, mas quando a gente está falando em modelagem de domínio rico, quando a gente está falando em domínio driven design, isso aqui não existe. O porquê que eu estou dizendo isso? Porque todas as vezes que eu for consultar essa entidade, por qualquer motivo, tá?

**[03:27]** Por qualquer motivo, eu tenho que garantir 100% das vezes que os dados desse cara estão consistentes, tá? Os dados desse cara aqui, eles têm que estar consistentes 100% das vezes. Não existe eu criar um cara e depois que eu criar esse cara, eu ia adicionando nome, eu ia adicionando e-mail, a não ser que o dado não seja obrigatório. Mas eu vou dar um exemplo aqui pra você. Existe algum cliente sem nome? Pode até que eu não tenha um endereço, mas sem nome você não vai ter um cliente. Isso significa que nesse momento a sua entidade não está consistente. E uma vez que ela não está consistente, ela não consegue validar regras de negócio.

**[04:19]** Essa entidade não serve pra nada, porque ela só vai ser um objeto incompleto, entendeu? Quando a gente está falando em domínio driven design, você tem que poder confiar 100% das vezes no estado atual do objeto. Então se eu tenho um customer, e esse customer aqui é um objeto criado, eu tenho que no mínimo poder confiar que os campos que são obrigatórios nesse cara estão preenchidos 100% das vezes. Se eles estão inconsistentes, eu não posso confiar que na hora que eu executar operações e regras de negócio, esse cara não exista, ou que os dados dele estejam desatualizados. Entende?

**[05:06]** Então o meu recado desse vídeo aqui pra você é, os dados a todo momento, eles precisam estar consistentes. Isso aqui não existe. No mínimo, eu teria que passar obrigatoriamente o nome desse cara no construtor, por exemplo. Eu obviamente posso alterar o nome dele, mas não existe esses dados estarem consistentes. Ou, por exemplo, vamos imaginar que esse cara, esse dado veio do banco de dados e ele não tem endereço. Ok, não tem problema, não tem endereço, mas uma vez que eu citei esse endereço, no meu programa inteiro, esse endereço tem que existir.

**[05:52]** Se ele está persistido no banco de dados ou não, é outro problema. Então o primeiro ponto que eu quero deixar claro aqui pra você é, esqueça nesse momento tudo que tem a ver com banco de dados, inclusive por conta do ID, porque o ID serve pra identificar esse cara no meu programa, não é pra identificar ele no banco de dados. Então galera, regra de ouro pra você nesse momento, 100% das vezes, esse cara tem que estar consistente. Se ele não estiver consistente, é porque você não está cumprindo as regras de negócio. Se você chegar pro seu cliente final, o cara que está desenvolvendo o sistema, ele falou pô, mas eu posso ter um cliente sem nome?

**[06:37]** Ele fala, não, não pode ter um cliente sem nome, então você não pode ter um cliente sem nome. É essa que é a grande pegada que ele vai colocar. Bacana? Agora vamos pensar num outro contexto, vamos imaginar que a gente tem uma lead, uma lead normalmente ele pode ser um possível cliente, ele pode virar uma possível oportunidade, e a lead nesse caso, as vezes só pega o e-mail e não tem o nome dela. Olha que muito louco, aí nesse caso, por uma questão de negócio, por uma questão de estratégia, eu não tenho obrigação de ter um nome. Entende a nuance, como a regra de negócio é importante? E eu não estou falando de uma simples validação, eu estou falando de negócio.

**[07:24]** Validar, programar, isso você já sabe fazer. O que eu estou querendo dizer aqui pra você é o conceito que está por trás de uma simples entidade. Maravilha? Então é isso aí, galera.

---

← [Regras de negócio](../m03-entidades/f319-m03-a04-regras-de-negocio.md) · [Princípio da autovalidação](../m03-entidades/f319-m03-a06-principio-da-autovalidacao.md) →
