---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Outras funcionalidades"
aula: 2
titulo: "Rodando npm remotamente"
duracao: "08:34"
status: transcrita
conteudo_id: 7386
video_id: "9437a1e0-91d2-4038-9559-c5064b7f1d66"
temas: []
---

# Rodando npm remotamente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Outras funcionalidades](f312-m04-outras-funcionalidades.md)

← [Criando app com express](../m04-outras-funcionalidades/f312-m04-a01-criando-app-com-express.md) · [Trabalhando com templates](../m04-outras-funcionalidades/f312-m04-a03-trabalhando-com-templates.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, agora que a gente já tem aqui a nossa aplicação com o Express, o que eu quero fazer? Eu quero que assim que eu suba a minha aplicação, ela possa funcionar ali pra gente. Então vamos lá, o seguinte, eu tenho essa minha aplicação, ela está guardadinha aqui na minha coisa e agora se a gente lembrar, a gente instalou logo de cara o Andinex aqui a primeira vez e depois disso, o que eu quero fazer? Eu quero botar essa aplicação aqui no ar. Então eu vou fazer o seguinte, somente pra facilitar um pouco a nossa vida, eu vou utilizar essa mesma instalação do Andinex pra organizar toda essa nossa aplicação. Eu não sei se você lembra, mas lembra que quando eu falei pra você que a gente poderia ter aqui a nossa pastinha files e ele consegue fazer a cópia desses arquivos pra gente lá no servidor? Então eu vou querer fazer algo parecido com isso aqui. Então vamos lá, primeira coisa, eu vou aqui na minha tarefa, onde ele está instalando o Andinex e iniciando todo o nosso processo aqui com o Andinex aqui pra gente.

**[01:20]** Então até aqui não tem muito erro. Agora o que eu vou pedir? Eu vou pedir pra ele criar uma pasta aqui pra gente. Então vamos lá, eu vou criar aqui, colocar aqui name, eu vou colocar aqui create dir barra pp. E aqui eu vou falar o seguinte, o dir vai ser file app, olha só que muito louco, ele já até já descobriu aqui pra mim. Então, create dir barra pp e ele vai criar esse diretório na pasta barra app pra gente. Agora eu quero fazer algumas coisinhas interessantes, eu quero copiar pra essa pasta, aquele nosso package.json que é onde a gente faz a instalação do express. Então vou colocar aqui, copy package.json E aqui eu vou usar o nosso pacote copy. E aqui o source eu vou colocar apenas package.json e o destino eu vou colocar aqui pra gente o package.json aqui. E agora dentro, a gente não tem a nossa pasta app, eu vou copiar o meu package.json daqui e vou colar esse cara dentro dessa pasta files. Olha só que bacana, então o que acontece toda vez que a gente rodar esse pedacinho, ele vai subir isso lá para o nosso servidor, legal? Então vamos fechar isso aqui, fechar esse cara aqui, então a gente sabe que ele acabou de subir esse cara. E agora assim que ele subir, o que eu quero que ele faça? Eu quero que ele rode o npm pra

**[03:05]** gente. Então vou colocar aqui o name e eu vou pedir pra ele dar um npm install aqui pra gente. Então ele tem um pacote chamado npm e eu vou colocar o path no barra app e o state é present. Então quando fizer isso ele vai dar um npm install aqui pra gente e eu vou estar feliz e contente aqui por conta do nosso resultado. Então vamos tentar executar isso pra ver como é que fica? Então primeiramente eu volto aqui naquele nosso playbook e agora eu vou fazer o seguinte, eu vou descomentar essa parte e vou comentar todo o resto aqui pra gente do nosso cluster. O nosso cluster a gente fez um exemplo basicamente e essa parte aqui agora a gente vai seguir os outros exemplos que é em relação à parte das pastinhas ali do Ansible Galaxy e etc. Então vamos botar esse nosso cara aqui pra rodar. Fizemos apenas essa parte, então eu vou colocar aqui, Ansible-playbook-i aqui pra gente, eu tô dentro da pasta app né, então deixa eu entrar na pasta roles agora aqui, pera aí, pasta roles e é esse cara aqui que a gente vai querer rodar né. Dentro da pasta roles eu tenho o meu main aqui pra gente, vamos lá vamos ver o que que acontece agora com esse camarada.

**[04:47]** Então o endinex, o install-endinex ele já tem, o init-endinex também ele já tem e o que vai faltar pra gente agora aqui é copiar né, criou o diretório, vai copiar o package e ele vai tentar instalar o npm install aqui pra gente. E agora ele deu ruim aqui falando aqui que file-to-find-requirement executável o npm, então acho que ele não achou o nosso npm nesse momento, como é que foi o que será que aconteceu, vamos ler direito aqui essa nossa mensagem file-to-find-requirement executável npm, eu acho que ele não tem o npm instalado aqui pra gente, então o que a gente pode fazer, o seguinte, vamos voltar deixa eu fechar aqui, aqui em cima onde a gente pede pra ele instalar o endinex eu posso até fazer algo um pouquinho diferente, eu posso pedir pra ele dentro do apt, falar que eu quero o pacote endinex, eu quero o pacote que eu esqueci de instalar também o nodejs e também o npm, porque ele não tinha isso instalado né, e agora eu posso deixar update-present, update-cache vamos ver se essa parada funciona agora meu povo, vamos lá agora esse install-endinex, vou até mudar o nome depois, vou colocar install-libs agora sim, ele vai demorar um pouquinho mais porque ele vai ter que instalar o node e ele vai ter que instalar o npm aqui pra gente, esses caras não tinham

**[06:31]** sido instalados no server ainda, por isso que ele deu ruim, por isso que ele deu esse tipo de erro, então vamos aguardar um pouquinho enquanto esse camarada é instalado, depois disso, e o interessante é que quando ele vai rodar isso, ele vai ver que o endinex já está instalado né, por conta do apt e depois ele só vai instalar o npm e o nosso querido nodejs, então vamos lá ele também já vai perceber que o nosso diretório foi criado, vai perceber que o nosso arquivo package.json também já foi pra lá também então ele tem que ficar verdinho nessas etapas quando ele rodar esses caras aí pra gente, então isso aí é um ponto importante então vamos lá, alterou né, vai ficar verdinho, vai ficar verdinho e agora ele vai rodar o npm e vai instalar esse camarada aí pra gente show de bola, vamos ver se isso é verdade ou eu só tô de conversinha aqui pra vocês, deixa eu dar um sh203, vamos ver se vai vou entrar na pasta barra app, listei e olha só aqui o meu nodemodules, o package.loc e o package.json aqui pra gente, quer dizer que deu certo galera então deixa eu sair aqui, então quer dizer que ele instalou bonitinho aqui pra gente, agora novamente eu vou voltar pra esse cara agora que eu já tenho o meu npm instalado e tudo isso bonitinho, agora a gente tem um outro cara que a gente pode copiar, lembra? que é o nosso index.js, então vou clicar, copiar aqui o

**[08:17]** nosso index.js e vou colocar esse cara aqui dentro do files e aí a gente vai fazer a cópia, a gente vai mexer com alguns pontos aqui em relação a esse cara e no próximo vídeo a gente continua então, bora!

---

← [Criando app com express](../m04-outras-funcionalidades/f312-m04-a01-criando-app-com-express.md) · [Trabalhando com templates](../m04-outras-funcionalidades/f312-m04-a03-trabalhando-com-templates.md) →
