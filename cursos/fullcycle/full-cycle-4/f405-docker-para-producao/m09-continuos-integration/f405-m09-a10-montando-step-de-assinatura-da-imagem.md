---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 10
titulo: "Montando step de assinatura da imagem"
duracao: "10:34"
status: transcrita
conteudo_id: 16886
video_id: "10692788-eadb-4084-972c-cfb21aa9d49c"
temas: []
---

# Montando step de assinatura da imagem

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Montando step do build final](../m09-continuos-integration/f405-m09-a09-montando-step-do-build-final.md) · [Montando CI com Docker Bake](../m09-continuos-integration/f405-m09-a11-montando-ci-com-docker-bake.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos terminar a esteira de CI fazendo a assinatura com o co-sign. Então teremos a última etapa de sign-image. Eu tinha me esquecido de acrescentar essa etapa final aqui na imagem, mas ela já está atualizada no repositório. Com o Cosign, nós podemos utilizar os certificados efêmeros sem ter que ficar se preocupando em gerar um certificado, colocá-lo na Secrets ou algo do tipo. Nós podemos usar apenas o nosso login com o próprio GitHub para realizar essa assinatura. Então, vai ser assim que a gente vai fazer. A SIGSTORE disponibiliza uma Action já prontinha para usar o Cosign, chamada de Cosign Installer. Mas eu vou deixar como referência também o Norway, que nós vimos durante o curso. Também já tem uma action para utilizá-lo. E aqui mais abaixo tem mais detalhes, tem até um exemplo de como que se pode usar com a Azure, porque agora a Azure está adotando essa ferramenta como padrão. Dentro do CI e ML, eu já fiz a implementação do que é necessário.

**[01:10]** Primeira coisa, usar a action em si. Então, install cos, somente se for diferente de pull request, eu só quero assinar se for uma imagem que foi gerada com o build final, que nós usamos essa mesma condicional. Então, usa a assinatura da action na versão 3.5.0, e a versão do cosign a ser utilizada é a 2.2.4. Então, aqui só faz a instalação. Na etapa seguinte de assinar a imagem publicada, que vai ser assinada caso não seja o pull request, aí terá o comando do cosign, mas aqui temos mais opções para contemplar toda a lista de tags que nós podemos ter.

**[01:55]** Então, passamos duas variáveis de ambiente que vão ficar apenas no contexto dessa step que está sendo executada, com tags. Estamos pegando as tags geradas pelo docker metadata que está mais acima. Nós podemos ter a tag 1, tag 2, tag 3, elas ficam separadas entre vírgula. E aqui o digress da imagem que conseguimos pegar da step build final, que é o build final. Ele tem o SHA-256 com o hash correspondente à imagem. Então, no run, fazemos um echo em todas as tags com o pipe e o comando xargs, "-i", nós vamos extrair todas essas tags, passando-as para o callsign e colocando exatamente aqui. Então, nós teremos algo assim, callsign, sign "--yes", mais, argentinaluis, barra, docker, prod, teste, dois pontos, nem a IA conseguiu identificar, por exemplo, latest, isso aqui é o nome completo da imagem, tem tudo aqui de identificação, tem a tag, tem o digest Aí ele vai dar um espaço, vai repetir de novo e colocar a outra tag. E nós assinamos todas essas tags. Então serve pra isso. Apenas utilizando os artifícios do próprio Linux. Mas a questão aqui está em como que vai ser feito o login. Nós já vimos lá na aula de assinatura do Cosign, nós temos que nos autenticar no Google ou no GitHub

**[04:05]** E claro que isso aqui não vai ser possível, porque não teremos a oportunidade de ter uma interface visual. Isso aqui tem que ser automatizado. Mas essas plataformas, GitHub, Google ou qualquer uma dessas redes sociais, dessas aplicações maiores que permitem que você faça o login nela para acessar uma outra plataforma, todas trabalham com o protocolo OpenID Connect, que está em cima do OAuth2. Então, esse protocolo aqui permite ter o single sign-on. Que é você fazer a autenticação em um lugar e você já está autenticado em todo mundo que está apontado para esse lugar centralizado de autenticação, que é o que essas plataformas estão fazendo. Então, esse OpentConnect acaba gerando um token que pode ser compartilhado com terceiros para eles saberem que você está autenticado até mesmo para usar essa autenticação e essa configuração que está aqui em cima Aqui na parte de Permissions, nós temos que acrescentar um id token write. Então, eu já estou autenticado no momento que eu estou fazendo ali essa execução com o GitHub Actions. Então, ele vai usar esse token dessa autenticação compartilhado com o co-sign e aí com menos e menos yes, ele já vai fazer o processo automaticamente usando esse token e gerando a assinatura. Simplesmente assim. Então, por isso que esses certificados efêmeros são muito eficientes, por conta da facilidade de se trabalhar. Vamos fazer aqui o commit e um push "-f".

**[06:08]** Aí ela até identificou. Nós temos aqui o padrão do OpenID Connect, que é essa abreviação. OpenID Connect. Então ele vai começar a executar todas as etapas, vai ser muito rápido porque temos tudo já em cache. Claro que teve um erro porque eu não coloquei isso aqui como um comentário. Logo vi que ele estava tag1, tag2. Estava realmente estranho, então vamos realizar um novo commit. Eu até achei que era alguma coisa de autenticação. Muitas vezes acontece um erro se passa o pior cenário na cabeça e não o cenário mais simples. Pode ser um erro bobo que acabou de acontecer. Então deixa ele rodar aqui novamente. Já está na parte de vulnerabilidades, já devemos ter uma resposta em breve. A parte do build final vai andar bem rápido. Aí ele vai fazer a assinatura jogando como nós já tínhamos visto antes. Ela vai ficar publicada no próprio registry. Já temos o login com o docker, então não tem mais nenhuma outra configuração. Pronto. Agora já está fazendo o build final. Já está gerando inclusive o sbone. Fazendo o push. Agora sim.

**[07:44]** Instalou o callsign e aí ele vai fazer a assinatura. Tem aqui o comando, foi feito, mas no final das contas vamos ter as tags, na verdade somente essa tag e o diagram em si. Pronto, já temos a assinatura, ele vai mostrar que ele fez o push da assinatura para o registry, então teremos Aqui está a assinatura, nós já vimos que o padrão que ele utiliza é esse. E essa aqui é a imagem que acabou de subir. Poderíamos ter outras tags também, mas todas apontariam para a mesma assinatura, de qualquer forma. E está aqui o ponto SIG. No log do GitHub Action é mostrado o índice que é criado no record. Nós já vimos isso também lá no capítulo, então posso pegar esse número e jogar naquele site de busca. Então aqui está a assinatura feita. Podemos fazer a verificação.

**[08:55]** se essa assinatura é válida. Mas as duas informações necessárias, que são o identity e o opendconnectissure, são um pouquinho diferentes do que a gente está acostumado. Porque o identity não tem um e-mail relacionado, não vai ser o meu, apesar de eu estar logado com a Argentina Luiz, Ele vai pegar o endereço do repositório até o arquivo arroba a referência do commit. Essa informação está descrita aqui. E o endereço do isser é o token.actions.github.usercontent.com Então, com essas duas informações mais a imagem e a sua devida tag, vamos dar um Enter.

**[09:49]** Pronto. Então aqui estamos com a assinatura validada. Então poderíamos usar o cosign, aí já entraria em questões de como organizar o nosso servidor de produção. Antes de fazer o pull da imagem, eu quero validar se essa nova imagem está válida. Poderia validar em várias etapas. Entraria aí o deploy contínuo, mas enfim. Temos aqui a assinatura feita e fechamos todas as etapas. Agora nós vamos ver o uso do bake e também do buildcloud do docker para que a gente possa fechar o capítulo.

---

← [Montando step do build final](../m09-continuos-integration/f405-m09-a09-montando-step-do-build-final.md) · [Montando CI com Docker Bake](../m09-continuos-integration/f405-m09-a11-montando-ci-com-docker-bake.md) →
