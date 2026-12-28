---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 6
titulo: "Conceitos fundamentais 4"
duracao: "03:29"
status: transcrita
conteudo_id: 18686
video_id: "ecbe89c7-046a-4114-b7da-b000c50575db"
temas: []
---

# Conceitos fundamentais 4

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [04 - Conceitos fundamentais 3](../m01-conceitos-fundamentais/f426-m01-a05-04-conceitos-fundamentais-3.md) · [Conceitos fundamentais 5](../m01-conceitos-fundamentais/f426-m01-a07-conceitos-fundamentais-5.md) →

## Transcrição

**[00:00]** Bom, vamos fazer aqui uma demonstração rápida sobre essa questão do check. Eu conectei aqui em uma base. É a base que a gente vai fazer outras demonstrações aqui no decorrer do curso. Mas vamos fazer essa primeira para a gente conseguir ver o check aqui em funcionamento. Vamos criar uma tabela. Uma tabela pequenininha aqui. Create table. A tabela vai chamar conta, por exemplo. E aí ela vai ter aqui, conta. Ela vai ter um id, que vai ser um serial. Ela vai ter também uma coluna que chama nome com text, text, sem limitação, sem quantidade de caracteres. E ela já vai ter uma restrição aqui, ela vai ser not null.

**[00:56]** E ela vai ter também aqui uma coluna de saldo, que vai ser numeric. Vai ser numeric e ela vai ter um check. O check vai ser o seguinte. Saldo tem que ser sempre maior ou igual a zero. Ou seja, eu não posso ter um saldo negativo. É isso. Vamos ver se deu certo. Tabela criada. Beleza. Tabela está criada. Não tem nenhum dado nela. Vamos inserir um dado nela. Insert into. Opa. Insert into. Vamos inserir então na tabela conta. Os valores nome e saldo. E aí os valores serão. Vamos lá. O nome vai ser. Peste.

**[01:46]** E o saldo vai ser menos 10. Vamos ver. Menos 10. Opa. A nova linha de relação conta viola a restrição de verificação. Conta saldo check. O registro contém menos 10. Ou seja, eu não posso inserir dados menores que zero. Vamos fazer de novo, só que inserindo 10. Será que vai dar erro? Inseriu. Ou seja, o check na hora do insert já faz isso. A gente disse que não pode ser nulo também o nome, né? Vamos tentar fazer um nome nulo? Vou explicitamente declarar aqui. O valor nulo da coluna nome da relação conta viola a restrição de não nulo. Então, aqui a gente tem uma visão já... de como as constraints protegem os nossos dados e as nossas tabelas, né? Por isso que é importante.

**[02:40]** Pô, eu coloquei um not null na minha API, mas será que é o suficiente? Será que não pode dar problema? Será que ninguém pode vir aqui e inserir direto na base uma informação nova para o script? O saldo, a mesma coisa. Eu inseri um saldo negativo aqui no caso que a gente pôs o check, né? Será que a minha aplicação, sei lá, um dia ela faz uma conta que dá negativo lá e eu inseri negativo aqui e não podia? Então, é muito importante a gente utilizar constraints e checks para garantir que a regra de negócio seja aplicada dentro do nosso banco, certo? Então, essa é a demonstração simples para a gente ver isso um pouco na prática. Vamos falar um pouquinho no próximo vídeo aqui sobre offset, que é importante também, certo? Então, até o próximo vídeo.

---

← [04 - Conceitos fundamentais 3](../m01-conceitos-fundamentais/f426-m01-a05-04-conceitos-fundamentais-3.md) · [Conceitos fundamentais 5](../m01-conceitos-fundamentais/f426-m01-a07-conceitos-fundamentais-5.md) →
