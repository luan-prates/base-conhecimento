---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 6
titulo: "Terraform move"
duracao: "13:16"
status: transcrita
conteudo_id: 282
video_id: "f8a157b1-838b-480e-b48c-8030e882d415"
temas: []
---

# Terraform move

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Terraform taint e Untaint](../m10-estado-no-terraform/dp12-m10-a05-terraform-taint-e-untaint.md) · [Terraform state rm](../m10-estado-no-terraform/dp12-m10-a07-terraform-state-rm.md) →

## Conteúdo

ARQUIVOS DA AULA

[https://drive.google.com/drive/folders/1dzrs84CICBx_fowttGK5hhrtyxYehnzz?usp=drive_link](https://drive.google.com/drive/folders/1dzrs84CICBx_fowttGK5hhrtyxYehnzz?usp=drive_link)

## Transcrição

**[00:00]** Então, agora, você já aprendeu aqui a listar os elementos que estão no estado do seu projeto Terraform. Você aprendeu a ver os valores, você aprendeu a recriar os recursos que são criados ali com o Terraform, que estão ali no seu estado do Terraform. Mas agora tem um ponto muito importante. O que algumas vezes é preciso ali dar uma refatorada no projeto, no seu projeto Terraform. Trocar nome, transformar o elemento em módulo, e isso vai fazer com que o Terraform entenda que, na verdade, você está recriando ali outros recursos, que você está criando recursos novos e não movendo recursos de lugar.

**[00:49]** E isso pode comprometer muito o seu projeto. Porque imagina, você está refatorando o seu código Terraform e, de repente, por conta disso, um servidor que está em produção é derrubado. Cara, isso é um problema. Isso vai gerar um impacto fenomenal, para não falar outra palavra. E, cara, isso não é legal. E o projeto precisa ser refatorado. Você sempre tem que melhorar a legibilidade do projeto, modularizar, criar reaproveitamentos. Então, você precisa refatorar, mas utilizando as práticas corretas do Terraform. Então, eu vou te mostrar agora um recurso que é fundamental para você que quer refatorar o seu projeto Terraform sem comprometer o estado atual do seu projeto, que é o Terraform Move.

**[01:38]** Então, eu vou voltar aqui para o projeto e eu vou fazer o seguinte. Eu vou criar um projetinho aqui simplão novamente esse projeto ele vai estar aí embaixo na plataforma você vai poder pegar aqui numa boa e eu vou dar um apply aqui e já vai recriar tudo não vou me preocupar com isso vamos lá deixa, deixa eu ver aqui. Terra Form, Apply. Ele vai recriar tudo aqui para mim. Beleza. Aí, eliminou tudo, só tem um arquivo. Ok, é isso aqui que eu quero. Então, agora, o que eu vou fazer aqui nesse projeto? Eu vou refatorar ele. Eu tenho aqui um arquivo criado e agora eu quero melhorar isso aqui.

**[02:27]** Eu quero adicionar, por exemplo, uma variável. Eu quero botar aqui uma variable quantidade, onde eu vou conseguir especificar a quantidade de recursos que eu quero criar e ele vai fazer o uso do count e vai criar vários recursos. Então eu vou pegar esse cara e vou alterar. Vou pegar aqui o random do patch, vou mudar aqui botando o count, var quantidade, e eu vou mudar aqui também no meu local file. Vou utilizar aqui o random patch. No caso aqui, eu vou pegar o índice do count. Vou botar count.index.

**[03:14]** E aqui eu vou ter que botar o count aqui embaixo também. Botar aqui embaixo, var quantidade. E aqui no caso, eu também tenho que mudar tudo isso lembrando eu estou refatorando o projeto você vê que o projeto está rodando eu tenho o arquivo criado e eu estou alterando aqui certo deixa eu alterar aqui beleza alterei aqui o meu projeto. E aí o que acontece? Se eu fizer isso aqui, agora, se eu executar um apply, olha o que vai acontecer. Ele me mostra o plano de execução da seguinte forma, ele fala, olha, você tem aqui um arquivo que foi criado e você alterou o projeto. Eu vou ter que alterar o estado desse projeto terraform.

**[04:07]** Eu vou criar outros recursos, criando aqui um replace, fazendo aqui um replace do arquivo. Ele vai mudar de arquivo.txt para arquivo 0-txt. E eu não quero isso. Eu não quero que isso aconteça. Então, o que eu vou ter que fazer aqui? Eu vou ter que pegar aqui O meu patch No caso aqui Ele vai fazer um replice do meu patch E se eu executar Ele vai mudar o conteúdo do meu Aquivo txt, o no troll eu não quero isso que eu vou fazer aqui eu vou executar agora uma troca vou botar aqui no eu vou fazer aqui uma troca executando terraform state move, eu vou fazer o move do que? Do tá aqui o random patch deixa eu mostrar aqui ó esse cara aqui ó no troll deixa eu até pegar aqui no notepad botar aqui eu vou pegar aqui esse id, que é o neutral, certo?

**[05:47]** Vou botar aqui, certo? E ele vai ter que manter esse valor no meu arquivo que vai ser criado. Eu tenho que manter aqui o estado no zero. Então, aqui, random underscore pet. Aqui, underscore patch, executo. Aí ele fala, olha, você moveu aqui um objeto. Se eu executar novamente aqui o apply, ele vai falar que vai mudar aqui, certo? O arquivo. Só que o que acontece? Esse valor aqui vai se manter. Eu vou manter o conteúdo como neutral. Deixa eu até confirmar aqui, que é o zero.

**[06:35]** É isso mesmo. Yes, executo. Aí vamos ver aqui o conteúdo. Olha lá, neutral. Por quê? Porque eu movi o meu recurso que foi criado lá no random patch, aquele primeiro que eu estava utilizando, para o índice zero desse que foi uma lista. Aí ele trocou aqui o arquivo, porque eu mudei o nome. Beleza. Mas ele manteve ali o valor. Certo? Eu vou fazer aqui um outro exemplo que vai ficar melhor ainda para você entender que é o seguinte eu vou pegar aqui o mesmo projeto tá pegar aqui o projeto Vou dar um apply aqui. Ok. Está lá.

**[07:26]** Está aqui. Vou dar um apply nele. E agora eu vou fazer o seguinte. Eu vou pegar esse cara aqui e vou transformar em um módulo. Deixa eu deletar esse arquivo aqui. Beleza. Deixa eu deletar esse arquivo. E agora eu vou fazer o seguinte. Eu vou pegar aqui e vou criar o módulo. Deixa eu abrir aqui. E eu vou criar o módulo que vai se chamar aqui arquivo patch. Arquivo arquivo patch. Arquivo traço patch. Beleza? E aí eu vou pegar esse main e vou jogar aqui para dentro.

**[08:14]** Certo? Vou jogar para cá. E agora eu vou criar um outro main.tf que vai chamar ali o meu módulo. Deixa eu criar aqui módulo arquivo underscore pet e vou usar aqui o fiz aqui? Eu peguei um projeto que tinha simplesmente a criação de um arquivo e criei um módulo. Eu refatorei esse cara. O módulo, como você já viu, ele serve para você criar a caixa preta, criar abstrações para criar reaproveitamento de projetos Terraform.

**[09:06]** Onde você consegue criar vários recursos utilizando o pacote que vai ser o módulo. Então, em algum momento eu decidi, olha, esse cara precisa virar um módulo. Então, eu peguei ele que estava aqui no meu root module e criei ali um módulo filho. Então, agora se eu executar esse cara novamente terraform init para ele carregar aqui o módulo e se eu executar o terraform apply ele vai destruir os meus elementos e vai recriar esse cara. Putz, eu não quero isso. Eu não quero que ele faça isso. Então eu preciso especificar para ele que o estado aqui dos meus recursos foram movidos para outros resources. Então eu vou utilizar novamente o terraform movie então eu venho aqui terraform state movie só que agora eu vou especificar que o meu local file na ponto arquivo ele vai ali no meu model.arquivo, deixa eu até confirmar aqui, arquivo pet, arquivo pet, deixa eu colar aqui.

**[10:32]** E o meu state que está dentro, o meu resource dentro do módulo, que representa o que era antes o arquivo, vai ser o arquivo patch arquivo. Certo? Esse carinha aqui. Se eu executar, resource type name. Ah, espera aí. O que eu fiz aqui? Deixa eu botar aqui também o tipo de recurso. É o local file recurso. É o local file arquivo. Então, eu estou pegando o local file arquivo que antes estava lá no meu módulo raiz e pegando aqui, movendo para dentro do meu módulo arquivo patch local file arquivo.

**[11:18]** Estou falando, olha, o que era antes o arquivo patch local file arquivo patch agora está dentro do módulo local file arquivo. Executo. Beleza, ele moveu. Vou fazer isso também com no patch. Terraform state move state move random patch patch random patch patch ponto patch indo para meu module ponto vou pegar aqui o nome do meu módulo arquivo patch você vê que assim, é importante fazer com muita atenção porque tem que ir certinho tem que ir certinho Você vê que é importante fazer com muita atenção, porque tem que ir certinho.

**[12:09]** Tem que ir certinho no recurso, botando direitinho o nome do módulo. Então, isso aqui tem que ser feito com muita calma. Você vê que eu explicando aqui, eu falando, digitando, acabo digitando errado, e isso pode comprometer um projeto. Então, beleza? Aqui, State Move Random Patch por Module, arquivo Patch, Random Patch, Patch. Executo. Olha lá, ele moveu também. Se eu executar agora o Terraform Apply, olha lá, não tem alteração. Eu consegui refatorar o meu projeto com sucesso é lógico que assim no dia a dia na você refatorando você não vai executar o terraforma e é melhor você utilizar o terraforma e clã nesse caso que você só vai ver o plano de ação não vai aplicar nada, é até melhor você utilizar o Terraform Plano, quase que nem eu que foi aqui direto utilizando o Terraform Apply, utiliza o Terraform Plano que você vai ser mais bem sucedido

---

← [Terraform taint e Untaint](../m10-estado-no-terraform/dp12-m10-a05-terraform-taint-e-untaint.md) · [Terraform state rm](../m10-estado-no-terraform/dp12-m10-a07-terraform-state-rm.md) →
