---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Templates"
aula: 2
titulo: "Template Simples"
duracao: "08:19"
status: transcrita
conteudo_id: 341
video_id: "5f3426a2-305f-4b57-ad75-be3e0a17f13e"
temas: []
---

# Template Simples

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Templates](dp13-m12-ansible-templates.md)

← [Introdução](../m12-ansible-templates/dp13-m12-a01-introducao.md) · [Template com estrutura de decisão](../m12-ansible-templates/dp13-m12-a03-template-com-estrutura-de-decisao.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos começar aqui com o uso de template. Eu vou começar com bem simples. Eu vou executar aqui o meu VS Code, beleza? Eu já tenho aqui um arquivo host, um arquivo de inventário com três máquinas que estão na lista Ocean. Meu playbook aqui está vazio, não tem nada. E vamos começar aqui a brincadeira. A primeira coisa que eu vou fazer é criar o meu arquivo de template. Então eu vou colocar aqui, exemplo.j2, que é aqui o arquivo de template do Jinja. Certo? Ah, eu vou criar também aqui um arquivo de variáveis. Vou ver aqui, variáveis.yaml, certo? E aqui eu vou definir já o usuário.

**[00:47]** Vou colocar aqui o usuário, fulano, já vou definir esse carinha aqui. E aqui no template eu vou botar aqui um template bem simples. Primeira coisa, eu vou botar aqui o que eu quero exibir nesse arquivo. Qual vai ser o resultado final? Eu quero que seja o Olá, no caso, fulano. Vou botar aqui embaixo, tudo bem com você? Dessa forma aqui. Eu quero que seja criado isso aqui. O que eu vou parametrizar aqui desse arquivo? No caso aqui, eu vou parametrizar o nome, que vai ser aqui, que está aqui como fulano. Então, esse cara aqui, ele vai ser removido e eu vou colocar uma variável nesse meu template.

**[01:39]** Eu vou definir que eu vou utilizar uma variável nesse meu template. Então, eu vou utilizar aqui o carácter especial para isso do Jinja, que são duas chaves de abertura e duas de fechamento. Já deixei aqui definido. E eu vou utilizar a variável que eu criei, que no caso vai ser a usuário. Então, dessa forma, quando eu executar o meu playbook, combinar com o valor que eu vou utilizar, ele vai gerar o output que eu quero, que é justamente, olá, fulano, tudo bem com você. Simples assim, tão simples quanto isso. Então, eu agora já defini a variável e eu vou criar agora o meu playbook. O playbook vai ter ali uma estrutura muito parecida, vou colocar aqui a estrutura inicial, que é com o name, e aí eu vou botar aqui trabalhando com templates, certo?

**[02:36]** Vou colocar aqui o host, no caso aqui eu vou colocar o localhost, depois a gente vai trabalhar ali com o remoto, vou colocar aqui o remote user não precisa e vou definir aqui as minhas tasks dessa forma aqui, já vou definir aqui o name da minha task que é executando o template, ou melhor, criando o template o template, ou melhor, criando o template, o template, dessa forma aqui, certo? E aí, agora, eu tenho que definir qual vai ser o módulo que eu vou utilizar aqui para trabalhar com o template. documentação do Ansible, deixa eu colocar aqui Ansible Collection, entrando aqui nas coleções que eu tenho do Ansible, deixa eu aumentar aqui um pouquinho, aqui, Collection Index, colocando aqui no Ansible Built-in, eu tenho aqui um carinha que é justamente esse que eu vou utilizar, que é o template.

**[03:47]** Cadê? Está aqui, template module. Esse módulo é justamente para trabalhar com o template do Genja 2. Inclusive, ele bota aqui, é para processar templates utilizando a linguagem do Genja 2. E aqui eu tenho os parâmetros que eu posso utilizar certo e aqui embaixo eu tenho os exemplos eu vou pegar aqui o link desse modo e vou colocar embaixo da plataforma para você dar uma olhada e ver as possibilidades a gente vai ver muito aqui sobre template ainda mas dá uma olhadinha na documentação porque vale a pena. Então eu vou pegar essa estrutura aqui inicial, vou pegar aqui esse template e vou colocar aqui, dessa forma assim.

**[04:35]** Lembrando que eu tenho que inventar, bonitinho. No caso aqui eu vou mudar os parâmetros, não vai ser o exemplo j2, eu vou colocar aqui, ou melhor, não vai ser aqui que estava, vai ser o exemplo j2, e o destino eu vou fazer o seguinte, eu vou colocar para ele criar aqui um arquivo exemplo.txt, então eu vou, para ficar mais fácil aqui, eu vou copiar o path completo desse meu diretório aqui na minha máquina, vou colocar aqui, no caso está em home, Fabrício Veronese, aula playbook.em, que eu peguei desse arquivo, então aqui eu só vou mudar pra exemplo.txt, dessa forma aqui. Esses casos aqui eu vou alterar, eu vou remover, não precisa, e é tão simples quanto isso, eu vou definir o não precisa. E é tão simples quanto isso.

**[05:25]** Eu vou definir o template, vou definir a variável aqui que eu vou trabalhar, no caso aqui, está aqui em variables. Lembrando que você pode definir aqui no playbook, você pode definir com arquivo separado, como eu fiz aqui. Você pode definir aqui no inventário, tanto faz. Você tem que ter as variáveis. As variáveis que você colocou aqui para trabalhar no template, precisam existir, estar definidas. Certo? Então, beleza. Criei aqui, simplão. Vamos lá para o terminal e vamos ver esse cara funcionando. Eu vou executar o Ansible Playbook. No caso aqui, eu não vou passar o inventário, porque eu não vou passar o inventário, porque eu não vou trabalhar com ele agora. Vou colocar só o Playbook. E vou colocar aqui o extra vars, certo?

**[06:14]** Onde eu também preciso definir aqui, arroba, porque eu vou trabalhar com arquivo, e vai ser aqui o variáveis.yaml. Variáveis.yaml. Variáveis.yaml. Dessa forma aqui. Executo e vamos ver o que vai acontecer com esse cara. Ele vai me dar o warning, porque aqui não tem o local host, não defini aqui o inventário, só trabalhar com local host. Estou trabalhando com local host. Botei aqui o getInfet, poderia remover esse cara, criando aqui o template, tá aqui, ó, change do localhost, e aqui, né, eu tô com o resultado onde ele executou aqui o getInfacts, o criando o template, e aqui ficou com o change de um, né, porque eu mudei aqui. E, se a gente olhar aqui no diretório, olha aqui, o exemplo. Olha que bonito.

**[07:06]** Tá lá. Olá, fulano. Tudo bem com você? E o legal, se eu mudar aqui, né? Colocar aqui, vamos lá. Fabrício, tá de boa. Executar de novo. Vamos ver o que vai acontecer. Olha lá, executou. Se eu vir aqui em exemplo, olá Fabrício, tudo bem com você. Então, eu criando o template, definindo a variável e setando essa variável corretamente, eu posso trabalhar com arquivos de configuração para o meu ambiente tranquilamente. Eu posso pegar o arquivo Nginx, eu posso pegar meu Prometheus, qualquer aplicação que utilize arquivos de configuração, que eu tenha que copiar e colar no meu servidor de forma parametrizável, onde esses valores mudam conforme eu vou definindo a configuração, eu consigo trabalhando com template.

**[07:59]** A gente vai ver isso mais para frente, como fazer isso com a aplicação, a gente vai fazer com o Nginx mas, cara, olha como é que é simples, você vai definir ali, a dica que eu te dou é define ali o arquivo estático e vai nos locais onde você vai precisar alterar e define aqui o template

---

← [Introdução](../m12-ansible-templates/dp13-m12-a01-introducao.md) · [Template com estrutura de decisão](../m12-ansible-templates/dp13-m12-a03-template-com-estrutura-de-decisao.md) →
