---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 2
titulo: "Modelagem da tabela de gêneros e relacionamentos"
duracao: "05:09"
status: transcrita
conteudo_id: 8021
video_id: "08ea9f32-4e85-48f5-a82a-d2f0995afe58"
temas: []
---

# Modelagem da tabela de gêneros e relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [TDD e model de gênero](../m12-infrastructure-genres/f338-m12-a01-tdd-e-model-de-genero.md) · [Implementar transaction](../m12-infrastructure-genres/f338-m12-a03-implementar-transaction.md) →

## Transcrição

**[00:00]** Continuando, então, o que a gente tem que fazer agora? Nós vamos criar a modelagem da tabela, da tabela de genre, e também da tabela para relacionar um genre com as categorias, a tabela vai precisar de um pivô, que vai precisar de um relacionamento de menos de um menos. O ponto importante também, que eu acabei falando, é que a gente vai testar o relacionamento. Sim, é possível a gente fazer um teste de unidade do relacionamento, mas para isso a gente terá que mocar a conexão, seria uma série de trabalhos. A gente consegue pegar essa seção, por exemplo, você não definiu um método de relacionamento do nosso model de genre com categorias, a gente consegue pegar essa seção de outras formas, no próprio teste de integração, em algum ponto aqui do nosso projeto, com a cobertura de teste, a gente pega isso. Então, feita essa consideração, vamos aqui para a prática. Primeiro ponto, a gente tem de models, o nosso genre, e vou criar o relacionamento com categorias.

**[00:47]** Vou criar esse relacionamento de longe e médio, que é de muito para muito, só em categoria. Eu posso criar esse relacionamento também lá no nosso model de categoria, um genre, e só isso. Aqui está ok, agora vamos para a modelagem mesmo da tabela. A modelagem da tabela, a gente já vem aqui no nosso arquivo de migration, que já foi criado. Eu vou copiar e descer as categorias, para adiantar para a gente, fica mais fácil. A única coisa que categorias têm, que as que não têm, é o name.

**[01:35]** A gente vai trabalhar com as tabelas deles também, perfeito. Então, a tabela é isso. E para criar o relacionamento de muitos para muitos, a gente pode criar essa própria tabela aqui, ou seja, a tabela que vai fazer o pivot entre categoria e genre, é bem comum esse tipo de procedimento, mas eu particularmente prefiro criar um arquivo separado, acho que está mais organizado. Então, para isso, você vai dar um ctrl-j que abre pelo terminal, e vai rodar o comando PHP, AXA, Migration, Plate, a nossa tabela vai chamar, até agora, Gen, Table, Migration, Make Migration, perfeito. Criou aqui o nosso arquivo, e aqui é onde a gente vai definir as colunas.

**[02:25]** Não precisa do timestamps, não precisa dessa coluna ID, aqui a gente vai ter uma coluna UID, que é o tipo do lugar que a gente está trabalhando, aqui vai ter o ID da categoria, a gente pega o nome da tabela no singular, underscore ID, e ela vai ser um índice. Também a gente pergunta o nosso genre, genre ID, e também vai ser um índice. E agora falta a gente falar que essas colunas aqui são eficazes, ou seja, para efetivamente trabalhar com o modelo relacional de banco de dados. E tem várias funções, tem gente que não gosta, tem gente que gosta, tem gente que defende, tem gente que não defende, mas enfim, eu vou trabalhar onde eu vou relacionar, sim, os dados. Embora lá no nosso próprio use key, a gente tenha toda a validação por presença, eu tento passar ou inserir um ID inválido, então a gente já tem uma validação para isso.

**[03:15]** Essa lógica, ou seja, essa responsabilidade de verificar isso no momento de inserir, não está com o banco, embora o banco vai validar também como a gente trabalha com o FK, mas perceba que a gente já tem essa dinâmica a nível de software, que é o que tem que ser. Então vamos para o nosso FK aqui, dizer que essa coluna, tem como a gente trabalhar com o ID, mas a gente vai simplesmente trabalhar com o ID, vamos colocar o nosso FK, esse cara aqui, a coluna categorize, ela faz referência, então referências, a coluna ID da tabela categorize, não vou trabalhar com dele de casquete, e eu vou copiar essa mesma lógica e vou colocar o nosso general ID, ela é um FK que referência a coluna ID da tabela de general, pronto, e para finalizar aqui, eu só vou colocar que esses valores são únicos, então eu vou passar um table, UNIX, e o único que eu posso passar é um array, e colocar que o nosso categoria ID é único, de forma que a gente não vai ter duplicado os valores, também eu vou ter que passar um ID de banco, e o general ID também é único, pronto, relacionamento criado, ou seja, tabelas criadas, e agora a hora da verdade, CTRL J aqui, no meu terminal, pega a para migrate, e vamos ver se tem algum erro, criou,

**[04:59]** no migrate, refresh, só para ver se o meu terminal está ok, está perfeito, é isso que eu sei que a gente precisa.

---

← [TDD e model de gênero](../m12-infrastructure-genres/f338-m12-a01-tdd-e-model-de-genero.md) · [Implementar transaction](../m12-infrastructure-genres/f338-m12-a03-implementar-transaction.md) →
