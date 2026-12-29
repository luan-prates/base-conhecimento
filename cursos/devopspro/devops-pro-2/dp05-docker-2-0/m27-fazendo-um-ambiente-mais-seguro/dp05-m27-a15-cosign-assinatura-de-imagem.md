---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 15
titulo: "Cosign - Assinatura de Imagem"
duracao: "13:41"
status: transcrita
conteudo_id: 606
video_id: "2f188196-0ca9-4e5b-becc-f2d72cd7e0d7"
temas: []
---

# Cosign - Assinatura de Imagem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [****Cosign - Gerando par de Chaves****](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a14-cosign-gerando-par-de-chaves.md) · [Linux Capabilities e Docker Privileged - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a16-linux-capabilities-e-docker-privileged-introducao.md) →

## Conteúdo

Página com a documentação de Instalação:
 https://docs.sigstore.dev/system_config/installation/

## Transcrição

**[00:00]** Agora que a gente tem o par de chaves, eu posso fazer a assinatura da imagem. Eu poderia pegar a imagem que eu criei lá no meu repositório, a imagem caótica, e simplesmente colocar lá e fazer a assinatura sem problema nenhum. Mas eu vou fazer o seguinte, vou fazer o processo aqui todo do zero. Construção da imagem, assinatura, subir para o repositório e tudo mais. Então, o que eu vou fazer o seguinte, vou fazer o processo aqui todo do zero. Construção da imagem, assinatura, subir pro repositório e tudo mais. Então, o que eu vou fazer aqui? Eu vou utilizar aqui, no caso, o mesmo projeto, tá? O projeto caótico, mas, cara, só vou mudar o repositório, certo? O processo de construção vai ser o mesmo. Eu vou fazer o seguinte, eu vou executar aqui, né, docker build O processo de construção vai ser o mesmo. Eu vou fazer o seguinte. Eu vou executar aqui.

**[00:47]** Docker build. Menos t. No caso, eu vou usar o kubedev de novo. Kubedev io. Barra. E vou botar aqui. Imagem assinada. E aí, eu vou botar aqui. V1. Construir. E beleza. Vou fazer aqui o processo de construção rapidinho, né? Porque eu estou utilizando aqui o mesmo Dockerfile, então tem o cache, está tudo certo. E eu criei aqui a minha imagem. Se eu vir aqui, Docker image.js, beleza. Imagem assinada, está aqui. Agora eu posso pegar esse cara e subir para o repositório. Então eu venho aqui, docker push e envio lá pro repositório, ele vai criar o repositório lá pra mim, deixa eu até abrir aqui no browser um um repositório, aqui a página do meu repositório se eu vir aqui, ó, tá lá já imagem assinada criou aqui o repositório tem aqui a aqui ó tá lá já imagem assinada na criou aqui o repositório tem aqui a tag é no caso V1 beleza aqui até agora o processo que eu fiz foi criar a imagem até agora eu não assinei não fiz nada disso por enquanto a minha imagem ela tá sem assinatura tá nesse primeiro processo aqui onde eu não tinha um par de chave nada disso ainda tendo problema aqui de segurança que alguém possa ir lá e a uma outra imagem e subir no lugar da minha então que que eu vou fazer agora eu vou assinar essa imagem como é que eu faço para assinar a imagem eu venho aqui é co-sign sign comando pra assinar a imagem, eu vou passar aqui a minha chave, no caso

**[02:28]** vai ser a minha chave privada o cosine, opa cosine.py vai ser a minha chave, e eu coloco aqui a imagem que eu quero assinar no caso vai ser a cubedev, deixa eu pegar aqui o nome pra não ter problema aqui vai ser a imagem assinada não é pra não errar aqui na digitação imagem assinada v1 e aí eu não preciso botar aqui com texto nada disso que eu tô simplesmente assinando aqui a minha imagem vem aqui vai pedir a minha senha. Eu coloco aqui a minha senha, certo? Opa, acho que eu coloquei a imagem errada. Ou melhor, eu botei a minha senha errada. Acho que eu digitei aqui errado.

