---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 14
titulo: "Testes do ConfigModule"
duracao: "05:27"
status: transcrita
conteudo_id: 11625
video_id: "cc0fef85-f3db-412e-a702-2b1bff7e1582"
temas: []
---

# Testes do ConfigModule

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Integração com MySQL, tmpfs e docker por ambiente](../m10-integracao-com-nest-js/f344-m10-a13-integracao-com-mysql-tmpfs-e-docker-por-ambiente.md) · [Testes do DatabaseModule](../m10-integracao-com-nest-js/f344-m10-a15-testes-do-databasemodule.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando nossa saga aqui no nosso CodeFlix, assistindo o catálogo. Agora eu quero fazer alguns testes no configmod, porque é muito importante a gente saber ali se os nossos esquemas estão ok, se eu apontar ele para o módulo, ele está carregando as coisas corretamente. Então, a gente vai acabar fazendo ali um teste de unidade, mas é aquela história do Chaves, o suco de tamarindo, mas parece de laranja, sei lá. Por isso que às vezes é controversa essa questão de teste de unidade e integração, mas é um teste bem rápido, que não vai ter banco de dados específico nesse caso. Então, bora lá ver como que a gente vai desenvolver esse teste. Não tem nada de novo, eu já tenho um teste criado aqui. Então, eu tenho um teste para poder validar os esquemas. À medida que vai tendo aqui esquemas, a gente vai criando ali o teste do DB esquema, o teste do RAPTMQ esquema, ou coisa do tipo.

**[01:09]** Então, dentro desse describing, nós estamos iniciando uma instância com o JOI passando o DB esquema, ou seja, nós vamos ter ali todas as variáveis com as suas devidas regras de validação. Então, eu vou passar uma por uma e avaliar se eu tenho os casos inválidos e se eu tenho os casos válidos. Nesse expect validate aqui, é justamente uma função que eu fiz aqui em cima, apenas para poder nos ajudar a fazer os expects, porque eu quero passar uma opção ali de abortar de forma prematura, ou melhor, eu não quero que ele aborte de forma prematura, para a gente poder validar a nossa informação aqui específica, porque eu quero fazer a avaliação dela, porque eu estou passando ali uma informação, ele vai acabar validando as outras também, eu até não imposto que ele valide as outras, desde que eu consiga ver a que eu quero. Então, para o DB Vendor, caso inválido, a gente vai passar aqui um esquema com um vazio, isso significa que eu estou validando aqui um vazio, ele vai falar que o DB Vendor é required. Se eu passar 5, ou qualquer outro valor, ele vai falar que precisa ser um dos valores esperados, que é mais que o SQL ou SQLite. Aí, o caso válido aqui, eu passo os dois

**[02:51]** casos válidos e faço a avaliação ali também. Então, nesse caso aqui, eu estou avaliando se, que eu estou pegando exatamente onde que eu estou fazendo aqui, eu estou retornando o expect, aí eu fico livre para poder fazer qualquer coisa, verificar se contém to be, ou qualquer coisa do próprio JS, das associações. Então, aqui eu quero ver se contém, ele pode conter outros erros, mas eu quero ver se contém esse. No caso válido, ele não pode conter nenhum erro para DB Vendor. Então, eu coloco not to contain DB Vendor. Então, a gente vai fazendo para os outros também, é a mesma história. Zername e tal, password, aí nós temos o caso de teste para o módulo. E aqui, só para a gente poder fazer uma validação aí do env, eu acabei criando aqui um env fake, com um vendor fake, ele tinha suficiente para que, quando eu gere esse módulo de teste, ele já vai lançar um erro, que é a nossa expectativa em relação ao configmod. Ele nem vai deixar a nossa aplicação subir. Então, testar isso é importante. Então, eu gero ali um teste módulo envolvendo com um trycatch, porque eu poderia usar aquela expressão expect aqui passando um callback, mas o to throw, ele não faz uma análise específica ali da mensagem. Então, quando eu quero fazer uma

**[04:33]** análise bem específica, eu prefiro capturar a mensagem e avaliar de fato ali a informação para poder ter certeza. Caso ele não falhe, então vai acabar caindo ali no fail do jest e ele vai crashar o erro. E aí, aqui é um teste bem categórico. Passando o configmod com o for root, ele vai acabar pegando o env de teste, porque a gente está rodando em teste, e tem que dar certo, não pode acontecer nada. Então, a gente só vê ali se o módulo é definido para poder consolidar, mas se tiver qualquer zika, ele vai lançar um erro, nosso teste também vai crashar. Então, esse teste aqui é muito importante. É um teste de unidade do módulo, mas outras coisas estão sendo avaliadas aqui também, pessoal. Show de bola. Então, vamos evoluir nossa saga, é isso aí e até a próxima.

---

← [Integração com MySQL, tmpfs e docker por ambiente](../m10-integracao-com-nest-js/f344-m10-a13-integracao-com-mysql-tmpfs-e-docker-por-ambiente.md) · [Testes do DatabaseModule](../m10-integracao-com-nest-js/f344-m10-a15-testes-do-databasemodule.md) →
