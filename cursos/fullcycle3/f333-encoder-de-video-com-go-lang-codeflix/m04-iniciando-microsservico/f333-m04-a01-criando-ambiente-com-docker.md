---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Iniciando Microsserviço"
aula: 1
titulo: "Criando Ambiente Com Docker"
duracao: "04:16"
status: transcrita
conteudo_id: 6005
video_id: "2630de02-2949-41bb-a407-5427b01bc0b8"
temas: []
---

# Criando Ambiente Com Docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Iniciando Microsserviço](f333-m04-iniciando-microsservico.md)

← [Microsserviços funcionando](../m03-apresentacao-do-microsservico/f333-m03-a02-microsservicos-funcionando.md) · [Dockerfile](../m04-iniciando-microsservico/f333-m04-a02-dockerfile.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente tem uma base um pouco melhor do Go, agora que você entendeu um pouco melhor a estrutura que a gente vai utilizar compondo os workers do nosso projeto, a gente vai começar oficialmente a desenvolver o nosso micro serviço. Esse micro serviço não é muito complexo, mas ele tem diversos passos que a gente vai ter que seguir, principalmente porque a gente vai estar fazendo muito download, muito upload de arquivos, tá? Então, vamos lá. Pra facilitar a nossa vida, eu tenho um Dockerfile pronto aqui, tá? Por quê? Porque os nossos vídeos, tá? Eles vão ser encodados no final das contas, extraídos, fragmentados, depois eu vou mostrar o processo pra você, utilizando uma ferramenta que é chamada de Bento4, tá? Bento4.

**[00:52]** Legal? E pra você não perder tempo instalando essa biblioteca, tudo isso, etc, eu tenho um Dockerfile pronto, legal? Que vai facilitar muito a nossa vida pra gente gerar essa imagem e botar tudo pra rodar. E é por isso que eu quero trazer esse camarada aqui prontinho, funcionando pra você, pra gente não perder tempo com isso. Então eu vou fazer o seguinte, galera. Pra gente começar, eu vou copiar esse Dockerfile, tem uma pasta vazia, a gente vai começar do zero esse microserviço, e eu vou colar aqui no final das contas é rodando e instalando aqui, tá?

**[01:48]** Essa biblioteca, que é o Bento 4, legal? Essa biblioteca, ela roda também em Python, então a gente tem que instalar o Python, então aqui está todo o processo de instalação que a gente precisava fazer. Porém, para facilitar também a nossa vida, a gente vai rodar também utilizando o Docker Compose então eu vou criar aqui um arquivo Docker Compose apenas lembrando que depois desse Docker Compose a gente vai criar mais um serviço nele aqui pra rodar o RabbitMQ por hora, eu quero criar a base do nosso projeto apenas a gente vai ter apenas um serviço em Go rodando então eu vou colocar version 3 aqui pra gente, legal? E eu vou colocar aqui services, e aqui eu vou colocar um service chamado app, legal?

**[02:36]** O build dessa app vai ser ponto, legal? Pra ele usar o docker file, e eu vou pedir pra ele compartilhar um volume aqui pra mim, e o volume vai ser o volume atual legal? e a pasta lá dentro do container vai ser barra go barra src, legal? então é basicamente isso que eu tava querendo fazer pra gente iniciar essa aula e pra gente testar essa parada toda aqui, então vamos ver se isso aqui funciona tá? então eu vou dar um docker compose app menos d, aqui pra gente, e ele tem que subir aqui pra gente. Legal? Ah... Ele conseguiu subir, beleza. E agora eu vou dar um docker compose exec app bash e prontinho. E agora eu vou dar um docker-compose exec app-bash.

**[03:26]** E prontinho, estou aqui na nossa imagem. Quer dizer, estou aqui no nosso container que a gente botou para rodar nesse nosso container app. Agora tudo que a gente for executar vai ser aqui nesse container app, onde a gente tem o Go instalado, a gente tem aquela biblioteca Ubuntu 4 instalado Python instalado, GCC instalado tudo que a gente vai precisar pra conseguir fazer todas as maracutaias vamos dizer assim, do nosso vídeo, então esse vídeo aqui era apenas pra gente iniciar o nosso ambiente você tem que ter Docker, legal então aproveita aí, não esquece pra você instalar o Docker pra trabalhar aqui com a gente. Beleza? Um grande abraço para você e até o nosso próximo vídeo.

---

← [Microsserviços funcionando](../m03-apresentacao-do-microsservico/f333-m03-a02-microsservicos-funcionando.md) · [Dockerfile](../m04-iniciando-microsservico/f333-m04-a02-dockerfile.md) →
