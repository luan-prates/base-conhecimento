---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 9
titulo: "Testes integrados do método update do gateway de categoria"
duracao: "05:27"
status: transcrita
conteudo_id: 8424
video_id: "2579e8c5-9087-467a-ac9f-3e1b465c03a7"
temas: []
---

# Testes integrados do método update do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Testes integrados do category repository para cenários not nullable](../m06-infraestrutura-e-categoria/f330-m06-a08-testes-integrados-do-category-repository-para.md) · [Implementando o método update do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a10-implementando-o-metodo-update-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o método de update da categoria. Ou melhor, o TDD do update da categoria. O teste antes e depois, na próxima aula, a gente implementa de fato o método. Vamos lá, eu estou aqui no nosso CategoryMySQLGatewayTest. Eu vou fazer o seguinte, eu vou copiar esse cara. Vou colocar aqui embaixo. Ok, então, deixa eu colapsar o menu para ficar focado aqui no centro da tela. A gente tem o ExpectedName, Description e IsActive. Eu vou gerar uma categoria com as informações erradas aqui para a gente garantir que está atualizando de fato.

**[00:55]** Então, vamos supor que era assim. Então, o filme e o NullableDescription, a gente vai persistir esse cara. Então, vamos chamar o nosso CategoryRepository.Save. A categoria já está para a EntityForum. Beleza, eu vou colocar SaveNFlush aqui para ele já enviar para o banco de dados. A partir deste momento, a gente deveria ter um cara aqui persistido. Então, já temos esse cara. E agora a gente vai chamar o nosso Update. Então, Update passando os novos valores, que vai ser o seguinte. Acategory.Clone.Update. Passando o novo Name, o novo Description e o ExpectedIsActive.

**[01:49]** E esse cara é o equivalente a UpdatedCategory. FinalVar. Vou quebrar uma linha aqui no Update. E aí a gente vai passar esse cara para cá. Beleza. Então, agora a gente tem a nossa categoria aqui. Ele vai atualizar. Depois que voltar do método de Update, a gente vai acertar que continua tendo só um cara no banco, o que faz sentido. Porque é um Update, não um Create. E a gente está verificando que o que retornou aqui, o ActualCategory, está de fato com o que a gente espera.

**[02:40]** Só tem um detalhe aqui que o método UpdatedAt, da nossa categoria, deve ser Before do novo UpdatedAt. Afinal, a gente chamou o método Update ali. Beleza. Então, acerte True. E o DeleteAt continua igual, que é Nulo. Aqui a mesma coisa. Então, vou pôr o Updated para cá também, que é a informação que pegou do banco. E aí a gente vai executar o teste. Ele vai falhar e na próxima aula a gente vai fazer esse teste passar, criando a implementação de fato. Combinado? Então, só repassando o teste aqui. A gente colocou os Expected Descriptions finais aqui.

**[03:31]** Criamos uma categoria com os valores inválidos. Acertamos que no banco não tinha nada. Persistimos a categoria com os valores inválidos, para que a gente possa fazer a atualização de fato. Fizemos o Assert do Count, que agora ele tem 1. Chamamos o Update, lembrando que a gente está fazendo um clone aqui. Então, a gente vai atualizar uma nova instância, para não refletir nessa instância aqui. Passamos para o Update. Na volta, acertamos que ainda tem 1, que de repente esse Update não foi um Create Invalid, o que pode acontecer. E fizemos os Asserts aqui de todos os valores, e depois fizemos uma busca no banco de dados para fazer os Asserts dos valores que estavam persistidos no banco.

**[04:20]** Esse cara a gente também poderia colocar aqui. Depois desse cara, a gente pode colocar ele aqui. Current Actual Invalid Entity, e fazer o Assert desses caras aqui. Actual Invalid Entity, que é o equivalente a estes valores aqui. Garantir que no banco foi persistido de fato com os valores inválidos. Vamos aqui, executar o nosso teste. Ah, ele vai quebrar, claro, porque a gente não implementou.

**[05:09]** Mas é uma maneira de a gente garantir que realmente ele persistiu no banco com os valores inválidos. E aí depois a gente chamou o método Update, e fez todas as atualizações. Então, vejo vocês na próxima aula.

---

← [Testes integrados do category repository para cenários not nullable](../m06-infraestrutura-e-categoria/f330-m06-a08-testes-integrados-do-category-repository-para.md) · [Implementando o método update do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a10-implementando-o-metodo-update-do-gateway-de.md) →
