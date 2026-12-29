---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Modules"
aula: 4
titulo: "Módulo com depends_on"
duracao: "03:34"
status: transcrita
conteudo_id: 273
video_id: "1ba0faaf-71e2-4b3e-8641-dd73ecedc27a"
temas: []
---

# Módulo com depends_on

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Modules](dp12-m09-terraform-modules.md)

← [Módulo com variables e outputs](../m09-terraform-modules/dp12-m09-a03-modulo-com-variables-e-outputs.md) · [Módulos com count](../m09-terraform-modules/dp12-m09-a05-modulos-com-count.md) →

## Transcrição

**[00:00]** E para você ver como é que fica fácil você reutilizar o módulo quantas vezes você quiser, eu vou fazer o seguinte, eu vou copiar aqui de novo o módulo. Aqui no caso tem que mudar, tem que colocar aqui no caso 1 e aqui no caso 2 também. O Sun vai ser o mesmo, porque eu vou utilizar o mesmo módulo. E é claro, também tem que mudar aqui o prefixo, porque vai conflitar. utilizar o mesmo modo e é claro também tem que mudar aqui o prefixo que vai conflitar né então aqui eu boto dois e aqui eu boto um e aí dessa forma ao invés de criar só dois arquivos eu vou estar chamando ali o modo eu vou criar quatro porque eu vou chamar o módulo duas vezes e então eu venho aqui no meu terminal né deixa eu ver se eu salvei sal salvei, executa aqui de novo, opa, deixa eu ver aqui, tem que dar o init novamente, eu alterei o projeto e eu estou utilizando o módulo duas vezes e tem que ler ali para poder baixar o plugin e inicializar corretamente.

**[01:02]** Beleza, aí agora eu aplico. O que aconteceu aqui? Ah, putz, cagado aqui, porque eu mudei o nome do módulo. Eu botei o módulo 2 e o 1. Deixa eu colocar aqui o 1 só. Deixa eu ver se foi esse o nome mesmo. Pets, opa, pets01, 01. E no caso aqui eu poderia colocar, mas não vou mexer aqui no output não, tá? Vamos só clicar aqui e ver esse carinha funcionando. Ele vai mostrar só aqui do patch 01. Só que agora, olha lá, eu tenho quatro arquivos. Eu não precisei pegar todos esses recursos aqui que fazem parte da criação do arquivo e copiar e colar, fazer tudo novamente, replicando o código. Não.

**[01:53]** Eu criei o módulo, reaproveitei o código, criei uma caixinha preta para criar esses arquivos e eu só vou chamando aqui no meu módulo raiz quantas vezes eu quiser. E como eu falei, também posso definir o depend zone ali para executar na ordem que eu preciso. Vamos dizer que, sei lá, o pets 2, ou lá, yes, e aplicar aqui novamente, vamos ver a ordem de criação aqui. Deixa eu ver, ó, primeiro ele cria o 1, para depois criar o 2. Então vamos fazer o seguinte, vamos fazer aqui de uma forma em que o 2 ou melhor o patch 1 ele depende do 2 então vou ter que criar o 2 primeiro vamos ver aqui né utilizando opa vem pra cá utilizando o depends on e aí eu coloco aqui ó já tem o autocomplete me ajuda né do vs code fica molezinha de trabalhar né e agora eu vou fazer o seguinte, destroy yes ele destruiu aqui pra mim se eu aplicar novamente vamos ver aqui ele cria o 2 primeiro pra depois criar o 1, por quê? Porque eu falei olha, esse resource o patch 1, ele depende do 2 pra funcionar.

**[03:26]** Então, você vai ter que criar aí na ordem correta, senhor terraform. Então, beleza. Mais um ponto que eu posso utilizar.

---

← [Módulo com variables e outputs](../m09-terraform-modules/dp12-m09-a03-modulo-com-variables-e-outputs.md) · [Módulos com count](../m09-terraform-modules/dp12-m09-a05-modulos-com-count.md) →
