---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "Introdução e Conceitos"
aula: 7
titulo: "Tipos de Colunas"
duracao: "04:06"
status: transcrita
conteudo_id: 19044
video_id: "723aff42-fa5f-4ef4-831b-02cd840c54fb"
temas: []
---

# Tipos de Colunas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [Introdução e Conceitos](f427-m01-introducao-e-conceitos.md)

← [Fk Foreign Key](../m01-introducao-e-conceitos/f427-m01-a06-fk-foreign-key.md) · [Instalando o Mysql](../m02-hands-on/f427-m02-a01-instalando-o-mysql.md) →

## Transcrição

**[00:00]** Embora eu já tenha adiantado esse formato que a gente pode trabalhar de dados, ou seja, tipos aceitos, aqui eu vou trazer os principais tipos que a gente tem e detalhar um pouco eles, embora eu já tenha trazido spoilers sobre cada um. Então inteiro, a gente cadastra apenas números. Então, por exemplo, tem uma coluna, a tabela, users, onde eu vou armazenar todos os meus usuários, e nessa tabela a gente tem as colunas. Então eu posso ter uma coluna do tipo int, cujos valores que vão ser aceitos naquela coluna são apenas valores inteiros. Beleza? Um próximo caso seria um decimal, onde a gente guardaria, por exemplo, os valores para dinheiro. Um formato muito comum é 10,2. Dependendo, você coloca mais casas decimais. Você tem ali uma variação de moedas muito grande. Então, você simplesmente muda esse valor aceito aqui. Então, 10,4, 11,4. Depende muito do caso.

**[00:49]** Então, você coloca números, não mais números inteiros. 10, 20, 30. Você coloca 10,44. Então, seria um valor decimal. Baixar. Por padrão no MySQL é 255, então você consegue colocar um texto de até 255 caracteres. Bastante atenção aqui no caso do VARCHAR, porque o VARCHAR, você falou assim, essa coluna é 255, então você só consegue colocar uma string de até 255 caracteres. Então, se você coloca mais ou menos, quanto menos melhor, porque ele vai guardar menos espaço em disco. E também disco, embora seja um recurso menos caro, quando a gente pensa em nuvem, ele é um recurso que tem seu preço. Ele tem seu custo, então o storage dele também conta. Então, você sempre tem que pensar bem sobre isso.

**[01:35]** Então, aqui no VARCHAR, a gente consegue ter uma string com um tamanho fixo, máximo permitido. Então, por exemplo, um e-mail, você não vai colocar um e-mail com, por exemplo, 300 caracteres. Não faz sentido. E o texto, então, se você tem um blog, por exemplo, que tem um texto longo ali, uma descrição muito grande, então você coloca um texto sem problema. Mas só coloca texto, porque ele não tem limite de caracteres, é um limite prático. Então, você só coloca um texto se realmente for necessário um texto. Se a quantidade de caracteres que eu vou colocar ali realmente for grande. Outro formato. Aqui do VARCHAR ainda tem um CHAR, que depois eu vou falar sobre ele. O CHAR tem as suas características, mais à frente eu exploro um pouco mais. Mas voltando aqui, a gente tem o DATE, DATETIME e o TIMESTAMP. Então, DATE, a gente armazena uma data. Então, ano, dia e mês.

**[02:22]** DATETIME. Então, a gente coloca ano, mês, dia e horário. E o TIMESTAMP é o formato de timestamps que a gente pode armazenar também. Então, o próprio MySQL aceita esses formatos aqui. Boolean, eu já disse, que é um verdadeiro ou falso, true ou false. Que no final, se você coloca um true para ele, o formato ali por baixo é um tinyint. Que basicamente você vai colocar um 1, ou seja, a quantidade de máscaras que ele vai aceitar é apenas 1, e você coloca 1 para True e 0 para False. No final, é isso. E BLOB, esse que eu realmente não recomendo utilizar, porque você consegue salvar dados binários, então você tem um arquivo, Uma imagem, você quer persistir isso no banco, você até pode, é possível, mas não é recomendado, porque além de... Do storage ficar muito caro, muito pesado e ser difícil de processar, porque você está pegando um vídeo, por exemplo, transformando em um blob e está salvando o vídeo puro no banco. É possível?

**[03:18]** Beleza, é. Mas nem tudo que é possível é viável. Então eu super sugiro que não utilize. Quando você trabalha com imagem, joga para um storage, um bucket, enfim, um S3, qualquer lugar, mas não armazene no banco. Você até pode. Depende do caso, depende do tipo de... Tem sistema que realmente precisa, às vezes um sistema tem uma editoria muito forte, você não pode persistir os dados de forma externa, tem que persistir o sistema governamental, beleza. Nesse caso, tem esse formato que é possível você guardar esse tipo de arquivo, então você salva um dado binário diretamente nesse tipo de coluna. Obviamente, existem outros tipos que a gente vai explorar ao longo do nosso curso aqui, mas, de forma geral, esses aqui são os principais e vão atender... 99,9% das aplicações que você for desenvolver. Beleza? É isso aí e bora continuar.

---

← [Fk Foreign Key](../m01-introducao-e-conceitos/f427-m01-a06-fk-foreign-key.md) · [Instalando o Mysql](../m02-hands-on/f427-m02-a01-instalando-o-mysql.md) →
