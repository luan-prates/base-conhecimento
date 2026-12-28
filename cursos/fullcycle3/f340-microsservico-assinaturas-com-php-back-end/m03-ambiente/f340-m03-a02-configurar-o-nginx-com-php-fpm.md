---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Ambiente"
aula: 2
titulo: "Configurar o nginx com php fpm"
duracao: "05:48"
status: transcrita
conteudo_id: 12759
video_id: "1eae4e21-075a-4360-b88b-2a68256e774d"
temas: []
---

# Configurar o nginx com php fpm

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Ambiente](f340-m03-ambiente.md)

← [Criar imagem docker php fpm 8](../m03-ambiente/f340-m03-a01-criar-imagem-docker-php-fpm-8.md) · [Adicionar composer ao projeto e configurar psr 4](../m03-ambiente/f340-m03-a03-adicionar-composer-ao-projeto-e-configurar-psr-4.md) →

## Transcrição

**[00:00]** Então, continuando aqui, o que é que a gente tem que fazer agora? Justamente criar, por exemplo, posso utilizar outra ferramenta, o Apache ou o NGX, mas no caso eu vou utilizar o próprio NGX, justamente para fazer esse Proxpass, onde ele recebe as requisições, por exemplo, numa determinada porta, posso falar que a porta 88, ou tanto faz, a porta aqui, e vai redirecionar, e vai fazer justamente o redirecionamento batendo aqui no nosso PHPFPM. Então, a gente já tem aqui o nosso container do PHPFPM, que é esse daqui, eu até chamei de PHPFPM, tanto faz, simplesmente para deixar bem explícito o que é que ele faz, mas vamos criar agora o nosso do NGX. NGX é o nome do nosso serviço aqui, e aqui a gente utiliza uma imagem, eu poderia obviamente criar um Dockerfile para o NGX, economizar ele, eu poderia fazer tudo isso, mas eu posso simplesmente utilizar uma imagem ponta, NGX na versão latest, versão mais atual, beleza?

**[00:56]** Próxima coisa que a gente vai fazer, definir quais portas, então eu vou expor a porta, por exemplo, 88 da minha máquina, vou colocar entre aspas duplas, que evita erros, dependendo do seu operacional, 88, e vou escutar a porta 80, que eu vou expor dentro do meu container do NGX, beleza? Próxima coisa, volumes, ponto bem importante, o volumes aqui é justamente esse mesmo Orkiddy, onde eu trabalhei aqui, os volumes eu tenho que mapear para dentro, é a mesma coisa, então ponto barra var, para pegar os arquivos local e mapear para dentro dos nossos volumes. E por último agora, eu defino as nossas redes, quais redes vai estar, tem que colocar na mesma rede para um conseguir comunicar com o outro, porque dessa forma um container consegue comunicar com o outro através do nome, e beleza, está definido.

**[01:47]** Próxima coisa que a gente precisa fazer, eu preciso criar um arquivo de configuração para fazer o Proxpass, ou seja, para receber as execuções na porta 80 dentro do meu container, e redirecionar para o meu container app, que é o do PHP e FPM. Então o que eu vou fazer aqui, eu vou criar aqui na raiz do nosso projeto, na raiz mesmo, diretório do Docker, dentro do Docker eu vou criar um diretório chamado do NGX, para ter as configurações específicas do NGX, que eu podia ter do PHP e FPM aqui, enfim, PHP-IN para customizar, e aqui eu vou criar um, por exemplo, app.conf, poderia ser qualquer nome, tanto faz o nome aqui. Esse cara que eu vou copiar para evitar isso, porque ele tem bastante detalhezinhos, mas eu explico aqui como que funciona. Um listing na porta 80, o nosso index vai ser um index.php, então ele vai tentar achar um arquivo chamado index.php, eu defino o nosso document-root, que é justamente aquele document que a gente mapeou lá para o nosso container, onde está o nosso worker.d, que é barra var www, perfeito, e eu falei que vai ser dentro de publics, um ponto bem importante, até mesmo pelas questões de segurança, para não expor arquivos de configuração do nosso projeto.

**[02:52]** O nosso document-root aqui. Aqui entra a parte mais importante, então vai pegar aqui as configurações de location do nosso .php, e aqui ele vai fazer o test.tgi.pass, que é justamente o prox.pass, mandando para um serviço chamado app, presta bastante atenção, se eu colocar aqui o nome de app, aqui tem que ser app, se eu colocar, por exemplo, php, tem que ser php, então o nome que você colocar nesse serviço aqui, tem que ser o mesmo nome, que senão não vai funcionar. Aqui é só para gerar logs, aqui as demais configurações, é tudo padrão, que conforme a própria documentação do label, manda você fazer os gerenciamentos, etc. É um arquivo bem padrão, configuração padrão, e agora o que eu vou fazer para finalizar aqui o nosso setup?

**[03:37]** Eu vou mapear, nesse container, este arquivo que a gente acabou de definir, eu vou mapear ele, então eu vou copiar ele, .docker, nginx, nosso app.conf, e eu vou mover ele para dentro do nosso container do nginx, .ntc, modifica as configurações do nginx, nginx, .conf.d, com o nome de default.conf, porque com isso você faz o replace de um arquivo que você já tem lá, arquivo de .conf. Perfeito? Vamos ver se ficou tudo certo, .ntc, .nginx, .conf.d e .conf.

**[04:24]** É isso que a gente precisa. Agora eu já posso subir este container, e a gente já pode testar a nossa brincadeira. .toj aqui, .docker, compose, .app-d, para subir também o nosso container do nginx, a gente está fazendo o pull da imagem aqui, baixando ela, foi, só que deu um erro aqui porque a minha porta 888 já está alocada, não tem problema, pode remover um outro quando a gente já está utilizando esta porta, ou eu posso vir aqui, e expor a porta 888, 888, vamos rodar o nosso projeto nesta porta aqui. Perfeito. Então agora se eu vier no browser, o browser, e acesse localhost 8888, já tem que abrir o nosso HP Info. Vou atacar, e está aqui.

**[05:19]** Vamos ver, a gente já tem a aplicação PHP, e eu consigo agora trabalhar nela. Um ponto legal aqui, eu posso vir aqui agora e dar simplesmente um echo teste, atualiza aqui, funciona perfeitamente, e a gente já consegue trabalhar nesta aplicação. É isso aí, e bora continuar.

---

← [Criar imagem docker php fpm 8](../m03-ambiente/f340-m03-a01-criar-imagem-docker-php-fpm-8.md) · [Adicionar composer ao projeto e configurar psr 4](../m03-ambiente/f340-m03-a03-adicionar-composer-ao-projeto-e-configurar-psr-4.md) →
