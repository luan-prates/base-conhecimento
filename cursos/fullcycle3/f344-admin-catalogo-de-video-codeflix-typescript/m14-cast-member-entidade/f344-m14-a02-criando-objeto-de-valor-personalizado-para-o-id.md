---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cast Member - Entidade"
aula: 2
titulo: "Criando objeto de valor personalizado para o ID"
duracao: "06:26"
status: transcrita
conteudo_id: 11858
video_id: "915125cf-465e-46ea-a012-a08ba3a9f4b2"
temas: []
---

# Criando objeto de valor personalizado para o ID

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cast Member - Entidade](f344-m14-cast-member-entidade.md)

← [Criando marcação de AggregateRoot](../m14-cast-member-entidade/f344-m14-a01-criando-marcacao-de-aggregateroot.md) · [Domínio de CastMember](../m14-cast-member-entidade/f344-m14-a03-dominio-de-castmember.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuamos a saga aqui no nosso Code Suite, o nosso admin do catálogo. Outra mudança necessária para que a gente construa uma boa aplicação, vá fluindo bem, é pegar aquele UUID, que é o nosso objeto de valor ali que descreve o UUID, e não usá-lo diretamente como UUID de entidades ou agregados. Por quê? Vai ser muito ruim a gente ter que descrever em cada método que a gente tiver que passar, eu quero passar o Category ID. Ele é a UUID, mas daqui a pouco vai ter o Cast Member, o Genre, o Vídeo também, todo mundo focado nesse ID.

**[00:47]** Quando a gente quiser comparar se um UUID é igual ao outro, a primeira comparação que a gente deveria fazer é o tipo da classe. E acaba que tudo vai ser igual, nós podemos ser compelidos a passar um UUID de uma entidade em um método de uma outra lá, e às vezes acaba tendo um comportamento inesperado. O que eu fiz aqui também de mudança na categoria, ao invés de usar diretamente o UUID, sempre, isso aqui é regra de ouro do DVD, sempre a gente vai criar um nome aqui da entidade do agregado, ID, estende de alguma coisa, ou você cria, descreve aqui o seu ID.

**[01:37]** Vamos pegar um exemplo de onde usar o UUID seria ruim. Vamos pegar aqui o caso do repositório. A gente tem aqui o iSearchableRepository, em que nós recebemos aqui esse EntityID para exclusão e para o FindByID. Imagine que a gente vai ter lá na frente um vídeo. Então, tem um vídeo, vídeo ID, que ele fosse igual, a princípio, ao UUID. Se a gente trabalhasse direto com o UUID e eu tivesse o repositório de categoria, categoria re, o que iria acontecer?

**[02:24]** Se eu fizesse um FindByID, ele iria aceitar que no TypeScript, não deveria. Então, isso é uma deficiência de tipagem, que também a gente tem que descrever com objeto de valor. Se eu passar aqui esse vídeo aí, já deveria dar um... Às vezes pode acontecer, né? Pode, às vezes, ter um método no repositório, que você tem lá um método XPTO da vida, que aí você recebe um CategoryID e um GenuID, que é o gênero. Mas vamos supor que você inverteu os parâmetros. Aí você só vai perceber no teste ou depois quando você subir a aplicação para a produção, que a tipagem dos dois parâmetros que você acabou declarando é igual.

**[03:16]** Isso aqui não descreve muito bem o ID de cada entidade. Então, usar um ID personalizado vai fazer com que a gente, inclusive, tenha aquela comparação aqui do equals. A gente verifica se é NULL ou se é Undefined, se é FALSE. Aí eu verifico o constructorName, que vai pegar o próprio nome da classe. Então, logo aqui de cara, eu não preciso nem olhar os dois, eu posso, às vezes, ter... Eu posso ter um CategoryID, que no final das contas, o valor dele é igual a um VideoID. Se eu quiser colocar o valor ali do UI, vai acabar sendo, mas se eu passar o equals, e o equals é muito importante para poder fazer verificações de repositório, a gente pode fazer alguma verificação num serviço ali que está sendo usado dentro de um UseCase.

**[04:16]** Em eventos também pode ser utilizado. Então, nós já temos uma linguagem para poder melhorar a descrição deles e evitar determinados problemas. Então, isso aqui é via de regra. Sempre a entidade, coloque ali um objeto de valor, porque o ID dela, sendo isso aqui, vai permitir comparar melhor, descrever melhor e forçar tipagem. Principalmente em linguagens que você tem tipagem dinâmica, ajuda bastante aqui. Você tem, por exemplo, em linguagens como Python e JavaScript, que a tipagem é dinâmica, apesar das diferenças aqui, que uma é tipagem forte e a outra é fraca.

**[05:07]** Se a gente passar a criar aqui um ID personalizado também, vai ajudar bastante. Em linguagens que não são dinamicamente também, definir igual seria muito ruim, porque ele iria aceitar tudo, enfim. Então, eu acho que você captou essa ideia. Então, essa mudança já está feita aqui também e fazendo essa mudança tem que fazer um monte de mudanças nos testes. Por isso que é bom os testes. Aqui a gente vai ver, você vai ver nos commits lá, que os testes estão validando tudo. Quando a gente roda aqui, está passando tudo. Então, é isso aqui, para isso que serve o teste. A aplicação, a gente não tem que ter medo de refatorar. Se você está com medo de refatorar, então tem alguma coisa errada.

**[05:54]** A gente precisa adequar nomes, mudar coisas. A aplicação não é algo de desenvolvimento, não é algo escrito em pedra. Sempre a gente vai ter um termo, uma mudança que vai melhorar e a gente não pode ser impedido de fazer isso. A gente não vai fazer ali por conta de algumas questões de backlog, mas a questão é se você tem medo de fazer ou se você tem algum problema. Então, maravilha, pessoal. Vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Criando marcação de AggregateRoot](../m14-cast-member-entidade/f344-m14-a01-criando-marcacao-de-aggregateroot.md) · [Domínio de CastMember](../m14-cast-member-entidade/f344-m14-a03-dominio-de-castmember.md) →
