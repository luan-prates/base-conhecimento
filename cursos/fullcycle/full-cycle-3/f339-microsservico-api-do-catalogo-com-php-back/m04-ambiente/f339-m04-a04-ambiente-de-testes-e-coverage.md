---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Ambiente"
aula: 4
titulo: "Ambiente de testes e coverage"
duracao: "03:57"
status: transcrita
conteudo_id: 10808
video_id: "c3ea07aa-1d89-4e55-8c2c-250c57095763"
temas: []
---

# Ambiente de testes e coverage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Ambiente](f339-m04-ambiente.md)

← [Instalar e configurar o pestphp](../m04-ambiente/f339-m04-a03-instalar-e-configurar-o-pestphp.md) · [Arquitetura limpa e ddd](../m05-domain-category/f339-m05-a01-arquitetura-limpa-e-ddd.md) →

## Transcrição

**[00:00]** Continuando aqui, vamos deixar o nosso ambiente de testes bem legalzinho, bem redondinho aqui para ficar bem fácil todos os nossos testes, a próxima coisa que a gente vai precisar em algum momento do nosso projeto, seja agora ou depois, é criar mocks. E a própria documentação do patch.php ele já te mostra aqui para a gente criar mocks. Então veja que tem várias opções e ele sugere que você instale essa libzinha aqui, que é o que a gente vai fazer. Vou copiar aqui. Agora a gente vai ter um pequeno erro, que vai ser um erro importante no momento de utilizar isso. Beleza, então está aqui certinho. Se eu quiser já criar mocks eu já consigo, o erro em si é sobre o cover art que eu já vou mostrar agora. O que acontece? Se eu vier aqui agora, no ctrl j, vou pegar aqui o nosso comando, aliás eu antes de mostrar esse erro eu vou criar aqui um alias para esse comando, para a gente não ter que ficar rodando toda hora.

**[00:53]** Vendor barra bin barra patch. O que a gente pode fazer? Eu posso vir aqui no meu composer, vou criar aqui em scripts, uma nova sessão chamada scripts. E aqui em scripts eu vou criar um novo script chamado, por exemplo, test. Toda vez que eu dar teste ele vai rodar este comando aqui, que vai ser um alias. Então faço isso, agora vamos testar então. Se eu rodo agora composer test, veja que já ficou mais simples. Beleza, então temos o nosso primeiro alias, bem legal. A gente já instalou aqui o nosso pacote, conferei que é o requiredev, tem o nosso patch.php e o mockery, esse mockery é muito bom para fazer testes, para criar mocks na realidade.

**[01:39]** Muitas vezes a gente precisa fazer reflection, declass e tudo mais, ele já facilita muito para a gente fazer isso. Beleza, aqui está tudo ok, e agora então vamos fazer o nosso cover art para mostrar justamente o erro que eu acabei falando. Vamos rodar aqui, um composer test, roda aqui, eu passo um, roda assim só para ele mostrar todas as opções que a gente tem. Posso passar o menos menos real porque ele mostra todas as opções, e aqui eu vou passar menos menos o bearish, veja que eu estou falando que a cobertura de teste está ok, mas por que funcionou? Porque aqui no caso ele pegou uma imagem, no meu caso não deu erro, porque ele acabou não criando essa imagem baseada nesse arquivo, porque ele já tinha essa imagem em outros projetos. Então o que a gente faz aqui? Ou seja, no meu caso ele não recriou a imagem, só que ele já pegou baseado nesse arquivo que já existia.

**[02:30]** Até mesmo o docker file que está errado. Vou desligar também. E eu vou precisar incluir aqui uma opção no meu docker file, que é isso daqui que eu vou colar agora. Então aqui eu estou simplesmente utilizando o pickle, fazendo a instalação, instalando o xdebug, já estou habilitando o xdebug, e por último, eu poderia ter um arquivo de php para mapear, porque já tem um arquivo de php aqui dentro do nosso docker, e mapear para lá, mas basicamente eu estou habilitando dentro do arquivo php-in o xdebug-multicoverage, então estou habilitando isso. No seu caso, provavelmente quando você rodou agora, deu um erro. Beleza? Então o que eu faço agora, nesse momento, você mudou o seu docker file, salva ele aqui, você pode vir aqui agora e sair do container, dar um docker compose, up-d, up-build, para ele recriar o seu projeto com base nas configurações novas do docker file.

**[03:26]** O procedimento pode demorar um pouquinho, veja que deu certinho aqui, funcionou com sucesso, acessa agora o nosso container app, de novo, e se eu rodo agora o nosso coverage, veja que funciona certinho, e está falando aqui que a nossa cobertura de testes está funcionando certinha. Então, com isso, a gente tem agora um ambiente bem legalzinho, e eu ainda consigo fazer uma cobertura de testes, para verificar se eu não deixei uma porta aberta na nossa aplicação, e fiz um teste bem completo. Então é isso aí, e bora para a nossa próxima aula.

---

← [Instalar e configurar o pestphp](../m04-ambiente/f339-m04-a03-instalar-e-configurar-o-pestphp.md) · [Arquitetura limpa e ddd](../m05-domain-category/f339-m05-a01-arquitetura-limpa-e-ddd.md) →