**[03:15]** Ah lá, agora foi. Ele assinou aqui. Ele vai mostrar o contrato e tal, para eu aceitar. No caso aqui, eu vou aceitar, beleza. E aí, o que ele vai fazer? Ele vai criar o arquivo, vai pegar o hash da minha imagem, certo? Pegar o hash da imagem que eu quero assinar, vai utilizar como tag e vai subir para o repositório. Então, se eu pegar aqui e atualizar, eu tenho aqui, cadê? Olha lá, eu tenho aqui, cadê? Olha lá, ó. Eu tenho aqui como se fosse uma imagem também, só que a tag dela é o resto dessa imagem. Então, se eu vir aqui, ó, e comparar, deixa eu botar aqui lado a lado, né? Eu tenho aqui, ó, D7C594, você vai ver que aqui, ó, é o mesmo hash. Aqui, ó, D97C594, você vai ver que aqui é o mesmo hash.

**[04:05]** Aqui eu dei 97, C594 e tal. Então, aqui, isso é a assinatura da minha imagem. Então, agora, eu assinei aqui a minha imagem. Ela está assinada. Então, agora, eu estou protegendo aqui essa versão aqui da imagem. Se alguém subir aqui e sobrescrever a imagem, cara, essa imagem não vai estar assinada. A gente vai ver que, putz, não está válida, não vai ser executada no ambiente. Como é que eu faço para verificar aqui como eu vejo se a minha imagem está assinada. Como é que eu faço a verificação? É fácil. Eu venho aqui, boto aqui, cosine, verify.

**[04:54]** E aí eu passo aqui, no caso, a chave pública, cosine.pub. E aí eu coloco aqui a imagem. No caso, V1, ele vai verificar a assinatura. Aqui, quando ele baixa, ele verifica. Beleza, está assinada. Certo? Eu posso também fazer o seguinte, na assinatura eu posso adicionar alguns parâmetros. Posso, por exemplo, vir aqui e botar algumas informações sobre a assinatura. Posso botar aqui no sign, passar aqui junto com a chave, passar aqui alguns parâmetros. Posso vir aqui, botar o "-a", botar aqui como, por exemplo, proprietário igual a, sei lá, Fabrício Veronese.

**[05:47]** Certo? Dessa forma. E aí eu executo, ele vai pedir a minha senha novamente. Ele vai sobrescrever a assinatura. Deixa eu ver aqui. Ele vai sobrescrever a assinatura. Deixa eu ver aqui agora. Atualizar. Vamos ver. vai sobre escrever a assinatura eu ver aqui agora atualizar vamos ver aqui ó ele sobre escreveu aqui assinatura mas eu verificar que agora na com o ver e vai mostrar aqui ó a assinatura e aqui ele tem o parâmetro que eu coloquei, Fabrício Verones. E um ponto muito legal também é que eu posso fazer o seguinte, eu posso fazer aqui a assinatura, fazer o sign novamente, só que ao invés de passar a chave aqui como um arquivo eu posso utilizar variável de ambiente dessa forma aqui ó deixa eu ver aqui e antes eu vou colocar o meu a minha chave como variável de ambiente vou botar aqui cosine é underscore key certo bota aqui e aí eu vou executar aqui um cat o meu co-sign aqui opa co-sign ponto aqui deixa eu verificar aqui está certo beleza executo tá lá, se eu der um env aqui agora, eu consigo verificar aqui, ó, o conteúdo da minha chave privada,

**[07:30]** o cosine key, certo? E aí, eu consigo executar aqui o mesmo comando de assinatura, só que agora a minha chave, ao invés de ser aqui o arquivo, eu boto como variável de ambiente. Boto aqui dois pontos. Parará. Opa. Coloco aqui cosine underscore key. E aí ele vai fazer aqui a assinatura. Pede a chave também. Beleza. Adiciona aqui. ok, beleza, fiz aqui o processo, assinei novamente, e eu posso fazer a mesma coisa com a verificação, eu posso vir aqui, export, botar aqui o cosine underscore, botar aqui o cosine underscore botar aqui pub vou botar aqui cosine pub e aí eu boto aqui igual tal cat cosine ponto pub dessa forma novamente se eu vir aqui um env ele vai mostrar aqui o meu arquivo, o conteúdo do arquivo e aí eu posso fazer a mesma coisa cosine verify ele vai mostrar aqui o meu arquivo, o conteúdo do arquivo, e aí eu posso fazer a mesma coisa.

