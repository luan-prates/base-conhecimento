---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade categorias"
aula: 10
titulo: "Implementando demais validações com TDD"
duracao: "11:42"
status: transcrita
conteudo_id: 8330
video_id: "7d4f4529-2dee-41f4-8a4c-640fe9198f84"
temas: []
---

# Implementando demais validações com TDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade categorias](f330-m03-entidade-categorias.md)

← [Refinando nossas exceptions](../m03-entidade-categorias/f330-m03-a09-refinando-nossas-exceptions.md) · [Comportamento de ativar e inativar uma category](../m03-entidade-categorias/f330-m03-a11-comportamento-de-ativar-e-inativar-uma-category.md) →

## Transcrição

**[00:00]** Olá a todos, sejam muito bem-vindos. E agora tá na hora da gente dar continuidade. Na aula passada a gente criou exceptions que dizem mais sobre o que elas estão fazendo. Então a gente tem a domain exception, que estende a no-stack-trace exception. É uma exception muito importante, como eu comentei com vocês, que ela inibe suppression e readable-stack-trace e false. Então ela não vai ficar enchendo a stack-trace. Isso em uma aplicação de alta performance é muito importante, porque é uma parada muito custosa. E tá na hora da gente continuar a implementar o nosso validator. Se a gente lembrar aqui, o nosso validator ainda não tem quase nada. Ele só estava fazendo uma validação para a gente testar o handler throwsValidationHandler.

**[00:49]** Então agora a gente tem que continuar, e nada mais justo, a gente continuar implementando com TDD. Então vamos começar a fazer uns testezinhos a mais. Eu vou copiar esse teste anterior. Vamos colocar aqui pra baixo. E vamos continuar. Qual que a gente vai criar aqui? A gente fez o invalid newName, então agora a gente tem que criar o invalid emptyName. E esse é o invalid emptyName. Pra ficar um pouquinho mais simples aqui, a gente não precisa ter essas variáveis.

**[01:35]** O expected, a gente pode passar direto, mas vamos continuar. Eu gosto de colocar as variáveis aqui antes pra ficar mais claro tudo que a gente está passando. Combinado? É só bater o olho aqui e você já vê o que é o esperado. Então agora a gente vai passar o blankName, que é um nome com um conteúdo vazio. E a gente espera que a mensagem de erro é shouldNotBeEmpty. Beleza. A gente vai rodar esse teste, vamos ver o que vai acontecer. E ele falhou. Por quê? Porque a gente ainda não tem a validação. Estamos fazendo os TDDs. Vamos continuar fazendo os TDDs aqui.

**[02:20]** Depois que a gente passou o nome vazio e o nome nulo, a gente pode ir pro terceiro teste que é invalid nameLength less than 3. Lembra lá no nosso slide? Se tiver menos de 3 caracteres, ele é inválido. Então vamos colocar aqui e um espaço. Por quê? Porque ele não tem 3 caracteres, ele tem um espaço. Então o ideal é que seja feito um trim e vai sobrar apenas 2 e ele vai sair inválido.

**[03:07]** E aí a mensagem de erro é nameMustBeBetween 3 and 255 characters. Então o nome deve ter de 3 a 255 caracteres. Beleza. Vamos para o nosso próximo teste que, como você já pode imaginar, é nameLength greater or more than 255. Agora, se tiver mais de 255, ele deve retornar um erro. E aí, meu povo, a gente vai utilizar do nosso querido gerador de lerolero.

**[03:58]** Aqui então, gerador de lerolero. Poderia ser um gerador de lorenypson, não tem problema. Mas vamos colocar aqui um gerador de lerolero. E aí a gente vai utilizar aqui também o novo... Vamos ver quantos caracteres. Ah, tem bastante caracteres, não precisa de tanto. Vamos ver aqui quantos que tem. Aqui já é suficiente. Então a gente vai colocar aqui, agora de linha, o bloco de texto que agora no Java é permitido. Vamos escrever aqui também.

**[04:43]** E a gente escreve uma linhazinha aqui também. Beleza. Então, ao receber essa stringona, a gente também deve retornar o erro. Fechou? Bom, agora falta só o último teste que é se a gente receber uma descrição, só que a descrição não tem validação. Então é bom a gente testar. Vamos testar, só que vamos testar copiando o método correto. Vamos só copiar o nome do anterior. Agora a gente vai passar uma descrição vazia.

