---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Iniciando com ansible"
aula: 2
titulo: "Ansible vs Terraform"
duracao: "07:45"
status: transcrita
conteudo_id: 7330
video_id: "474efffd-1115-4535-ad5e-20e939cd7f54"
temas: []
---

# Ansible vs Terraform

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Iniciando com ansible](f312-m01-iniciando-com-ansible.md)

← [Boas vindas](../m01-iniciando-com-ansible/f312-m01-a01-boas-vindas.md) · [Rodando primeiro ping](../m01-iniciando-com-ansible/f312-m01-a03-rodando-primeiro-ping.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior eu te dei boas-vindas aqui pra gente falar e iniciar todo esse nosso processo aqui com o Ansible. Mas agora eu quero ir um pouquinho mais nos detalhes aqui contigo pra gente entender bem qual é que é essa do Ansible, o que é essa história de ferramenta de automação de processos no final das contas. E uma dúvida que muita gente também acaba fazendo, qual que é a diferença entre o Ansible e também o Terraform. Então vamos lá, vamos tirar essas dúvidas porque isso aí é fundamental você entender antes de a gente digitar qualquer linha de código aqui, legal? Então vamos lá pessoal, quando a gente está falando de Ansible, a gente está falando de uma ferramenta que ela é capaz de automatizar tarefas pra você, mas ela automatiza essas tarefas de forma muito inteligente porque na maioria das vezes o Ansible ele consegue garantir algo que a gente chama de indepotência, é isso mesmo, ele garante que ele não vai repetir novamente uma tarefa que ele já realizou pra não dar rolo, se ele já criou um diretório uma vez ele não vai tentar criar novamente esse mesmo diretório, mas quais são os tipos de tarefa que a gente consegue realizar com Ansible? Somente pra te dar uma perspectiva um pouco maior vamos imaginar o seguinte, que eu sou um cara que eu tenho cinco servidores na

**[01:40]** minha mão, então meu chefe foi lá deu cinco IPs com as senhas que eu tenho que acessar esses caras aí e falou Wesley, olha, instale aqui os seus web servers legal? Então o que eu vou fazer? Eu vou entrar no servidor 1, botar lá o Nginx pra rodar, configurar ali a minha aplicação, sei lá, um PHP, um Node.js não interessa, boto aquela parada pra rodar, tá funcionando? Novamente faço a mesma coisa para o servidor 2, para o servidor 3, para o servidor 4, servidor 5 Se você pensar bem, a chance de eu errar em uma dessas tarefas é muito grande, por mais que o trabalho às vezes seja até simples. E se eu tivesse 50 servidores desse pra configurar? E se eu tivesse 100 servidores desse pra configurar? Ou se eventualmente eu tenho que instalar um módulo, eu tenho que fazer um update em alguma máquina? Já pensou você ter que acessar uma por uma e executar esses tipos de coisa? Então, é aí que o Ansible entra. O Ansible é uma ferramenta muito bem bolada, que ela faz o seguinte, basicamente, bem a grosso modo, ela entra via SSH nas máquinas e executa as instruções que você passa pra ele. E o mais bacana de tudo é que ele consegue entrar via SSH nas mais diversas máquinas, então, basicamente, o que eu tenho com ele sempre é um arquivo que a gente chama de inventário. Nesse arquivo de inventário eu falo todas as máquinas que eu quero acessar. E aí você fala quais são as tarefas que ele pode executar nessas

**[03:22]** máquinas. Agora, uma coisa interessante é que você não pode pensar que o Ansible é somente uma forma de você entrar com SSH em um monte de máquina e sair digitando o comando shell script ou qualquer coisa desse tipo. Não, o Ansible ele vai muito além disso, porque ele tem plugins e ele tem uma toda uma estrutura para que você consiga rodar as mais diversos tipos de tarefa. Não é apenas você chegar lá e rodar um monte de coisa com SSH. Eu posso me comunicar com o cluster Kubernetes, eu posso trabalhar com o Docker, eu posso utilizar os mais diversos tipos de comandos ou de sistemas do Linux, quando eu estou trabalhando com o Ansible. E isso muda completamente o jogo. Hoje em dia, inclusive, é muito comum a gente escutar das empresas dizendo que elas fazem o que? O provisionamento dela com o Terraform e executa as configurações usando o Ansible. Por quê? Porque o Ansible ele é um ótimo camarada para automatizar configuração. Então vamos imaginar, eu subi minha máquina EC2 com o Terraform, agora eu tenho que instalar o Nginx, tem que instalar o Node, tem que instalar o NPM, tem que fazer aquela configuração no Firewall, tem que liberar isso, tem que fazer aquilo. Quem vai fazer essas tarefas é o Ansible. E o Terraform é o camarada que sobe esse ambiente.

**[04:58]** Wesley, mas é possível eu subir um ambiente com o Ansible? Sim, é totalmente possível também. Eu poderia, inclusive, subir um ambiente do zero, criando um cluster Kubernetes com o Ansible. É possível. Porém, da mesma forma como eu costumo falar que o Terraform, ele não é muito bom para executar configurações, depois que ele sobe um ambiente, e quem normalmente faz isso muito bem é o Ansible, eu costumo dizer que o Ansible, ele foi feito, o que ele faz muito bem é o gerenciamento dessas configurações. Porém, a parte de provisionamento, que normalmente o Terraform é muito bom, o Ansible, entre aspas, não é muito bom dessa forma. Então a gente pode dizer que o Terraform, ele tem uma vocação muito forte, pra quê? Para provisionar a infraestrutura. E o Ansible, ele tem uma vocação muito forte pra quê? Pra rodar tarefas automatizadas de configurações nessa infraestrutura que pode ter sido gerado ou não ali com o Terraform.

**[06:08]** Então esse é o ponto principal que eu preciso que você entenda quando a gente está trabalhando com Ansible. Você quer automatizar tarefas para fazer as configurações de tudo que você precisa para o seu ambiente, sem dúvidas você consegue fazer tudo aí com Ansible. Agora, um ponto que é muito importante somente pra você ter ideia de como que as coisas estão andando, hoje em dia muitas tarefas, por exemplo, de pipelines de CI e CD, o que acontece? Elas acabam utilizando Ansible. Então quando cai lá no pipeline, você manda o Ansible rodar, ele executa todo o processo, configurações e tudo mais, pra ver se está tudo certinho com o seu build e depois ele passa ou não. Então olha só que interessante, você consegue inclusive então colocar o Ansible aí também na sua pipeline para a parte de CI e CD, legal? Bom, eu sei que eu falei bastante de forma geral e eu acho que quando eu começar a mostrar pra você as telas, o projeto, mostrar um pouco melhor como é que funciona, inclusive a documentação do Ansible. Gente, é super importante que você sempre fique de olho na documentação, porque não dá pra decorar tudo, é um monte de detalhezinho, mas não é nada assim tão difícil. Então vamos nessa, vamos botar a cara no computador, entender melhor como é que funciona esse projeto, fazer as nossas principais e primeiras configurações pra gente começar a brincar com Ansible.

**[07:39]** Show de bola? Então bora lá, galera!

---

← [Boas vindas](../m01-iniciando-com-ansible/f312-m01-a01-boas-vindas.md) · [Rodando primeiro ping](../m01-iniciando-com-ansible/f312-m01-a03-rodando-primeiro-ping.md) →
