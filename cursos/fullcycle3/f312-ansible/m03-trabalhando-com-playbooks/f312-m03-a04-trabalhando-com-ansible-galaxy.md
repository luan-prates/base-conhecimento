---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Trabalhando com Playbooks"
aula: 4
titulo: "Trabalhando com ansible galaxy"
duracao: "07:40"
status: transcrita
conteudo_id: 7379
video_id: "db10c255-e6eb-4468-97a7-f23e5b745d49"
temas: []
---

# Trabalhando com ansible galaxy

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Trabalhando com Playbooks](f312-m03-trabalhando-com-playbooks.md)

← [Iniciando com playbooks](../m03-trabalhando-com-playbooks/f312-m03-a03-iniciando-com-playbooks.md) · [Instalando docker usando ansible role](../m03-trabalhando-com-playbooks/f312-m03-a05-instalando-docker-usando-ansible-role.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Uma das coisas aqui que pra gente são muito importantes no final das contas é como que eu consigo organizar os meus playbooks principalmente quando eu tenho playbooks muito grandes. Playbook que a gente criou aqui tem dois comandinhos, duas tarefinhas bobas aqui pra gente, mas e quando quiser por exemplo configurar algo realmente grandioso, vamos dizer assim, aí nesse caso as coisas mudam um pouquinho de figura e é por conta disso que a gente tem uma ferramenta que nos ajuda a criar diretórios e criar toda uma estrutura pra eu conseguir trabalhar com os meus playbooks de uma forma muito mais organizada. Essa ferramenta ela é chamada de Ansible Galaxy e a gente vai ver esse camarada agora mesmo. Então é o seguinte, uma das coisas que a gente tem que perceber quando a gente trabalha com Ansible Galaxy normalmente a gente trabalha com Roles. O que são Roles? São papéis, são funções que a gente quer poder executar. Então por exemplo, eu vou criar uma pasta aqui pra mim chamada Roles porque eu sei que aqui dentro, tudo que estiver aqui dentro, são papéis específicos de comandos e de tarefas que eu quero que sejam executadas. Por exemplo, eu posso ter uma tarefa específica só pra configuração e organização do meu indinex, eu posso ter uma tarefa para fazer o deploy de uma aplicação, uma tarefa específica para fazer todos os passos da instalação do docker, eu posso ter diversos tipos de tarefas, mas essas

**[01:42]** tarefas elas são basicamente um agrupamento delas. Instalar o docker não é um comando apenas, eu tenho que rodar diversos comandos, então posso ter uma role específica para instalar o docker, por exemplo. Então olha só que interessante, dentro dessa pasta Roles eu posso criar diversos playbooks, mas esses playbooks eles são organizados e o Ansible Galaxy ele nos ajuda a fazer esse processo de organização. Então olha só que interessante galera, olha só que muito interessante isso aqui que eu vou mostrar pra vocês. Eu vou entrar aqui nessa pasta Roles aqui e você vai perceber que você tem um comando chamado de Ansible Galaxy. No Ansible Galaxy eu vou aqui criar um comando, colocando aqui um init e eu quero falar o seguinte, olha só, eu vou dar um init aqui pra mim, que é o meu install-nginx. E quando eu fizer isso aqui pra mim, você vai perceber que ele vai criar uma role aqui pra mim, com um monte de pasta. E aí você fala, meu deus do céu Wesley, o que esse monte de pasta, pra que serve esse monte de pastas e coisas desse tipo?

**[03:00]** Essas pastas elas têm o objetivo de organizar e separar as responsabilidades de cada tipo de tarefa. Eu já vou ser bem claro aqui pra você, normalmente você vai utilizar essa pasta Files, Handlers, Tasks, Templates e Vars. Essas são as pastas mais utilizadas, são as que a gente vai ver aqui no nosso curso aqui. Então é o seguinte, pra deixar essa nossa pasta um pouco mais clara, aqui esse conjunto de pastas, o ponto central aqui dessas nossas pastas, no final das contas, são o que? As nossas Tasks. Nessas nossas Tasks a gente vai concentrar... Opa, subiu o zoom aqui pra gente... Bom, nessas Tasks aqui, o que eu posso colocar? Fazer as minhas principais tarefas que eu quero que sejam executadas na hora que eu for trabalhar pra subir o meu NGINX, por exemplo. Então isso aí é um dos pontos mais importantes que a gente tem pra se ligar. Então quando a gente começa aqui, a gente já começa diretamente com as tarefas. A gente não tem que fazer essa configuração inteira aqui.

**[04:18]** Então o que eu faço? Ao invés de eu criar esse espécie de cabeçalho, eu já trabalho aqui dentro. Olha só, eu vou copiar e eu vou colar esses meus caras aqui. Obviamente que eu vou dar uma voltadinha aqui. E agora sim, eu tenho a minha tarefa pra eu conseguir rodar o meu playbook. Agora, uma coisa que você deve estar se perguntando aqui é o seguinte... Wesley, como que eu executo o meu playbook aqui nesse caso? E é aí que é o grande ponto. Tudo que a gente está vendo aqui nesse momento, ele é apenas uma parte desse monte de passos que eu tenho aqui, que eu tô dentro de Rows. Então o que eu vou fazer aqui nesse momento? Dentro de Rows, eu vou criar um arquivo aqui. Eu vou chamar esse arquivo de main.yaml ou... vou chamar de main.yaml.

**[05:23]** Perceba galera, o main.yaml está fora da pasta endinx aqui pra mim. Estou com esse meu main.yaml aberto e nesse meu main.yaml, o que eu vou fazer? Aqui sim, eu vou fazer as configurações. Então aqui eu vou colocar hosts, eu vou colocar all. Become, eu vou colocar yes. E aqui eu vou colocar Rows. E nessas Rows aqui, adivinha qual Row que eu vou colocar? install endinx. Então quando eu colocar aqui, install endinx e eu rodar esse playbook, o que ele vai fazer?

**[06:09]** Quando eu rodar esse playbook e dar um main.yaml, ele vai ler esse arquivo, vai ver que eu tenho essa Row, aí ele vai ver que essa Row chama install endinx, ele vai entrar nessa pasta install endinx, vai buscar as minhas tarefas e vai começar a executar. Então essa aqui é a nossa ideia. Fica tudo muito mais organizado para que você consiga trabalhar. Então olha só que interessante aqui. Então eu vou rodar aqui esse playbook e eu vou dar um main.yaml. E agora ele falou que a minha lista de inventário, toda vez eu esqueço. Menos i, meu host está em um diretório abaixo.

**[06:59]** Olha só o que ele vai fazer. Ele vai lá fazer aquele processo de instalação do endinx, como já estava feito. Está tudo verdinho aqui pra mim. Eu estou feliz e contente. E agora o que a gente acabou fazendo? A gente já rodou o nosso playbook, mas dentro da estrutura do nosso Ansible Galaxy, que criou aquelas pastas. E agora a gente está rodando o nosso playbook baseado em Rows, ou seja, a gente tem pastas e toda uma estrutura para trabalhar com cada um dos nossos playbooks. Maravilha? Então até o nosso próximo vídeo.

---

← [Iniciando com playbooks](../m03-trabalhando-com-playbooks/f312-m03-a03-iniciando-com-playbooks.md) · [Instalando docker usando ansible role](../m03-trabalhando-com-playbooks/f312-m03-a05-instalando-docker-usando-ansible-role.md) →