**[08:52]** Cosine, verify, passando aqui, aqui, deixa eu limpar aqui para ficar melhor. Cosine, verify, passando aqui a aqui só que agora por variável de ambiente cosine underscore pub e aqui passando a no caso aqui eu já tinha copiado aqui mas pegar lá o nome de novo aqui opa fiz besteira vou colocar aqui imagem assinada no caso aqui v1 roda aqui vai funcionar da mesma forma olha lá com parâmetro e tudo agora vamos fazer o seguinte essa minha imagem ela está assinada agora eu vou fazer o seguinte eu vou simular aqui na a construção de uma imagem com a mesma tag é enviar lá para o repositório e verificar isso a alteração ver o que que vai acontecer eu vou então reconstruir aqui só que agora eu vou botar um código sem safada que eu vou botar um código safado aqui, vou botar aqui um run, ou então eu posso botar aqui deixa eu botar aqui aqui no meu arquivo no server eu vou colocar aqui um console.log botar aqui código safado código safadinho, safadinho.

**[10:32]** Vou colocar aqui, beleza? Agora eu vou fazer aqui o processo de construção de novo. Vamos pegar aqui o nome de novo da imagem, no caso aqui é a assinada v1 né então vamos lá docker build menos vou botar aqui o push já para ele já subir ó e aí eu boto menos t beleza no caso v1, contexto e executo. Opa! Ah, faz certo o grafeto, né? Coloco aqui menos t, e aí eu subo esse cara. Aí vai fazer lá o processo, ela vai construir, deixa ele terminar.

**[11:20]** Beleza. Subiu aqui, né? Se eu verificar aqui no meu repositórioório eu já vou ver que tem alguma coisa estranha porque porque vai ter aqui assinatura beleza e eu verificando aqui o v1 ó aqui ó o resto já é diferente então pô tem alguma coisa esquisita Algo não está certo aqui Mas, pra verificar Eu verifico aqui pela assinatura com verify E aí eu posso botar aqui o arquivo ou não Eu posso botar a variável de ambiente ou não Cosine.pub E aí eu coloco aqui a minha imagem Que no caso é a V1 Executo, olha lá, opa, cosine verify, cosine.pub, não achou o cosine, ué, o que eu fiz aqui?

**[12:19]** Pera aí, vamos ver. Cosine, ah, putz, se faz certo, dá certo, né? Escreve certo o negócio também, né? Aqui Vamos lá Ah, putz, eu botei consigne É consigne Aqui Agora sim Olha lá, ó Ele deu erro, ó As assinaturas não batem Então, dessa forma, eu consigo fazer com que isso aqui não aconteça. E aí, é claro, no meu ambiente aqui de execução, eu posso colocar esse processo todo numa pipeline CICD, para a minha pipeline verificar a assinatura. Eu posso colocar isso como uma regra de admissão no Kubernetes. A gente vai ver isso no treinamento de kubernetes eu mostro isso lá na parte de segurança também como fazer essa verificação então cabe a você implementar aqui o processo de assinatura de imagem é claro isso aqui tem que estar guardado não pode ser acessado ali por qualquer pessoa. Você pode colocar num gerenciamento de chaves, enfim, isso aqui não pode estar de fácil acesso, certo?

**[13:34]** Então, dessa forma, você consegue ter muito mais segurança no teu ambiente de containers no seu ambiente Docker.

---

← [****Cosign - Gerando par de Chaves****](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a14-cosign-gerando-par-de-chaves.md) · [Linux Capabilities e Docker Privileged - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a16-linux-capabilities-e-docker-privileged-introducao.md) →
