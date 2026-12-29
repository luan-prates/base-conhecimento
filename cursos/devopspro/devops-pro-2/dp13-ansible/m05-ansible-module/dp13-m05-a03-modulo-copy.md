---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Module"
aula: 3
titulo: "Módulo Copy"
duracao: "06:02"
status: transcrita
conteudo_id: 318
video_id: "e77aaded-6374-42a7-9713-2e6fed2dfde6"
temas: []
---

# Módulo Copy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Module](dp13-m05-ansible-module.md)

← [Módulo Reboot](../m05-ansible-module/dp13-m05-a02-modulo-reboot.md) · [Módulo Apt](../m05-ansible-module/dp13-m05-a04-modulo-apt.md) →

## Transcrição

**[00:00]** E agora eu vou te mostrar um outro módulo, que é o módulo copy, que vai fazer a cópia de um arquivo. Então vamos lá no módulo, deixa eu voltar aqui na coleção, botar aqui em built-in, e aqui ó, copy module. Mesma coisa, é um módulo que vai fazer a cópia de um arquivo que está aqui local na minha máquina e vai copiar lá para o servidor remoto. Então, se eu quiser aplicar alguma configuração, precisar de um arquivo de configuração nas máquinas, eu vou utilizar aqui o copy. E para isso, eu vou vir aqui, opa, voltar aqui no comando, deixa eu fechar. Eu vou criar aqui um arquivo, fazer melhor, vou fazer assim, eu vou vir aqui, eco, e vou botar arquivo de teste certo e agora eu venho aqui arquivo.txt, vem aqui, aliás está aqui o arquivo, cat, arquivo, está lá o conteúdo do meu arquivo. Eu quero pegar esse arquivo e colocar lá em todos os servidores que eu tenho listado. Eu quero pegar e fazer mais ou menos, que eu mostrei que é possível fazer, onde eu tenho aqui diversos servidores diversos servidores onde eu vou pegar aqui o Ansible e jogar aqui o arquivo para todos eles.

**[01:36]** Vou fazer exatamente isso. Para fazer isso, volto aqui na minha tela, eu executo Ansible all-i host e aí eu vou utilizar aqui ó o "-m", vai definir o módulo e vou utilizar o copy. Mas tem um detalhe, se eu colocar só o copy aqui vai dar ruim, porque em momento nenhum aqui eu especifiquei qual arquivo que eu quero enviar. Não fiz nada disso. Então, só passar o módulo não vai funcionar como funcionou nos outros. Eu tenho que passar também o parâmetro de configuração. Para isso eu vou utilizar aqui o "-a", para passar o parâmetro.

**[02:24]** E eu preciso saber qual parâmetro. Certo? E eu preciso saber qual parâmetro que eu vou passar aqui. Se eu procurar na documentação, eu tenho aqui dois parâmetros que eu vou utilizar nesse momento. Aqui é o src, onde eu defino onde é que está o arquivo de origem na minha máquina. E também o dest, que é o destino. Cadê que é o destino. Cadê? Aqui, destino. Certo? Se eu descer mais um pouquinho e olhar aqui em exemplos, tem uma porrada de configurações que eu posso fazer utilizando o playbook. Mas calma, a gente não vai ver isso agora. Vamos ver mais na frente quando falar de playbook. Por enquanto, eu vou só definir o src e o dest. Por enquanto eu vou só definir o src e o dest. Então aqui no "-a", eu vou botar src. Vou definir aqui o arquivo .txt.

**[03:14]** E o dest, certo? Que vai ser... Deixa eu botar aqui. Já que a gente está utilizando o usuário root, eu vou colocar lá na pasta home do root. Arquivo txt está aqui. Pego aqui e executo. Vamos ver o que vai acontecer. Olha lá. Beleza. Novamente, ele mostrou aqui como changed. O que acontece aqui? Deixa eu antecipar o que acontece nesse momento quando ele mostra o changed. A gente vai ver isso mais claro no playbook. Mas aqui, o que acontece aqui? Deixa eu antecipar o que acontece nesse momento quando ele mostra o change. A gente vai ver isso mais claro no playbook. Mas aqui, o que acontece? Toda vez que eu mudo o estado da minha máquina, que eu altero o estado da minha máquina remota, eu mudo alguma característica que ele não tinha antes, que no caso aqui é adicionar o arquivo no servidor, ele vai mostrar que está aqui como Changed, que eu mudei o estado.

**[04:10]** Antes, no ping, ele não aparecia isso. Por quê? Porque eu não mudava o estado da máquina. Ele simplesmente ia lá, ping, pingava, retornava, pong, beleza. O outro comando lá também, no reboot, você vê que ele mudou para Changed. Por quê? Porque eu mudei o estado, eu rebootei a máquina. Se eu executar aqui novamente a cópia, vamos ver o que vai acontecer executando novamente. Olha que interessante. Ele agora me mostrou sucesso. Verde. Não me mostrou amarelo, changed. Por quê? Porque eu não mudei o estado da máquina. Por quê? Porque o arquivo já está lá. O arquivo já existe lá. Então, o Ansible tem esse controle de mudança de estado das máquinas remotas também. A gente vai ver isso com calma no playbook.

**[04:57]** Calma. É só para adiantar aqui para você o que é esse status aqui. Depois fica mais claro vai ficar bem legal de visualizar quando tiver utilizando o playbook mas beleza executei lá e subir o arquivo vamos dar uma olhada eu vou acessar aqui uma das máquinas ssh-i ssh vou colocar aqui aula e vou utilizar aqui root, vou pegar o ip aqui de uma das máquinas vou colocar aqui, executo, vamos ver, está lá, vm1, se eu dar um ls, olha lá, arquivo.txt. Se eu executar aqui um cat para ver o conteúdo, está lá, arquivo de teste. Então, o módulo de copy me dá essa possibilidade, pegar ali um arquivo e replicar em todas as minhas máquinas de uma forma muito simples, fácil de fazer.

---

← [Módulo Reboot](../m05-ansible-module/dp13-m05-a02-modulo-reboot.md) · [Módulo Apt](../m05-ansible-module/dp13-m05-a04-modulo-apt.md) →
