---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Módulos"
aula: 1
titulo: "Introdução aos módulos"
duracao: "02:24"
status: transcrita
conteudo_id: 7318
video_id: "eecc2364-60c7-48ec-a810-44a00c4e4fbe"
temas: []
---

# Introdução aos módulos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Módulos](f311-m04-modulos.md)

← [Criando deployment e destruindo cluster](../m03-criando-cluster-kubernetes/f311-m03-a16-criando-deployment-e-destruindo-cluster.md) · [Criando módulo de VPC](../m04-modulos/f311-m04-a02-criando-modulo-de-vpc.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a trabalhar no Terraform com módulos, é isso mesmo. Eu acredito que até agora a nossa jornada foi bem interessante, porque a gente conseguiu te mostrar passo a passo de como provisionar os nossos ambientes. A gente foi e inclusive provisionou o nosso cluster utilizando o Terraform. Porém, o que acontece? Eu não sei se você se lembra, mas quando nós estávamos mostrando aqui o site do Terraform, o registry aqui, a gente tinha uma parte chamada de providers e a outra parte aqui chamada de módulos. Vamos dar uma olhada aqui, olha só, BrowseProviders e BrowseModules. Mas Wesley, o que é um módulo no final das contas? Como que isso vai me ajudar no dia a dia?

**[00:54]** Na realidade, módulos é um conceito bem interessante, ele pega um agrupamento de resources e coloca tudo junto. Então, ao invés de você digitar ali um monte de coisa, linhas e mais linhas gigantes, você pega apenas essa chamada do módulo e ele vai executar tudo aquilo pra você. E o mais interessante é que no Terraform a gente já tem módulos pra tudo, pra tudo. Dá uma olhada aqui, módulos, se eu pegar aqui a Terraform e a AWS Módules pra VPC, eu tenho 160 opções de parâmetros que eu posso passar, 109 parâmetros que eu posso receber e ele utiliza aqui junto pra fazer esse módulo funcionar, 76 resources diferentes.

**[01:43]** Então dá pra perceber que a utilização aqui, a pegada é bem diferente, olha só, eu coloco o módulo, eu falo o source, da onde que o módulo tá, passo os parâmetros que eu quero e ele vai criar tudo isso pra mim. Obviamente, tá? Obviamente que eu não queria ficar com uma explicação rasa aqui como essa, então o que a gente vai fazer no nosso próximo vídeo? A gente vai pegar todas aquelas opções que a gente trabalhou até agora no Terraform e nós vamos converter tudo aquilo pra gente poder trabalhar com módulos. Bora nessa? Então até o nosso próximo vídeo!

---

← [Criando deployment e destruindo cluster](../m03-criando-cluster-kubernetes/f311-m03-a16-criando-deployment-e-destruindo-cluster.md) · [Criando módulo de VPC](../m04-modulos/f311-m04-a02-criando-modulo-de-vpc.md) →
