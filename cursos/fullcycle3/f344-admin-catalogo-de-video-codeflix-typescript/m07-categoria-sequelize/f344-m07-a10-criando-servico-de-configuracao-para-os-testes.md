---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 10
titulo: "Criando servico de configuração para os testes"
duracao: "07:47"
status: transcrita
conteudo_id: 11544
video_id: "2a572ec6-96b6-407c-b07a-9ba636ce5278"
temas: []
---

# Criando servico de configuração para os testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Criando mapeador para Categoria e o model do sequelize](../m07-categoria-sequelize/f344-m07-a09-criando-mapeador-para-categoria-e-o-model-do.md) · [Criando helper de testes para criar instância do Sequelize](../m07-categoria-sequelize/f344-m07-a11-criando-helper-de-testes-para-criar-instancia-do.md) →

## Transcrição

**[00:00]** Salve das belezas! Continuamos a façar aqui o nosso Codeflex, o nosso time do catálogo. Chegou o momento agora que seria interessante, na verdade, seria não. É indispensável que a gente faça determinadas configurações para permitir que, através de variáveis de ambiente ou de uma parte separada da aplicação, eu consiga configurar qual é o tipo de banco de dados que eu queira utilizar. A gente está utilizando ali esse CollideMemory, que vai acelerar os testes que estão na memória RAM, mas se a gente quiser rodar com uma SQL, vou ter que chegar em cada arquivo e fazer modificação? Como é que vai ficar o controle de versão? A gente tem que criar uma parte de configuração como reza ali as boas práticas do 12-factor criado lá pelo pessoal do Heroku, e um dos quesitos é configuração.

**[00:49]** Então, a gente vai fazer aqui essa seguinte configuração. À medida que a gente for avançando aqui no curso, mais coisas vão sendo acrescentadas. Então, nós temos uma classe de configuração que vai ter as variáveis de ambiente, ou a gente pode colocar as informações diretamente aqui numa variável estática. E aí, para cada tipo de configuração que a gente tiver, um grupo ali, nós podemos criar um método estático também que vai acabar expondo ali as configurações necessárias. Para o caso do SQLite, eu quero colocá-lo em dialeto, um host e um login. Aqui no caso da nossa aplicação, a gente não vai ter teste como SQL.

**[01:38]** Então, eu até fixei aqui o SQLite, mas eu poderia ter uma variável de ambiente aqui que seria o env.db.dialeto. Então, eu quero qual que é o host do banco e se o login está ativo ou não para poder mostrar todos os queries que estão sendo executados. Então, na hora que eu chamo esse db aqui, ele vai chamar o método readEnv, que vai verificar se tem alguma coisa já no env, se não, ele vai retornar aqui. Se eu tiver já lido as variáveis de ambiente, não preciso fazer nada. Mas se eu não tiver lido ainda, nós vamos usar o tão famoso pacote .env do Node.js para poder fazer a leitura.

**[02:31]** Eu acho que eu coloquei aqui o caminho correto. Então, eu vou ter uma pastinha de env no meu projeto e quando o Jest roda por padrão, esse Node.env aqui vai ser o valor teste. Então, a gente vai pegar esse arquivo aqui por padrão, que já nos atende aqui. Então, dentro desse arquivo, nós vamos colocando variáveis de ambiente. Por enquanto, nós vamos ter essas variáveis aqui. O dbVendor vai servir mais quando a gente tiver o nest, mas eu já estou deixando ele aqui. E também como que seriam as configurações para o MySQL. Então, a gente tem o SQLite em memória com login falso. Então, somente essas duas informações aqui já são capturadas.