**[05:52]** Receive OK. Então a gente vai passar uma descrição vazia aqui. A gente vai chamar o nosso queridinho validate. E com um assertions does not throw. Bom, beleza. Então a gente espera aqui que a gente vai chamar o nosso querido validate com uma descrição vazia e que ele não vai lançar uma exception. Porque está tudo bem a gente começar com uma descrição vazia. E um outro cara aqui que é se a gente começar giving a valid false, isActive.

**[06:51]** Então se a gente já passar um isActive false, não deveria ter problema também. A categoria mais assistida. Então a gente vai passar um isActive false, ele não deveria ter problema algum. A diferença é que expected name isActive vai ser igual ao false. Not null, not null e assert. Aqui a gente deveria ter um assert not null. Porque ele já vai ser cadastrado como false. Então ele por padrão já vai ser deletado. Então vamos lá. Vamos executar todos os nossos testes.

**[07:37]** Vamos ver tudo quebrando. Eu só executei um. Vamos executar a classe inteira aqui. Vamos executar a classe inteira enquanto executa. Está vendo, tudo quebrou. Vamos lá para os nossos validations. Aqui dentro de category validator. E vamos implementar os validadores. O primeiro, a gente já tinha deixado aqui um dummy que é o do name. Mas vamos fazer o seguinte. Vamos apertar Command Option M para extrair para o método. E vamos extrair para o método chamado checkNameConstraint. Então o que esse cara vai fazer? Ele vai verificar se o nome de fato está correto ou não.

**[08:23]** Aqui então, vamos lá. Primeiro a gente está vendo se está nulo. Mas esse cara, como a gente teoricamente vai usar para várias coisas, vamos assinalar ele para uma variável. Então finalVarName. Se var for nulo, a gente dá um return aqui porque a gente não quer continuar para as próximas validações. Essa validação de name já está suficiente. A gente faz o append nela e ok. Se não, se var for isBlank, a gente vai append aqui, shouldNotBeEmpty. Do contrário, vem a última validação. Então se name.length. E aí a gente pode também colocar uma variável aqui.

**[09:09]** finalInt.length por maior que 255 ou length por menor que 3. A gente vai também colocar um erro. E esse aqui, por ser o último, não precisa de um return. Então vamos pegar a mensagem de erro que a gente colocou aqui. Só para ficar coerente. Vamos colar aqui. Beleza. Vamos rodar os testes, mas vai quebrar o último teste aqui. Que é este teste do active. Porque aqui a gente está passando um deletedDate. Sempre como nulo.

**[09:54]** A gente não está colocando se ele vier um isActivelyFalse. Então a gente pode criar um novo cara aqui que é o seguinte. deletedAt igual. isActive. Então se for active, vai ser nulo. Se não, vai ser null. Beleza. E agora aqui a gente pode rodar todos os nossos testes. Vamos ver. Opa, teve um que ainda está falhando. Vamos ver o que ele falhou. Cadê? Cadê? Esperou lançar uma exceção, mas nada foi lançado.

**[10:45]** Ok. Vamos ver porque ele não lançou. Ah, foi nesse de cima. Ah, então. Com o 3dd a gente já pegou um cara. O ideal é que a gente coloque um Trim aqui. Trim. Lembra que eu comentei? Vamos fazer um Trim para ele tirar os espaços vazios. E aí uma vez que a gente tira o espaço vazio, a gente vê quantos caracteres realmente tem esse cara. A gente tira o espaço vazio das pontas. E aí agora sim. Ele passou. Combinado? Bom, na aula de hoje a gente implementou mais validações. Fizemos um TDD em cima das validações, o que nos ajudou a pegar um probleminha aqui que foi a falta do Trim.

**[11:36]** E na próxima aula a gente continua então. Muito obrigado. Vejo vocês na próxima aula.

---

← [Refinando nossas exceptions](../m03-entidade-categorias/f330-m03-a09-refinando-nossas-exceptions.md) · [Comportamento de ativar e inativar uma category](../m03-entidade-categorias/f330-m03-a11-comportamento-de-ativar-e-inativar-uma-category.md) →
