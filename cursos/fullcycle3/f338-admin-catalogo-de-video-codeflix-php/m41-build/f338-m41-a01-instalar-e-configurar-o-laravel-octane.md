---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Build"
aula: 1
titulo: "Instalar e configurar o laravel octane"
duracao: "04:06"
status: transcrita
conteudo_id: 10460
video_id: "fa3d26bb-1da4-4236-a1c3-eba6d80270b9"
temas: []
---

# Instalar e configurar o laravel octane

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Build](f338-m41-build.md)

← [Corrigir processo de ci](../m40-logs/f338-m40-a13-corrigir-processo-de-ci.md) · [Criar setup docker para produção com supervisor e swoole](../m41-build/f338-m41-a02-criar-setup-docker-para-producao-com-supervisor-e.md) →

## Transcrição

**[00:00]** Voltei mais uma vez para o futuro, dessa vez para trazer uma novidade bem legal. O que é que a gente vai fazer? Nós vamos utilizar agora o larval octane, o larval octane resumido aqui para você, você pode ler a documentação depois, basicamente a gente vai rodar o larval em memória, utilizando o suo. Aí o octane eu posso utilizar o suo ou o roadrunner. Com o teste de benchmark que eu fiz, testes reais, com o suo ele é bem mais rápido, então a gente vai optar por ele, justamente por ser uma extensão nativa do PHP, que o roadrunner é basicamente um binário em Golang, então a gente vai fazer com recursos nativo do PHP. Então vamos pesquisar aqui na documentação do larval, vamos pôr octane, então a primeira parte que a gente precisa fazer é justamente a instalação do octane, aqui tem todo o passo a passo, tudo como funciona, eu sugiro que você leia isso aqui depois, mas é algo bem simples.

**[00:52]** Vamos instalar o octane, vem aqui no nosso projeto, vou dar um CTRL J, vou abrir aqui um novo terminalzinho, antes de qualquer coisa, eu vou fazer todo esse procedimento, eu poderia deixar aqui para toda vez que fizesse um push para benchmark, eu vou falar mais sobre isso, ele faria o nosso processo de build, que é o que a gente vai fazer depois, mas por ora eu convencer que é um módulo, um recurso bônus, que eu quero mostrar só para nível de curiosidade, que você sim pode utilizar, mas eu vou deixar ele específico em uma branch, eu vou criar uma branch para isso, eu vou chamar ela aqui de deployment, por exemplo, então gate checkout, "-v", para criar essa branch, chamada deployment, deployment, ok, se eu dar um gate branch, eu vou estar nessa branch, certo, ok, então eu vou fazer todo esse procedimento aqui dentro, então a primeira coisa que a gente vai fazer é a instalação do larval octane, vamos aguardar aqui fazer a instalação dele, é relativamente rápida, nosso ambiente ainda não está preparado para trabalhar com o larval octane, ele não está pronto para lidar com o larval octane, ok, próximo passo, fiz a instalação dele, agora vamos pegar o parts octane install, posso copiar aqui para não ter erro, ele vai gerar um arquivo de configuração, vai criar uma entrada no arquivo .env, enfim, e pergunta aqui, você vai utilizar o loadrunner, loadrunner, ou o suo, vou utilizar o suo, opção 1, perfeito, aí eu falo, cria no tutorial vr verde ambiente, essa entrada aqui, octane server e passa ela para octane, para suo, desculpa, então copio aqui, para não ter erro, lembrando também

**[02:37]** quando a gente for subir o supervisor, agora o nosso setup tem que ter o supervisor para garantir que o octane vai estar sempre rodando, esse cenário aqui não é o principal do nginx, o próprio octane já vai expor a porta, já vai receber as porradas, enfim, com o octane a aplicação agora ganha uma robustez gigantesca, vamos criar aqui o nosso octane com as configurações dele, legal, o que eu vou fazer, vem aqui no nosso .env example primeiramente, crio essa entrada, bem importante, o octane, passar aqui para suo, e já vou criar o nosso .env real, para não esquecer, já está aqui, ele criou para mim automático, legal, só vou dar um espaçozinho, e ali só está para comitar, o que mais que eu preciso fazer, aí agora tem mais algumas configurações, o nosso ambiente ainda, ele sugere que você trabalhe consigo, nosso ambiente como eu disse, ainda não está preparado para trabalhar com o octane, porque o nosso docker file, ele não tem a extensão do suo, eu poderia simplesmente tentar habilitar ela aqui e subir o supervisor, mas eu vou trazer um docker file mais robusto, acho que vai fazer mais sentido, então por ora eu vou encerrar essa aula aqui, onde a gente simplesmente fez a instalação do octane, e agora a gente vai preparar o nosso ambiente para atender o suo, o octane e tudo que precisa para esse ambiente bem robusto, para a gente fazer o build da nossa aplicação, então a gente cria uma imagem, uma aplicação dockerizada, vai ficar bem legal.

---

← [Corrigir processo de ci](../m40-logs/f338-m40-a13-corrigir-processo-de-ci.md) · [Criar setup docker para produção com supervisor e swoole](../m41-build/f338-m41-a02-criar-setup-docker-para-producao-com-supervisor-e.md) →
