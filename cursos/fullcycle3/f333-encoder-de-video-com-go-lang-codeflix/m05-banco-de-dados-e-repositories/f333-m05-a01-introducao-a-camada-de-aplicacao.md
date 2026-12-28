---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Banco de dados e repositories"
aula: 1
titulo: "Introdução a camada de aplicação"
duracao: "07:38"
status: transcrita
conteudo_id: 6205
video_id: "30f16a33-cbec-4a89-ab8e-ff754b9fde3e"
temas: []
---

# Introdução a camada de aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Banco de dados e repositories](f333-m05-banco-de-dados-e-repositories.md)

← [Validando e testando Job](../m04-iniciando-microsservico/f333-m04-a06-validando-e-testando-job.md) · [Configurando banco de dados](../m05-banco-de-dados-e-repositories/f333-m05-a02-configurando-banco-de-dados.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Seja muito bem-vindo a mais um vídeo aqui nesse nosso curso, nesse nosso módulo de microserviços. E agora a gente vai para um caminho um pouquinho diferente, tá? A gente terminou, entre aspas, a parte que a gente trabalha com o nosso domínio e a gente vai para mais uma camada, a gente vai dar um passo adiante na nossa aplicação e a gente vai para a nossa camada de application. É isso mesmo, tá? A camada de application, ela vai utilizar o nosso domínio, tá? Para que ela consiga executar algumas transações. Como que seja, por exemplo, falar com o banco de dados, executar algumas tarefas que vão ser importantes, por exemplo, para fazer o processo de conversão e tudo mais, tá?

**[00:46]** E nesse nosso caso, a gente vai trabalhar agora, dentro da camada de aplicação, em algo em um padrão que a gente chama Repository, tá? O que que esse Repository ele faz no final das contas? Ele é um canal que ele vai falar, no nosso caso, com alguma fonte de dados, tá? Então, somente pra você se ligar, quando a gente tá falando do padrão repository, a gente não tá falando em bancos de dados em si. A gente tá falando, tá, em uma forma de você se comunicar com qualquer fonte de dados, tá? No nosso caso, por exemplo, como a gente vai trabalhar, sei lá, com vídeo e com job, a gente sim, a gente vai utilizar bancos de dados, tá? Mas pra isso, a gente vai ter que fazer dois passos principais. Um passo, criar uma, como que eu posso dizer, uma interface de repositório. Como assim?

**[01:42]** Essa interface, ela vai definir quais são os métodos que esse nosso repositório vai ter, legal? e depois a gente vai fazer uma implementação desse repositório para falar com o banco de dados legal porém vamos imaginar que amanhã nosso repositório seja um arquivo txt a gente vai poder implementar essa mesma interface tá mas com um repositório TXT. Então vamos imaginar que eu tenho um repositório DB e um repositório TXT. Ambos implementam a mesma interface. Então o meu programa não está preocupado em saber se você está falando com banco de dados, com arquivo texto ou com alguma API externa. O que ele está afim de saber é qual é a interface que ele vai implementar. No nosso caso aqui, por exemplo, a gente exemplo a gente vai implementar inicial processo de implementação do nosso repositório de vídeo tá ou seja a gente vai ter dois métodos que a gente vai precisar que é um método de inserir um método de buscar um find a gente vai ter dois métodos no nosso repositório que a gente vai trabalhar porém para que isso tudo funcione a gente vai precisar trabalhar e fazer todo o nosso processo de configuração de banco de dados tá para isso a gente vai trabalhar com uma ferramenta que a gente pode utilizar no gol em que é chamado de gol rm tá é um rm que a gente trabalha com gol e esse camarada ele vai nos ajudar nessa tarefa o grande ponto é que a gente vai querer testar também esses repositórios para garantir que os dados estejam sendo inseridos no banco de dados corretamente então a gente vai separar a nossa aplicação em um ambiente de desenvolvimento e um ambiente de teste

**[03:26]** um ambiente de produção e um ambiente de teste o ambiente de teste a gente vai criar um banco de dados em memória que vai ser um ciclo light que a gente vai conseguir rodar rapidamente para garantir que está em seguida os dados no banco de dados quando nós vamos rodar em produção e o mesmo ambiente de desenvolvimento aí a gente vai utilizar o Postgres SQL. Então o Postgres e o SQLite para testar. O SQLite em memória não vai precisar nem gravar um arquivo físico esses testes que a gente vai rodar. E para isso a gente vai ter que fazer um setup agora aqui na aplicação. Lembrando que o GoRM é uma forma, é como se fosse um tipo de um framework que vai nos ajudar nesse processo.

**[04:14]** E esse camarada, então, ele está em outra camada. E a camada que esse camarada tá é uma camada de framework, que eu tô chamando, tá? Então vamos pensar que a gente tem três camadas domínio application e framework legal sendo que a framework é onde a gente vai inclusive configurar o GoRM legal que a gente está configurando da onde que vem toda a mágica a application vai ser a camada que vai utilizar o GoRM tá vai utilizar o domínio, e daí esse camarada vai fazer a mágica de colocar tudo no banco de dados. Você vai perceber também que a gente vai trabalhar muito com o conceito de injeção de dependência. Ou seja, não é porque eu vou trabalhar com o GoRM que eu vou instanciar um objeto do GoRM dentro do meu repositório ou dentro da minha struct, tá?

**[05:09]** Dentro dos métodos que eu vou trabalhar. O que eu vou fazer? Eu vou receber ali o meu GoRM via injeção de dependência na hora que eu for trabalhar com o meu repositório. Então vai ficar muito mais simples e a minha dependência vai ser um pouco menor. Porém, tem um ponto muito importante tá como é eu vou trabalhar com o gol rm eu vou colocar e vou deixar um pouquinho acoplado tá o gol rm com a minha estante tá por que eu estou dizendo isso porque eu não vou querer sair criando milhares de interface do gol rm somente para deixar tudo desacoplado e se um dia você quiser trocar de ORM, fica melhor. Se você fosse seguir os padrões sólidos à risca, seria isso que a gente deveria fazer, mas no nosso caso seria preparar uma bazuca para matar uma formiga.

**[05:59]** Porém, a gente vai deixar de uma forma ou de outra isso de uma forma bem bacana, tá? Para que você consiga criar quantos repositórios você quiser sem nenhum problema e com um acoplamento, assim, bem bacana também. Um acoplamento que não é muito forte aí nesses nossos casos. Beleza? Deixa eu ver se eu tenho mais um recado que eu gostaria de dar em relação a esse vídeo aqui também. Legal. Outra coisa, a gente vai criar os testes, tá? Quando a gente for criar esses nossos repositórios. E para isso, o nosso repositório vai trabalhar com testes. Então, a gente vai utilizar muito variáveis de ambiente. Para a gente conseguir definir o que é teste e o que é ambiente de desenvolvimento ou produção.

**[06:50]** Então a gente vai trabalhar ali, criar um tipo de um arquivo .env que a nossa aplicação, quando ela botar, ela vai olhar esse nosso arquivo e baseado no conteúdo desse arquivo, ela vai preparar o ambiente para a gente. Beleza? Então a gente vai fazer o seguinte. No nosso próximo vídeo, a gente vai iniciar o processo em si de implementação desses passos. Mas eu acho que era super necessário você ter entendido esse passo a passo aqui nessa explicação desse vídeo agora. Beleza? Então vamos lá pro nosso próximo vídeo onde a gente vai começar a colocar a mão na massa em tudo isso. Um grande abraço e bora lá!

---

← [Validando e testando Job](../m04-iniciando-microsservico/f333-m04-a06-validando-e-testando-job.md) · [Configurando banco de dados](../m05-banco-de-dados-e-repositories/f333-m05-a02-configurando-banco-de-dados.md) →
