---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 7
titulo: "Testes de integração e implementação do update de cast members"
duracao: "07:02"
status: transcrita
conteudo_id: 8148
video_id: "91431004-cd11-4bfb-a8eb-c0d9b05bf4ee"
temas: []
---

# Testes de integração e implementação do update de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [Testes de integração e implementação da paginação de cast members](../m17-infra-de-cast-members/f338-m17-a06-testes-de-integracao-e-implementacao-da-paginacao.md) · [Testes de integração e implementação do delete de cast members](../m17-infra-de-cast-members/f338-m17-a08-testes-de-integracao-e-implementacao-do-delete-de.md) →

## Transcrição

**[00:00]** Vamos agora implementar então o nosso update, mas antes de implementar ele, obviamente a gente tem que criar o nosso teste. E, novamente, o update entra em dois casos, o que é interessante a gente fazer esse teste aqui. Primeiro, se eu passo um ID inválido, ou seja, um Cast Member, uma entidade cujo ID não existe no banco. O que eu tenho que fazer? Tem que selecionar um exception. Então vamos testar primeiramente este caso. Exatamente como a gente fez ali no find. Você quer copiar aqui do find? Aqui, onde a gente está no exception. Cadê? Cadê? Este. Aqui, vai vir para baixo. Então, teste update not found. Update. Vamos testar aqui, vai estar no exception. Quando eu passar justamente uma entidade cujo ID é inválido.

**[00:46]** Quando eu passar pelo nosso método update, uma entidade falsa. Então, eu vou criar uma entidade falsa aqui. Entity. Recebe new Entity. Vou passar um name. Qualquer coisa. E eu vou passar também um type. Aqui são as formas que eu preciso passar. Então, eu pego um Cast Member type. E vou pegar aqui um type qualquer. Diretor. Perfeito. Ok. Neste caso aqui, ele vai gerar um ID para mim. No momento, ele vai entender que eu estou criando. Ou seja, ele entende que eu estou querendo persistir uma nova entidade. Então, ele gerou um ID novo aqui para mim.

**[01:32]** Um novo ID. Um novo Value Over. Logo, este ID não existe no banco. Então, se eu passar este ID aqui. Ou seja, se eu passar esta entidade. E ela tem um ID que não tem persistido no banco. Ele tem que estar exceto. Eu só rodo este teste que obviamente vai falhar. Falhou. Maravilha. E agora eu vou fazer, passar pelo teste. Então, para você passar pelo teste. C. Data. Database. Recebe. Ou seja, se não existir este dado aqui. Vai na Lua. This. Model. Find. Pego o ID da entidade. Se não encontrar este dado. Eu vou instalar um exception. Basicamente a nossa.

**[02:18]** True. New. Not Found. Exception. Eu vou até pegar uma mensagem de print. Para não ter que. Duplicar isto. É mais fácil. Beleza. Então, se encontrou. Vai instalar o exception. Se encontrou. O que eu vou fazer. Ele já está implementado. Vou só passar aqui. Vou rodar de novo. Vou fazer o teste. Não passou. Não passou. Não passou. Cast Member ID. Indefinível. Variável. Cast Member ID. Deixa eu ver aqui. Cast Member ID. O ID é este daqui. Roda de novo. Passou. Beleza.

**[03:04]** E agora nós vamos realmente fazer o update. Então eu pego. Bebedeira. Ou seja, o dado está no imóvel. Vamos no appdate. E aqui. Eu atualizo o que tiver que atualizar. No caso. A gente está atualizando. Apenas o name. Então. O nome. Apenas o name. O type não permite atualizar. Mas se você quiser atualizar o type também. Fica até o que se pede. Porque a gente vai receber entidade com tudo que tem que atualizar nela. Eu vou atualizar o type também. Se depois eu quiser mudar. Aqui na camada de depositor já está pronto. Beleza. Então eu vou pegar aqui.

**[03:50]** O name. Seria o novo name. E eu vou passar o type. Para colocar o meu type. Vai receber justamente o nosso castmember. Type. Já que eu quero que é um enum. Então beleza. Estou permitindo ter o nome e o tipo. Se o tipo já estava, o jeito já era. Persiste com o mesmo jeito. E por último aqui. Agora eu faço um. Refresh. Para atualizar essa propriedade. Ou seja. Atualizar o nosso objeto do model aqui. E por último. Eu retorno. Como ele espera aqui um castmember. Eu converto. Então eu faço um. Converte-to-entity. Já convertei o nosso dbData.

**[04:36]** Com os dados atualizados no banco. Para o tipo entidade. Só isso e nada mais. Agora vamos ver um novo teste. Do playclick método. Deve ter feito o teste antes de ter feito a implementação. Agora eu não espero que. Está no exception. Por que? Agora eu boto a entidade. Então se eu inserir a entidade no banco. Castmember. Recebe new model. Vector. Great. Agora eu estou realmente. Algo no banco. Então aqui eu vou carregar o id. Sendo o new value. Ou seja. O nosso id. Eu estou renamendo.

**[05:22]** Esse import aqui. Porque sempre me incomoda. Isso simplesmente o id. A gente tem vários id em vários lugares. Aqui que. Test value object. O id. Eu simplesmente estou colocando. Não só o value object. Porque a gente pode ter outros objetos de valor no nosso projeto. Agora eu estou passando o id. Estou passando o id equivalente. Ou seja. O id que realmente existe no banco. Passando o nome. O type. E eu nem vou passar a data. Porque importa para a gente as outras informações. Mando atualizar. Tiremos um response. Que vai ser o name.

**[06:10]** New name. Ou seja. Não vai ser atualizado. E agora eu vou verificar se existe no banco. Para verificar se realmente atualizou. Porque antes tinha. Um nome de uma forma. Asset. Not Equals. Ou seja. Tem que ser diferente. O nome que tinha. O nome que tinha. Era este. E agora. Um novo nome. Então tem que ser diferente. E eu vou usar um Asset Equals. Também. Para verificar se realmente atualizou no banco. Colocando este nome. Modo de novo.

**[06:58]** E passou de primeira. É isso aí. E bora para o nosso próximo teste.

---

← [Testes de integração e implementação da paginação de cast members](../m17-infra-de-cast-members/f338-m17-a06-testes-de-integracao-e-implementacao-da-paginacao.md) · [Testes de integração e implementação do delete de cast members](../m17-infra-de-cast-members/f338-m17-a08-testes-de-integracao-e-implementacao-do-delete-de.md) →
