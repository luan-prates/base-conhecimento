---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação de Usuário"
aula: 4
titulo: "Camada de infra de usuário"
duracao: "08:22"
status: transcrita
conteudo_id: 13477
video_id: "02aaebed-dcc2-4826-945e-23dff078ba31"
temas: []
---

# Camada de infra de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação de Usuário](f340-m12-camada-de-aplicacao-de-usuario.md)

← [Corrigindo os casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a03-corrigindo-os-casos-de-uso-de-usuario.md) · [Implementar repositório de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a05-implementar-repositorio-de-usuario.md) →

## Transcrição

**[00:00]** Bom, revisando aquilo que a gente já viu até então, eu já explorei bastante na camada de nossa implementação do capítulo de plano, então a gente já fez a nossa entidade, nossos cases e agora a gente vai para a nossa camada de infra, agora nessa parte aqui. Então aqui em infra, eu defini que a infra vai ficar fora, dentro do próprio arvore, facilita bastante o nosso teste, facilita em vários sentidos, a gente tem aqui esse plano repositório, eu vou dar um ctrl shift s, talvez cale como user repositor, e agora eu dou um nosso replace, então onde tiver plano, eu coloco user, onde tiver plano, coloco user, os climbers, lembrando que a gente faz essa distinção, ok, então os erros aqui que a gente vai trabalhá-los agora, vai implementar o nosso user repositor interface, o que eu tenho que fazer também aqui, não posso esquecer, vou lá no nosso apps provider, a gente criou aqui o nosso repositor service provider, e aqui a gente pode fazer o bind, ou seja, onde tiver utilizando o nosso user repositor interface, eu quero que utilize o nosso user repositor, porque a gente trabalha com inversão de dependência, de forma que uma camada não interfere a outra, então o nosso model de user, o model de user, eu

**[01:42]** vou lá e trabalhar algumas propriedades nele também, o user, nós temos, não tem senha, esse usuário aqui ele é diferente, porque eu não fiz a senha em si, a autenticação vem a partir do QClub, então ele tem um nome, eu vou pegar aqui a nossa entidade user, vou copiar aqui, e o que eu tenho que colocar ali, pronto, no nosso fillable, vou colocar aqui, o nome, o class name, o age, esse hide aqui, porque eu não vou usar isso, o age, o endereço vai ser um relacionamento que depois a gente vai definir, vou criar um endereço, um tipo, esse tipo a gente pode até utilizar o próprio N1 ali, para definir esse tipo, posso criar um type, embora o N1 ali de tipo, ele é um objeto de valor, então o type no final das contas ele entra como um string, aí eu podia ter uma coluna também de tipo, aí nessa coluna eu falarei se é CNPJ ou pessoa física, ele fala, é uma CNPJ, uma pessoa física, esse é para chamar de document, por exemplo, type e document, beleza, então

**[03:28]** class name, last name, age, type e o document, o endereço depois a gente define, o endereço ali, isso, no casting eu posso usar um casting de age, ele é do tipo header, por enquanto apenas isso, eu vou lá na nossa tabela de users, e aqui a gente vai trabalhar essa tabela, então em users o que é que eu vou ter, preset password, vou deixar a sessão aqui, não vai valer nada, password token, essa, posso remover isso aqui também, tá boa, sessão, a gente não precisa de sessão, já que é um API, vem, me embertou que eu não preciso, e vamos lá, vamos trabalhar então, temos o nome, temos o last name, temos o age, age eu vou deixar como header, temos o tipo, esse tipo aqui, posso fechá-lo como enum, aí eu podia até criar uma classe de enum para facilitar isso aí, se for CNPJ ou CPF, e por último um documento, no endereço a gente pode criar uma tabela para fazer um relacionamento de um para muitos ou de um para um, e fica até o seu critério também como você vai trabalhar isso aí, o nome, last name, age, o tipo, sendo CPF ou CNPJ,

**[05:09]** e o próprio documento em si, vou deixar o documento como string, caso tiver 0 à esquerda, beleza, aqui tá feito, com o model definido, aqui também tá feito, depois a gente trabalha aqui no repositório, o que eu já vou fazer também, já vou criar o nosso endereço, recompose, tec, dash, hp-arts-make-2.model, vou criar o nosso model chamado adress, e menosenho para o gráfico de migration, o migration foi criado com o endereço, adress, ele aqui, o nosso bridge, number, a gente colocou isso e pega o nosso address, bridge, city, state, country, zip code.

**[06:15]** Pronto, aqui faltou que eu definir também o id do tipo user, nos form, ind o id, user id, ele já faz referência à tabela user, ele já tá aqui, ele já consegue fazer isso, e agora eu venho no nosso model de user, antes disso, eu vou no model de endereço, definir o nosso fillable, perfeito, eu vou criar um relacionamento, return user, relacionamento do tipo belongs to, é de um para um investido, belongs to, perfeito, aqui no user, relacionamento, verdade, no model, no model de user, eu crio o relacionamento para retornar o endereço do usuário.

**[07:27]** Adress, pronto, relacionamento de um para um, ele é um para um inverso, tá pronto, tá pronto, tá pronto, e eu posso fazer esse migration se eu quiser, PHP artisan, response fresh, para deletar as tabelas e criar de novo, com a nova estrutura, só para ver se tem algum erro, ó, deletou, criou de novo, a gente tem todas as tabelas aqui bonitinhas, e com isso então a gente consegue partir para esse repositório, justamente o que a gente vai fazer a partir de agora, então é isso aí, e bora continuar.

---

← [Corrigindo os casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a03-corrigindo-os-casos-de-uso-de-usuario.md) · [Implementar repositório de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a05-implementar-repositorio-de-usuario.md) →
