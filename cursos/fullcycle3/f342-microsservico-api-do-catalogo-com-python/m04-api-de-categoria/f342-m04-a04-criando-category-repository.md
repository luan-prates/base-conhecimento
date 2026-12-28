---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "API de categoria"
aula: 4
titulo: "Criando Category Repository"
duracao: "04:19"
status: transcrita
conteudo_id: 14939
video_id: "294dbdc0-7b65-4dff-85f3-27edf9caf82e"
temas: []
---

# Criando Category Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [API de categoria](f342-m04-api-de-categoria.md)

← [Criando Category Domain](../m04-api-de-categoria/f342-m04-a03-criando-category-domain.md) · [ListCategory Use Case](../m04-api-de-categoria/f342-m04-a05-listcategory-use-case.md) →

## Transcrição

**[00:00]** Agora, pessoal, a gente vai criar o nosso repositório, ou melhor, só a interface do nosso repositório que vai ser responsável por interagir com, no nosso caso, um Elasticsearch. Mas, mais uma vez, a gente vai criar isso de maneira que o nosso domínio ou o nosso use case não tenha que saber qual é a implementação por baixo dos panos. O nosso use case não pode depender diretamente do Elasticsearch. Ele tem que depender de uma interface, que é mais abstrata, Elasticsearch. Ele tem que depender de uma interface que é mais abstrata e implementações também vão depender dessa interface, seja um Elasticsearch, seja se a gente estivesse utilizando o MySQL diretamente ou algo assim, o importante para a gente é sempre a interface a ser definida. E nesse caso, a gente vai ter uma interface bem simples. Vamos criar aqui logo o nosso CategoryRepository. CategoryRepository. Tá bom? A nossa interface vai ser basicamente a seguinte.

**[00:47]** Vai ser um método search. Ou melhor, já vamos criar aqui a classe CategoryRepository. Ela vai ser uma classe abstrata. Então ela vai herdar de ABC. Vamos ter um AbstractMethods. E aqui a gente vai chamar esse método de search. Por exemplo, algo bem simples. E aqui vai ser o seguinte. O que esse search vai receber? Ele vai receber a página, que vai ser um inteiro por padrão 1, caso não seja passado. Vai receber o per page, que vai ser aqui, por exemplo, a gente pode colocar igual a 5 por default. Então, caso não passe nada, o default vai ser 5. Vai receber o search, que vai ser um argumento, vai ser uma string, e aqui, inclusive, vou fazer o seguinte, só para evitar, para a gente diferenciar se essa string foi passada como uma string vazia ou se não foi passada, eu vou falar que ela, por padrão, é none, tá bom? E não uma string vazia.

**[01:38]** E o sort, mesma coisa, tá bom? Por padrão vai ser none, então por padrão eu não estou ordenando por um campo diretamente, e direction a gente vai passar aqui uma string também, a princípio pode ser, opa, ASC, por exemplo, mas para evitar ficar utilizando isso aqui de hardcoded, a gente pode criar um enum, a gente vai criar aqui, por exemplo, sort direction, que vai ser um string enum, A gente vai criar aqui por exemplo, sort direction que vai ser um string enum só porque é um enum mais fácil de utilizar do Python. E a gente vai ter aqui o Compile.js já até acertou o que eu quero um ask e um desk. Tá bom? Então vamos salvar aqui, vamos alterar esse cara aqui de direction para sort direction. E por default ele vai ser ascendente. Beleza? E deixa eu terminar aqui de importar o que a gente precisa.

**[02:27]** Importar esse abstract methods também. E o que esse método vai retornar? Ele vai retornar uma lista de category. Perfeito? Então, aqui, importa a category. E raise not implemented error. Not implemented error. Por quê? Porque esse cara aqui é só uma interface uma classe abstrata que está definindo uma interface que repositórios de categoria devem utilizar então essa é o que a gente vai estar passando para ele, isso é uma boa diferença entre como a gente fez no nosso outro projeto, onde acho que se não me engano a paginação e essas coisas de listagem e tudo mais, estavam sendo feitas na camada de aplicação. Agora a gente vai delegar tudo isso para o nosso banco de dados, o que inclusive costuma ser mais eficiente, principalmente tratando-se de Elasticsearch, que é especializado em fazer buscas, tá bom?

**[03:16]** Então é por isso que agora esses atributos vão ser passados diretamente para o repositório, e o repositório vai ser responsável pela implementação de tudo isso, da listagem, ordenação, da busca, tá bom? Então, com isso a gente praticamente já definiu aqui o nosso repositório, a interface dele, e eu só queria extrair isso aqui para algo como default pagination size. Default pagination size. Só para a gente não ficar com isso aqui marretado, tá bom? Que a gente pode querer depois mudar isso para outro valor, 10, 20, se quiser, você pode botar isso aqui no arquivo de configuração, que seja, tá bom? config.py, você pode colocar onde você achar melhor. Por enquanto, eu vou deixar aqui só por simplicidade, tá bom? Default pagination size e o page ser 1 por default é só porque é o que faz sentido, não preciso criar uma variável de controle para isso aqui.

**[04:06]** Então, com isso, a gente acabou de definir o nosso repositório e eu acho que o grande ponto de atenção é esse aqui. Toda a lógica de filtragem, ordenação, tudo mais, vai ser delegada para a implementação desse repositório.

---

← [Criando Category Domain](../m04-api-de-categoria/f342-m04-a03-criando-category-domain.md) · [ListCategory Use Case](../m04-api-de-categoria/f342-m04-a05-listcategory-use-case.md) →
