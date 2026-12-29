---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 9
titulo: "Gerenciamento de estado remoto no Terraform"
duracao: "06:13"
status: transcrita
conteudo_id: 285
video_id: "6df44761-f2ed-47ec-a0a2-3466ee6b7295"
temas: []
---

# Gerenciamento de estado remoto no Terraform

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Terraform import](../m10-estado-no-terraform/dp12-m10-a08-terraform-import.md) · [Backend Local](../m10-estado-no-terraform/dp12-m10-a10-backend-local.md) →

## Conteúdo

ARQUIVOS DA AULA
[https://drive.google.com/drive/folders/1HTkmLFz3HvDKvDs73dEZGCtbSFkjnF0c?usp=drive_link](https://drive.google.com/drive/folders/1HTkmLFz3HvDKvDs73dEZGCtbSFkjnF0c?usp=drive_link)

## Transcrição

**[00:00]** Bom, recapitulando aqui o conteúdo até agora, eu falei sobre o Terraform State Show, o Terraform State List, eu falei sobre comandos para você trabalhar com o estado do Terraform. A gente removeu recursos do Terraform, nós incluímos também utilizando import, utilizando remove, nós trabalhamos de diversas formas com o Terraform State. Mas até aqui a gente tem um problema. Até agora nós trabalhamos com o estado do Terraform localmente na nossa máquina. Lembrando que toda vez que eu aplico um projeto Terraform, que eu aplico uma infraestrutura, o estado do nosso projeto Terraform é armazenado no terraform.tfstate, o arquivo de estado do Terraform localmente na nossa máquina. O que acontece com esse modelo? Quando nós trabalhamos sozinhos, de uma forma isolada, eu tenho aqui eu trabalhando na minha maquininha e o tfstate fica aqui dentro, o tfstate está aqui dentro da minha máquina.

**[01:17]** Eu tenho problema de que se eu perder esse arquivo já era, então isso já passa a ser um problema porque eu posso perder esse arquivo e o projeto Terraform quando eu executar o Apply ou executar um plan, ele vai entender que eu estou executando pela primeira vez e isso não é verdade, porque eu já tenho algo criado lá no meu Cloud Provider. Mas quando eu trabalho de forma colaborativa, é pior pior porque eu tenho diversas pessoas na minha equipe né aí pode ser desenvolvedores profissionais de infraestrutura e o que acontece com isso cara o todo o estado do projeto está na minha máquina e aí que eu vou fazer? Vou jogar por e-mail esse arquivo, o pessoal aplicar lá na máquina e depois mandar distribuir ou utilizar um versionador de arquivo?

**[02:11]** Não parece ser algo realmente eficiente, né? Trabalhar dessa forma. Porque pode dar merda, né? Vamos combinar, pode dar merda. Então, a partir de agora, eu quero mostrar para você um recurso chamado Backend Remote no Terraform, onde eu consigo pegar o estado do meu projeto Terraform e persistir em outro lugar, em um local remoto. E assim, eu consigo trabalhar de forma distribuída, onde várias pessoas conseguem alterar o estado do meu projeto Terraform. Conseguem pegar o código do meu projeto Terraform e aí você vai utilizar versionador de arquivo para isso. Você vai colocar, por exemplo, aqui no nosso caso, você vai pegar os arquivos .pf, vai colocar na nuvem, vai colocar isso num repositório aqui git, ok?

**[03:09]** E o seu estado, o estado do projeto, ele também não vai ficar ali na sua máquina. Você pode colocar em diversos serviços diferentes, que a gente vai ver aqui, mas o estado, ele vai estar aí em outro lugar o estado do projeto vai estar em outro lugar e dessa forma você consegue trabalhar colaborativamente porque diversas pessoas da sua equipe vão poder acessar o código aplicar as alterações e tudo vai ser persistido remotamente hoje eu vou falar com você sobre três serviços diferentes são três formas diferentes de armazenar o estado do seu projeto terraforme nós vamos falar sobre a persistência local a gente vai fazer aqui algumas alterações na persistência eu vou mostrar para você também como persistir o estado do seu projeto num postgri num banco de dados postgri e também no kubernetes tem diversas outras formas de fazer isso deixa eu abrir aqui a documentação do Terraform, compartilhar aqui. E aqui, nessa parte aqui, nesse item da documentação, eu vou colocar o link aí embaixo na plataforma.

**[04:32]** Você vê a explicação sobre o back-end remote, ou também chamado de back-end. E aqui, ele mostra quais as opções que eu tenho para trabalhar com o meu estado remoto do projeto terraforma tem local tem um remote tem utilizando o Azure Consum GCS HTTP Kubernetes S3 posso utilizar Amazon então hoje eu vou mostrar aqui para você o local no Kubernetes e também o PG que é é o Postgre. Ah, Fabrício, mas eu quero ver como é que trabalha na AWS, como é que trabalha no Azure, quero ver como é que trabalha nos principais cloud providers. Vou chegar até mais perto aqui para te contar. Calma, calma, que como você sabe, esse ano nós teremos os módulos dos três cloud providers hoje do mercado, os três principais, AWS, Azure e Google.

**[05:30]** E nesses módulos eu vou explicar como utilizar os serviços, porque eu não quero colocar aqui simplesmente o serviço de uma forma aleatória, chutada, porque se você não conhece, se você não tem contato com a AWS com Azure com Google você vai ter problemas para implementar se você já trabalha com os Cloud Providers você já conhece aí você também não vai ter problema nenhum de pegar esse conhecimento aqui e colocar lá no Cloud Provider seguindo aqui a documentação. E qualquer dúvida que você tiver, enquanto não saem os módulos, coloca lá na comunidade que eu e os alunos da formação vamos te ajudar.

---

← [Terraform import](../m10-estado-no-terraform/dp12-m10-a08-terraform-import.md) · [Backend Local](../m10-estado-no-terraform/dp12-m10-a10-backend-local.md) →
