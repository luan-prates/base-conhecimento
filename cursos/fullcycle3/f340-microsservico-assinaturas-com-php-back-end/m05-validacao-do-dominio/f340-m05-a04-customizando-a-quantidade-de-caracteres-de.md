---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validação do Domínio"
aula: 4
titulo: "Customizando a quantidade de caracteres de excessão do domain validator"
duracao: "08:07"
status: transcrita
conteudo_id: 12772
video_id: "c5368d3e-d1a2-4ffa-a954-918a0715fa6f"
temas: []
---

# Customizando a quantidade de caracteres de excessão do domain validator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validação do Domínio](f340-m05-validacao-do-dominio.md)

← [Customizando a mensagem de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a03-customizando-a-mensagem-de-excessao-do-domain.md) · [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a05-customizando-a-quantidade-de-caracteres-de.md) →

## Transcrição

**[00:00]** Continuando aqui, o próximo teste que a gente pode fazer, vou criar um novo teste, nesse caso aqui, só que eu vou definir a quantidade De caracteres, qual é o nome que eu posso colocar para esse teste, então eu vou falar assim Ele tem que ter um total de caracteres, então ele tem que ser String It will be String and MaxCharacters Ele precisa ter um total máximo de caracteres, o que acontece, eu vou passar por enquanto apenas Vamos passar aqui uma quantidade, para gerar esses caracteres, eu poderia pegar uma mensagem que já existe Vamos pegar isso aqui, um String bem grande, ou poderia gerar um Faker, tem um pacote chamado Faker Que a gente poderia instalar e ele geraria esses caracteres, é uma alternativa interessante para Instalar uma String aqui muito grande, por ora vou criar aqui um Value, com essa String bem grande Vou passar com uma String bem grande, para ter mais de 2,5 caracteres, beleza Aqui eu pego esse Value e passo aqui, então vejo que a quantidade máxima, eu já passo aí, o que eu vou ter aqui É um objeto chamado, por exemplo, strString, seguindo aí a nomenclatura do PHP, Max, total máximo, Length Beleza, então esse seria o nome, então ele vai instalar essa String, e a mensagem que eu espero é que seja essa aqui

**[01:44]** Value must not be greater than 2,55 caracteres, beleza, então essa é a mensagem que eu espero Estamos dando erro agora, obviamente, porque a gente não tem esse método, vamos criar esse método aqui Ela retorna void, agora já está dando erro, porque não tem os parâmetros que a gente espera, no caso o Value Então vamos passar aqui o Value, String, Value, certo, aqui no String Value eu posso, deixa eu receber um NULL, por exemplo Um valor vazio, beleza, dá na mesma, NULL, vazio, e agora aqui eu verifico, se, utilizo a função strLength, PHP, verifico se o nosso Value Ele tem um total de, maior ou igual, 2,55, seria o nosso valor, depois a gente pode customizar esse valor aqui Se esse valor for maior que 2,55, eu vou instalar um exception, qual exception que eu vou instalar?

**[03:23]** Ctrl, New, Int Validation Exception, aqui a mensagem, eu vou pegar a mensagem que a gente criou no teste, que é este daqui Vamos passar essa mensagem aqui Então pronto, a gente explorou essa exception, com a mensagem customizada, e vamos testar, teoricamente é esse teste que a gente tem que passar Se eu tiver colocado a quantidade de caracteres ali, maior que 2,55 Beleza, então passou, um beijo aqui para a exception, só para resolver algo aqui, eu não vou gerar isso aqui dessa forma, está me incomodando, cria-se um string desse tamanho Vou instalar aqui um pacote de Faker, se eu achar esse pacote aqui, a gente já continua Então deixa eu pegar aqui na operação do teste, pode vir em Get Started, vou escrever aqui por Faker Aqui ele mostra como faz a instalação, então a gente pode fazer a instalação dele Utiliza apenas em Dev, beleza, vou mandar um Ctrl C aqui, e aqui ele mostra como que utiliza, tem inclusive uma opção para o Larva Vamos na instalação desse Faker, vai demorar um pouquinho obviamente Pronto, então agora o que a gente pode fazer aqui, ao invés de gerar dessa forma, o que eu vou fazer Aqui a gente pega e faz assim, dentro desse Faker tem um Factor Faker Factor, e aqui a gente pode gerar os caracteres, então Create, aqui no Create poderia passar alguma informação de localização, de idioma, enfim

**[05:17]** E aqui no Create a gente passa o que eu quero que ele gere, então temos um Sentence Tem várias opções, e aqui eu passo a quantidade de caracteres que eu quero que gere, no caso 300, veja que ficou bem mais enxuto Eu espero que fale, não falha, eu espero que passe pelo teste Maravilha, está passando, veja que é exatamente o que eu preciso, e deu certo A gente gerou aqui a quantidade maior de caracteres, se você quiser fazer o teste falhar, então o que a gente pode fazer aqui É importante, vamos passar 200, a quantidade que a gente definiu ali é 255, então isso aqui tem que falhar Opa, não falhou, vamos ver aqui, realmente gerou aqui a quantidade Vamos ver também se o nosso validador está certo, se o valor foi igual ou maior, o que a gente pode fazer, vamos debugar aqui Vamos dar um die aqui, isso é importante para o teste falhar, justamente para a gente ver o que está acontecendo com os gargalos Deu um die ali, só que não cuspiu para mim, o que eu vou fazer então?

**[06:36]** Vou dar um die aqui, ou um dump, tem também Um var, um dump, aqui eu pego um strlen Modo de novo Está aqui, deu um total de, vejo que está gerando muitos caracteres na verdade, deixa eu ver aqui por que Quando eu estou passando 200 ali, está gerando um mix de valores muito grande, então ele não está gerando apenas 300 Mesmo passando 200 ali, ele está passando um número de palavras, na realidade, olha aí Número de palavras, vamos passar aqui para 2 Gerou apenas duas palavras, então 200, agora sim, gerou apenas duas palavras Então veja que o nosso teste realmente está falhando, mas não tem como ter que falhar Então vou deixar aqui para gerar 100 palavras, vamos gerar uns 255 palavras, porque não gera letras, gera palavras Se não me engano, esse vector aqui também tem um word, quer ele criar uma quantidade de letras Agora eu tenho que passar, é isso aí, e está funcionando

---

← [Customizando a mensagem de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a03-customizando-a-mensagem-de-excessao-do-domain.md) · [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a05-customizando-a-quantidade-de-caracteres-de.md) →
