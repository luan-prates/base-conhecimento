---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 11
titulo: "Trivy - Scan de Imagem"
duracao: "11:10"
status: transcrita
conteudo_id: 602
video_id: "7c4575a0-8adf-48d9-90e6-c0505815a09c"
temas: []
---

# Trivy - Scan de Imagem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Trivy - Analise do Dockerfile](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a10-trivy-analise-do-dockerfile.md) · [Trivy - Inventário de softwares instalados (SBOM)](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a12-trivy-inventario-de-softwares-instalados-sbom.md) →

## Conteúdo

Documentação:
 https://aquasecurity.github.io/trivy/v0.48/docs/target/container_image/

## Transcrição

**[00:00]** Agora, vamos fazer o seguinte, deixa eu remover aqui. Vamos fazer agora a verificação realmente de imagem. Vamos escanear a imagem e verificar ali como é que está em relação a vulnerabilidades, a problemas de configuração, verificar o que o Triv vai retornar para mim. Como eu falei antes, eu não vou reconstruir a imagem novamente, como a gente fez no Docker Scout, porque o processo vai ser o mesmo vamos otimizar aqui e já trabalhar com as imagens que a gente já criou então eu vou executar aqui ó é triv image certo colocando aqui a imagem kubedev.io barra imagem imagem qual foi mesmo que eu coloquei?

**[00:48]** deixa eu verificar aqui no meu no meu hub deixa eu executar aqui no no docker opa docker image image ls imagem caótica, então vamos lá vou até pegar aqui vou vou executar aqui ó, triv, image, colocar aqui, no caso eu vou botar a v1, que é tipo, mais caótica que a gente trabalhou, né, até o momento, né, que foi o primeiro que eu fiz, inclusive olha a diferença de tamanho da imagem lá quando a gente começou E ali com o Alpine, utilizando o Node com o Alpine Mas vamos lá, vamos rodar aqui Ele vai fazer a atualização lá do database Vai fazer ali o download, beleza Vai executar e a gente vai ver ali as vulnerabilidades A gente sabe que essa imagem aqui tem bastante vulnerabilidade.

**[01:46]** Olha lá. Ele mostra aqui uma vulnerabilidade crítica. Mas olha só que detalhe interessante. Ele mostra vulnerabilidade, ele mostra um problema crítico no meu arquivo JS. Mas vamos subir aqui. Depois a gente vê isso aí. Vamos lá em cima verificar aqui as informações que ele passa. Ficou bem mal formatado. Eu vou fazer o seguinte. Eu vou diminuir aqui um pouquinho. Vou dar um clear. E vou executar aqui novamente. Aí você executa você vai visualizar aí melhor. Deixa eu diminuir aqui. E aqui. Agora eu acho que vai ficar melhor. Vai ficar bem pequenininho aí, galera, mas depois você dá uma olhadinha e executa que você vai conseguir enxergar melhor.

**[02:33]** Nossa, aqui tá péssimo. Tá muito pequeno. Vou fazer o seguinte. Deixa eu melhorar aqui. Vou botar aqui, é pra texto.txt. Vamos verificar, ver se vai melhorar. Aqui, vou jogar pra cá. Beleza. Vamos ver aqui. Ah, agora eu acho que ficou melhor, né? Que aí pelo menos a gente consegue aqui botar pro lado. Mas aqui, ó. Ele mostra pra mim as vulnerabilidades aqui, ó. No caso, 17 críticos. 132 altos. Aqui, medium, botou 322, botou baixo aqui 500, botou desconhecidos 4, então tem aqui um total de 9 muita vulnerabilidade. E aí aqui a gente tem os detalhes em cada vulnerabilidade aqui da nossa aplicação, com o código aqui CVE também.

**[03:39]** Falando aqui sobre o problema do Bash, botando aqui diversos elementos aqui que a gente sabe que tem, que a gente viu a quantidade de vulnerabilidade. Mas aqui, olha que legal. Ele mostra também aqui a vulnerabilidade do Node.js. Mas olha só que detalhe interessante. Ele mostra problema de vulnerabilidade aqui. Na verdade, não é um problema de vulnerabilidade, mas um problema de configuração que a gente não pegou no docker scout que é a aqui ó eu exibindo né o melhor eu aqui com o meu código com credencial aqui hardcode ó eu tenho meu código aqui do da Amazon é minhas credenciais da Amazon expostas aqui no meu código.

**[04:25]** Você provavelmente não deve ter notado isso ainda. Ou se notou, já viu que eu tinha feito isso, mas eu fiz de propósito. Inclusive, se você tentar usar aí, não vai rolar porque eu já desativei. Mas é legal que aqui eu detectei um problema que o Docker Scout não tinha detectado. Vamos fazer agora o seguinte, vamos executar aqui a versão, a imagem v2, ou melhor vamos botar aqui a v4, que é a nossa última imagem. Eu vou colocar aqui texto vou botar aqui v4.txt executo aqui a mesma coisa. Vamos ver o que ele vai mostrar. Aqui, olha. Aí, ele mostra que a gente zerou aqui as vulnerabilidades.

