---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 7
titulo: "ADD"
duracao: "04:43"
status: transcrita
conteudo_id: 490
video_id: "25db11e5-18e8-42a1-8c33-f0e8d28fc419"
temas: []
---

# ADD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [COPY](../m09-avancando-em-imagens-docker-com/dp05-m09-a06-copy.md) · [LABEL](../m09-avancando-em-imagens-docker-com/dp05-m09-a08-label.md) →

## Transcrição

**[00:00]** O copy, ele faz a cópia de arquivos da minha máquina, do diretório aqui da minha máquina, para dentro da imagem. Beleza? Eu tenho que estar aqui no contexto e ok. Agora, eu tenho também o add. O add, ele também faz a cópia, ele funciona parecido com o copy, mas o add também pode ser utilizado para arquivos remotos ou arquivos compactados. o Edge também pode ser utilizado para arquivos remotos ou arquivos compactados. Dessa forma aqui. Se eu quiser, por exemplo, sei lá, por algum motivo eu quero pegar a página do Google e salvar num HTML aqui dentro da minha imagem. Eu posso utilizar aqui o Edge e utilizar aqui o https://www.ogle.com na e criar aqui o página.html posso colocar esse cara aqui e aí o que que vai acontecer no momento em que eu fazer o processo de build ele vai pegar aí o conteúdo, vai colocar dentro da minha imagem e quando eu executar aqui o container, da mesma forma que eu fiz antes, eu vou ter o página.html com o conteúdo da página do Google.

**[01:16]** Aqui no caso eu coloquei a página do Google, mas você pode botar, sei lá, um repositório de projeto, algum arquivo remoto que você tenha disponível e queira copiar aqui para a sua imagem. Mas além disso, o Edge também funciona para arquivos compactados. Então, vamos dizer o seguinte, eu tenho aqui, deixa eu criar aqui um diretório arquivo e aqui, deixa eu mover para cá, e aqui eu vou colocar mais um arquivo também ela teste. TXT certo vou botar aqui teste certo dessa forma aqui e agora eu vou fazer o seguinte eu vou compactar esse arquivo num ponto tar então eu vou utilizar aqui o tar é menos zcvf botar aqui teste ponto tar certo dessa forma aqui ponto gz dessa forma e aí eu vou botar aqui ó arquivos na bibliodiretório aqui arquivos executo opa cadê a não arquivo beleza a beleza não é esta aqui ó teste.tar.gz agora que que eu vou fazer eu vou pegar aqui e vou botar aqui é de teste deixa eu pegar aqui ó meu arquivo para não fazer besteira e vou botar aqui meu diretório corrente também certo dessa

**[03:01]** forma e aí que que vai acontecer ele vai copiar copiar o arquivo compactado e vai jogar para cá ou ele vai descompactar tudo dentro da imagem? Vamos dar uma olhada. Deixa eu botar aqui o build. Executo novamente. Está lá, pegou aqui o google.com página.html. Isso é um ponto bem interessante também. Você percebe que quando utiliza o ed pegando aqui o https na fazendo o acesso remoto ele acaba não fazendo o uso de cache né porque como é um arquivo remoto na internet putz esse cara vai ser alterado a todo momento então ele não faz aqui o cache Então é importante ter isso em mente também Ou você evita usar Ou você coloca ele aqui por último Para aproveitar o cache das outras camadas E aí Aqui no caso ele já construiu Agora eu vou fazer o seguinte Vou executar aqui E aí vamos ver o conteúdo Olha lá, ele pegou e descompactou Então agora Se eu vir aqui, entrar em arquivo, tá lá os meus dois arquivos. Então o Edge você vai utilizar para arquivos remotos e arquivos compactados. Você deve estar pensando assim, ah Fabrício, putz, o Edge faz cópia igual copy, faz ali também remoto, compactado, vou o add não faça isso é uma boa prática você dar preferência em utilizar o copy no lugar do add só utiliza o add se você precisar desses dois cenários utilizar para arquivo remoto ou para arquivo compactado se não utiliza o copy que é

---

← [COPY](../m09-avancando-em-imagens-docker-com/dp05-m09-a06-copy.md) · [LABEL](../m09-avancando-em-imagens-docker-com/dp05-m09-a08-label.md) →
