---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 5
titulo: "Helm Kustomize"
duracao: "05:41"
status: transcrita
conteudo_id: 19087
video_id: "c40f2ce7-ddb7-4943-8668-b9e4a21020d6"
temas: []
---

# Helm Kustomize

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Helm Beneficios e Limitacoes](../m01-helm-na-pratica/f424-m01-a04-helm-beneficios-e-limitacoes.md) · [Instalação](../m01-helm-na-pratica/f424-m01-a06-instalacao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Voltando aqui à nossa aula, a gente vai dar continuidade para o módulo 1, hoje a gente está falando das diferenças entre o Realm e o Customize. Então eu vou avançar aqui na nossa apresentação e a gente vai estar entendendo. Como eu mencionei nas aulas anteriores, o Realm é um gerenciador de pacotes para o Kubernetes, então ele vai ter suporte tanto ao template, gerenciamento de dependências, ao versionamento das nossas aplicações. Em contrapartida, o Customize pratica a customização diretamente nos manifestos do Kubernetes, nos existentes. Então, ele acaba fazendo ali uma sobreposição. Ele só descreve um arquivo existente que a gente esteja utilizando dos manifestos.

**[00:47]** Nesse comparativo, a gente pode entender as principais vantagens de cada uma dessas abordagens. E ambas, especificamente aqui nesse ponto dos manifestos, elas permitem a personalização de um conjunto de manifestos do Kubernetes e essa é praticamente a extensão em que elas são semelhantes. Esses são os únicos requisitos ali que eles são parecidos. Então, de vez em quando elas têm um objetivo bem distinto. Então, enquanto o Realm vai focar... em ser um gerenciador de pacotes e dependências do Kubernetes, como a gente veio a aprender ao longo das aulas, além de fornecer o suporte à criação de modelos e o controle de versão da nossa aplicação. A gente está fazendo ali o deploy, a gente cria uma análise. Por outro lado, o Customize tem o objetivo geral de realmente personalizar os manifests do Kubernetes, sobrepondo as alterações, o que a gente chama de overlaying.

**[01:43]** Portanto, o Customize se limita ao uso dos manifestos, seja em YAML ou em JSON, enquanto o Realm introduz esse conceito de recurso que permite modular os artefatos. Então, a gente começa a falar de artefatos, que são nossos charts, o que torna ali um trabalho com o Realm um pouco mais complexo. E aí, já olhando aqui, apesar dessa complexidade, o Realm é uma solução mais robusta e simplifica o nosso processo, o gerenciamento dos nossos pacotes. Ele vai exigir que a gente tenha que aprender a trabalhar com o modelo e a estrutura geral de como os charts se compõem, como que a gente faz a composição de um chart, além do ciclo de vida dos charts.

**[02:30]** Em contrapartida, o Customize acaba sendo mais simples de trabalhar, a gente acaba só utilizando os próprios arquivos de manifesto do próprio Kubernetes. É mais simples, introduz uma linguagem de template um pouco mais amigável. Por isso a gente foi falar do JSON também. Apesar de eu preferir o YAML, que ele acaba sendo mais legível. No Realm a gente tem um sistema mais completo, mais robusto de template. Então ele vai ter condicionais, loops, funções que a gente vai conseguir fazer ali. Substituição de variáveis também. O YAML Customizer tem uma estratégia que é o Helm Charts, O tanto JSON Pets Tem prefixo e sufixo de nomes que a gente pode estar utilizando, como os labels, annotations. O Uno realmente vai ter lá o empacotamento e gerenciamento das nossas aplicações e ele vai conseguir lidar com as dependências de uma forma mais inteligente, igual a gente comentou nas aulas anteriores.

**[03:28]** Isso assemelha muito ao gerenciador de pacote do Linux, do Mac, lá o Homebrew, o APT, o DNF do Fedora. Já no Customize, a gente tem o direcionamento de customizações para o ambiente. A gente normalmente vai ter lá o arquivozinho de dev, a gente vai ter o de staging, vai ter o de prod. Então, para quem já está familiarizado com o Terraform, também tem essa estratégia. Você tem lá um arquivo, um tf .vars ali para o ambiente de dev, ou mod, prod, mas a gente também consegue estar criando ali um dinâmico. Então, essa é a vantagem do Realm. A gente consegue se assemelhar um pouco mais ao Terraform nesse sentido. É o gerenciamento das aplicações, a gente consegue estar criando ali releases, né, dentro do nosso charts.

**[04:14]** E o legal é que depois, na próxima aula, já dando um spoiler, a gente vai estar navegando um pouquinho sobre o Artifact Hub, então a gente vai entender como que ele estrutura, né, tanto a versão da aplicação quanto a versão do chart. No Customize, a gente vai ter o gerenciamento ali de customizações específicas, né, do... opa, acabei repetindo isso, é... As aplicações de patch e modificações normalmente não vão ter duplicado os arquivos do VM. Em contrapartida, às vezes isso pode acontecer com o Helm, às vezes você precisa ter que duplicar um arquivo para poder estar configurando outro trecho ou aplicando algum patch em específico. No Helm, a gente pode ter uma customização mais avançada via arquivos de template e arquivos de valores. Pegando o gancho.

**[05:04]** Quando você fala que você pode ter mais de um arquivo para poder estar aplicando, às vezes você quer deixar ele dinâmico e exige que você tenha mais arquivos ali na composição do chart. Mas no geral é isso. Essa é uma visão que eu queria trazer entre essas duas ferramentas. E na próxima aula a gente vai estar olhando mais como que faz a configuração do setup, como que a gente consegue estar baixando ali. É um chart oficial do Artifact Hub. Está instalando e conseguindo visualizar essa aplicação funcionando. Beleza? Bom, por hoje é isso. Eu espero que você tenha gostado dessa aula. Te vejo na próxima.

---

← [Helm Beneficios e Limitacoes](../m01-helm-na-pratica/f424-m01-a04-helm-beneficios-e-limitacoes.md) · [Instalação](../m01-helm-na-pratica/f424-m01-a06-instalacao.md) →