**[05:13]** A vulnerabilidade da imagem não tem mais. Aqui, olha. Do server.js tem, porque eu não fiz aqui a correção da imagem no caso aqui tirando as credenciais tirando aqui as credenciais da imagem então eu teria que criar de novo né construir novamente para poder corrigir vou fazer isso daqui a pouquinho mas antes eu quero te mostrar o seguinte Que eu posso configurar aqui Eu posso definir o que eu quero escanear Eu posso, junto aqui na execução do TRIV Deixa eu limpar aqui o terminal, que é melhor Aqui, no TRIV, eu posso colocar o TRIV e IMAG E definir o que eu quero escanear E aí eu posso botar aqui, vulnerabilidade, posso botar aqui problemas de configuração, misconfiguration, opa, misconfig, posso definir aqui a parte de secret, e também elementos de licença.

**[06:23]** Eu posso definir aqui exatamente o que eu quero escanear. Então, por exemplo, aqui eu estou fazendo tudo. Estou fazendo toda a parte de escaneamento. Por padrão, ele faz o de vulnerabilidade e o de secret. Problemas de configuração e de licença ele não faz por padrão. Então, aqui eu estou fazendo uma varredura full. Eu estou fazendo um full scan. Então vamos testar aqui. Cube. Dev. I. O. Barra. Imagem. Caótica. Aqui V1. V4. Beleza. Executo. Aí ele vai me dar mais informações. Ele mostra também, não só a parte de vulnerabilidade mas também de configuração e junto também o de secret e licença então aqui, ele me dá mais informações, ele fala inclusive, ele mostra a configuração do Dockerfile, ele fala olha, tem problema aí no Dockerfile, mas a gente já sabe, A parte aqui de Secret. Aqui ele fala, ó, sobre licenças, pra eu ficar atento aqui, ó, sobre licenças que utilizam, ó, GPL.

**[07:34]** Então, ele mostra aqui restrições. Aí você tem que avaliar se você vai utilizar ou não. E aqui ele tem mais algumas informações em relação à minha imagem. Então, cara, eu recomendo que você faça sempre esse full screen aqui. E é claro, eu posso remover também. Por exemplo, eu não quero ver a parte de secret, não quero verificar aqui se eu tenho problemas de configuração de segredos. Se eu executar aqui, ele não vai mostrar mais lá o problema no Node.js. Aqui no caso, porque eu fui lá no topo, deixa eu limpar aqui para ficar melhor. Executar aqui novamente tem o secret.

**[08:21]** Se eu vir aqui, ele não mostra para mim a parte do server.js. Mas vamos fazer o seguinte, vamos corrigir esse cara, antes da gente continuar aqui. Eu vou fazer o seguinte, pior que eu tinha deletado aqui tudo, eu botei aqui a minha imagem aqui já antiga, né? Ou melhor, o Dockerfile antigo. Mas eu vou fazer o seguinte. Eu vou voltar aqui. Vamos voltar aqui. hub.docker.com Beleza. Vamos pegar aqui. Pegar lá o Node. Não tem problema. A gente acerta aqui rapidinho rapidinho aí eu vou criar a imagem v5 deixou procurar aqui ao pai 18 18 pontos 19.0 traço alpine aqui ela faz certo que dá certo aqui beleza é aqui eu tenho server.js que a gente pode vir aqui e colocar o npm install e vai dar o comando de correção beleza igual a gente fez Ok. Ok. Agora eu vou ver aqui.

**[09:48]** Docker image ls. Imagem caótica. E executar aqui. Docker build menos t. Passando aqui no caso a v5. Botando aqui o push para ele subir. E aí eu executo aqui a construção. A gente vai ver aqui. Opa! Não tirei lá a configuração, beleza? Não tirei aqui o secret, né? Agora sim, executo, ele vai fazer aqui a construção e vai enviar aqui as camadas. Deixa ele fazer aqui, vai lá, e agora eu posso fazer aqui novamente o clipe é e mais de colocando aqui a minha imagem ea agora assim zero vulnerabilidade inclusive o gerenciamento de Secret. Então, cara, vale muito a pena você utilizar aqui o Triv também para te ajudar nessa verificação de gerenciamento também de segredos aqui e de configuração. Agora vamos dar mais um passo aqui e ver como gerenciar os nossos softwares verificar o sboom aqui o sboom da nossa imagem utilizando o triv no lugar do docker scout

---

← [Trivy - Analise do Dockerfile](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a10-trivy-analise-do-dockerfile.md) · [Trivy - Inventário de softwares instalados (SBOM)](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a12-trivy-inventario-de-softwares-instalados-sbom.md) →