**[03:18]** Esse env.test não seria legal dele ficar no controle de versão porque são configurações locais. É a pessoa que está rodando a aplicação que decide. Então, eu gosto de fazer essa seguinte forma de organização. A gente pode ir criando envs para determinados propósitos, para desenvolvimento e produção, e sempre o example que fica no controle de versão, deixando que a pessoa escolha ali como que ela vai criar as suas configurações com o env sem o example. Então, nós podemos criar um gitignore aqui dentro. Poderia até colocar no raiz ali, mas uma coisa que eu às vezes fazia muito é colocar tudo na raiz, fica muito ruim. Você pode criar os seus gitsignores dentro das pastas.

**[04:06]** Então, eu quero ignorar tudo, exceto arquivos que terminem com .example. Então, ele não vai ignorar aqui. A gente pode fazer o commit depois. Se eu quiser criar lá um dev, então crio um env.dev, ele vai estar ignorado, mas aí tem o example. Vamos voltar aqui para o config, que eu estou achando que eu coloquei mais um diretório que eu tenho que remover para voltar, que eu estou aqui. Aí eu tenho que voltar um diretório, dois, três. Aqui eu tenho quatro, então está sobrando um aqui. Depois a gente vai organizar o projeto e vai ser quatro. Beleza. Vamos dar uma olhada agora nessas configurações.

**[04:52]** Eu não quero usar exatamente nessa aula, a gente vai usar na próxima, mas vamos ter um gostinho de como vai funcionar isso aqui, pegando um teste. Na verdade, eu tenho que pegar um teste de categoria com o SQLite. E aqui eu estou colocando ele na infra, porque isso é uma parte de configuração do nosso projeto, que é compartilhado. Então, vamos pegar aqui um teste qualquer. A gente pode fazer aqui um DB direto, não preciso fazer ali a leitura. Então, ele vai fazer a leitura a primeira vez, das próximas aqui que vai ser chamada no before each, ele não lê mais.

**[05:40]** Então, vamos executar aqui o watch, para ver exatamente qual configuração que ele vai retornar. Então, o SQLite que é fixo, o memory está ali e o login falso. Se eu chegar aqui no meu .env e passar login para true, vamos rodar novamente aqui o teste. Então, usando o modo watch, ou qualquer outra forma vai ser bem legal de você já ter o resultado, que você chega ali na variável, já modificou. A gente vai deixar sempre falso por padrão. O login do SQLite vai servir ali, porque em alguns momentos a gente quer ver a carry, porque está acontecendo um problema, quer fazer um debug. Eu ativo somente quando eu preciso, por causa do MySQL também.

**[06:25]** A gente vai deixar dessa forma. Show de bola, pessoal. Então, temos aqui a nossa configuração. Qualquer coisa nova, é só adicionar um novo método. Eu estou organizando por áreas. A gente tem a área de DB, daqui a pouco eu posso ter várias variáveis de ambientes relacionadas para alguma coisa. Então, eu crio esse método ali. Isso aqui não vai servir exatamente para a gente poder rodar nossa aplicação em produção. O propósito mesmo é para teste, porque a gente vai ter uma parte lá no NestJS que vai organizar essas configurações e etc. Então, isso aqui é para teste e é essencial a gente ter isso, porque senão você fica colocando informações ou variáveis de ambientes diretamente, que é muito ruim.

**[07:12]** Você trabalhar com variáveis de ambientes aqui é um caminho para você poder dinamizar, mas às vezes você quer colocar essas configurações baseado em alguma lógica que está dentro da própria aplicação que não seja variável de ambientes. E aí você está preso também a variável de ambientes. A gente tem que sempre ter a nossa aplicação presa a um serviço de configuração. A variável de ambientes vai ser um modo que a gente vai configurar esse serviço de configuração que vai espalhar essas informações entre a nossa aplicação. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando mapeador para Categoria e o model do sequelize](../m07-categoria-sequelize/f344-m07-a09-criando-mapeador-para-categoria-e-o-model-do.md) · [Criando helper de testes para criar instância do Sequelize](../m07-categoria-sequelize/f344-m07-a11-criando-helper-de-testes-para-criar-instancia-do.md) →
