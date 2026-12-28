---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 14
titulo: "Tdd e atualizar a entidade"
duracao: "05:15"
status: transcrita
conteudo_id: 10822
video_id: "19e15445-ca27-418e-b6cb-ef602999fe41"
temas: []
---

# Tdd e atualizar a entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Tdd ativar e desativar a entidade](../m05-domain-category/f339-m05-a13-tdd-ativar-e-desativar-a-entidade.md) · [Usar trait nas entidades](../m05-domain-category/f339-m05-a15-usar-trait-nas-entidades.md) →

## Transcrição

**[00:00]** Continuando a mesma pegada aqui de adicionar comportamento, agora o que nós vamos fazer? A gente vai atualizar a nossa entidade. Então, o que eu vou atualizar? O nome? A descrição? No caso, se for ativar e desativar, a gente já tem método específico para isso. Mas, por exemplo, eu posso atualizar o nome e a descrição, posso atualizar o nome ou a descrição, posso atualizar um ou outro, os dois, como você quiser. Então, agora aqui ó, update. Então, aqui tem uma categoria normal, beleza. Vou colocar aqui com a description. Description qualquer. Description válida, com desk. Isso aqui vai estar tudo certo. E agora, o que a gente vai fazer?

**[00:45]** Eu vou chamar o método update para atualizar esse cara. Vou falar que lá dentro tem um parâmetro chamado name. Vou passar o nome para update name. Depois a gente tem que garantir também que quando atualizou, não quebrou as validações. E para a description, eu vou fazer um update desk. Beleza. Então, o valor agora, a gente vai testar se realmente atualizou. Então, o nome, o name, ele precisa ser igual a update name. E a description precisa ser update desk.

**[01:32]** Então, eu estou verificando se realmente atualizou. Beleza. Vou testar um segundo cenário aqui, onde eu chamo de novo. Vou testar dentro do mesmo método aqui, já que é a mesma atualização. Onde eu vou atualizar apenas o nome e a descrição não. Então, perceba, eu vou deixar a descrição original. Então, ele tem que permanecer nessa mesma desk. Eu chamo aqui de updated name. Vai atualizar o nome e a descrição tem que permanecer a mesma. Beleza. Essa roda obviamente vai falhar, tem que falhar mesmo. E vamos criar nosso método update e criar essa lógica nele. Então, eu vou adicionar um novo comportamento.

**[02:18]** Public function update. Vou falar que o retorno é void. E aqui no update, eu vou receber um parâmetro, conforme a gente descreveu lá. Um string name, o name é obrigatório. E vou receber uma string description, porém a description é opcional. Então, o que a gente faz aqui? Então, eu pego o nosso disname, recebo o novo name. E a description muda um pouco. Description. O que eu posso fazer? Se a description for nu, eu não posso atualizar o estado para nu. Eu tenho que pegar o que já tinha. Então, eu verifico se informou a description. Eu pego o valor dela. Caso contrário, eu pego o valor que já tinha na description.

**[03:05]** Então, se continuou nu, se continuou int, não int. Se fosse qualquer string, continuaria esse mesmo valor. Pronto. Comportamento adicionado. Então, eu dou esse aqui. Voilá. Passou de primeira. Legal. A gente já garantiu que esse comportamento atualizou do jeito que deveria. Ainda dá tempo, o que a gente pode fazer agora? E se eu atualizo no segundo cenário? O que está para baixo? Valores inválidos. Vou mudar isso aqui. Remover essa parte. Deixar apenas a primeira verificação. Não precisa nem fazer o inspect. Aqui é o que eu quero. Eu quero que ele lance um exception. Um show de update. With.

**[03:51]** Invalid. Show. Exception. With. Update. With. Invalid. Valid. Então, se eu tentar atualizar com um valor inválido. Passando aqui. Dois caracteres para o nome. Tem que lançar a exceção. Deve. Aqui está criando um estado inválido. Agora eu vou atualizar passando assim. Ele não vai dar o erro. Por quê? Vou usar um throws. Tem que lançar aqui. Int. Validation. Exception. Ele não vai passar. Por quê? Porque a gente não validou o nosso update. Vamos salvar daqui. A gente não validou. Então, perceba. Nosso teste está garantindo mais um comportamento da nossa entidade. Então, como que eu faço para isso aqui funcionar?

**[04:36]** Simples. Vem aqui. E faça um dis. Validate. E agora, toda vez que eu atualizar. Ele também valida. Isso é algo bem importante. O nosso teste garante isso. Eu boto aqui. Passou. Por que passou? Porque justamente. A gente está validando. Eu nem preciso validar a descrição. Porque a gente já viu que está validando. Então, a garantia é ter certeza. Quando eu chamar o nosso meta-update. Ele também valida. E com isso a gente já conseguiu cercar. Também essa possibilidade. E com isso, então. O nosso comportamento. Funcionou com sucesso. Ou seja, o comportamento de atualizar. Nossa entidade de categoria. É isso aí. E bora para a próxima aula.

---

← [Tdd ativar e desativar a entidade](../m05-domain-category/f339-m05-a13-tdd-ativar-e-desativar-a-entidade.md) · [Usar trait nas entidades](../m05-domain-category/f339-m05-a15-usar-trait-nas-entidades.md) →
