---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Outras funcionalidades"
aula: 6
titulo: "Considerações finais"
duracao: "08:25"
status: transcrita
conteudo_id: 7390
video_id: "876aad01-4779-455f-a32d-f6011a476d71"
temas: []
---

# Considerações finais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Outras funcionalidades](f312-m04-outras-funcionalidades.md)

← [Configurando nginx como proxy reverso](../m04-outras-funcionalidades/f312-m04-a05-configurando-nginx-como-proxy-reverso.md)

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior, rolou uma enhaca. No final das contas, o que aconteceu foi o seguinte, eu copiei o arquivo errado, ou seja, eu botei o endinex.conf, eu substituí o endinex.conf no lugar do nosso default. E isso aí foi um problema, porque o nosso endinex aí não funcionava mais. Aí o que eu fiz? Eu recorri a um camarada chamado stackoverflow, olha só que bacana. E o stackoverflow falou o seguinte pra mim, pra você remover aquela pasta endinex, e quando você remover, adicionar de novo aquela pasta endinex do exatamente jeito que você roda, você tinha que dar um apt-get purge o endinex. Eu fiz isso, eu dei um apt-remove, mas não funcionou. Tem que dar também o endinex common e o endinex full. Então se você fizer isso, ele vai matar tudo do endinex, e quando você instalar novamente, as pastas magicamente vão aparecer. Então é basicamente isso que eu fiz, e pra você não ter que ficar vendo eu fazer isso nos três servidores, eu entrei em cada um e matei essas pastas. Eu poderia ter feito isso com o Ansible inclusive, mas como já estava ali na mão, resolvi fazer dessa forma. E agora essa parada tem que funcionar. Então nem eu mesmo rodei pra ele copiar no lugar certo. Então vamos botar pra rodar pra ver se realmente funciona, ou se eu tô de conversinha aqui pra vocês.

**[01:37]** Então eu vou colocar o Ansible aqui, vamos lá. O que eu tô fazendo? Vamos lá, playbook aqui. Show! Vamos lá. Então agora ele vai partir desde o princípio, já vai estar tudo verdinho a parte do endinex, porque ele já está instalado normal, e agora a gente tem que ver, no final das contas, o nosso handler em ação. Então a gente vai copiar aquele arquivo do endinex, e assim que copia o arquivo do endinex, o que vai acontecer no final das contas, ele vai dar o reload do endinex. Então é exatamente isso que a gente precisava.

**[02:24]** Ou seja, quando eu copio o arquivo do endinex, ele executa um handler. Então era basicamente aí onde estava o nosso raciocínio quando nós estávamos trabalhando. Então o que que acontece nesse momento? Deixa eu pegar qualquer máquina aqui, vou pegar essa aqui com o final.6. Quando eu acessar essa máquina agora aqui com o final.6, que está o welcome com o endinex, quando eu der um atualizar, o endinex internamente tem que chamar a nossa aplicação node, e quando ele chamar a aplicação node tem que aparecer o hello full cycle aqui, deixa eu ver se é verdade. Está aqui, hello full cycle. Então quando eu acesso aqui, ele chama o node internamente, e daí se eu quisesse que ninguém tivesse acesso sem ser pela porta 80, era só eu bloquear aqui nas nossas seguranças. Eu nem estou mais logado, mas nos nossos grupos de segurança aqui na nossa Amazon. E daí no final das contas, a gente teria aí bonitão o endinex pra gente. Então isso aí é um dos pontos mais legais pra você trabalhar com endinex no dia a dia, tá? Porque isso nos ajuda assim pra caramba. Por quê?

**[03:35]** Porque você consegue configurar seu servidor web, e você consegue agora rodar handlers, ou seja, cada ação tem uma reação. Então toda vez que eu rodar uma determinada ação, a reação, que no caso é o handler, vai ser executado, e daí no final das contas, a gente precisa, pra botar essa nossa aplicação no ar, a gente conseguiu, utilizando o Ansible pra tudo. Então se a gente analisar aqui, né, e entrar no nosso playbook de forma inteira aqui, né, opa, não é nesse, nesse nosso cara, vamos fechar aqui, somente pra não causar confusão, nesse nosso main, a gente então consegue instalar o endinex, instalar o docker, instalar o manager do docker swarm, configurar o worker, e ainda fazer um deploy no swarm, tudo isso de forma automatizada, trabalhando com o Ansible, tá? Basicamente a gente tem uma ação rodando no endinex, a gente tem um docker swarm rodando, com três máquinas, e ainda a gente consegue fazer o deploy nessas três máquinas, de forma totalmente automatizada.

**[04:53]** Então não sei se vocês perceberam galera, o Ansible, ele tem um poder extremamente forte, tá, pra conseguir automatizar esses tipos de tarefa. Obviamente, tá, que existe plug-in do Ansible existe o plug-in do Ansible pra um monte de coisa, mas lembrando, você consegue inclusive até provisionar um ambiente o kubernetes do zero, utilizando o Ansible, mas nesse caso não é o ponto principal dele, né, a indepotência que ele tem de conseguir sair criando, modificando, fazendo um monte de coisa, não é tão boa quanto a do terraform, então sempre eu vou recomendar da seguinte forma pra você, quando você subir um ambiente com terraform, você automatiza as configurações do ambiente com o Ansible ali pra você, tá? Então isso aí é um dos pontos mais importantes, tá? Terraform provisiona, o Ansible configura. Dá pra você provisionar com Ansible?

**[05:55]** Dá, mas não tão bem quanto com terraform. Dá pra você executar tarefas com terraform parecido com o Ansible? Dá também, mas não tão bem quanto Ansible. Então se você perceber, o terraform e o Ansible, eles se completam, tá? Tem coisas que um faz melhor que o outro, então é melhor usar os dois do que tentar fazer o terraform automatizar um monte de tarefa que não é o forte dele. Dá também pra você utilizar o Ansible pra provisionar ambiente, o que também não é tão o forte dele. Então é preferível realmente você trabalhar com terraform e com Ansible no seu dia a dia, um complementando o outro, e aí você vai ser feliz e contente e aí ter aí super coisas aí na sua mão.

**[06:46]** Esses são os principais recursos que eu acabei mostrando pra você do Ansible. O restante daqui basicamente, galera, não tem muito o que fazer. É documentação, ver quais os comandos que você precisa utilizar pra executar e ir utilizando as suas tarefas, tá? O Ansible não tem segredo, é ir fazendo cada um desses pontos. Os principais recursos estão aí com o que eu acabei mostrando pra você. Show de bola? Então espero que você tenha curtido aqui esse nosso capítulo de Ansible, espero que você tenha aprendido a como automatizar. Lembrando também que o Ansible permite que você rode tarefas localmente. Se você chegar aqui no seu host e configurar, você pode falar que você quer executar tarefas localmente. Você fala que o tipo de connection, ao invés de você passar private key, você vai passar uma connection local e aí ele vai rodar na sua própria máquina. Quando normalmente isso acontece? Quando você, por exemplo, quer executar na vida, por exemplo, um kubectl e você já tem um kubeconfig na sua própria máquina ou qualquer coisa desse tipo. Então você pode rodar tarefas para automatizar recursos na máquina que você está utilizando também. Mas basicamente é essa a pegada. Show de bola? Pessoal, um grande abraço aí pra você, espero que você tenha curtido esse módulo e até a próxima!

---

← [Configurando nginx como proxy reverso](../m04-outras-funcionalidades/f312-m04-a05-configurando-nginx-como-proxy-reverso.md)
