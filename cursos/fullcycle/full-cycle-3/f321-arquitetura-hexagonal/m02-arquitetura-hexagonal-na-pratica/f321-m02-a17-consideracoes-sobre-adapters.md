---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 17
titulo: "Considerações sobre adapters"
duracao: "04:23"
status: transcrita
conteudo_id: 7009
video_id: "20c3ec63-26da-4d24-92e8-d543cd4e2304"
temas: []
---

# Considerações sobre adapters

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Testando Service com DbAdapter](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a16-testando-service-com-dbadapter.md) · [Criando Adaptador CLI](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a18-criando-adaptador-cli.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, pra que que eu tô querendo gravar esse vídeo aqui? Esse vídeo aqui eu não vou digitar novo código, tá? Mas eu quero fazer algumas considerações que são importantes. Eu sei que muitos de vocês, talvez você que esteja assistindo, pode estar pensando Nossa Wesley, mas quanto código que a gente digitou só pra fazer, sei lá, um crude? Só pra ativar e desativar um produto? Não galera! A resposta é o seguinte. Quando a gente está criando algo, quando a gente está desenvolvendo um software, a gente tem um trade-off, ou seja, a gente não pode ter todas as melhores situações do mundo. O que que acontece? Quando você demora mais pra criar algo, estruturar o miolo da aplicação e depois ir criando os adapters, isso aí, no final das contas, ele vai gerar pra você um trabalho maior inicial.

**[00:55]** Mas esse trabalho maior inicial, ao longo do tempo, ele vai se diluir com uma facilidade de manutenção. Se você fizer o contrário, você consegue fazer muito mais rápido no começo, mas provavelmente a manutenção, conforme o tempo vai passando, vai aumentar. Então não tem pra onde fugir. Você pode escolher se você quer fazer mais rápido e se matar pra manter, ou se matar pra fazer e facilidade de manter. Esses exemplos que a gente está colocando aqui, obviamente, a gente está falando de um produto e etc, mas se você perceber, a ideia que eu estou querendo fazer com você é que você consiga se ligar o quão importante é você conseguir encaixar essas peças.

**[01:43]** Perceba aqui, a gente criou uma conexão com banco, eu poderia estar com MySQL, eu poderia estar com Postgres, eu poderia estar com o banco que eu quisesse. E eu simplesmente ia passar esse banco de dados e ia criar. Perceba que em nenhum momento, aqui, eu estou tendo um contato direto com o product em si. E por que eu não tenho esse contato direto? Porque simplesmente o serviço faz isso pra mim, o meu product está protegido, ninguém consegue manipular, eu sei que o estado dele a todo momento está ok, eu posso confiar no estado que está acontecendo no meu produto. Diferente se a gente fosse trabalhar com uma classe totalmente anêmica, com uma structure totalmente anêmica, que não faz nada, que não verifica nada e você não consegue garantir que o dado que você vai botar pra persistir, ele é válido.

**[02:39]** Então é por isso que quando a gente está trabalhando aqui com o service, ele vai conseguir fazer um monte de coisa aqui pra gente, que são as operações que a gente precisa. E o DBAdapter, ele só vai servir no final das contas, pra gente conseguir realmente persistir os dados no banco. Agora, se você perceber, eu poderia criar um adapter aqui, sei lá, text file, onde os arquivos, o método get, ele vai buscar no arquivo txt e o método save, ele vai salvar no arquivo txt. Basta eu substituir esse adapter e vai estar funcionando a minha aplicação. Ah, eu quero fazer um adapter que vai no DynamoDB da Amazon. Venho aqui, crio o adapter, só substituo aqui e vai estar funcionando.

**[03:28]** Perceba como o coração da minha aplicação está simplesmente protegido. Galera, se você conseguir entender isso, eu estou muito feliz, porque esse é o grande objetivo de quando a gente está falando nesses tipos de arquitetura. Independente da arquitetura hexagonal, se a gente está falando sobre Domain Driven Design, de forma geral, como se a gente está falando em Onion Architecture, se a gente vai estar falando em Clean Architecture, a grande sacada aqui é você conseguir fazer essa separação. E as coisas que vão utilizar a nossa aplicação são simplesmente adaptadores. E é exatamente isso que a gente conseguiu fazer por aqui. Maravilha? Pessoal, agora a gente vai ter que partir para outros adapters que a gente vai fazer no próximo vídeo.

**[04:16]** Maravilha? Então, vamos lá!

---

← [Testando Service com DbAdapter](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a16-testando-service-com-dbadapter.md) · [Criando Adaptador CLI](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a18-criando-adaptador-cli.md) →
