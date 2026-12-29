---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Variables"
aula: 10
titulo: "Outras formas de passar variáveis"
duracao: "14:13"
status: transcrita
conteudo_id: 254
video_id: "9dae4739-a5f2-416f-8dce-b9fd45eb276c"
temas: []
---

# Outras formas de passar variáveis

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Variables](dp12-m03-variables.md)

← [Tuple](../m03-variables/dp12-m03-a09-tuple.md) · [Introdução](../m04-meta-arguments/dp12-m04-a01-introducao.md) →

## Conteúdo

### ARQUIVOS DA AULA

###  

[https://drive.google.com/drive/folders/1QOBTvsxx8xlQEuEPUduWo3T8v7zpus7Q?usp=drive_link](https://drive.google.com/drive/folders/1QOBTvsxx8xlQEuEPUduWo3T8v7zpus7Q?usp=drive_link)

## Transcrição

**[00:00]** Bom, show de bola. Então, você viu aí os tipos de variáveis que podem ser utilizados no Terraform, mas tem um ponto muito importante também. Até agora, eu utilizei o arquivo terraform.tfvars para definir os valores das variáveis. E nem sempre essa é a melhor forma, principalmente quando a gente fala em dados sensíveis, né? Porque, pô, a chave do token lá da DigitalOcean, por exemplo, ficou dentro do arquivo. Então, isso não vai lá para o meu repositório, isso não pode ficar aqui localmente, porque é um dado muito sensível, um dado que pode vazar e trazer algumas complicações. Então, eu vou mostrar outras formas também de setar essas variáveis, e aí você vai escolher qual a forma que é mais adequada ali para o que você precisa.

**[00:50]** Você pode, inclusive, fazer uma combinação de todas as formas. E para mostrar isso, eu vou utilizar aqui um projeto bem simples. Não vou nem utilizar a Digital Ocean para isso. Eu vou colocar aqui main.ts. O importante é você entender aqui como funciona. Depois a gente vai colocar isso para rodar em exemplo prático. Fica tranquilo. Mas eu vou utilizar aqui esse projeto aqui. Eu vou colocar o código aí embaixo na plataforma. E aqui eu estou fazendo nada mais nada menos do que criar dois arquivos utilizando um resource de local file para pegar aqui o conteúdo de uma variável do tipo string e colocar aqui, no caso esse aqui de baixo, e também passando aqui uma lista de strings e utilizando aqui para também criar um outro arquivo.

**[01:49]** Aqui eu estou utilizando uma função, eu ainda não expliquei sobre isso, mas basicamente ele junta aqui o conteúdo da lista e forma uma string só. Mas calma, a gente vai ver mais sobre funções e expressões lá na frente. Aqui é só realmente para servir de exemplo. Então aqui ele vai simplesmente criar os dois arquivos com esse conteúdo. Vamos rodar aqui, vou executar terraform init, ele vai baixar aqui os plugins, certo? No caso o plugin do local file e executar aqui o terraform apply para ver se vai funcionar. Vai criar aqui. Criou a string e a lista. E aqui a string. Então, beleza. Funcionou numa boa. Mas aqui eu utilizei os valores default. Deixa eu tirar aqui para não utilizar o default e a gente vê como fazer aqui o uso da passagem de variáveis.

**[02:49]** A primeira forma que eu quero te mostrar aqui é utilizando variáveis de ambiente. Eu posso pegar uma variável e colocar como variável de ambiente aqui para passar para o meu projeto. E para isso eu vou utilizar o export, que define variáveis de ambiente no ambiente Linux. Vou utilizar aqui, tf, underscore, var. Já ia botar var. E aí, eu pego aqui o nome dessa variable. No caso, então, é muito simples. Você vai pegar tf, underscore, var, underscore e vai juntar aqui com o nome e vai colocar aqui, igual, certo? Opa, deixa eu botar aqui, teste de variável de ambiente.

**[03:39]** Dessa forma aqui, definir aqui esse conteúdo na minha variável de ambiente, tf var conteúdo string, vou definir aqui o outro também, vou até copiar aqui esse conteúdo inicial e vou colocar aqui lista nomes, mesma coisa, a única coisa que vai ser diferente aqui é que agora eu vou definir uma lista e aí eu boto a máquina01, aí vírgula, máquina02, certo? Fecha aqui, beleza. Agora eu aplico esse cara e eu tenho definido aqui os valores das minhas variables, das minhas variáveis.

**[04:25]** Pô, Fabrício, então eu posso definir string, number, object, pod, map, pod, numa boa. Tudo isso vai funcionar utilizando aqui variáveis de ambiente. Então, só para a gente ver aqui, eu vou instar as minhas variáveis, certo? Vai vir tudo, mas vamos facilitar aqui a vida. Vou botar aqui um env com um grep. E aí eu consigo ver, ó, underscore var. Ah, eu consigo ver tudo que está definido como variables e variáveis de ambiente. Então isso aqui ajuda bastante também, você fazer esse grep sempre para ver os valores. E agora, se eu executar terraform apply ele me mostra vai fazer aqui o replace desses valores na que eu já tinha aplicado antes utilizando default e aqui ó yes beleza ele fez aqui o replace pra mim então quando você está trabalhando com dados sensíveis, já é uma abordagem legal.

**[05:29]** Você pode colocar na sua pipeline para executar esse export antes, com um dado sensível, pegando de um local que tenha isso armazenado de forma segura, não colocando em arquivo texto. Isso aqui já é uma forma bem legal. E em casos de ambiente local, se é uma máquina de desenvolvimento que você está trabalhando constantemente, você pode colocar, inclusive, o token definido lá direto na sua variável de ambiente. Eu, normalmente, não faço isso, porque deixar lá direto no ambiente eu não curto muito, porque pode acabar dando problema. Mas você pode fazer isso também para não ter que ficar definindo o tempo inteiro. Mas evita.

**[06:16]** A outra forma que eu posso fazer também é com arquivos de variáveis. Eu mostrei lá o padrão, o terraformtfvars, mas você pode criar um outro tipo de arquivo também. Você pode vir aqui e criar, sei lá, um arquivo traço valores. Sei lá, arquivo traço valores .tfvars, certo? Por padrão, ele sempre vai pegar o terraform.tfvars certo? por padrão ele sempre vai pegar o terraform tfvars mas você pode criar aqui um outro nome de arquivo também certo? e aí mesma coisa do terraform tfvars você vai colocar aqui certo? vai pegar aqui também ok e vai definir aqui como se estivesse utilizando o testvice, teste de variável com arquivo, certo, e aqui, vou botar aqui, máquina 01, vou botar diferente, vou botar aqui máquina 05, certo?

**[07:34]** E aqui, máquina 06, ok. Definir aqui. Ah, tem um ponto muito importante, eu tenho que tirar as variáveis de ambiente, então vou colocar aqui um anset tf underscore var, deixa eu pegar aqui o nome, senão ele vai pegar e vai tratar a variável de ambiente também, então tem que tirar esse cara beleza e aqui eu também vou tirar a variável daqui e agora eu vou aplicar novamente terraform apply só que agora eu vou passar aqui uma flag var file igual ao meu arquivo.

**[08:35]** Deixa eu pegar aqui o arquivo, arquivo, qual é o nome do arquivo mesmo? Arquivo valores, deixa eu copiar aqui para não fazer cagada, beleza, executo, cadê, deu algum problema de carácter, deixa eu ver o que aconteceu, ah, aqui no caso não tem, beleza aplico aqui, conteúdo string, faz certo e dá certo né eu troquei aqui as bolas, botei aqui o que era string na lista e o que era lista coloquei string. Troca aqui. Agora vamos ver.

**[09:31]** Beleza, faz certo que dá certo. Don't yes. Funcionou. Se eu vir aqui, ele foi lá, trocou aqui para mim também. E a outra forma que eu também tenho é utilizando direto na linha de comando. Quando eu vou executar o Terraform Apply, eu passo as variáveis ali junto no comando. Também é uma forma segura de você passar variáveis que têm dados sensíveis. Ao invés de você colocar em variável de ambiente, você pode passar aqui também. Então, vamos fazer isso aqui. Para isso, eu vou deletar aqui o arquivo. Já que eu não vou passar aí, não vai pegar, mas vou deletar aqui também, para ficar mais claro.

**[10:18]** E eu posso passar aqui, terraform, apply, e passar aqui, varconteudo__string", e agora eu tenho que passar certo, aqui no vou botar aspas simples. teste de variável com passagem por comando. Os valores assim, eu tenho imaginação zero para essas coisas, mas vai funcionar. O importante é que você entenda como fazer isso.

**[11:06]** Aqui, var, igual. Aí eu vou botar aspas simples, lista de nomes. E aí aqui eu boto, ó. Máquina 10, vírgula máquina 11. Ok, fecho aqui. Aspas simples. Executo. Opa, o que que houve aqui? Ah, olha aqui. Aqui no caso é aspas duplas. Ah lá, agora foi. Bem aqui, né, faz certo, dá certo. No caso eu tinha colocado aspas simples no final, no caso eram aspas duplas. Vem agora e vou ver aqui, 10, 11 beleza, aqui ó, fiz errado, ele foi com aspas simples, botei aqui na string, não precisava, vamos lá, vai dar certo, yes, aí meu erro.

**[12:25]** Beleza. Show? Então, passo aqui dessas três formas. Pô, beleza. Então, você tem aí mais opções para passar esses parâmetros. Mas é importante você ter em mente o seguinte. A ordem de prioridade, o peso que esses caras têm na hora de você executar o projeto. Pode ser que você coloque a mesma variável em várias formas diferentes. E aí, cara, uma forma sobrescreve a outra. E a ordem é a seguinte, o que tem o peso mais leve, o que é desprezado primeiro, é a variável de ambiente. Se você colocar lá TF underscore var underscore o nome do valor e depois você colocar de outra forma, ele vai ser ignorado logo de cara. A segunda forma é com o arquivo terraform tf var. Se você colocar lá o arquivo terraform tf var, ele vai ter um peso maior sobre as variáveis de ambiente.

**[13:27]** Mas, em compensação, o que tem peso maior é quando você passa ali o valor na linha de comando ou define ali um arquivo varfiles. Então, tenha isso muito claro quando você for executar ali um comando passando essas variáveis, para que você não coloque ali valores iguais, ou melhor, variáveis iguais com valores diferentes e acabe ali passando, seja aplicado ali o valor que você não esperava. Então, a prioridade é, o peso, é o seguinte, mais leve variável de ambiente, TF e depois por linha de comando. Linha de comando vai sobrescrever geral.

---

← [Tuple](../m03-variables/dp12-m03-a09-tuple.md) · [Introdução](../m04-meta-arguments/dp12-m04-a01-introducao.md) →
